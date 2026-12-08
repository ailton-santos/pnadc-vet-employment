# Variable Dictionary

> **Status**: Placeholders only. Per project rules, **no IBGE variable codes are invented or pre-filled**. Every code, category, and IBGE description below will be confirmed directly from `dicionario_PNADC_microdados_trimestre2_20260619.xls` and `input_PNADC_trimestre2_20260619.txt` in Stage 2 and populated in Stage 3.

| Role | Concept | IBGE Variable Code | IBGE Description | English Description | Coding / Categories | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Design | State (UF) | `TBD` | `TBD` | Federative Unit (State) | `TBD` | Used for geographic filtering (`"35"` or `"all"`) |
| Design | Stratum | `TBD` | `TBD` | Sampling stratum | `TBD` | Preserved untouched for survey design awareness |
| Design | PSU (UPA) | `TBD` | `TBD` | Primary Sampling Unit | `TBD` | Preserved untouched for survey design awareness |
| Design | Survey weight | `TBD` | `TBD` | Calibrated person weight | `TBD` | Preserved untouched; used in weighted descriptives |
| Design | Household ID | `TBD` | `TBD` | Household identifier(s) | `TBD` | Used to verify/compute household-level checks if needed |
| Treatment | Technical secondary course | `TBD` | `TBD` | Completed technical secondary course (*curso técnico de nível médio*) | `TBD` | Binary indicator (`1` = completed, `0` = otherwise) |
| Outcome (Primary) | Formal employment | `TBD` | `TBD` | Formal job (*carteira assinada* / formal contract) | `TBD` | Defined among employed respondents |
| Outcome (Secondary) | Employment status | `TBD` | `TBD` | Employed in any job vs. not employed | `TBD` | Defined over full working-age sample |
| Covariate | Age | `TBD` | `TBD` | Age in years | `TBD` | Also constructs $\text{Age}^2$ |
| Covariate | Sex | `TBD` | `TBD` | Sex | `TBD` | Categorical / binary |
| Covariate | Race / colour | `TBD` | `TBD` | Race or skin colour | `TBD` | Categorical |
| Covariate | Education | `TBD` | `TBD` | Years of schooling / education level | `TBD` | Baseline educational attainment |
| Covariate | Urban / rural | `TBD` | `TBD` | Urban vs. rural area | `TBD` | Geographic context |
| Covariate | Household position | `TBD` | `TBD` | Position in the household | `TBD` | Categorical |
| Covariate | Household size | `TBD` | `TBD` | Number of household members | `TBD` | Integer / numeric |
| Covariate | Household income (excl. own) | `TBD` | `TBD` | Total household income minus own labour income | `TBD` | Divided by household size (or excluding respondent) to avoid post-treatment bias |
| Excluded | Occupation | `TBD` | `TBD` | Occupation code | `TBD` | **Excluded**: post-treatment variable |
| Excluded | Sector | `TBD` | `TBD` | Economic activity sector | `TBD` | **Excluded**: post-treatment variable |
| Excluded | Own wage | `TBD` | `TBD` | Own labour income | `TBD` | **Excluded** from covariates; used solely to subtract from total household income |
