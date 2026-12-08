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

TBD — preenchido após a execução da análise.

## Limitações

- **Desenho transversal**: A mensuração simultânea de covariáveis e desfechos impede o estabelecimento de ordenamento temporal estrito e de prova causal definitiva.
- **Confundimento não observado**: Pesquisas domiciliares não capturam motivação intrínseca, habilidades socioemocionais/cognitivas, qualidade escolar ou redes de contatos familiares que influenciam tanto a escolha pelo ensino técnico quanto o acesso ao emprego formal.
- **Foco no setor formal**: O desfecho principal analisa a formalização entre trabalhadores ocupados; efeitos secundários sobre salários ou estabilidade no emprego estão fora do escopo da especificação principal.
- **Erro de memória e autorrelato**: A declaração retrospectiva de conclusão de curso técnico pode introduzir erro de mensuração.
- **Desenho amostral complexo vs. pareamento**: O pareamento padrão por escore de propensão não replica nativamente estimadores de variância para estratificação e conglomeração em múltiplos estágios; essa limitação é tratada de forma transparente na metodologia e nas análises de robustez.

## Meu Papel

O autor concebeu a pergunta de pesquisa, definiu o plano de pré-análise, selecionou a população-alvo, covariáveis, estimando causal (ATT), especificação de pareamento e critérios de sensibilidade, verificou todos os códigos de variáveis do IBGE na documentação oficial e validou todos os resultados empíricos.

## Como Reproduzir

1. **Crie o ambiente** (Python 3.11):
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
   ```

3. **Explore o notebook narrativo**:
   ```bash
   jupyter notebook notebooks/full_analysis.ipynb
   ```

Todos os parâmetros configuráveis (caminhos, filtros populacionais, códigos de variáveis, semente aleatória e hiperparâmetros de pareamento) estão centralizados em `config/config.yaml`.
