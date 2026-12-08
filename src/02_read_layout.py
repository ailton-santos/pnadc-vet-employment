"""Parse IBGE SAS input layout, search variable dictionary, and build Parquet subset.

Purpose:
    1. Parse the SAS-style fixed-width input layout (input_*.txt) into a table
       of (variable, start, width, end, is_string, colspec).
    2. Provide an accent-insensitive, case-insensitive keyword search helper
       over the official IBGE .xls dictionary so variable codes and categories
       can be verified before any modeling configuration is finalized.
    3. Read the >1 GB fixed-width microdata inside the ZIP archive in chunks,
       keeping only columns configured in config/config.yaml, filtering early by
       UF and age range, logging row counts at every filter, and saving to Parquet.
Inputs:
    config/config.yaml (paths, reading, population_filter, variables)
    data/raw/PNADC_2025_trimestre2_20260619.zip
    data/raw/input_PNADC_trimestre2_20260619.txt
    data/raw/dicionario_PNADC_microdados_trimestre2_20260619.xls
Outputs:
    data/processed/pnadc_2025_q2_subset.parquet (when run without --search-dictionary)
    docs/dictionary_search_output.md (when run with --search-dictionary)
How to run:
    python src/02_read_layout.py --search-dictionary
    python src/02_read_layout.py
"""

from __future__ import annotations

import argparse
import io
import logging
import re
import sys
import unicodedata
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

# Ensure repo root is importable when executed directly as `python src/02_read_layout.py`
if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config, resolve_path, setup_logging

SAS_INPUT_PATTERN = re.compile(r"@(\d+)\s+([A-Za-z0-9_]+)\s+(\$?)(\d+)\.")

DEFAULT_SEARCH_KEYWORDS = [
    "técnico",
    "curso",
    "carteira",
    "posição na ocupação",
    "ocupad",
    "peso",
    "estrato",
    "UPA",
    "idade",
    "sexo",
    "cor ou raça",
    "nível de instrução",
    "anos de estudo",
    "rendimento",
    "situação do domicílio",
    "condição no domicílio",
    "unidade da federação",
]


def normalize_text(value: Any) -> str:
    """Return lowercase, accent-stripped string for robust Portuguese keyword matching."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    text = unicodedata.normalize("NFKD", str(value))
    without_accents = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", without_accents).strip().lower()


def _clean_cell(value: Any) -> str:
    """Convert an Excel cell to a clean single-line string, returning '' for NaN."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def parse_sas_layout(layout_path: Path, encoding: str = "latin-1") -> pd.DataFrame:
    """Parse SAS '@' column specs into a table of (variable, start, width, end, is_string, colspec).

    SAS '@' positions are 1-indexed, whereas pandas.read_fwf colspecs expect
    0-indexed half-open intervals (start - 1, start - 1 + width).
    """
    if not layout_path.exists():
        raise FileNotFoundError(f"SAS layout file not found: {layout_path}")

    rows: list[dict[str, Any]] = []
    with layout_path.open("r", encoding=encoding, errors="replace") as handle:
        for line in handle:
            match = SAS_INPUT_PATTERN.search(line)
            if not match:
                continue
            start_1idx = int(match.group(1))
            var_name = match.group(2)
            is_string = match.group(3) == "$"
            width = int(match.group(4))
            rows.append(
                {
                    "variable": var_name,
                    "start": start_1idx,
                    "width": width,
                    "end": start_1idx + width - 1,
                    "is_string": is_string,
                    "colspec": (start_1idx - 1, start_1idx - 1 + width),
                }
            )

    if not rows:
        raise ValueError(f"No SAS '@' field definitions found in {layout_path}")

    layout_df = pd.DataFrame(rows)
    return layout_df


