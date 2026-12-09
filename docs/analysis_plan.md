# Pre-Analysis Plan

This document records the study design and analytical decisions **before** examining empirical results.

## 1. Research Question

Is completing a technical secondary education course (*curso técnico de nível médio*) associated with a higher probability of formal employment (*carteira assinada* / formal job) among working-age adults in Brazil, after adjusting for observable demographic and household characteristics?

- **Primary question**: Among employed working-age adults, is technical secondary course completion associated with formal employment?
- **Secondary question**: Among all working-age adults in the target sample, is technical secondary course completion associated with being employed (any job)?

## 2. Target Population

- **Data source**: IBGE PNAD Contínua, Annual microdata, 2nd quarter (education module), 2025.
- **Geographic scope**: Configurable via `config/config.yaml` (`population_filter.uf_code`). Default initial subset is São Paulo (`"35"`), with `"all"` supported for national-level execution.
- **Age range**: Working-age adults (`population_filter.age_min` = 18 to `population_filter.age_max` = 64, configurable).
- **Analytical sample restrictions**:
  - Complete-case sample on treatment, outcome(s), baseline covariates, and survey design variables (missingness logged per variable before listwise deletion).
  - Primary outcome analysis restricts to employed individuals; secondary outcome analysis includes all working-age adults in the clean sample.

## 3. Treatment Definition

- **Treatment ($T \in \{0, 1\}$)**: Binary indicator equal to `1` if the individual has completed a technical secondary education course (*curso técnico de nível médio*), and `0` otherwise.
- Exact IBGE variable code and category codes will be confirmed against the official dictionary (`dicionario_PNADC_microdados_trimestre2_20260619.xls`) in Stage 2 and recorded in `config/config.yaml` and `docs/variable_dictionary.md`.

## 4. Outcomes

1. **Primary Outcome ($Y_1 \in \{0, 1\}$)**: Formal employment among employed individuals (e.g., private/public formal contract with *carteira assinada*, statutory civil servant, or equivalent formal status per official IBGE classification).
2. **Secondary Outcome ($Y_2 \in \{0, 1\}$)**: Employed in any job vs. not employed (unemployed or out of the labour force) among all working-age adults in the analytical sample.

## 5. Covariates & Exclusion of Post-Treatment Variables

### Included Baseline / Pre-Treatment Covariates
Selected to capture socio-demographic background and household context prior to or concurrent with labour-market positioning without conditioning on job-level mediators:
- Age and $\text{Age}^2$
- Sex
- Race/colour
- Education level / years of schooling
- Urban/rural status (and region/UF when running `"all"`)
- Household position (e.g., head, spouse, child)
- Household size
- Household per-capita income **excluding** the individual's own labour income

### Explicitly Excluded Post-Treatment Variables
To avoid **post-treatment (collider/mediator) bias**, variables determined *after* or *jointly with* employment and formal job sorting are **excluded** from the propensity score model:
- Occupation
- Economic sector / industry
- Individual labour wage / earnings

Similarly, subtracting the individual's own labour income from total household income ensures household financial resources do not leak the individual's own employment/formality outcome into the covariates.

## 6. Causal Estimand

- **Estimand**: **Average Treatment Effect on the Treated (ATT)**:
  $$\tau_{\text{ATT}} = \mathbb{E}[Y(1) - Y(0) \mid T = 1]$$
- **Interpretation**: Because this is a cross-sectional observational study, $\hat{\tau}_{\text{ATT}}$ estimates the conditional association for technical course completers under unconfoundedness and positivity, not definitive causal proof.

## 7. Matching Specification

