# Educação Profissional Técnica de Nível Médio e Emprego Formal no Brasil (PNAD Contínua 2025)

[![English Version](https://img.shields.io/badge/lang-en-blue.svg)](README.md)

## Pergunta de Pesquisa

A conclusão de um curso técnico de nível médio está associada a uma maior probabilidade de emprego formal (carteira assinada) entre adultos em idade ativa no Brasil, após o ajuste por características observáveis?

Também avaliamos um desfecho secundário — a probabilidade geral de ocupação (estar ocupado em qualquer trabalho vs. não ocupado) — para distinguir a inserção no mercado de trabalho da formalização entre os ocupados. Por se tratar de um estudo observacional com dados transversais, todas as estimativas representam associações condicionais e não devem ser interpretadas como prova causal definitiva.

## Fonte de Dados

Este estudo utiliza microdados oficiais da **PNAD Contínua (Pesquisa Nacional por Amostra de Domicílios Contínua) do IBGE**, **divulgação Anual, 2º trimestre (módulo de Educação), ano de 2025**.

- **Diretório FTP oficial do IBGE**: [PNAD Contínua Anual — 2º Trimestre](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Trimestre/Trimestre_2/)
- **Microdados**: `Dados/PNADC_2025_trimestre2_20260619.zip`
- **Dicionário de variáveis**: `Documentacao/dicionario_PNADC_microdados_trimestre2_20260619.xls`
- **Layout de leitura (SAS)**: `Documentacao/input_PNADC_trimestre2_20260619.txt`
- **Tabela de deflatores**: `Documentacao/deflator_PNADC_2025_trimestre2.xls`

Todos os códigos de variáveis e categorias são verificados diretamente nos arquivos oficiais de dicionário e layout do IBGE antes da análise (ver [docs/variable_dictionary.md](docs/variable_dictionary.md)).

## Método e Pressupostos

Estimamos o **Efeito Médio do Tratamento nos Tratados (ATT)** por meio de **Pareamento por Escore de Propensão (Propensity Score Matching — PSM)**:

1. **Estimação do Escore de Propensão**: Regressão logística que estima a probabilidade de conclusão de curso técnico de nível médio a partir de covariáveis demográficas e domiciliares pré-tratamento/basais (idade, idade², sexo, cor/raça, escolaridade/nível de instrução, situação urbano/rural, condição no domicílio, tamanho do domicílio e renda domiciliar per capita *excluindo* a renda do próprio trabalho do indivíduo para evitar viés pós-tratamento). Variáveis pós-tratamento (ocupação, setor de atividade, salário próprio) são explicitamente excluídas.
2. **Especificação do Pareamento**: Pareamento por vizinho mais próximo (1:1) no logito do escore de propensão, com reposição e *caliper* de `0,2 × DP(logit(PS))`.
3. **Diagnósticos e Inferência**: Inspeção de suporte comum, verificação de balanceamento por Diferenças Médias Padronizadas (`|SMD| < 0,1`) e intervalos de confiança de 95% via *bootstrap* (semente aleatória fixa). Diferenças ingênuas (não ajustadas) são reportadas em conjunto com o ATT ajustado.
4. **Atenção ao Desenho Amostral**: Pesos amostrais, estratos e unidades primárias de amostragem (UPAs) são preservados e aplicados nas estatísticas descritivas. As limitações da integração entre pesos amostrais complexos e pareamento são documentadas explicitamente.
5. **Sensibilidade e Robustez**: *Calipers* alternativos (`0,1`, `0,05`), pareamento 1:3, Ponderação por Probabilidade Inversa (IPW) e análise de sensibilidade a confundidores não observados.

Os pressupostos de identificação — **independência condicional (ausência de confundimento não observado)** e **positividade (suporte comum)** — estão detalhados em [docs/analysis_plan.md](docs/analysis_plan.md).

## Resultados

- **Amostra analítica**: **7.257** adultos em idade ativa (**568** tratados, **6.689** controles) em São Paulo (`UF == 35`), com idades entre 25 e 64 anos e ensino médio completo (`VD3004 == 5`), excluindo quem frequenta atualmente curso técnico ou normal, quem frequentou sem concluir e concluintes de magistério.
- **Balanceamento das covariáveis**: O `max |SMD|` ponderado pelos pesos amostrais nas 13 covariáveis de base foi de **0,2566** antes do ajuste (`area_rest_uf`) para **0,0650** após o IPW com corte (`area_rest_rm`), mantendo todas as covariáveis abaixo do limite de `0,10`. Ver [results/figures/love_plot.png](results/figures/love_plot.png).

| Desfecho | Dif. Ingênua | Duplamente Robusto (AIPW) ATT (IC 95%) | IPW ATT (IC 95%) | PSM 1:5 + RA ATT (IC 95%) |
|---|---:|---:|---:|---:|
| `employed` | +0,0646 | +0,0507 (+0,0147, +0,0860) | +0,0504 (+0,0147, +0,0838) | +0,0449 (+0,0012, +0,0946) |
| `formal` | +0,0685 | +0,0546 (+0,0042, +0,1015) | +0,0541 (+0,0023, +0,1024) | +0,0450 (−0,0059, +0,1170) |
| `formal_strict` | +0,0477 | +0,0372 (−0,0164, +0,0838) | +0,0370 (−0,0166, +0,0832) | +0,0269 (−0,0196, +0,0992) |

*Nota: Intervalos de confiança de 95% obtidos por bootstrap em conglomerados de UPA (500 réplicas, `seed = 42`), reestimando o escore de propensão em cada réplica. Todos os números vêm de [results/tables/att_results.csv](results/tables/att_results.csv) e [results/tables/balance.csv](results/tables/balance.csv).*

O estimador principal é o **duplamente robusto (AIPW)** para o ATT (`+5,1` p.p. em ocupação, `+5,5` p.p. em emprego formal e `+3,7` p.p. em formalidade estrita CLT, sendo que este último cruza zero), resultados corroborados de perto pelo IPW com corte (`max |SMD| = 0,0650`) e pelo pareamento 1:5 com ajuste por regressão. A especificação **PSM 1:1** (`+0,0951` para `employed`, `+0,0776` para `formal`, `+0,0587` para `formal_strict`, `max |SMD| = 0,1964`) é mantida em `att_results.csv` apenas como referência, pois empates exatos no escore de propensão entre covariáveis discretas inflaram a estimativa pontual e o bootstrap não é válido para pareamento 1:1 com reposição (Abadie & Imbens, 2008).

## Extensão: confiabilidade de pequenas amostras nos rankings de cursos (SAEP 2026, relatório público DN)

Utilizando agregados públicos por curso de 34 cursos técnicos do SENAI-SP ([data/external/saep_2026_sp_courses.csv](data/external/saep_2026_sp_courses.csv); `n_po` entre 11 e 3.799), o script [src/07_small_sample_reliability.py](src/07_small_sample_reliability.py) ajusta um modelo Beta-Binomial Empírico de Bayes por máxima verossimilhança para a proporção de estudantes no nível *"Avançado"* da prova objetiva (`po_advanced / n_po`).

- **Priori Beta estimada**: $\hat{\alpha} = 0,9012$, $\hat{\beta} = 1,1818$ (média a priori = `0,4326`, força da priori $\alpha + \beta = 2,0831$).
- **Encolhimento (*shrinkage*) e rankings**: Cursos com poucos estudantes encolhem de forma visível em direção à média a priori (`Celulose e Papel`, `n = 11`: `0,9091` → `0,8332`, IC 95% `0,5983–0,9741`), enquanto cursos grandes permanecem praticamente inalterados (`Desenvolvimento de Sistemas`, `n = 3.799`: `0,1977` → `0,1978`, IC 95% `0,1853–0,2106`). Entre os 34 cursos, apenas dois cursos adjacentes no meio da tabela trocam de posição (`Plástico`, `n = 169`, `21 → 20`; `Eletromecânica`, `n = 873`, `20 → 21`).
- **Conclusão**: No nível estadual por curso, o ranking é robusto porque os totais por curso são grandes frente à força da priori (`2,08`); o encolhimento Empírico de Bayes é mais relevante na desagregação por **escola × curso**. Ver [results/tables/saep_eb_shrinkage.csv](results/tables/saep_eb_shrinkage.csv) e [results/figures/saep_eb_shrinkage.png](results/figures/saep_eb_shrinkage.png).

## Limitações

- **Desenho transversal**: A mensuração simultânea de covariáveis e desfechos impede o estabelecimento de ordenamento temporal estrito e de prova causal definitiva.
- **Confundimento não observado**: Pesquisas domiciliares não capturam motivação intrínseca, habilidades socioemocionais/cognitivas, qualidade escolar ou redes de contatos familiares que influenciam tanto a escolha pelo ensino técnico quanto o acesso ao emprego formal.
- **Foco no setor formal**: O desfecho principal analisa a formalização entre trabalhadores ocupados; efeitos secundários sobre salários ou estabilidade no emprego estão fora do escopo da especificação principal.
- **Erro de memória e autorrelato**: A declaração retrospectiva de conclusão de curso técnico pode introduzir erro de mensuração.
- **Desenho amostral complexo vs. pareamento**: O pareamento padrão por escore de propensão não replica nativamente estimadores de variância para estratificação e conglomeração em múltiplos estágios; essa limitação é tratada de forma transparente na metodologia e nas análises de robustez.

## Meu Papel

O autor concebeu a pergunta de pesquisa, definiu o plano de pré-análise, selecionou a população-alvo, covariáveis, estimando causal (ATT), especificação de pareamento e critérios de sensibilidade, verificou todos os códigos de variáveis do IBGE na documentação oficial e validou todos os resultados empíricos.

## Como Reproduzir

1. **Crie o ambiente** (Python 3.12):
   ```bash
   conda env create -f environment.yml
   conda activate pnadc-vet-employment
   ```
   Ou via `pip`:
   ```bash
   python -m venv .venv
   # Ative o ambiente .venv e execute:
   pip install -r requirements.txt
   ```

2. **Execute o pipeline em ordem a partir da raiz do repositório**:
   ```bash
   python src/01_download.py
   python src/02_read_layout.py
   python src/03_clean.py
   python src/04_descriptive.py
   python src/05_psm.py
   python src/06_sensitivity.py
   python src/07_small_sample_reliability.py
   ```

3. **Explore o notebook narrativo**:
   ```bash
   jupyter notebook notebooks/full_analysis.ipynb
   ```

Todos os parâmetros configuráveis (caminhos, filtros populacionais, códigos de variáveis, semente aleatória e hiperparâmetros de pareamento) estão centralizados em `config/config.yaml`.