def _detect_dictionary_columns(sheet_df: pd.DataFrame) -> tuple[int, dict[str, int]]:
    """Locate the header row and column indices inside an IBGE PNAD Contínua .xls sheet."""
    for row_idx in range(min(15, len(sheet_df))):
        row_norm = [normalize_text(val) for val in sheet_df.iloc[row_idx].tolist()]
        joined = " | ".join(row_norm)
        if ("codigo" in joined and "variavel" in joined) or ("posicao" in joined and "tamanho" in joined):
            col_map: dict[str, int] = {}
            for col_idx, cell_text in enumerate(row_norm):
                if "posicao" in cell_text:
                    col_map.setdefault("position", col_idx)
                elif "tamanho" in cell_text:
                    col_map.setdefault("length", col_idx)
                elif "codigo" in cell_text and "variavel" in cell_text:
                    col_map.setdefault("var_code", col_idx)
                elif "quesito" in cell_text:
                    col_map.setdefault("quesito_start", col_idx)
                elif "categori" in cell_text:
                    col_map.setdefault("cat_start", col_idx)
                elif "periodo" in cell_text:
                    col_map.setdefault("period", col_idx)

            # Check subheader row immediately below for Quesito (Nº / Descrição) and Categorias (Tipo / Descrição)
            if row_idx + 1 < len(sheet_df):
                sub_norm = [normalize_text(val) for val in sheet_df.iloc[row_idx + 1].tolist()]
                quesito_start = col_map.get("quesito_start", 3)
                cat_start = col_map.get("cat_start", 5)
                for c_idx, sub_text in enumerate(sub_norm):
                    if c_idx >= quesito_start and c_idx < cat_start and "descri" in sub_text:
                        col_map["var_desc"] = c_idx
                    elif c_idx >= cat_start:
                        if "tipo" in sub_text or "cod" in sub_text:
                            col_map.setdefault("cat_code", c_idx)
                        elif "descri" in sub_text:
                            col_map.setdefault("cat_desc", c_idx)

            # Standard IBGE fallback positions if merged subheaders omit text
            col_map.setdefault("position", 0)
            col_map.setdefault("length", 1)
            col_map.setdefault("var_code", 2)
            col_map.setdefault("var_desc", col_map.get("quesito_start", 3) + 1)
            col_map.setdefault("cat_code", col_map.get("cat_start", 5))
            col_map.setdefault("cat_desc", col_map.get("cat_start", 5) + 1)
            return row_idx + 2, col_map

    raise ValueError("Could not detect IBGE dictionary header row in Excel sheet.")


def load_dictionary_blocks(dictionary_path: Path) -> list[dict[str, Any]]:
    """Parse all sheets of the IBGE .xls dictionary into structured variable blocks."""
    if not dictionary_path.exists():
        raise FileNotFoundError(f"IBGE dictionary file not found: {dictionary_path}")

    sheets: dict[str, pd.DataFrame] = pd.read_excel(
        dictionary_path, sheet_name=None, header=None, dtype=str
    )

    blocks: list[dict[str, Any]] = []
    for sheet_name, raw_df in sheets.items():
        if raw_df.empty:
            continue
        try:
            start_row, col_map = _detect_dictionary_columns(raw_df)
        except ValueError:
            continue

        current_block: dict[str, Any] | None = None
        num_cols = raw_df.shape[1]

        def get_cell(row_vals: list[Any], key: str) -> str:
            idx = col_map.get(key, -1)
            if 0 <= idx < num_cols:
                return _clean_cell(row_vals[idx])
            return ""

        for r_idx in range(start_row, len(raw_df)):
            row_vals = raw_df.iloc[r_idx].tolist()
            var_code = get_cell(row_vals, "var_code")
            pos = get_cell(row_vals, "position")
            length = get_cell(row_vals, "length")
            var_desc = get_cell(row_vals, "var_desc")
            cat_code = get_cell(row_vals, "cat_code")
            cat_desc = get_cell(row_vals, "cat_desc")
            period = get_cell(row_vals, "period")

            # A valid variable code starts a new variable block
            if var_code and re.match(r"^[A-Za-z][A-Za-z0-9_]*$", var_code):
                current_block = {
                    "sheet": sheet_name,
                    "variable": var_code,
                    "position": pos,
                    "length": length,
                    "description": var_desc,
                    "period": period,
                    "categories": [],
                }
                blocks.append(current_block)
                if cat_code or cat_desc:
                    current_block["categories"].append((cat_code, cat_desc))
            elif current_block is not None:
                # Continuation row: either extra description text or category values
                if cat_code or cat_desc:
                    current_block["categories"].append((cat_code, cat_desc))
                elif var_desc and not pos and not length:
                    # Section banners often span column 0; only append if it looks like continuation
                    if _clean_cell(row_vals[0]) == "":
                        current_block["description"] = (
                            f"{current_block['description']} {var_desc}".strip()
                        )

    return blocks


