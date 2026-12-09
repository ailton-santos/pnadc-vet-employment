"""Clean variables, construct treatment/outcomes/covariates, and log missingness.

Purpose:
    Construct the analysis-ready dataset strictly from confirmed config variable
    codes: treatment (completed technical secondary course via V3019A/V3021A/V3023A),
    outcomes (employed, formal, formal_strict defined for everyone in the sample),
    baseline covariate dummies (age, age_sq, female, race, urban, area type,
    household position, household size), and untouched survey design variables
    (UF, Estrato, UPA, V1028, household_id). Explicitly verifies exclusion of
    post-treatment variables (VD4010, VD4011, VD4019, VD4020).
Inputs:
    config/config.yaml
    data/processed/pnadc_2025_q2_subset.parquet
Outputs:
    data/processed/analysis_sample.parquet
    results/tables/missingness_summary.csv
    docs/variable_dictionary.md
How to run:
    python src/03_clean.py
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config, resolve_path, setup_logging

COVARIATE_COLUMNS = [
    "age",
    "age_sq",
    "female",
    "race_black",
    "race_brown",
    "race_other",
    "urban",
    "area_rest_rm",
    "area_rest_ride",
    "area_rest_uf",
    "hh_pos_spouse",
    "hh_pos_child",
    "hh_pos_other",
    "hh_size",
]


def _to_int_code(series: pd.Series) -> pd.Series:
    """Parse string/numeric IBGE category codes into nullable integer codes."""
    cleaned = series.astype("string").str.strip()
    cleaned = cleaned.replace("", pd.NA)
    return pd.to_numeric(cleaned, errors="coerce").astype("Int64")


def build_treatment_and_outcomes(df: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Filter to target population and construct binary treatment and outcome indicators."""
    out = df.copy()
    pop_cfg = config["population_filter"]
    var_cfg = config["variables"]
    design_cfg = var_cfg["survey_design"]
    treat_cfg = var_cfg["treatment"]
    outcome_cfg = var_cfg["outcomes"]

    uf_col = str(design_cfg["uf"])
    age_col = str(var_cfg["covariates"]["age"])
    edu_col = str(pop_cfg["education_var"])
    edu_codes = {int(c) for c in pop_cfg["education_codes"]}

    uf_code = str(pop_cfg["uf_code"]).strip()
    age_min = int(pop_cfg["age_min"])
    age_max = int(pop_cfg["age_max"])

    if uf_code.lower() != "all":
        out = out[out[uf_col].astype("string").str.strip() == uf_code].copy()

    age_num = pd.to_numeric(out[age_col], errors="coerce")
    out = out[(age_num >= age_min) & (age_num <= age_max)].copy()

    edu_num = _to_int_code(out[edu_col])
    out = out[edu_num.isin(edu_codes)].copy()

    curr_col = str(treat_cfg["currently_attending"])
    prev_col = str(treat_cfg["previous_attendance"])
    comp_col = str(treat_cfg["completion"])

    curr_code = _to_int_code(out[curr_col])
    prev_code = _to_int_code(out[prev_col])
    comp_code = _to_int_code(out[comp_col])

    curr_excl = {int(c) for c in treat_cfg["currently_attending_exclude_codes"]}
    vet_att = {int(c) for c in treat_cfg["vet_attended_codes"]}
    vet_comp = {int(c) for c in treat_cfg["vet_completed_codes"]}
    ctrl_codes = {int(c) for c in treat_cfg["control_never_attended_codes"]}

    is_currently_attending = curr_code.isin(curr_excl).fillna(False)
    is_treated = (~is_currently_attending) & prev_code.isin(vet_att).fillna(False) & comp_code.isin(vet_comp).fillna(False)
    is_control = (~is_currently_attending) & prev_code.isin(ctrl_codes).fillna(False)

    out["treated"] = np.where(is_treated, 1, np.where(is_control, 0, np.nan))
    out = out[out["treated"].notna()].copy()
    out["treated"] = out["treated"].astype(int)

    emp_col = str(outcome_cfg["employed_status"])
    emp_codes = {int(c) for c in outcome_cfg["employed_codes"]}
    formal_col = str(outcome_cfg["formal_status"])
    formal_codes = {int(c) for c in outcome_cfg["formal_codes"]}
    formal_strict_codes = {int(c) for c in outcome_cfg["formal_strict_codes"]}

    emp_code = _to_int_code(out[emp_col])
    formal_code = _to_int_code(out[formal_col])

    # Defined across ALL individuals in the sample (no conditioning on employment)
    out["employed"] = emp_code.isin(emp_codes).fillna(False).astype(int)
    out["formal"] = formal_code.isin(formal_codes).fillna(False).astype(int)
    out["formal_strict"] = formal_code.isin(formal_strict_codes).fillna(False).astype(int)

    return out


