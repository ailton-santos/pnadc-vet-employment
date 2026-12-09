# Technical Secondary Education and Formal Employment in Brazil (PNAD Contínua 2025)

[![Portuguese Version](https://img.shields.io/badge/lang-pt--BR-green.svg)](README.pt-BR.md)

## Research Question

Is completing a technical secondary education course (*curso técnico de nível médio*) associated with a higher probability of formal employment (*carteira assinada* / formal job) among working-age adults in Brazil, after adjusting for observable characteristics?

We also examine a secondary outcome—overall employment probability (employed in any job vs. not employed)—to distinguish labour-market entry from job formality among the employed. Because the study relies on cross-sectional observational data, all estimates represent conditional associations rather than definitive causal proof.

## Data Source

This study uses official microdata from the **IBGE PNAD Contínua (Pesquisa Nacional por Amostra de Domicílios Contínua)**, **Annual release, 2nd quarter (Education module), year 2025**.

- **IBGE FTP root directory**: [PNAD Contínua Anual — 2º Trimestre](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Trimestre/Trimestre_2/)
- **Microdata**: `Dados/PNADC_2025_trimestre2_20260619.zip`
- **Variable dictionary**: `Documentacao/dicionario_PNADC_microdados_trimestre2_20260619.xls`
- **SAS input layout**: `Documentacao/input_PNADC_trimestre2_20260619.txt`
- **Deflator table**: `Documentacao/deflator_PNADC_2025_trimestre2.xls`

All variable codes and categories are verified directly against the official IBGE dictionary and layout files before analysis (see [docs/variable_dictionary.md](docs/variable_dictionary.md)).

## Method & Assumptions

We estimate the **Average Treatment Effect on the Treated (ATT)** using **Propensity Score Matching (PSM)**:

1. **Propensity Score Estimation**: Logistic regression predicting technical secondary course completion from pre-treatment / baseline demographic and household covariates (age, age², sex, race/colour, education level/years of schooling, urban/rural status, household position, household size, and household per-capita income *excluding* the respondent's own labour income to avoid post-treatment bias). Post-treatment variables (occupation, sector, own wage) are explicitly excluded.
2. **Matching Specification**: 1:1 nearest-neighbour matching on the logit of the propensity score, with replacement, using a caliper of `0.2 × SD(logit(PS))`.
3. **Diagnostics & Inference**: Common support inspection, covariate balance verified via Standardized Mean Differences (`|SMD| < 0.1`), and bootstrap 95% confidence intervals (fixed random seed). Naive unadjusted differences are reported alongside adjusted ATT estimates.
4. **Survey Design Awareness**: Survey weights, strata, and primary sampling units (PSUs) are preserved and applied in descriptive statistics. Limitations of integrating complex survey weights with matching are explicitly documented.
5. **Sensitivity & Robustness**: Alternative calipers (`0.1`, `0.05`), 1:3 matching, Inverse Probability Weighting (IPW), and sensitivity analysis for unobserved confounding.

Key identifying assumptions—**conditional independence (unconfoundedness)** and **positivity (common support)**—are detailed in [docs/analysis_plan.md](docs/analysis_plan.md).

## Results

- **Analytical sample**: **7,257** working-age adults (**568** treated, **6,689** control) in São Paulo (`UF == 35`), ages 25–64, with completed secondary education (`VD3004 == 5`), excluding respondents currently attending technical/normal courses, those who attended without completing, and *magistério* graduates.
- **Covariate balance**: Survey-weighted `max |SMD|` across the 13 baseline covariates was **0.2566** before adjustment (`area_rest_uf`) and **0.0650** after trimmed IPW (`area_rest_rm`), bringing every covariate below the `0.10` threshold. See [results/figures/love_plot.png](results/figures/love_plot.png).

| Outcome | Naive Diff | Doubly Robust (AIPW) ATT (95% CI) | IPW ATT (95% CI) | PSM 1:5 + RA ATT (95% CI) |
|---|---:|---:|---:|---:|
| `employed` | +0.0646 | +0.0507 (+0.0147, +0.0860) | +0.0504 (+0.0147, +0.0838) | +0.0449 (+0.0012, +0.0946) |
| `formal` | +0.0685 | +0.0546 (+0.0042, +0.1015) | +0.0541 (+0.0023, +0.1024) | +0.0450 (−0.0059, +0.1170) |
| `formal_strict` | +0.0477 | +0.0372 (−0.0164, +0.0838) | +0.0370 (−0.0166, +0.0832) | +0.0269 (−0.0196, +0.0992) |

*Note: 95% confidence intervals come from 500 UPA-cluster bootstrap replicates (`seed = 42`), re-estimating the propensity score in each replicate. All estimates come from [results/tables/att_results.csv](results/tables/att_results.csv) and [results/tables/balance.csv](results/tables/balance.csv).*

The main estimator is the **doubly robust (AIPW)** ATT (`+5.1` pp on employment, `+5.5` pp on formal employment, and `+3.7` pp on strict CLT formality, with the `formal_strict` CI crossing zero), closely corroborated by trimmed IPW (`max |SMD| = 0.0650`) and 1:5 matching with regression adjustment. The original **PSM 1:1** specification (`+0.0951` for `employed`, `+0.0776` for `formal`, `+0.0587` for `formal_strict`, `max |SMD| = 0.1964`) is retained in `att_results.csv` strictly for reference because exact propensity-score ties across discrete covariates inflated the 1:1 point estimate and the bootstrap is not valid for fixed-ratio nearest-neighbour matching with replacement (Abadie & Imbens, 2008).

## Extension: small-sample reliability of course rankings (SAEP 2026, public DN report)

Using public course-level aggregates from 34 SENAI-SP technical courses ([data/external/saep_2026_sp_courses.csv](data/external/saep_2026_sp_courses.csv); `n_po` ranging from 11 to 3,799), [src/07_small_sample_reliability.py](src/07_small_sample_reliability.py) fits a Beta-Binomial Empirical Bayes model by maximum likelihood to the share of students reaching the *"Avançado"* proficiency level on the objective test (`po_advanced / n_po`).

- **Fitted Beta prior**: $\hat{\alpha} = 0.9012$, $\hat{\beta} = 1.1818$ (prior mean = `0.4326`, prior strength $\alpha + \beta = 2.0831$).
- **Shrinkage & rankings**: Small-sample courses shrink noticeably toward the prior mean (`Celulose e Papel`, `n = 11`: `0.9091` → `0.8332`, 95% credible interval `0.5983–0.9741`), whereas large courses remain virtually unchanged (`Desenvolvimento de Sistemas`, `n = 3,799`: `0.1977` → `0.1978`, 95% CrI `0.1853–0.2106`). Across all 34 courses, only two adjacent middle-ranked courses swap positions (`Plástico`, `n = 169`, `21 → 20`; `Eletromecânica`, `n = 873`, `20 → 21`).
- **Conclusion**: At the state-wide course level, rankings are robust because most course totals are large relative to the prior strength (`2.08`); Empirical Bayes shrinkage matters most when disaggregating to smaller **school × course** cells. See [results/tables/saep_eb_shrinkage.csv](results/tables/saep_eb_shrinkage.csv) and [results/figures/saep_eb_shrinkage.png](results/figures/saep_eb_shrinkage.png).

## Limitations

- **Cross-sectional design**: Simultaneous measurement of covariates and outcomes prevents establishing strict temporal ordering and definitive causal proof.
- **Unobserved confounding**: Administrative/household surveys do not capture innate motivation, cognitive/non-cognitive skills, school quality, or family networks that influence both vocational track selection and formal employment.
- **Formal sector focus**: The primary outcome focuses on formal jobs among employed workers; secondary effects on wages or job stability are outside the scope of the primary specification.
- **Recall and reporting error**: Retrospective self-reporting of technical course completion may introduce measurement error.
- **Complex survey design vs. matching**: Standard propensity score matching does not natively replicate multi-stage stratification and clustering variance estimators; we address this transparently in the methodology and robustness checks.

## My Role

The author conceived the research question, defined the pre-analysis plan, selected the target population, covariates, causal estimand (ATT), matching specification, and sensitivity criteria, verified every IBGE variable code against official documentation, and validated all empirical outputs.

## How to Reproduce

1. **Create the environment** (Python 3.12):
   ```bash
   conda env create -f environment.yml
   conda activate pnadc-vet-employment
   ```
   Or using `pip`:
   ```bash
   python -m venv .venv
   # Activate .venv, then:
   pip install -r requirements.txt
   ```

2. **Run the pipeline sequentially from the repository root**:
   ```bash
   python src/01_download.py
   python src/02_read_layout.py
   python src/03_clean.py
   python src/04_descriptive.py
   python src/05_psm.py
   python src/06_sensitivity.py
   python src/07_small_sample_reliability.py
   ```

3. **Explore the narrative notebook**:
   ```bash
   jupyter notebook notebooks/full_analysis.ipynb
   ```

All configurable parameters (paths, population filters, variable codes, random seed, matching hyperparameters) are centralized in `config/config.yaml`.