1. **Propensity Score Model**: Logistic regression (`statsmodels`) estimating $e(X) = P(T = 1 \mid X)$ on all baseline covariates.
2. **Distance Metric**: Linear predictor / logit of the propensity score: $\text{logit}(e(X)) = \ln\left(\frac{e(X)}{1 - e(X)}\right)$.
3. **Matching Algorithm**: 1:1 nearest-neighbour matching **with replacement**.
4. **Caliper**: `0.2 × SD(logit(PS))` (configurable via `psm.caliper_sd_multiplier`). Treated observations without a control match inside the caliper are dropped from the matched ATT sample, and the share of treated matched is explicitly reported.
5. **Inference**: Non-parametric bootstrap 95% confidence intervals (`psm.n_boot` iterations, fixed `random_seed`).
6. **Baseline Comparison**: Report both the naive (unadjusted) difference in outcome means and the matched ATT estimate.
7. **Survey Design Awareness**: Survey weights, strata, and PSUs are used in descriptive statistics (`04_descriptive.py`) and retained throughout; the methodological trade-offs between complex survey weights and matching are documented in `05_psm.py`.

## 8. Balance & Overlap Criteria

- **Covariate Balance**: Standardized Mean Difference ($|\text{SMD}| < 0.1$) across all covariates after matching, evaluated numerically and via a Love plot.
- **Common Support (Overlap)**: Visual inspection of propensity score density distributions before and after matching, alongside the percentage of treated observations matched within the caliper.

## 9. Robustness & Sensitivity Checks

1. **Alternative Calipers**: `0.1 × SD(logit(PS))` and `0.05 × SD(logit(PS))`.
2. **Alternative Matching Ratio**: 1:3 nearest-neighbour matching with replacement.
3. **Alternative Estimator**: Inverse Probability Weighting (IPW) for the ATT.
4. **Unobserved Confounding Sensitivity**: Rosenbaum bounds or E-value analysis (with methodological justification for the chosen metric).

## 10. Criteria for a Null Result

A result will be interpreted as **null or inconclusive** if:
- The 95% bootstrap confidence interval for the ATT includes zero ($p \ge 0.05$), **or**
- The estimated ATT magnitude is practically negligible (e.g., $< 1$ percentage point) even if statistically distinguishable from zero in large samples, **or**
- Covariate balance cannot be achieved ($|\text{SMD}| \ge 0.1$ on key covariates) or the estimate collapses under modest sensitivity bounds for unobserved confounding (e.g., E-value near 1.0 or small Rosenbaum $\Gamma$).

## 11. Deviations from the Plan

- **Primary estimator changed from PSM 1:1 to Doubly Robust (AIPW)**: After executing Stage 4, diagnostic inspection showed that 282 of 568 treated units had exact zero-distance propensity-score ties across the discrete covariates, inflating the single-pick 1:1 point estimate on `employed` (`+0.0951` vs. a bootstrap mean of `+0.0530` and exact-tie average of `+0.0660`) and leaving residual imbalance on `race_black` (`|SMD| = 0.1964`) and `urban` (`|SMD| = 0.1714`). Moreover, the bootstrap is theoretically invalid for fixed-ratio nearest-neighbour matching with replacement (Abadie & Imbens, 2008). To obtain valid UPA-cluster bootstrap inference and full covariate balance, the primary estimator was updated to **Doubly Robust (AIPW)** for the ATT with propensity scores trimmed to `[0.01, 0.99]` (`max |SMD| = 0.0650`), corroborated by trimmed IPW and 1:5 matching with regression adjustment, while retaining 1:1 PSM strictly as a reference row.
- **Population and covariate refinements**: The sample was restricted to prime working ages `25–64` and completed secondary schooling (`VD3004 == 5`, with `{5, 6, 7}` as robustness), using the populated `"A"` technical-course variables (`V3019A`, `V3021A`, `V3023A`) because legacy `V3019`/`V3021`/`V3023` are 100% blank in 2025 Q2. Household/own income variables were excluded entirely from the propensity score due to post-treatment collider risk, and `formal` was defined over all respondents (`VD4009 in {1, 3, 5, 7}`) without conditioning on employment (`VD4002 == 1`) to avoid selection bias.