def build_baseline_covariates(
    df: pd.DataFrame,
    config: dict[str, Any],
    logger: logging.Logger | None = None,
) -> tuple[pd.DataFrame, list[str]]:
    """Construct baseline dummy covariates and verify exclusion of post-treatment variables."""
    out = df.copy()
    var_cfg = config["variables"]
    cov_cfg = var_cfg["covariates"]
    design_cfg = var_cfg["survey_design"]
    excluded_cfg = var_cfg.get("excluded_post_treatment", {})

    excluded_codes = {str(v) for v in excluded_cfg.values() if v is not None}
    leaked = excluded_codes.intersection(set(out.columns))
    if leaked:
        raise AssertionError(f"Post-treatment variables unexpectedly present in subset: {sorted(leaked)}")

    age_vals = pd.to_numeric(out[str(cov_cfg["age"])], errors="coerce")
    sex_vals = _to_int_code(out[str(cov_cfg["sex"])])
    race_vals = _to_int_code(out[str(cov_cfg["race_colour"])])
    urban_vals = _to_int_code(out[str(cov_cfg["urban_rural"])])
    area_vals = _to_int_code(out[str(cov_cfg["area_type"])])
    hhpos_vals = _to_int_code(out[str(cov_cfg["household_position"])])
    hhsize_vals = pd.to_numeric(out[str(cov_cfg["household_size"])], errors="coerce")

    out["age"] = age_vals.astype(float)
    out["age_sq"] = (age_vals ** 2).astype(float)

    # Sex: 1=Male (ref), 2=Female
    out["female"] = np.where(sex_vals.isna(), np.nan, (sex_vals == 2).astype(float))

    # Race/colour (V2010): 1=White (ref), 2=Black, 4=Brown (Parda), {3,5,9}=Other
    out["race_black"] = np.where(race_vals.isna(), np.nan, (race_vals == 2).astype(float))
    out["race_brown"] = np.where(race_vals.isna(), np.nan, (race_vals == 4).astype(float))
    out["race_other"] = np.where(race_vals.isna(), np.nan, race_vals.isin([3, 5, 9]).astype(float))

    # Urban/rural (V1022): 1=Urban, 2=Rural (ref)
    out["urban"] = np.where(urban_vals.isna(), np.nan, (urban_vals == 1).astype(float))

    # Area type (V1023): 1=Capital (ref), 2=Rest of RM, 3=Rest of RIDE, 4=Rest of UF
    out["area_rest_rm"] = np.where(area_vals.isna(), np.nan, (area_vals == 2).astype(float))
    out["area_rest_ride"] = np.where(area_vals.isna(), np.nan, (area_vals == 3).astype(float))
    out["area_rest_uf"] = np.where(area_vals.isna(), np.nan, (area_vals == 4).astype(float))

    # Household position (VD2002): 1=Head (ref), 2=Spouse, 3=Child, >=4=Other
    out["hh_pos_spouse"] = np.where(hhpos_vals.isna(), np.nan, (hhpos_vals == 2).astype(float))
    out["hh_pos_child"] = np.where(hhpos_vals.isna(), np.nan, (hhpos_vals == 3).astype(float))
    out["hh_pos_other"] = np.where(hhpos_vals.isna(), np.nan, (hhpos_vals >= 4).astype(float))

    out["hh_size"] = hhsize_vals.astype(float)

    # Drop empty dummy categories (e.g., area_rest_ride in São Paulo)
    active_covs: list[str] = []
    for col in COVARIATE_COLUMNS:
        if col in {"area_rest_rm", "area_rest_ride", "area_rest_uf", "race_black", "race_brown", "race_other", "hh_pos_spouse", "hh_pos_child", "hh_pos_other"}:
            if out[col].fillna(0).sum() == 0:
                if logger is not None:
                    logger.info("Dropping empty dummy category: %s", col)
                out = out.drop(columns=[col])
                continue
        active_covs.append(col)

    # Survey design columns in clean numeric/string types
    weight_col = str(design_cfg["weight"])
    psu_col = str(design_cfg["psu"])
    stratum_col = str(design_cfg["stratum"])
    uf_col = str(design_cfg["uf"])

    out[weight_col] = pd.to_numeric(out[weight_col], errors="coerce")
    out[psu_col] = out[psu_col].astype("string").str.strip()
    out[stratum_col] = out[stratum_col].astype("string").str.strip()
    out[uf_col] = out[uf_col].astype("string").str.strip()
    out["household_id"] = (
        out["UPA"].astype("string").str.strip()
        + "_"
        + out["V1008"].astype("string").str.strip()
        + "_"
        + out["V1014"].astype("string").str.strip()
    )

    return out, active_covs


