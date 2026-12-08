# References

## Data & Survey Methodology
- **IBGE — Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua)**: Annual Microdata, 2nd Quarter (Education Module), 2025. Official FTP: https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Trimestre/Trimestre_2/
- **IBGE (2014–2025)**: *Notas Metodológicas da PNAD Contínua* (sampling design, stratification, primary sampling units, and calibrated weights).

## Propensity Score Matching & Covariate Balance
- **Rosenbaum, P. R., & Rubin, D. B. (1983)**. The central role of the propensity score in observational studies for causal effects. *Biometrika*, 70(1), 41–55.
- **Austin, P. C. (2011)**. Optimal caliper widths for propensity-score matching when estimating differences in means and differences in proportions in observational studies. *Pharmaceutical Statistics*, 10(2), 150–161. *(Recommends `0.2 × SD` of the logit of the propensity score.)*
- **Austin, P. C. (2009)**. Balance diagnostics for comparing the distribution of baseline covariates between treatment groups in propensity-score matched samples. *Statistics in Medicine*, 28(25), 3083–3107. *(Standardized mean differences threshold `|SMD| < 0.1`.)*
- **Stuart, E. A. (2010)**. Matching methods for causal inference: A review and a look forward. *Statistical Science*, 25(1), 1–21.

## Propensity Score Methods with Complex Survey Data
- **DuGoff, E. H., Schuler, M., & Stuart, E. A. (2014)**. Generalizing observational study results: Applying propensity score methods to complex surveys. *Health Services Research*, 49(1), 284–303.
- **Ridgeway, G., Kovalchik, S. A., Griffin, B. A., & Kabeto, M. U. (2015)**. Propensity score analysis with survey weighted data. *Journal of Causal Inference*, 3(2), 237–249.

## Sensitivity Analysis for Unobserved Confounding
- **Rosenbaum, P. R. (2002)**. *Observational Studies* (2nd ed.). Springer. *(Rosenbaum bounds for matched pairs.)*
- **VanderWeele, T. J., & Ding, P. (2017)**. Sensitivity analysis in observational research: Introducing the E-value. *Annals of Internal Medicine*, 167(4), 268–274.