def search_dictionary(dictionary_path: Path, keywords: list[str]) -> pd.DataFrame:
    """Search the official IBGE .xls dictionary for keywords (case/accent-insensitive)."""
    blocks = load_dictionary_blocks(dictionary_path)
    norm_keywords = [(kw, normalize_text(kw)) for kw in keywords]

    matched_rows: list[dict[str, Any]] = []
    for block in blocks:
        cat_text = " | ".join(f"{c}: {d}" if c else d for c, d in block["categories"])
        searchable = normalize_text(
            f"{block['variable']} {block['description']} {cat_text}"
        )
        hits = [orig for orig, norm in norm_keywords if norm and norm in searchable]
        if hits:
            matched_rows.append(
                {
                    "variable": block["variable"],
                    "position": block["position"],
                    "length": block["length"],
                    "description": block["description"],
                    "categories": cat_text,
                    "matched_keywords": ", ".join(hits),
                    "sheet": block["sheet"],
                    "categories_list": block["categories"],
                }
            )

    return pd.DataFrame(matched_rows)


def format_search_results_markdown(
    results_df: pd.DataFrame,
    keywords: list[str],
    dictionary_path: Path,
) -> str:
    """Render dictionary keyword matches as structured Markdown for variable confirmation."""
    lines: list[str] = [
        "# IBGE PNAD Contínua 2025 Q2 — Dictionary Keyword Search Output",
        "",
        f"- **Source dictionary**: `{dictionary_path.as_posix()}`",
        f"- **Keywords searched ({len(keywords)})**: " + ", ".join(f"`{k}`" for k in keywords),
        f"- **Total unique variables matched**: {len(results_df)}",
        "",
    ]

    if results_df.empty:
        lines.append("No matching variables found.")
        return "\n".join(lines)

    for _, row in results_df.iterrows():
        lines.append(f"## `{row['variable']}` — {row['description']}")
        lines.append(
            f"- **Sheet**: {row['sheet']} | **Position**: {row['position']} | **Length**: {row['length']}"
        )
        lines.append(f"- **Matched keywords**: {row['matched_keywords']}")
        cats: list[tuple[str, str]] = row["categories_list"]
        if cats:
            lines.append("- **Categories**:")
            for cat_code, cat_desc in cats:
                code_display = f"`{cat_code}`" if cat_code else "`(blank)`"
                lines.append(f"  - {code_display}: {cat_desc}")
        lines.append("")

    return "\n".join(lines)


def _collect_configured_columns(config: dict[str, Any]) -> list[str]:
    """Collect all confirmed variable codes from config, failing loudly if any TODO remains."""
    var_cfg = config["variables"]
    required_groups = ["survey_design", "treatment", "outcomes", "covariates"]
    missing_keys: list[str] = []
    columns: list[str] = []

    for group in required_groups:
        group_dict: dict[str, Any] = var_cfg[group]
        for key, val in group_dict.items():
            # Category code lists (e.g., *_codes) are values, not column names
            if key.endswith("_codes"):
                if val is None:
                    missing_keys.append(f"variables.{group}.{key}")
                continue
            if val is None:
                missing_keys.append(f"variables.{group}.{key}")
            elif isinstance(val, list):
                columns.extend(str(v) for v in val)
            else:
                columns.append(str(val))

    if missing_keys:
        raise ValueError(
            "Cannot read full microdata yet because the following config variables are still null/TODO: "
            + ", ".join(missing_keys)
        )

    # Deduplicate while preserving order
    return list(dict.fromkeys(columns))


