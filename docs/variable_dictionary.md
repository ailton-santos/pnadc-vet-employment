# Variable Dictionary — PNAD Contínua 2025 Q2 (São Paulo, Ages 25–64, `VD3004 == 5`)

Verified directly against `data/raw/dicionario_PNADC_microdados_trimestre2_20260619.xls` and `data/raw/input_PNADC_trimestre2_20260619.txt`.

| Role | Concept | IBGE Code | IBGE Description | English Description | Coding / Categories | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Design | State (UF) | `UF` | Unidade da Federação | Federative Unit (State) | `35` = São Paulo | Sample restricted to UF == 35 |
| Design | Stratum | `Estrato` | Estrato | Sampling stratum | 7-digit code | Preserved untouched for survey design |
| Design | PSU (UPA) | `UPA` | Unidade Primária de Amostragem (UPA) | Primary Sampling Unit | 9-digit code | Resampled in cluster bootstrap (1,174 UPAs in sample) |
| Design | Survey weight | `V1028` | Peso do domicílio e das pessoas | Calibrated quarterly person/household weight | Continuous positive float | Used in weighted descriptives and ATT (matched controls inherit treated pair's weight) |
| Design | Domicile selection no. | `V1008` | Número de seleção do domicílio | Domicile selection number | `01`–`14` | Component of `household_id = UPA + V1008 + V1014` |
| Design | Panel | `V1014` | Painel | Sample group / panel | `01`–`99` | Component of `household_id = UPA + V1008 + V1014` |
| Population filter | Age | `V2009` | Idade do morador na data de referência | Age in years | `25`–`64` | Working-age adults after typical schooling completion |
| Population filter | Highest education level | `VD3004` | Nível de instrução mais elevado alcançado (padronizado 9 anos) | Highest educational attainment | `5` = Médio completo (robustness: `5, 6, 7`) | Primary sample restricted to `VD3004 == 5` |
| Check | Years of schooling | `VD3005` | Anos de estudo (padronizado 9 anos) | Standardized years of schooling | `0`–`16` | Kept for Stage 2/3 checks only |
| Treatment | Currently attending technical/magistério | `V3019A` | ... frequenta curso técnico de nível médio ou curso normal (magistério)? | Currently attending technical secondary or normal/teaching course | `1`=Tech, `2`=Magistério, `3`=No, blank=N/A | Codes `1` and `2` excluded from analytical sample; legacy `V3019` 100% blank in 2025 Q2 |
| Treatment | Previously attended technical/magistério | `V3021A` | Anteriormente, ... frequentou curso técnico de nível médio ou curso normal (magistério)? | Previously attended technical secondary or normal/teaching course | `1`=Tech, `2`=Magistério, `3`=No, blank=N/A | `1` (with `V3023A==1`) = Treated; `3` = Control; `2` (magistério) excluded; legacy `V3021` 100% blank |
| Treatment | Completed previous technical/magistério | `V3023A` | ... concluiu este curso técnico ou normal (magistério) que frequentou? | Completed previously attended technical/teaching course | `1`=Yes, `2`=No, blank=N/A | `1` required for `treated=1`; `2` excluded; legacy `V3023` 100% blank |
| Outcome (Secondary) | Employed | `VD4002` | Condição de ocupação na semana de referência (14+ anos) | Employment status in reference week | `1`=Employed -> `1`; else `0` | Defined for everyone in sample (includes unemployed and out of labour force) |
| Outcome (Primary) | Formal employment | `VD4009` | Posição na ocupação e categoria do emprego do trabalho principal | Formal employment (signed contract or statutory/military) | `1, 3, 5, 7` -> `1`; else `0` | Defined for everyone in sample without conditioning on employment to avoid selection bias |
| Outcome (Robustness) | Formal employment (strict CLT) | `VD4009` | Posição na ocupação e categoria do emprego do trabalho principal | Formal employment with *carteira assinada* only | `1, 3, 5` -> `1`; else `0` | Excludes code `7` (military and statutory civil servants); defined for everyone |
| Check | Labour force status | `VD4001` | Condição em relação à força de trabalho na semana de referência | Labour force participation status | `1`=In LF, `2`=Out of LF | Kept for diagnostic checks |
| Covariate | Age & Age squared | `V2009` | Idade do morador na data de referência | Age in years (`age`) and `age^2` (`age_sq`) | Numeric (`25`–`64`) | Included in propensity score |
| Covariate | Female | `V2007` | Sexo | Sex indicator (`female` = 1 if Female) | `1`=Male (ref), `2`=Female | Binary dummy |
| Covariate | Race / colour | `V2010` | Cor ou raça | Self-reported race/colour dummies | `1`=White (ref), `2`=Black, `4`=Brown (*Parda*), `{3,5,9}`=Other | Asian (`3`), Indigenous (`5`), Ignored (`9`) grouped into `race_other` due to small cells |
| Covariate | Urban | `V1022` | Situação do domicílio | Urban residence (`urban` = 1 if Urban) | `1`=Urban, `2`=Rural (ref) | Binary dummy |
| Covariate | Area type | `V1023` | Tipo de área | Metropolitan / geographic area dummies | `1`=Capital (ref), `2`=Rest of RM, `3`=Rest of RIDE, `4`=Rest of UF | `area_rest_ride`: Dropped because empty in São Paulo (UF=35) |
| Covariate | Household position | `VD2002` | Condição no domicílio | Relationship to household head dummies | `1`=Head (ref), `2`=Spouse, `3`=Child, `>=4`=Other | Categorical dummies |
| Covariate | Household size | `VD2003` | Número de componentes do domicílio | Number of household members | Integer `1`–`30` (`hh_size`) | Excludes domestic employees and pensioners per IBGE |
| Excluded | Sector | `VD4010` | Grupamentos de atividade principal do trabalho principal | Economic activity sector | Codes `1`–`12` | **Excluded**: post-treatment labour-market mediator |
| Excluded | Occupation | `VD4011` | Grupamentos ocupacionais do trabalho principal | Occupational group | Codes `1`–`11` | **Excluded**: post-treatment labour-market mediator |
| Excluded | Habitual own income | `VD4019` | Rendimento mensal habitual de todos os trabalhos | Habitual monthly labour income | BRL | **Excluded**: post-treatment outcome / collider risk |
| Excluded | Effective own income | `VD4020` | Rendimento mensal efetivo de todos os trabalhos | Effective monthly labour income | BRL | **Excluded**: post-treatment outcome / collider risk |