def report_and_filter_missing(
    df: pd.DataFrame,
    required_cols: list[str],
    logger: logging.Logger,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute per-variable missingness counts and perform complete-case filtering."""
    total_rows = len(df)
    records: list[dict[str, Any]] = []
    for col in required_cols:
        n_miss = int(df[col].isna().sum())
        pct_miss = (100.0 * n_miss / total_rows) if total_rows > 0 else 0.0
        records.append(
            {
                "variable": col,
                "total_rows": total_rows,
                "n_missing": n_miss,
                "pct_missing": round(pct_miss, 4),
            }
        )
        logger.info("Missing check | %-16s | n_missing=%d (%.3f%%)", col, n_miss, pct_miss)

    missing_df = pd.DataFrame(records)
    clean_df = df.dropna(subset=required_cols).copy()
    logger.info(
        "Complete-case filter: %d -> %d rows (%d dropped).",
        total_rows,
        len(clean_df),
        total_rows - len(clean_df),
    )
    return clean_df, missing_df


def write_variable_dictionary(output_path: Path, active_covs: list[str]) -> None:
    """Write docs/variable_dictionary.md with confirmed IBGE descriptions, English names, and roles."""
    dropped_note = (
        "Dropped because empty in São Paulo (UF=35)"
        if "area_rest_ride" not in active_covs
        else "Active indicator"
    )
    rows = [
        ("Design", "State (UF)", "UF", "Unidade da Federação", "Federative Unit (State)", "`35` = São Paulo", "Sample restricted to UF == 35"),
        ("Design", "Stratum", "Estrato", "Estrato", "Sampling stratum", "7-digit code", "Preserved untouched for survey design"),
        ("Design", "PSU (UPA)", "UPA", "Unidade Primária de Amostragem (UPA)", "Primary Sampling Unit", "9-digit code", "Resampled in cluster bootstrap (1,174 UPAs in sample)"),
        ("Design", "Survey weight", "V1028", "Peso do domicílio e das pessoas", "Calibrated quarterly person/household weight", "Continuous positive float", "Used in weighted descriptives and ATT (matched controls inherit treated pair's weight)"),
        ("Design", "Domicile selection no.", "V1008", "Número de seleção do domicílio", "Domicile selection number", "`01`–`14`", "Component of `household_id = UPA + V1008 + V1014`"),
        ("Design", "Panel", "V1014", "Painel", "Sample group / panel", "`01`–`99`", "Component of `household_id = UPA + V1008 + V1014`"),
        ("Population filter", "Age", "V2009", "Idade do morador na data de referência", "Age in years", "`25`–`64`", "Working-age adults after typical schooling completion"),
        ("Population filter", "Highest education level", "VD3004", "Nível de instrução mais elevado alcançado (padronizado 9 anos)", "Highest educational attainment", "`5` = Médio completo (robustness: `5, 6, 7`)", "Primary sample restricted to `VD3004 == 5`"),
        ("Check", "Years of schooling", "VD3005", "Anos de estudo (padronizado 9 anos)", "Standardized years of schooling", "`0`–`16`", "Kept for Stage 2/3 checks only"),
        ("Treatment", "Currently attending technical/magistério", "V3019A", "... frequenta curso técnico de nível médio ou curso normal (magistério)?", "Currently attending technical secondary or normal/teaching course", "`1`=Tech, `2`=Magistério, `3`=No, blank=N/A", "Codes `1` and `2` excluded from analytical sample; legacy `V3019` 100% blank in 2025 Q2"),
        ("Treatment", "Previously attended technical/magistério", "V3021A", "Anteriormente, ... frequentou curso técnico de nível médio ou curso normal (magistério)?", "Previously attended technical secondary or normal/teaching course", "`1`=Tech, `2`=Magistério, `3`=No, blank=N/A", "`1` (with `V3023A==1`) = Treated; `3` = Control; `2` (magistério) excluded; legacy `V3021` 100% blank"),
        ("Treatment", "Completed previous technical/magistério", "V3023A", "... concluiu este curso técnico ou normal (magistério) que frequentou?", "Completed previously attended technical/teaching course", "`1`=Yes, `2`=No, blank=N/A", "`1` required for `treated=1`; `2` excluded; legacy `V3023` 100% blank"),
        ("Outcome (Secondary)", "Employed", "VD4002", "Condição de ocupação na semana de referência (14+ anos)", "Employment status in reference week", "`1`=Employed -> `1`; else `0`", "Defined for everyone in sample (includes unemployed and out of labour force)"),
        ("Outcome (Primary)", "Formal employment", "VD4009", "Posição na ocupação e categoria do emprego do trabalho principal", "Formal employment (signed contract or statutory/military)", "`1, 3, 5, 7` -> `1`; else `0`", "Defined for everyone in sample without conditioning on employment to avoid selection bias"),
        ("Outcome (Robustness)", "Formal employment (strict CLT)", "VD4009", "Posição na ocupação e categoria do emprego do trabalho principal", "Formal employment with *carteira assinada* only", "`1, 3, 5` -> `1`; else `0`", "Excludes code `7` (military and statutory civil servants); defined for everyone"),
        ("Check", "Labour force status", "VD4001", "Condição em relação à força de trabalho na semana de referência", "Labour force participation status", "`1`=In LF, `2`=Out of LF", "Kept for diagnostic checks"),
        ("Covariate", "Age & Age squared", "V2009", "Idade do morador na data de referência", "Age in years (`age`) and `age^2` (`age_sq`)", "Numeric (`25`–`64`)", "Included in propensity score"),
        ("Covariate", "Female", "V2007", "Sexo", "Sex indicator (`female` = 1 if Female)", "`1`=Male (ref), `2`=Female", "Binary dummy"),
        ("Covariate", "Race / colour", "V2010", "Cor ou raça", "Self-reported race/colour dummies", "`1`=White (ref), `2`=Black, `4`=Brown (*Parda*), `{3,5,9}`=Other", "Asian (`3`), Indigenous (`5`), Ignored (`9`) grouped into `race_other` due to small cells"),
        ("Covariate", "Urban", "V1022", "Situação do domicílio", "Urban residence (`urban` = 1 if Urban)", "`1`=Urban, `2`=Rural (ref)", "Binary dummy"),
        ("Covariate", "Area type", "V1023", "Tipo de área", "Metropolitan / geographic area dummies", "`1`=Capital (ref), `2`=Rest of RM, `3`=Rest of RIDE, `4`=Rest of UF", f"`area_rest_ride`: {dropped_note}"),
        ("Covariate", "Household position", "VD2002", "Condição no domicílio", "Relationship to household head dummies", "`1`=Head (ref), `2`=Spouse, `3`=Child, `>=4`=Other", "Categorical dummies"),
        ("Covariate", "Household size", "VD2003", "Número de componentes do domicílio", "Number of household members", "Integer `1`–`30` (`hh_size`)", "Excludes domestic employees and pensioners per IBGE"),
        ("Excluded", "Sector", "VD4010", "Grupamentos de atividade principal do trabalho principal", "Economic activity sector", "Codes `1`–`12`", "**Excluded**: post-treatment labour-market mediator"),
        ("Excluded", "Occupation", "VD4011", "Grupamentos ocupacionais do trabalho principal", "Occupational group", "Codes `1`–`11`", "**Excluded**: post-treatment labour-market mediator"),
        ("Excluded", "Habitual own income", "VD4019", "Rendimento mensal habitual de todos os trabalhos", "Habitual monthly labour income", "BRL", "**Excluded**: post-treatment outcome / collider risk"),
        ("Excluded", "Effective own income", "VD4020", "Rendimento mensal efetivo de todos os trabalhos", "Effective monthly labour income", "BRL", "**Excluded**: post-treatment outcome / collider risk"),
    ]

    lines = [
        "# Variable Dictionary — PNAD Contínua 2025 Q2 (São Paulo, Ages 25–64, `VD3004 == 5`)",
        "",
        "Verified directly against `data/raw/dicionario_PNADC_microdados_trimestre2_20260619.xls` and `data/raw/input_PNADC_trimestre2_20260619.txt`.",
        "",
        "| Role | Concept | IBGE Code | IBGE Description | English Description | Coding / Categories | Notes |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in rows:
        lines.append(f"| {r[0]} | {r[1]} | `{r[2]}` | {r[3]} | {r[4]} | {r[5]} | {r[6]} |")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    """Entry point for Stage 3 cleaning and variable construction script."""
    config = load_config()
    logger = setup_logging(config.get("logging", {}).get("level", "INFO"))

    subset_path = resolve_path(config["paths"]["subset_parquet"])
    analysis_path = resolve_path(config["paths"]["clean_parquet"])
    tables_dir = resolve_path(config["paths"]["tables_dir"])
    dict_md_path = resolve_path("docs/variable_dictionary.md")

    logger.info("Loading subset Parquet from %s", subset_path)
    raw_df = pd.read_parquet(subset_path)
    logger.info("Loaded %d rows x %d columns.", len(raw_df), raw_df.shape[1])

    df_to = build_treatment_and_outcomes(raw_df, config)
    logger.info(
        "After UF/age/VD3004==5 and treatment group rules: %d rows (treated=%d, control=%d).",
        len(df_to),
        int((df_to["treated"] == 1).sum()),
        int((df_to["treated"] == 0).sum()),
    )

    df_cov, active_covs = build_baseline_covariates(df_to, config, logger=logger)
    required_cols = ["treated", "employed", "formal", "formal_strict", "V1028", "UPA", "Estrato", "UF", "household_id"] + active_covs

    clean_df, missing_df = report_and_filter_missing(df_cov, required_cols, logger)

    tables_dir.mkdir(parents=True, exist_ok=True)
    missing_path = tables_dir / "missingness_summary.csv"
    missing_df.to_csv(missing_path, index=False)
    logger.info("Saved missingness summary to %s", missing_path)

    analysis_path.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_parquet(analysis_path, index=False)
    logger.info(
        "Saved analysis sample (%d rows: %d treated, %d control) to %s",
        len(clean_df),
        int((clean_df["treated"] == 1).sum()),
        int((clean_df["treated"] == 0).sum()),
        analysis_path,
    )

    write_variable_dictionary(dict_md_path, active_covs)
    logger.info("Updated %s", dict_md_path)


if __name__ == "__main__":
    main()