def read_microdata_subset(
    zip_path: Path,
    layout_df: pd.DataFrame,
    selected_columns: list[str],
    config: dict[str, Any],
    logger: logging.Logger,
) -> pd.DataFrame:
    """Read fixed-width microdata in chunks, keeping only configured columns and filters."""
    if not zip_path.exists():
        raise FileNotFoundError(f"Microdata ZIP not found: {zip_path}")

    layout_lookup = layout_df.set_index("variable")
    missing_in_layout = [col for col in selected_columns if col not in layout_lookup.index]
    if missing_in_layout:
        raise KeyError(
            f"Configured columns not found in SAS layout: {missing_in_layout}"
        )

    colspecs = [tuple(layout_lookup.loc[col, "colspec"]) for col in selected_columns]
    chunksize = int(config["reading"]["chunksize"])
    encoding = str(config["reading"].get("encoding", "latin-1"))

    pop_cfg = config["population_filter"]
    uf_filter = str(pop_cfg["uf_code"])
    age_min = int(pop_cfg["age_min"])
    age_max = int(pop_cfg["age_max"])

    uf_col = str(config["variables"]["survey_design"]["uf"])
    age_col = str(config["variables"]["covariates"]["age"])

    total_read = 0
    total_after_uf = 0
    total_after_age = 0
    filtered_chunks: list[pd.DataFrame] = []

    with zipfile.ZipFile(zip_path, mode="r") as archive:
        txt_members = [m for m in archive.namelist() if m.lower().endswith(".txt")]
        if not txt_members:
            raise FileNotFoundError(f"No .txt microdata file found inside {zip_path}")
        member_name = txt_members[0]
        logger.info("Reading fixed-width member '%s' in chunks of %d rows.", member_name, chunksize)

        with archive.open(member_name, mode="r") as raw_stream:
            text_stream = io.TextIOWrapper(raw_stream, encoding=encoding, errors="replace")
            reader = pd.read_fwf(
                text_stream,
                colspecs=colspecs,
                names=selected_columns,
                dtype=str,
                chunksize=chunksize,
            )

            for chunk_idx, chunk in enumerate(reader, start=1):
                total_read += len(chunk)

                if uf_filter.lower() != "all":
                    chunk = chunk[chunk[uf_col].str.strip() == uf_filter.strip()]
                total_after_uf += len(chunk)

                age_numeric = pd.to_numeric(chunk[age_col], errors="coerce")
                chunk = chunk[(age_numeric >= age_min) & (age_numeric <= age_max)]
                total_after_age += len(chunk)

                if not chunk.empty:
                    filtered_chunks.append(chunk)

                if chunk_idx % 5 == 0:
                    logger.info(
                        "Chunk %d processed | cumulative read=%d | after_uf=%d | after_age=%d",
                        chunk_idx,
                        total_read,
                        total_after_uf,
                        total_after_age,
                    )

    logger.info(
        "Subsetting complete | total_read=%d | after_uf(%s)=%d | after_age(%d-%d)=%d",
        total_read,
        uf_filter,
        total_after_uf,
        age_min,
        age_max,
        total_after_age,
    )

    if not filtered_chunks:
        return pd.DataFrame(columns=selected_columns)
    return pd.concat(filtered_chunks, ignore_index=True)


def _parse_args() -> argparse.Namespace:
    """Parse CLI arguments so dictionary search can run independently of full subsetting."""
    parser = argparse.ArgumentParser(
        description="Parse IBGE SAS layout, search dictionary, or extract Parquet subset."
    )
    parser.add_argument(
        "--search-dictionary",
        action="store_true",
        help="Search the IBGE .xls dictionary for keywords and save docs/dictionary_search_output.md.",
    )
    parser.add_argument(
        "--keywords",
        nargs="+",
        default=DEFAULT_SEARCH_KEYWORDS,
        help="Keywords to search in the IBGE dictionary.",
    )
    parser.add_argument(
        "--output-md",
        default="docs/dictionary_search_output.md",
        help="Markdown output path for dictionary search results.",
    )
    return parser.parse_args()


def main() -> None:
    """Entry point for Stage 2 layout parsing, dictionary search, and subsetting."""
    args = _parse_args()
    config = load_config()
    logger = setup_logging(config.get("logging", {}).get("level", "INFO"))

    layout_path = resolve_path(config["paths"]["layout_txt"])
    dictionary_path = resolve_path(config["paths"]["dictionary_xls"])

    if args.search_dictionary:
        logger.info("Parsing SAS layout for reference: %s", layout_path)
        layout_df = parse_sas_layout(
            layout_path, encoding=str(config["reading"].get("encoding", "latin-1"))
        )
        logger.info("Parsed %d variables from SAS layout.", len(layout_df))

        logger.info("Searching IBGE dictionary: %s", dictionary_path)
        results_df = search_dictionary(dictionary_path, args.keywords)
        markdown_text = format_search_results_markdown(
            results_df, args.keywords, dictionary_path
        )

        output_md_path = resolve_path(args.output_md)
        output_md_path.parent.mkdir(parents=True, exist_ok=True)
        output_md_path.write_text(markdown_text, encoding="utf-8")
        logger.info(
            "Saved %d matched variables to %s", len(results_df), output_md_path
        )
        sys.stdout.write(markdown_text + "\n")
        return

    layout_df = parse_sas_layout(
        layout_path, encoding=str(config["reading"].get("encoding", "latin-1"))
    )
    logger.info("Parsed %d variable definitions from %s", len(layout_df), layout_path)

    selected_columns = _collect_configured_columns(config)
    logger.info("Selected %d configured columns for extraction.", len(selected_columns))

    zip_path = resolve_path(config["paths"]["data_zip"])
    subset_df = read_microdata_subset(zip_path, layout_df, selected_columns, config, logger)

    subset_path = resolve_path(config["paths"]["subset_parquet"])
    subset_path.parent.mkdir(parents=True, exist_ok=True)
    subset_df.to_parquet(subset_path, index=False)
    logger.info("Saved subset Parquet (%d rows) to %s", len(subset_df), subset_path)


if __name__ == "__main__":
    main()
