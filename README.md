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

TBD — filled after running the analysis.

## Limitations

- **Cross-sectional design**: Simultaneous measurement of covariates and outcomes prevents establishing strict temporal ordering and definitive causal proof.
- **Unobserved confounding**: Administrative/household surveys do not capture innate motivation, cognitive/non-cognitive skills, school quality, or family networks that influence both vocational track selection and formal employment.
- **Formal sector focus**: The primary outcome focuses on formal jobs among employed workers; secondary effects on wages or job stability are outside the scope of the primary specification.
- **Recall and reporting error**: Retrospective self-reporting of technical course completion may introduce measurement error.
- **Complex survey design vs. matching**: Standard propensity score matching does not natively replicate multi-stage stratification and clustering variance estimators; we address this transparently in the methodology and robustness checks.

## My Role

The author conceived the research question, defined the pre-analysis plan, selected the target population, covariates, causal estimand (ATT), matching specification, and sensitivity criteria, verified every IBGE variable code against official documentation, and validated all empirical outputs.

## How to Reproduce

1. **Create the environment** (Python 3.11):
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
   ```

3. **Explore the narrative notebook**:
   ```bash
   jupyter notebook notebooks/full_analysis.ipynb
   ```

All configurable parameters (paths, population filters, variable codes, random seed, matching hyperparameters) are centralized in `config/config.yaml`.
