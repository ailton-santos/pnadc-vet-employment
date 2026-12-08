# IBGE PNAD Contínua 2025 Q2 — Dictionary Keyword Search Output

- **Source dictionary**: `D:/Users/2227585/PycharmProjects/pnadc-vet-employment/data/raw/dicionario_PNADC_microdados_trimestre2_20260619.xls`
- **Keywords searched (17)**: `técnico`, `curso`, `carteira`, `posição na ocupação`, `ocupad`, `peso`, `estrato`, `UPA`, `idade`, `sexo`, `cor ou raça`, `nível de instrução`, `anos de estudo`, `rendimento`, `situação do domicílio`, `condição no domicílio`, `unidade da federação`
- **Total unique variables matched**: 598

## `UF` — Unidade da Federação
- **Sheet**: dicionário pnad contínua | **Position**: 6 | **Length**: 2
- **Matched keywords**: idade, unidade da federação
- **Categories**:
  - `11`: Rondônia
  - `12`: Acre
  - `13`: Amazonas
  - `14`: Roraima
  - `15`: Pará
  - `16`: Amapá
  - `17`: Tocantins
  - `21`: Maranhão
  - `22`: Piauí
  - `23`: Ceará
  - `24`: Rio Grande do Norte
  - `25`: Paraíba
  - `26`: Pernambuco
  - `27`: Alagoas
  - `28`: Sergipe
  - `29`: Bahia
  - `31`: Minas Gerais
  - `32`: Espírito Santo
  - `33`: Rio de Janeiro
  - `35`: São Paulo
  - `41`: Paraná
  - `42`: Santa Catarina
  - `43`: Rio Grande do Sul
  - `50`: Mato Grosso do Sul
  - `51`: Mato Grosso
  - `52`: Goiás
  - `53`: Distrito Federal

## `UPA` — Unidade Primária de Amostragem (UPA)
- **Sheet**: dicionário pnad contínua | **Position**: 12 | **Length**: 9
- **Matched keywords**: UPA, idade
- **Categories**:
  - `(blank)`: UF (2) + Número Sequencial (6) + DV (1)

## `Estrato` — 
- **Sheet**: dicionário pnad contínua | **Position**: 21 | **Length**: 7
- **Matched keywords**: estrato, idade, unidade da federação
- **Categories**:
  - `(blank)`: As 2 primeiras posições representam o código da Unidade da Federação

## `V1022` — Situação do domicílio
- **Sheet**: dicionário pnad contínua | **Position**: 33 | **Length**: 1
- **Matched keywords**: situação do domicílio
- **Categories**:
  - `1`: Urbana
  - `2`: Rural

## `V1023` — Tipo de área
- **Sheet**: dicionário pnad contínua | **Position**: 34 | **Length**: 1
- **Matched keywords**: idade, unidade da federação
- **Categories**:
  - `1`: Capital
  - `2`: Resto da RM (Região Metropolitana, excluindo a capital)
  - `3`: Resto da RIDE (Região Integrada de Desenvolvimento Econômico, excluindo a capital)
  - `4`: Resto da UF (Unidade da Federação, excluindo a região metropolitana e a RIDE)

## `V1027` — Peso do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 35 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista sem calibração pela projeção de população

## `V1028` — Peso do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 50 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1033` — Projeção da população por sexo e idade
- **Sheet**: dicionário pnad contínua | **Position**: 74 | **Length**: 9
- **Matched keywords**: idade, sexo
- **Categories**:
  - `(blank)`: Projeção da população do trimestre por sexo e idade (referência: mês do meio)

## `posest` — Domínios de projeção geográficos
- **Sheet**: dicionário pnad contínua | **Position**: 83 | **Length**: 3
- **Matched keywords**: idade, unidade da federação
- **Categories**:
  - `(blank)`: As 2 primeiras posições representam o código da Unidade da Federação e a última, o tipo de área. UF(2) + V1023(1)

## `posest_sxi` — Domínios de projeção por sexo e idade
- **Sheet**: dicionário pnad contínua | **Position**: 86 | **Length**: 3
- **Matched keywords**: idade, sexo
- **Categories**:
  - `(blank)`: A primeira posição representa o sexo (1- Homens; 2-Mulheres) e as 2 últimas representam os grupos etários. Sexo(1) + Idade(2)

## `V2005` — Condição no domicílio
- **Sheet**: dicionário pnad contínua | **Position**: 93 | **Length**: 2
- **Matched keywords**: sexo, condição no domicílio
- **Categories**:
  - `01`: Pessoa responsável pelo domicílio
  - `02`: Cônjuge ou companheiro(a) de sexo diferente
  - `03`: Cônjuge ou companheiro(a) do mesmo sexo
  - `04`: Filho(a) do responsável e do cônjuge
  - `05`: Filho(a) somente do responsável
  - `06`: Enteado(a)
  - `07`: Genro ou nora
  - `08`: Pai, mãe, padrasto ou madrasta
  - `09`: Sogro(a)
  - `10`: Neto(a)
  - `11`: Bisneto(a)
  - `12`: Irmão ou irmã
  - `13`: Avô ou avó
  - `14`: Outro parente
  - `15`: Agregado(a) - Não parente que não compartilha despesas
  - `16`: Convivente - Não parente que compartilha despesas
  - `17`: Pensionista
  - `18`: Empregado(a) doméstico(a)
  - `19`: Parente do(a) empregado(a) doméstico(a)

## `V2007` — Sexo
- **Sheet**: dicionário pnad contínua | **Position**: 95 | **Length**: 1
- **Matched keywords**: sexo
- **Categories**:
  - `1`: Homem
  - `2`: Mulher

## `V2009` — Idade do morador na data de referência
- **Sheet**: dicionário pnad contínua | **Position**: 104 | **Length**: 3
- **Matched keywords**: idade
- **Categories**:
  - `0 a 130`: Idade (em anos)

## `V2010` — Cor ou raça
- **Sheet**: dicionário pnad contínua | **Position**: 107 | **Length**: 1
- **Matched keywords**: cor ou raça
- **Categories**:
  - `1`: Branca
  - `2`: Preta
  - `3`: Amarela
  - `4`: Parda
  - `5`: Indígena
  - `9`: Ignorado

## `V3003` — Qual é o curso que ... frequenta?
- **Sheet**: dicionário pnad contínua | **Position**: 111 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Pré-escolar (maternal e jardim de infância)
  - `02`: Alfabetização de jovens e adultos
  - `03`: Regular do ensino fundamental
  - `04`: Educação de jovens e adultos (EJA) ou supletivo do ensino fundamental
  - `05`: Regular do ensino médio
  - `06`: Educação de jovens e adultos (EJA) ou supletivo do ensino médio
  - `07`: Superior - graduação
  - `08`: Mestrado
  - `09`: Doutorado
  - `(blank)`: Não aplicável

## `V3003A` — Qual é o curso que ... frequenta?
- **Sheet**: dicionário pnad contínua | **Position**: 113 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Creche (disponível apenas no questionário anual de educação)
  - `02`: Pré-escola
  - `03`: Alfabetização de jovens e adultos
  - `04`: Regular do ensino fundamental
  - `05`: Educação de jovens e adultos (EJA) do ensino fundamental
  - `06`: Regular do ensino médio
  - `07`: Educação de jovens e adultos (EJA) do ensino médio
  - `08`: Superior - graduação
  - `09`: Especialização de nível superior
  - `10`: Mestrado
  - `11`: Doutorado
  - `(blank)`: Não aplicável

## `V3004` — A duração deste curso que ... frequenta é de:
- **Sheet**: dicionário pnad contínua | **Position**: 115 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: 8 anos
  - `2`: 9 anos
  - `(blank)`: Não aplicável

## `V3004A` — Esse curso superior que .... frequenta é de graduação tecnológica?
- **Sheet**: dicionário pnad contínua | **Position**: 116 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3005` — Este curso que ... frequenta é seriado?
- **Sheet**: dicionário pnad contínua | **Position**: 117 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3005A` — Esse curso que .... frequenta é dividido em:
- **Sheet**: dicionário pnad contínua | **Position**: 118 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Períodos semestrais
  - `2`: Anos
  - `3`: Outra forma
  - `(blank)`: Não aplicável

## `V3006` — Qual é o ano/série/semestre que ... frequenta?
- **Sheet**: dicionário pnad contínua | **Position**: 119 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Primeira (o)
  - `02`: Segunda (o)
  - `03`: Terceira (o)
  - `04`: Quarta (o)
  - `05`: Quinta (o)
  - `06`: Sexta (o)
  - `07`: Sétima (o)
  - `08`: Oitava (o)
  - `09`: Nona (o)
  - `10`: Décimo
  - `11`: Décimo primeiro
  - `12`: Décimo segundo
  - `13`: Curso não classificado em séries ou anos
  - `(blank)`: Não aplicável

## `V3006B` — Este curso que ... frequenta é:
- **Sheet**: dicionário pnad contínua | **Position**: 122 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Presencial
  - `2`: A distância
  - `(blank)`: Não aplicável

## `V3006C` — Em que turno ... frequenta este curso?
- **Sheet**: dicionário pnad contínua | **Position**: 123 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Somente de manhã
  - `2`: Somente de tarde
  - `3`: Somente de noite
  - `4`: Manhã e tarde
  - `5`: Outros
  - `(blank)`: Não aplicável

## `V3007` — ... já concluiu algum outro curso de graduação?
- **Sheet**: dicionário pnad contínua | **Position**: 124 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3009` — Qual foi o curso mais elevado que ... frequentou anteriormente?
- **Sheet**: dicionário pnad contínua | **Position**: 126 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Classe de alfabetização - CA
  - `02`: Alfabetização de jovens e adultos
  - `03`: Antigo primário (elementar)
  - `04`: Antigo ginásio (médio 1º ciclo)
  - `05`: Regular do ensino fundamental ou do 1º grau
  - `06`: Educação de jovens e adultos (EJA) ou supletivo do ensino fundamental
  - `07`: Antigo científico, clássico, etc. (médio 2º ciclo)
  - `08`: Regular do ensino médio ou do 2º grau
  - `09`: Educação de jovens e adultos (EJA) ou supletivo do ensino médio
  - `10`: Superior - graduação
  - `11`: Mestrado
  - `12`: Doutorado
  - `(blank)`: Não aplicável

## `V3009A` — Qual foi o curso mais elevado que ... frequentou?
- **Sheet**: dicionário pnad contínua | **Position**: 128 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Creche (disponível apenas no questionário anual de educação)
  - `02`: Pré-escola
  - `03`: Classe de alfabetização - CA
  - `04`: Alfabetização de jovens e adultos
  - `05`: Antigo primário (elementar)
  - `06`: Antigo ginásio (médio 1º ciclo)
  - `07`: Regular do ensino fundamental ou do 1º grau
  - `08`: Educação de jovens e adultos (EJA) ou supletivo do 1º grau
  - `09`: Antigo científico, clássico, etc. (médio 2º ciclo)
  - `10`: Regular do ensino médio ou do 2º grau
  - `11`: Educação de jovens e adultos (EJA) ou supletivo do 2º grau
  - `12`: Superior - graduação
  - `13`: Especialização de nível superior
  - `14`: Mestrado
  - `15`: Doutorado
  - `(blank)`: Não aplicável

## `V3010` — A duração deste curso que ... frequentou era de:
- **Sheet**: dicionário pnad contínua | **Position**: 130 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: 8 anos
  - `2`: 9 anos
  - `(blank)`: Não aplicável

## `V3011` — Este curso que ... frequentou era seriado?
- **Sheet**: dicionário pnad contínua | **Position**: 131 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3010A` — Este curso superior que ... frequentou era de graduação tecnológica?
- **Sheet**: dicionário pnad contínua | **Position**: 132 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3011A` — Esse curso que .... frequentou era dividido em:
- **Sheet**: dicionário pnad contínua | **Position**: 133 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Períodos semestrais
  - `2`: Anos
  - `3`: Outra forma
  - `(blank)`: Não aplicável

## `V3012` — ... concluiu com aprovação, pelo menos a primeira série deste curso que frequentou?
- **Sheet**: dicionário pnad contínua | **Position**: 134 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `3`: Curso não classificado em séries ou anos
  - `(blank)`: Não aplicável

## `V3013` — Qual foi o último ano/série/semestre que ... concluiu com aprovação, neste curso que frequentou
- **Sheet**: dicionário pnad contínua | **Position**: 135 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Primeira (o)
  - `02`: Segunda (o)
  - `03`: Terceira (o)
  - `04`: Quarta (o)
  - `05`: Quinta (o)
  - `06`: Sexta (o)
  - `07`: Sétima (o)
  - `08`: Oitava (o)
  - `09`: Nona (o)
  - `10`: Décimo
  - `11`: Décimo primeiro
  - `12`: Décimo segundo
  - `(blank)`: Não aplicável

## `V3013B` — ... Concluiu os anos iniciais deste curso que frequentou?
- **Sheet**: dicionário pnad contínua | **Position**: 138 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3014` — ... concluiu este curso que frequentou
- **Sheet**: dicionário pnad contínua | **Position**: 139 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3017` — Este curso que ... frequentou foi realizado:
- **Sheet**: dicionário pnad contínua | **Position**: 140 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Somente na rede privada
  - `2`: Somente na rede pública
  - `3`: Na rede privada e pública
  - `(blank)`: Não aplicável

## `V3017A` — o curso de graduação que frequentou anteriomente foi realizado:
- **Sheet**: dicionário pnad contínua | **Position**: 141 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Somente na rede privada
  - `2`: Somente na rede pública
  - `3`: Na rede privada e pública
  - `(blank)`: Não aplicável

## `V3018` — O curso do ensino médio (2° grau ou de médio 2° ciclo) que ... frequentou anteriormente foi realizado:
- **Sheet**: dicionário pnad contínua | **Position**: 142 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Somente na rede privada
  - `2`: Somente na rede pública
  - `3`: Na rede privada e pública
  - `(blank)`: Não aplicável

## `V3019` — ... frequenta curso técnico de nível médio?
- **Sheet**: dicionário pnad contínua | **Position**: 143 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3019A` — ... frequenta curso técnico de nível médio ou curso normal (magistério)?
- **Sheet**: dicionário pnad contínua | **Position**: 144 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Sim, curso técnico de nível médio
  - `2`: Sim, curso normal (magistério)
  - `3`: Não
  - `(blank)`: Não aplicável

## `V3020` — Este curso técnico que ... frequenta é feito:
- **Sheet**: dicionário pnad contínua | **Position**: 145 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Após a conclusão do ensino médio (forma subsequente)
  - `2`: No mesmo curso do ensino médio (forma integrada ao ensino médio - 1 matrícula)
  - `3`: O ensino médio é realizado em um curso e o técnico em outro (forma concomitante com o ensino médio - duas matrículas)
  - `(blank)`: Não aplicável

## `V3020B` — Este curso técnico ou normal (magistério) que ... frequenta é:
- **Sheet**: dicionário pnad contínua | **Position**: 146 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Curso após a conclusão do ensino médio (forma subsequente)
  - `2`: Curso no mesmo curso do ensino médio (forma integrada ao ensino médio - 1 matrícula)
  - `3`: Curso realizado em um curso e o ensino médio em outro (forma concomitante com o ensino médio - duas matrículas)
  - `(blank)`: Não aplicável

## `V3020C` — Esse curso técnico ou curso normal (magistério) que frequenta é feito em:
- **Sheet**: dicionário pnad contínua | **Position**: 147 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Instituição pública (federal, estadual, municipal)
  - `2`: SENAI, SESI, SENAC, SESC ou outra instituição dos Serviços Nacionais de Aprendizagem
  - `3`: Outra instituição particular
  - `(blank)`: Não aplicável

## `V3021` — ... frequentou anteriormente curso técnico de nível médio?
- **Sheet**: dicionário pnad contínua | **Position**: 148 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3021A` — Anteriomente,... frequentou curso técnico de nível médioou curso normal (magistério)?
- **Sheet**: dicionário pnad contínua | **Position**: 149 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Sim, curso técnico de nível médio
  - `2`: Sim, curso normal (magistério)
  - `3`: Não
  - `(blank)`: Não aplicável

## `V3022` — Este curso técnico que ... frequentou anteriormente foi feito:
- **Sheet**: dicionário pnad contínua | **Position**: 150 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Após a conclusão do ensino médio (forma subsequente)
  - `2`: No mesmo curso do ensino médio (forma integrada ao ensino médio - 1 matrícula)
  - `3`: O ensino médio é realizado em um curso e o técnico em outro (forma concomitante com o ensino médio - duas matrículas)
  - `(blank)`: Não aplicável

## `V3022A` — Em que ano ... iniciou este curso técnico que frequentou anteriormente?
- **Sheet**: dicionário pnad contínua | **Position**: 151 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Até 2007
  - `2`: 2008 a 2010
  - `3`: 2011 em diante:
  - `(blank)`: Não aplicável

## `V3022C` — Este curso técnico ou normal (magistério) que ... frequentou era:
- **Sheet**: dicionário pnad contínua | **Position**: 152 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Curso após a conclusão do ensino médio (forma subsequente)
  - `2`: Curso no mesmo curso do ensino médio (forma integrada ao ensino médio - 1 matrícula)
  - `3`: Curso realizado em um curso e o ensino médio em outro (forma concomitante com o ensino médio - duas matrículas)
  - `(blank)`: Não aplicável

## `V3022D` — Esse curso técnico ou curso normal (magistério) que frequentou era feito em:
- **Sheet**: dicionário pnad contínua | **Position**: 153 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Instituição pública (federal, estadual, municipal)
  - `2`: SENAI, SESI, SENAC, SESC ou outra instituição dos Serviços Nacionais de Aprendizagem
  - `3`: Outra instituição particular
  - `(blank)`: Não aplicável

## `V3022E` — Em que ano ... iniciou este curso técnico ou curso normal (magistério) que frequentou?
- **Sheet**: dicionário pnad contínua | **Position**: 154 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Até 2010
  - `2`: 2011 em diante
  - `(blank)`: Não aplicável

## `V3023` — ... concluiu este curso técnico que frequentou anteriormente?
- **Sheet**: dicionário pnad contínua | **Position**: 155 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3023A` — ... concluiu este curso técnico ou normal (magistério) que frequentou?
- **Sheet**: dicionário pnad contínua | **Position**: 156 | **Length**: 1
- **Matched keywords**: técnico, curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3024` — ...frequenta curso pré-vestibular?
- **Sheet**: dicionário pnad contínua | **Position**: 157 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3024A` — Atualmente, ... frequenta frequenta curso de alfabetização de jovens e adultos (AJA)?
- **Sheet**: dicionário pnad contínua | **Position**: 158 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3025` — ...frequenta algum curso de extensão ou capacitação de nível superior?
- **Sheet**: dicionário pnad contínua | **Position**: 159 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3026` — ...frequenta algum curso de qualificação profissional?
- **Sheet**: dicionário pnad contínua | **Position**: 160 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3026A` — Este curso qualificação profissional que ... frequenta é de:
- **Sheet**: dicionário pnad contínua | **Position**: 161 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Instituição pública (federal, estadual ou municipal)
  - `2`: SENAI, SESI, SENAC, SESC ou outra instituição dos Serviços Nacionais de Aprendizagem
  - `3`: Empreendimento em que trabalha
  - `4`: Outra instituição particular
  - `(blank)`: Não aplicável

## `V3028` — Anteriormente, ... frequentou algum curso de extensão ou capacitação de nível superior?
- **Sheet**: dicionário pnad contínua | **Position**: 162 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3029` — Anteriormente, ... frequentou algum curso de qualificação profissional?
- **Sheet**: dicionário pnad contínua | **Position**: 163 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3029A` — Em que ano ... Iniciou o (último) curso de qualificação profissional que frequentou anteriormente?
- **Sheet**: dicionário pnad contínua | **Position**: 164 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Até 2010
  - `2`: 2011 em diante
  - `(blank)`: Não aplicável

## `V3030` — Em que ano ... Iniciou o (último) curso de qualificação profissional que frequentou anteriormente?
- **Sheet**: dicionário pnad contínua | **Position**: 165 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Até 2007
  - `2`: De 2008 a 2010
  - `3`: 2011 em diante
  - `(blank)`: Não aplicável

## `V3030A` — Este curso de qualificação profissional que ... Frequentou era feito em:
- **Sheet**: dicionário pnad contínua | **Position**: 166 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Instituição de pública (federal, estadual ou municipal)
  - `2`: SENAI, SESI, SENAC, SESC ou outra instituição dos Serviços Nacionais de Aprendizagem
  - `3`: Empreendimento em que trabalha
  - `4`: Outra instituição particular
  - `(blank)`: Não aplicável

## `V3032` — Concluiu este (último) curso que ... frequentou?
- **Sheet**: dicionário pnad contínua | **Position**: 167 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V3033` — Por que motivo ... não frequenta escola ou creche?
- **Sheet**: dicionário pnad contínua | **Position**: 168 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Não tem escola ou creche na localidade ou a escola fica distante
  - `2`: Falta de vaga na escola ou creche
  - `3`: Falta de dinheiro para pagar as despesas (mensalidade, transporte, material escolar etc)
  - `4`: Os pais ou responsáveis não querem que frequente
  - `5`: Problema de saúde ou de deficiência (física ou mental)
  - `6`: Outro motivo
  - `(blank)`: Não aplicável

## `V3033A` — Qual o principal motivo para ... não frequentar escola ou creche?
- **Sheet**: dicionário pnad contínua | **Position**: 169 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Não tem escola ou creche ou a escola fica distante
  - `2`: Falta de vaga na escola ou creche
  - `3`: A escola ou creche não aceita a criança por conta da idade
  - `4`: Falta de dinheiro para pagar a mensalidade, transporte, material escolar etc.
  - `5`: As escola ou creches não são boas ou seguras ou adaptadas para criança com deficiência
  - `6`: Problema de saúde permanente da criança
  - `7`: Por opção dos pais ou responsáveis (acham muito nova para ir a escoa, preferem cuidar em casa etc.)
  - `8`: Outro motivo
  - `(blank)`: Não aplicável

## `V3034` — Por que motivo ... não frequenta escola?
- **Sheet**: dicionário pnad contínua | **Position**: 171 | **Length**: 2
- **Matched keywords**: curso, idade
- **Categories**:
  - `01`: Trabalha, está procurando trabalho ou conseguiu trabalho que vai começar em breve
  - `02`: Não tem escola na localidade ou a escola fica distante
  - `03`: Falta de vaga na escola
  - `04`: Falta de dinheiro para pagar as despesas (mensalidade, transporte, material escolar etc)
  - `05`: Por gravidez
  - `06`: Por ter que cuidar de criança ou adolescente
  - `07`: Por ter que cuidar dos afazeres domésticos ou de idoso ou pessoa com necessidades especiais
  - `08`: Estudando para concurso ou estudando por conta própria para vestibular
  - `09`: Por já ter concluído o nível de estudo que desejava
  - `10`: Desistiu por não ter sido aprovado no vestibular ou ENEM
  - `11`: Por problema de saúde ou de deficiência (física ou mental)
  - `12`: Não tem interesse
  - `13`: Outro motivo
  - `(blank)`: Não aplicável

## `V3034A` — Com que idade ... deixou de frequentar escola /o curso superior pela última vez?
- **Sheet**: dicionário pnad contínua | **Position**: 173 | **Length**: 2
- **Matched keywords**: curso, idade
- **Categories**:
  - `5 a 98`: Idade (em anos)
  - `(blank)`: Não aplicável

## `V3034B` — Na época, qual foi o principal motivo de ter deixado de frequentar a escola/ o curso superior? Qual foi o principal motivo de nunca ter frequentado escola?
- **Sheet**: dicionário pnad contínua | **Position**: 175 | **Length**: 2
- **Matched keywords**: curso, idade
- **Categories**:
  - `01`: Precisava trabalhar
  - `02`: Não tinha escola na localidade ou esta ficava distante
  - `03`: Faltava vaga na escola ou não tinha turno letivo desejado
  - `04`: Faltava de dinheiro para pagar mensalidade, transporte, material escolar etc.
  - `05`: Por gravidez
  - `06`: Tinha que realizar afazeres domésticos ou cuidar de criança, adolescente, idoso ou pessoa com deficiência
  - `07`: Desistiu por não aprender ou por excesso de repetência
  - `08`: Ter concluído o nível de estudo que desejava
  - `09`: A escola não era adaptada para pessoa com deficiência
  - `10`: Por ter problema de saúde permanente
  - `11`: Não tinha interesse em estudar
  - `12`: Outro motivo
  - `(blank)`: Não aplicável

## `V3034C` — Atualmente, qual o principal motivo de não frequentar escola/curso superior ou outro curso (nível técnico, qualificação profissional ou pré-vestibular)? Qual foi o principal motivo de nunca ter frequentado escola?
- **Sheet**: dicionário pnad contínua | **Position**: 177 | **Length**: 2
- **Matched keywords**: técnico, curso, idade
- **Categories**:
  - `01`: Trabalhava ou estava procurando trabalho
  - `02`: Não tem escola ou faculdade na localidade ou ficam distantes
  - `03`: Falta de vaga na escola ou no turno letivo desejado
  - `04`: Não tem curso ou vaga nos cursos de interesse (nível técnico, qualificação profissional ou pré-vestibular)
  - `05`: Falta de dinheiro para pagar mensalidade, transporte, material escolar etc.
  - `06`: Por gravidez
  - `07`: Por ter que realizar afazeres domésticos ou cuidar de criança, adolescente, idoso ou pessoa com deficiência
  - `08`: Estudando para concurso ou por conta própria para vestibular/ENEM
  - `09`: Por já ter concluído o nível de estudo que desejava
  - `10`: Por ter problema de saúde permanente
  - `11`: Não tem interesse em estudar
  - `12`: Outro motivo
  - `(blank)`: Não aplicável

## `V4001` — Na semana de ... a ... (semana de referência), ... trabalhou ou estagiou, durante pelo menos 1 hora, em alguma atividade remunerada em dinheiro?
- **Sheet**: dicionário pnad contínua | **Position**: 179 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V4002` — Na semana de ... a ... (semana de referência), ... trabalhou ou estagiou, durante pelo menos 1 hora, em alguma atividade remunerada em produtos, mercadorias, moradia, alimentação, etc.?
- **Sheet**: dicionário pnad contínua | **Position**: 180 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V4003` — Na semana de ... a ... (semana de referência), ... fez algum bico ou trabalhou em alguma atividade ocasional remunerada durante pelo menos 1 hora?
- **Sheet**: dicionário pnad contínua | **Position**: 181 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V4006` — Na semana de ... a .... (semana de referência), por que motivo ... estava afastado desse trabalho?
- **Sheet**: dicionário pnad contínua | **Position**: 184 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Férias, folga ou jornada de trabalho variável
  - `2`: Licença maternidade
  - `3`: Licença remunerada por motivo de doença ou acidente da própria pessoa
  - `4`: Outro tipo de licença remunerada (estudo, paternidade, casamento, licença prêmio, etc.)
  - `5`: Afastamento do próprio negócio/empresa por motivo de gestação, doença, acidente, etc., sem ser remunerado por instituto de previdência
  - `6`: Fatores ocasionais (tempo, paralisação nos serviços de transportes, etc.)
  - `7`: Greve ou paralisação
  - `8`: Outro motivo
  - `(blank)`: Não aplicável

## `V4006A` — Na semana de ... a .... (semana de referência), por que motivo ... estava afastado desse trabalho?
- **Sheet**: dicionário pnad contínua | **Position**: 185 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Férias, folga ou jornada de trabalho variável
  - `2`: Licença maternidade ou paternidade
  - `3`: Licença remunerada por motivo de saúde ou acidente da própria pessoa
  - `4`: Outro tipo de licença remunerada (estudo, casamento, licença prêmio, etc.)
  - `5`: Afastamento do próprio negócio/empresa por motivo de gestação, doença, acidente, etc., sem ser remunerado por instituto de previdência
  - `6`: Fatores ocasionais (tempo, paralisação nos serviços de transportes, etc.)
  - `7`: Outro motivo
  - `(blank)`: Não aplicável

## `V4010` — Código da ocupação (cargo ou função)
- **Sheet**: dicionário pnad contínua | **Position**: 195 | **Length**: 4
- **Matched keywords**: UPA
- **Categories**:
  - `código`: Ver "Composição dos Grupamentos Ocupacionais" e "Classificação de Ocupações para as Pesquisas Domiciliares – COD" em ANEXO de Notas Metodológicas
  - `(blank)`: Não aplicável

## `V4013` — Código da principal atividade desse negócio/empresa
- **Sheet**: dicionário pnad contínua | **Position**: 201 | **Length**: 5
- **Matched keywords**: UPA, idade
- **Categories**:
  - `código`: Ver "Composição dos Grupamentos de Atividade" e “Relação de Códigos de Atividades” da CNAE-Domiciliar em ANEXO de Notas Metodológicas
  - `(blank)`: Não aplicável

## `V40132` — Qual a seção da atividade?
- **Sheet**: dicionário pnad contínua | **Position**: 206 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Agricultura, pecuária silvicultura, exploração florestal, pesca ou aquicultura
  - `2`: Outra atividade, inclusive as atividades de apoio à agricultura, pecuária, silvicultura, exploração florestal, pesca ou aquicultura.
  - `(blank)`: Não aplicável

## `V40132A` — Qual a seção da atividade?
- **Sheet**: dicionário pnad contínua | **Position**: 207 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Agricultura, pecuária silvicultura, exploração florestal, pesca ou aquicultura e atividades de apoio à agricultura, pecuária, silvicultura, exploração florestal, pesca ou aquicultura.
  - `2`: Outra atividade
  - `(blank)`: Não aplicável

## `V4022` — Então onde ... exercia normalmente esse trabalho ?
- **Sheet**: dicionário pnad contínua | **Position**: 232 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Em estabelecimento de outro négocio/empresa
  - `2`: Em local designado pelo empregador, cliente ou freguês
  - `3`: Em domicílio de empregador, patrão, sócio ou freguês
  - `4`: No domicílio de residência, em local exclusivo para o desempenho da atividade
  - `5`: No domicílio de residência, sem local exclusivo para o desempenho da atividade
  - `6`: Em veículo automotor (táxi, ônibus, caminhão, automóvel, embarcação, etc.)
  - `7`: Em via ou área pública (rua, rio, manguezal, mata pública, praça, praia etc.)
  - `8`: Em outro local, especifique
  - `(blank)`: Não aplicável

## `V4029` — Nesse trabalho, ... tinha carteira de trabalho assinada ?
- **Sheet**: dicionário pnad contínua | **Position**: 238 | **Length**: 1
- **Matched keywords**: carteira
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V4033` — Qual era o rendimento bruto mensal que ... recebia/fazia normalmente nesse trabalho? (variável auxiliar)
- **Sheet**: dicionário pnad contínua | **Position**: 240 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Indica se o quesito foi respondido
  - `(blank)`: Não aplicável

## `V40331` — Recebia/fazia normalmente nesse trabalho rendimento/retirada em dinheiro?
- **Sheet**: dicionário pnad contínua | **Position**: 241 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Em dinheiro
  - `(blank)`: Não ou não aplicável

## `V403311` — Número da faixa do rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 242 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V403312` — Qual era o rendimento bruto/retirada mensal que ... recebia/fazia normalmente nesse trabalho ? (valor em dinheiro)
- **Sheet**: dicionário pnad contínua | **Position**: 243 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V40332` — Recebia/fazia normalmente nesse trabalho rendimento/retirada em produtos e mercadorias ?
- **Sheet**: dicionário pnad contínua | **Position**: 251 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `2`: Em produtos ou mercadorias
  - `(blank)`: Não ou não aplicável

## `V403321` — Número da faixa do rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 252 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V403322` — Qual era o rendimento bruto/retirada mensal que ... recebia/fazia normalmente nesse trabalho ? (valor estimado dos produtos ou mercadorias)
- **Sheet**: dicionário pnad contínua | **Position**: 253 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V40333` — Recebia/fazia normalmente nesse trabalho rendimento/retirada somente em benefícios ?
- **Sheet**: dicionário pnad contínua | **Position**: 261 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `3`: Em benefícios
  - `(blank)`: Não ou não aplicável

## `V403331` — Tipo de rendimento/retirada em benefícios que recebia/fazia nesse trabalho
- **Sheet**: dicionário pnad contínua | **Position**: 262 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Pessoa recebendo somente em beneficios, exceto aprendizado
  - `2`: Aprendiz ou estagiário recebendo em aprendizado e outros beneficios
  - `3`: Aprendiz ou estagiário recebendo somente em aprendizado
  - `(blank)`: Não aplicável

## `V4034` — Qual foi o rendimento bruto que ... recebeu/fez nesse trabalho, no mês de referência? (variável auxiliar)
- **Sheet**: dicionário pnad contínua | **Position**: 263 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Indica se o quesito foi respondido
  - `(blank)`: Não aplicável

## `V40341` — Recebeu/fez nesse trabalho rendimento/retirada em dinheiro no mês de referência
- **Sheet**: dicionário pnad contínua | **Position**: 264 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Em dinheiro
  - `(blank)`: Não ou não aplicável

## `V403411` — Número da faixa do rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 265 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `0`: 0
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V403412` — Qual foi o rendimento bruto/retirada que ... recebeu/fez nesse trabalho, no mês de referência ? (valor em dinheiro)
- **Sheet**: dicionário pnad contínua | **Position**: 266 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não ou não aplicável

## `V40342` — Recebeu/fez nesse trabalho no mês de referencia, rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 274 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `2`: Em produtos ou mercadorias
  - `(blank)`: Não ou não aplicável

## `V403421` — Número da faixa do rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 275 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `0`: 0
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V403422` — Qual foi o rendimento bruto/retirada que ... recebeu/fez nesse trabalho, no mês de referência ? (valor estimado dos produtos ou mercadorias)
- **Sheet**: dicionário pnad contínua | **Position**: 276 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V4041` — Código da ocupação (cargo ou função)
- **Sheet**: dicionário pnad contínua | **Position**: 297 | **Length**: 4
- **Matched keywords**: UPA
- **Categories**:
  - `código`: Ver "Classificação nacional de ocupações para pesquisas domiciliares (COD) 2010"
  - `(blank)`: Não aplicável

## `V4044` — Código da principal atividade desse negócio/empresa
- **Sheet**: dicionário pnad contínua | **Position**: 303 | **Length**: 5
- **Matched keywords**: UPA, idade
- **Categories**:
  - `código`: Ver "Composição dos Grupamentos de Atividade" e “Relação de Códigos de Atividades” da CNAE-Domiciliar
  - `(blank)`: Não aplicável

## `V4048` — Nesse trabalho secundário tinha carteira de trabalho assinada?
- **Sheet**: dicionário pnad contínua | **Position**: 311 | **Length**: 1
- **Matched keywords**: carteira
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `(blank)`: Não aplicável

## `V4050` — Qual era o rendimento bruto mensal que ... recebia/fazia normalmente nesse trabalho secundário? (variável auxiliar)
- **Sheet**: dicionário pnad contínua | **Position**: 313 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Indica se o quesito foi respondido
  - `(blank)`: Não aplicável

## `V40501` — Recebia/fazia normalmente nesse trabalho secundário rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 314 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Em dinheiro
  - `(blank)`: Não ou não aplicável

## `V405011` — Número da faixa do rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 315 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V405012` — Valor em dinheiro do rendimento mensal que recebia normalmente nesse trabalho secundário
- **Sheet**: dicionário pnad contínua | **Position**: 316 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V40502` — Recebia/fazia normalmente nesse trabalho secundário rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 324 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `2`: Em produtos ou mercadorias
  - `(blank)`: Não ou não aplicável

## `V405021` — Número da faixa do rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 325 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V40503` — Recebia/fazia normalmente nesse trabalho secundário rendimento/retirada somente em benefícios
- **Sheet**: dicionário pnad contínua | **Position**: 334 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `3`: Em benefícios
  - `(blank)`: Não ou não aplicável

## `V405031` — Tipo de rendimento/retirada em benefícios que recebia/fazia nesse trabalho secundário
- **Sheet**: dicionário pnad contínua | **Position**: 335 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Pessoa recebendo somente em beneficios, exceto aprendizado
  - `2`: Aprendiz ou estagiário recebendo em aprendizado e outros beneficios
  - `3`: Aprendiz ou estagiário recebendo somente em aprendizado
  - `(blank)`: Não aplicável

## `V4051` — Qual foi o rendimento bruto que ... recebeu/fez nesse trabalho secundário, no mês de referência? (variável auxiliar)
- **Sheet**: dicionário pnad contínua | **Position**: 336 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Indica se o quesito foi respondido
  - `(blank)`: Não aplicável

## `V40511` — Recebeu/fez nesse trabalho secundário rendimento/retirada em dinheiro no mês de referência
- **Sheet**: dicionário pnad contínua | **Position**: 337 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Em dinheiro
  - `(blank)`: Não ou não aplicável

## `V405111` — Número da faixa do rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 338 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `0`: 0
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V405112` — Valor em dinheiro do rendimento mensal que recebeu nesse trabalho secundário no mês de referência
- **Sheet**: dicionário pnad contínua | **Position**: 339 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V40512` — Recebeu/fez nesse trabalho secundário no mês de referencia, rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 347 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `2`: Produtos ou mercadorias
  - `(blank)`: Não ou não aplicável

## `V405121` — Número da faixa do rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 348 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `0`: 0
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V4058` — Qual era o rendimento bruto mensal que ... recebia/fazia normalmente nesse(s) outro(s) trabalho(s)? (variável auxiliar)
- **Sheet**: dicionário pnad contínua | **Position**: 364 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Indica se o quesito foi respondido
  - `(blank)`: Não aplicável

## `V40581` — Recebia/fazia normalmente nesse(s) outro(s) trabalho(s) rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 365 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Em dinheiro
  - `(blank)`: Não ou não aplicável

## `V405811` — Número da faixa do rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 366 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V405812` — Valor em dinheiro do rendimento mensal que recebia normalmente nesse(s) outro(s) trabalho(s)
- **Sheet**: dicionário pnad contínua | **Position**: 367 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V40582` — Recebia/fazia normalmente nesse(s) outro(s) trabalho(s) rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 375 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `2`: Em produtos ou mercadorias
  - `(blank)`: Não aplicável

## `V405821` — Número da faixa do rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 376 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V40583` — Recebia/fazia normalmente nesse(s) outro(s) trabalho(s) rendimento/retirada somente em benefícios
- **Sheet**: dicionário pnad contínua | **Position**: 385 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `3`: Em benefícios
  - `(blank)`: Não aplicável

## `V405831` — Tipo de rendimento/retirada em benefícios que recebia/fazia nesse(s) outro(s) trabalho(s)
- **Sheet**: dicionário pnad contínua | **Position**: 386 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Pessoa recebendo somente em beneficios, exceto aprendizado
  - `2`: Aprendiz ou estagiário recebendo em aprendizado e outros beneficios
  - `3`: Aprendiz ou estagiário recebendo somente em aprendizado
  - `(blank)`: Não aplicável

## `V4059` — Qual foi o rendimento bruto que ... recebeu/fez nesse(s) outro(s) trabalho(s), no mês de referência? (variável auxiliar)
- **Sheet**: dicionário pnad contínua | **Position**: 388 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Indica se o quesito foi respondido
  - `(blank)`: Não aplicável

## `V40591` — Recebeu/fez nesse(s) outro(s) trabalho(s) rendimento/retirada em dinheiro no mês de referência
- **Sheet**: dicionário pnad contínua | **Position**: 389 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Em dinheiro
  - `(blank)`: Não ou não aplicável

## `V405911` — Número da faixa do rendimento/retirada em dinheiro
- **Sheet**: dicionário pnad contínua | **Position**: 390 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `0`: 0
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V405912` — Valor em dinheiro do rendimento mensal que recebeu nesse(s) outro(s) trabalho(s) no mês de referência
- **Sheet**: dicionário pnad contínua | **Position**: 391 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `valor em reais`: R$
  - `(blank)`: Não aplicável

## `V40592` — Recebeu/fez nesse(s) outro(s) trabalhos no mês de referencia, rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 399 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `2`: Em produtos ou mercadorias
  - `(blank)`: Não aplicável

## `V405921` — Número da faixa do rendimento/retirada em produtos e mercadorias
- **Sheet**: dicionário pnad contínua | **Position**: 400 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `0`: 0
  - `1`: 1 a [0,5SM]
  - `2`: [0,5SM]+1 a [1SM]
  - `3`: [1SM]+1 a [2SM]
  - `4`: [2SM]+1 a [3SM]
  - `5`: [3SM]+1 a [5SM]
  - `6`: [5SM]+1 a [10SM]
  - `7`: [10SM]+1 a [20SM]
  - `8`: [20SM]+1 ou mais
  - `(blank)`: Não aplicável

## `V4072` — No período de ... a ... (período de referência de 30 dias), qual foi a principal providência que ... tomou para conseguir trabalho?
- **Sheet**: dicionário pnad contínua | **Position**: 420 | **Length**: 2
- **Matched keywords**: curso
- **Categories**:
  - `01`: Entrou diretamente em contato com empregador (em fábrica, fazenda, mercado, loja ou outro local de trabalho)
  - `02`: Fez ou inscreveu-se em concurso
  - `03`: Consultou agência privada ou sindicato
  - `04`: Consultou agência municipal, estadual ou o Sistema Nacional de Emprego (SINE)
  - `05`: Colocou ou respondeu anúncio
  - `06`: Consultou parente, amigo ou colega
  - `07`: Buscou ajuda financeira para iniciar o próprio negócio
  - `08`: Procurou local, equipamento ou maquinário para iniciar o próprio negócio
  - `09`: Solicitou registro ou licença para iniciar o próprio negócio
  - `10`: Tomou outra providência
  - `11`: Não tomou providência efetiva
  - `(blank)`: Não aplicável

## `V4072A` — No período de ... a ... (período de referência de 30 dias), qual foi a principal providência que ... tomou para conseguir trabalho?
- **Sheet**: dicionário pnad contínua | **Position**: 422 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Entrou em contato com empregador (pessoalmente, por telefone, por email ou pelo portal da empresa, inclusive enviando currículo)
  - `2`: Colocou ou respondeu anúncio de trabalho em jornal ou revista
  - `3`: Consultou ou inscreveu-se em agência de emprego privada ou sindicato
  - `4`: Consultou ou inscreveu-se em agência de emprego municipal, estadual ou no Sistema Nacional de Emprego (SINE)
  - `5`: Fez ou inscreveu-se em concurso
  - `6`: Consultou parente, amigo ou colega
  - `7`: Tomou medida para iniciar o próprio negócio (recursos financeiros, local para instalação, equipamentos, legalização etc.)
  - `8`: Tomou outra providência, especifique:
  - `9`: Não tomou providência efetiva
  - `(blank)`: Não aplicável

## `V4074` — Qual foi o principal motivo de ... não ter tomado providência para conseguir trabalho no período de ... a ... (período de referência de 30 dias)?
- **Sheet**: dicionário pnad contínua | **Position**: 424 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Conseguiu proposta de trabalho para começar após a semana de referência
  - `2`: Aguardando resposta de medida tomada para conseguir trabalho
  - `3`: Desistiu de procurar por não conseguir encontrar trabalho
  - `4`: Acha que não vai encontrar trabalho por ser muito jovem ou muito idoso
  - `5`: Tinha que cuidar de filho(s), de outro(s) dependente(s) ou dos afazeres domésticos
  - `6`: Estudo
  - `7`: Incapacidade física, mental ou doença permanente
  - `8`: Outro motivo
  - `(blank)`: Não aplicável

## `V4074A` — Qual foi o principal motivo de ... não ter tomado providência para conseguir trabalho no período de ... a ... (período de referência de 30 dias)?
- **Sheet**: dicionário pnad contínua | **Position**: 425 | **Length**: 2
- **Matched keywords**: curso, idade
- **Categories**:
  - `01`: Conseguiu proposta de trabalho para começar após a semana de referência
  - `02`: Estava aguardando resposta de medida tomada para conseguir trabalho
  - `03`: Não conseguia trabalho adequado
  - `04`: Não tinha experiência profissional ou qualificação
  - `05`: Não conseguia trabalho por ser considerado muito jovem ou muito idoso
  - `06`: Não havia trabalho na localidade
  - `07`: Tinha que cuidar dos afazeres domésticos, do(s) filho(s) ou de outro(s) parente(s)
  - `08`: Estava estudando (curso de qualquer tipo ou por conta própria)
  - `09`: Por problema de saúde ou gravidez
  - `10`: Outro motivo, especifique
  - `(blank)`: Não aplicável

## `V4078` — Qual foi o principal motivo para ... não querer(poder começar a) trabalhar na semana de ... a ... (semana de referência)?
- **Sheet**: dicionário pnad contínua | **Position**: 438 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Tinha que cuidar de filho(s), de outro(s) dependente(s) ou dos afazeres domésticos
  - `2`: Estudo
  - `3`: Incapacidade física, mental ou doença permanente
  - `4`: Aposentado ou idoso para trabalhar
  - `5`: Muito jovem para trabalhar
  - `6`: Não desejava trabalhar
  - `7`: Outro motivo
  - `(blank)`: Não aplicável

## `V4078A` — Qual foi o principal motivo para ... não querer(poder começar a) trabalhar na semana de ... a ... (semana de referência)?
- **Sheet**: dicionário pnad contínua | **Position**: 439 | **Length**: 1
- **Matched keywords**: curso
- **Categories**:
  - `1`: Tinha que cuidar dos afazeres domésticos, do(s) filho(s) ou de outro(s) parente(s)
  - `2`: Estava estudando (em curso de qualquer tipo ou por conta própria)
  - `3`: Por problema de saúde ou gravidez
  - `4`: Por ser muito jovem ou muito idoso para trabalhar
  - `5`: Por não querer trabalhar
  - `6`: Outro motivo, especifique:
  - `(blank)`: Não aplicável

## `VI5001A` — No mês de ... (mês de referência), ... recebeu rendimentos de Benefício Assistencial de Prestação Continuada – BPC-LOAS? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 441 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5002A` — No mês de ... (mês de referência), ... recebeu rendimentos de Programa Bolsa Família? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 450 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5003A` — No mês de ... (mês de referência), ... recebeu rendimentos de outros programas sociais do governo? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 459 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5004A` — No mês de ... (mês de referência), ... recebeu rendimentos de aposentadoria ou pensão de instituto de previdência federal (INSS), estadual, municipal, ou do governo federal, estadual, municipal? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 468 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5005A` — No mês de ... (mês de referência), ... recebeu rendimentos de seguro-desemprego, seguro-defeso? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 477 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5006A` — No mês de ... (mês de referência), ... recebeu rendimentos de pensão alimentícia, doação ou mesada em dinheiro de pessoa que não morava no domicílio? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 486 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5007A` — No mês de ... (mês de referência), ... recebeu rendimentos de aluguel ou arrendamento? (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 495 | **Length**: 1
- **Matched keywords**: rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `VI5008A` — No mês de ... (mês de referência), ... recebeu outros rendimentos (bolsa de estudos, rendimento de caderneta de poupança, aplicações financeiras, etc.). (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 504 | **Length**: 1
- **Matched keywords**: UPA, rendimento
- **Categories**:
  - `1`: Sim
  - `2`: Não
  - `9`: Ignorado

## `S12003` — Quando foi a última vez que o(a) ______ (“nome da criança”) utilizou algum tipo de atendimento (médico, dentista, exames, vacinação, nebulização (inalação) etc.) na Unidade Básica de Saúde (posto ou centro de saúde) ou Unidade de Saúde da Família?
- **Sheet**: dicionário pnad contínua | **Position**: 515 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Nos últimos 15 dias
  - `2`: Mais de 15 dias até 1 mês
  - `3`: Mais de 1 mês até 6 meses
  - `4`: Mais de 6 meses até 12 meses
  - `5`: Mais de 12 meses
  - `6`: Nunca utilizou
  - `7`: Não sabe/ não lembra
  - `(blank)`: Não aplicável

## `S12005` — Qual foi o principal motivo para dar essa pontuação?
- **Sheet**: dicionário pnad contínua | **Position**: 518 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: As instalações físicas (infraestrutura)
  - `2`: Organização e limpeza do local
  - `3`: A forma como você ou a criança foram recebidos na Unidade de Saúde (acolhimento)
  - `4`: A rapidez ou a demora no atendimento da criança (velocidade)
  - `5`: A atuação dos profissionais da unidade de saúde na resolução do problema (equipe)
  - `6`: Outro motivo
  - `(blank)`: Não aplicável

## `S12008` — Onde foi esse atendimento médico?
- **Sheet**: dicionário pnad contínua | **Position**: 521 | **Length**: 1
- **Matched keywords**: UPA, idade
- **Categories**:
  - `1`: Unidade básica de saúde (posto ou centro de saúde) ou Unidade de Saúde da Família
  - `2`: Policlínica pública, PAM (Posto de Assistência Médica) ou Centro de Especialidades público
  - `3`: UPA (Unidade de Pronto Atendimento), outro tipo de Pronto Atendimento Público (24 horas) ou Pronto-socorro/emergência de hospital público ou ligado as forças armadas
  - `4`: Ambulatório de hospital público ou ligado as forças armadas
  - `5`: Consultório particular, clínica privada ou ambulatório de hospital privado
  - `6`: Pronto-atendimento ou emergência de hospital privado
  - `7`: No domicílio
  - `8`: Outro local
  - `(blank)`: Não aplicável

## `S12021` — Você se sente à vontade contando as suas preocupações ou problemas com o(a) ______ (“nome da criança”) ao(à) Dr.(a) ________ (“nome do(a) médico(a)”)?
- **Sheet**: dicionário pnad contínua | **Position**: 533 | **Length**: 1
- **Matched keywords**: UPA
- **Categories**:
  - `4`: Com certeza sim
  - `3`: Provavelmente sim
  - `2`: Provavelmente não
  - `1`: Com certeza não
  - `5`: Não sabe/Não lembra
  - `(blank)`: Não aplicável

## `S12027` — O(A) Dr.(a) “nome do(a) médico(a)” pareceu interessado(a) na qualidade do cuidado que o(a) “nome da criança” recebeu no(a) especialista ou serviço especializado (perguntou se a criança foi bem ou mal atendida)?
- **Sheet**: dicionário pnad contínua | **Position**: 539 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `4`: Com certeza sim
  - `3`: Provavelmente sim
  - `2`: Provavelmente não
  - `1`: Com certeza não
  - `5`: Não sabe/Não lembra
  - `(blank)`: Não aplicável

## `S12034` — Mudanças do crescimento e desenvolvimento da criança, isto é, o que você deve esperar de cada idade (ex.: quando a criança irá caminhar, controlar o xixi etc.)
- **Sheet**: dicionário pnad contínua | **Position**: 546 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `4`: Com certeza sim
  - `3`: Provavelmente sim
  - `2`: Provavelmente não
  - `1`: Com certeza não
  - `5`: Não sabe/Não lembra
  - `(blank)`: Não aplicável

## `VD2002` — Condição no domicílio
- **Sheet**: dicionário pnad contínua | **Position**: 566 | **Length**: 2
- **Matched keywords**: condição no domicílio
- **Categories**:
  - `1`: Pessoa responsável
  - `2`: Cônjuge ou companheiro(a)
  - `3`: Filho(a)
  - `4`: Enteado(a)
  - `5`: Genro ou nora
  - `6`: Pai, mãe, padrasto ou madrasta
  - `7`: Sogro(a)
  - `8`: Neto(a)
  - `9`: Bisneto(a)
  - `10`: Irmão ou irmã
  - `11`: Avô ou avó
  - `12`: Outro parente
  - `13`: Agregado(a)
  - `14`: Convivente
  - `15`: Pensionista
  - `16`: Empregado(a) doméstico(a)
  - `17`: Parente do(a) empregado(a) doméstico(a)

## `VD2003` — Número de componentes do domicílio (exclusive as pessoas cuja condição no domicílio era pensionista, empregado doméstico ou parente do empregado doméstico)
- **Sheet**: dicionário pnad contínua | **Position**: 568 | **Length**: 2
- **Matched keywords**: condição no domicílio
- **Categories**:
  - `01 a 30`: Pessoa(s)

## `VD2004` — Espécie da unidade doméstica
- **Sheet**: dicionário pnad contínua | **Position**: 570 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Unipessoal
  - `2`: Nuclear
  - `3`: Estendida
  - `4`: Composta

## `VD3004` — Nível de instrução mais elevado alcançado (pessoas de 5 anos ou mais de idade) padronizado para o Ensino fundamental com duração de 9 anos
- **Sheet**: dicionário pnad contínua | **Position**: 573 | **Length**: 1
- **Matched keywords**: idade, nível de instrução
- **Categories**:
  - `1`: Sem instrução e menos de 1 ano de estudo
  - `2`: Fundamental incompleto ou equivalente
  - `3`: Fundamental completo ou equivalente
  - `4`: Médio incompleto ou equivalente
  - `5`: Médio completo ou equivalente
  - `6`: Superior incompleto ou equivalente
  - `7`: Superior completo
  - `(blank)`: Não aplicável

## `VD3005` — Anos de estudo (pessoas de 5 anos ou mais de idade) padronizado para o Ensino fundamental com duração de 9 anos
- **Sheet**: dicionário pnad contínua | **Position**: 574 | **Length**: 2
- **Matched keywords**: idade, anos de estudo
- **Categories**:
  - `0`: Sem instrução e menos de 1 ano de estudo
  - `1`: 1 ano de estudo
  - `2`: 2 anos de estudo
  - `3`: 3 anos de estudo
  - `4`: 4 anos de estudo
  - `5`: 5 anos de estudo
  - `6`: 6 anos de estudo
  - `7`: 7 anos de estudo
  - `8`: 8 anos de estudo
  - `9`: 9 anos de estudo
  - `10`: 10 anos de estudo
  - `11`: 11 anos de estudo
  - `12`: 12 anos de estudo
  - `13`: 13 anos de estudo
  - `14`: 14 anos de estudo
  - `15`: 15 anos de estudo
  - `16`: 16 anos ou mais de estudo
  - `(blank)`: Não aplicável

## `VD3006` — Grupos de anos de estudo (pessoas de 5 anos ou mais de idade) padronizado para o Ensino fundamental - SISTEMA DE 9 ANOS
- **Sheet**: dicionário pnad contínua | **Position**: 576 | **Length**: 1
- **Matched keywords**: idade, anos de estudo
- **Categories**:
  - `1`: Sem instrução e menos de 1 ano de estudo
  - `2`: 1 a 4 anos de estudo
  - `3`: 5 a 8 anos de estudo
  - `4`: 9 a 11 anos de estudo
  - `5`: 12 a 15 anos de estudo
  - `6`: 16 anos ou mais de estudo
  - `(blank)`: Não aplicável

## `VD4001` — Condição em relação à força de trabalho na semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 577 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Pessoas na força de trabalho
  - `2`: Pessoas fora da força de trabalho
  - `(blank)`: Não aplicável

## `VD4002` — Condição de ocupação na semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 578 | **Length**: 1
- **Matched keywords**: ocupad, UPA, idade
- **Categories**:
  - `1`: Pessoas ocupadas
  - `2`: Pessoas desocupadas
  - `(blank)`: Não aplicável

## `VD4003` — Força de trabalho potencial para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 579 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Pessoas fora da força de trabalho e na força de trabalho potencial
  - `2`: Pessoas fora da força de trabalho e fora da força de trabalho potencial
  - `(blank)`: Não aplicável

## `VD4004A` — Subocupação por insuficiência de horas habitualmente trabalhadas em todos os trabalhos
- **Sheet**: dicionário pnad contínua | **Position**: 580 | **Length**: 1
- **Matched keywords**: ocupad, UPA
- **Categories**:
  - `1`: Pessoas subocupadas
  - `(blank)`: Não aplicável

## `VD4007` — Posição na ocupação no trabalho principal da semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 582 | **Length**: 1
- **Matched keywords**: posição na ocupação, UPA, idade
- **Categories**:
  - `1`: Empregado (inclusive trabalhador doméstico)
  - `2`: Empregador
  - `3`: Conta própria
  - `4`: Trabalhador familiar auxiliar
  - `(blank)`: Não aplicável

## `VD4008` — Posição na ocupação no trabalho principal da semana de referência para pessoas de 14 anos ou mais de idade (com subcategorias de empregados)
- **Sheet**: dicionário pnad contínua | **Position**: 583 | **Length**: 1
- **Matched keywords**: posição na ocupação, UPA, idade
- **Categories**:
  - `1`: Empregado no setor privado
  - `2`: Trabalhador doméstico
  - `3`: Empregado no setor público (inclusive servidor estatutário e militar)
  - `4`: Empregador
  - `5`: Conta-própria
  - `6`: Trabalhador familiar auxiliar
  - `(blank)`: Não aplicável

## `VD4009` — Posição na ocupação e categoria do emprego do trabalho principal da semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 584 | **Length**: 2
- **Matched keywords**: carteira, posição na ocupação, UPA, idade
- **Categories**:
  - `1`: Empregado no setor privado com carteira de trabalho assinada
  - `2`: Empregado no setor privado sem carteira de trabalho assinada
  - `3`: Trabalhador doméstico com carteira de trabalho assinada
  - `4`: Trabalhador doméstico sem carteira de trabalho assinada
  - `5`: Empregado no setor público com carteira de trabalho assinada
  - `6`: Empregado no setor público sem carteira de trabalho assinada
  - `7`: Militar e servidor estatutário
  - `8`: Empregador
  - `9`: Conta-própria
  - `10`: Trabalhador familiar auxiliar
  - `(blank)`: Não aplicável

## `VD4010` — Grupamentos de atividade principal do empreendimento do trabalho principal da semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 586 | **Length**: 2
- **Matched keywords**: UPA, idade
- **Categories**:
  - `1`: Agricultura, pecuária, produção florestal, pesca e aquicultura
  - `2`: Indústria geral
  - `3`: Construção
  - `4`: Comércio, reparação de veículos automotores e motocicletas
  - `5`: Transporte, armazenagem e correio
  - `6`: Alojamento e alimentação
  - `7`: Informação, comunicação e atividades financeiras, imobiliárias, profissionais e administrativas
  - `8`: Administração pública, defesa e seguridade social
  - `9`: Educação, saúde humana e serviços sociais
  - `10`: Outros Serviços
  - `11`: Serviços domésticos
  - `12`: Atividades mal definidas
  - `(blank)`: Não aplicável

## `VD4011` — Grupamentos ocupacionais do trabalho principal da semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 588 | **Length**: 2
- **Matched keywords**: técnico, UPA, idade
- **Categories**:
  - `1`: Diretores e gerentes
  - `2`: Profissionais das ciências e intelectuais
  - `3`: Técnicos e profissionais de nível médio
  - `4`: Trabalhadores de apoio administrativo
  - `5`: Trabalhadores dos serviços, vendedores dos comércios e mercados
  - `6`: Trabalhadores qualificados da agropecuária, florestais, da caça e da pesca
  - `7`: Trabalhadores qualificados, operários e artesões da construção, das artes mecânicas e outros ofícios
  - `8`: Operadores de instalações e máquinas e montadores
  - `9`: Ocupações elementares
  - `10`: Membros das forças armadas, policiais e bombeiros militares
  - `11`: Ocupações maldefinidas
  - `(blank)`: Não aplicável

## `VD4012` — Contribuição para instituto de previdência em qualquer trabalho da semana de referência para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 590 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Contribuinte
  - `2`: Não contribuinte
  - `(blank)`: Não aplicável

## `VD4013` — Faixa das horas habitualmente trabalhadas por semana em todos os trabalhos para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 591 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Até 14 horas
  - `2`: 15 a 39 horas
  - `3`: 40 a 44 horas
  - `4`: 45 a 48 horas
  - `5`: 49 horas ou mais
  - `(blank)`: Não aplicável

## `VD4014` — Faixa das horas efetivamente trabalhadas na semana de referência em todos os trabalhos para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 592 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Até 14 horas
  - `2`: 15 a 39 horas
  - `3`: 40 a 44 horas
  - `4`: 45 a 48 horas
  - `5`: 49 horas ou mais
  - `(blank)`: Não aplicável

## `VD4015` — Tipo de remuneração habitualmente recebida no trabalho principal para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 593 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Remuneração em dinheiro, produtos ou mercadorias no trabalho principal
  - `2`: Remuneração em benefícios ou sem remuneração no trabalho principal
  - `(blank)`: Não aplicável

## `VD4016` — Rendimento mensal habitual do trabalho principal para pessoas de 14 anos ou mais de idade (apenas para pessoas que receberam em dinheiro, produtos ou mercadorias no trabalho principal)
- **Sheet**: dicionário pnad contínua | **Position**: 594 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável

## `VD4017` — Rendimento mensal efetivo do trabalho principal para pessoas de 14 anos ou mais de idade (apenas para pessoas que receberam em dinheiro, produtos ou mercadorias no trabalho principal)
- **Sheet**: dicionário pnad contínua | **Position**: 602 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável

## `VD4018` — Tipo de remuneração habitualmente recebida em todos os trabalhos para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 610 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Remuneração em dinheiro, produtos ou mercadorias em pelo menos um dos trabalhos
  - `2`: Remuneração em benefícios ou sem remuneração em todos os trabalhos
  - `(blank)`: Não aplicável

## `VD4019` — Rendimento mensal habitual de todos os trabalhos para pessoas de 14 anos ou mais de idade (apenas para pessoas que receberam em dinheiro, produtos ou mercadorias em qualquer trabalho)
- **Sheet**: dicionário pnad contínua | **Position**: 611 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável

## `VD4020` — Rendimento mensal efetivo de todos os trabalhos para pessoas de 14 anos ou mais de idade (apenas para pessoas que receberam em dinheiro, produtos ou mercadorias em qualquer trabalho)
- **Sheet**: dicionário pnad contínua | **Position**: 619 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável

## `VDI4022` — Rendimento mensal efetivo de todas as fontes (apenas para pessoas que receberam em dinheiro, produtos ou mercadorias em qualquer trabalho ou que receberam rendimentos em dinheiro de outras fontes)(Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 627 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VD4023` — Motivo pelo qual não procurou trabalho ou não gostaria de ter trabalhado ou não estava disponível para iniciar um trabalho
- **Sheet**: dicionário pnad contínua | **Position**: 635 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Tinha que cuidar dos afazeres domésticos, do(s) filho(s) ou de outro(s) dependente(s)
  - `2`: Estava estudando
  - `3`: Por incapacidade física, mental ou doença permanente
  - `4`: Por ser muito jovem ou muito idoso para trabalhar
  - `5`: Por não querer trabalhar
  - `6`: Por outro motivo
  - `(blank)`: Não aplicável

## `VD4031` — Horas habitualmente trabalhadas por semana em todos os trabalhos para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 637 | **Length**: 3
- **Matched keywords**: idade
- **Categories**:
  - `1 a 120`: 
  - `(blank)`: Não se aplica

## `VD4032` — Horas efetivamente trabalhadas na semana de referência no trabalho principal para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 640 | **Length**: 3
- **Matched keywords**: idade
- **Categories**:
  - `0 a 120`: 
  - `(blank)`: Não se aplica

## `VD4033` — Horas efetivamente trabalhadas na semana de referência no trabalho secundário para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 643 | **Length**: 3
- **Matched keywords**: idade
- **Categories**:
  - `0 a 120`: 
  - `(blank)`: Não se aplica

## `VD4034` — Horas efetivamente trabalhadas na semana de referência nos outros trabalhos para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 646 | **Length**: 3
- **Matched keywords**: idade
- **Categories**:
  - `0 a 120`: 
  - `(blank)`: Não se aplica

## `VD4035` — Horas efetivamente trabalhadas na semana de referência em todos os trabalhos para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 649 | **Length**: 3
- **Matched keywords**: idade
- **Categories**:
  - `0 a 120`: 
  - `(blank)`: Não se aplica

## `VD4036` — Faixa das horas habitualmente trabalhadas por semana no trabalho principal para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 652 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Até 14 horas
  - `2`: 15 a 39 horas
  - `3`: 40 a 44 horas
  - `4`: 45 a 48 horas
  - `5`: 49 horas ou mais
  - `(blank)`: Não aplicável

## `VD4037` — Faixa das horas efetivamente trabalhadas na semana de referência no trabalho principal para pessoas de 14 anos ou mais de idade
- **Sheet**: dicionário pnad contínua | **Position**: 653 | **Length**: 1
- **Matched keywords**: idade
- **Categories**:
  - `1`: Até 14 horas
  - `2`: 15 a 39 horas
  - `3`: 40 a 44 horas
  - `4`: 45 a 48 horas
  - `5`: 49 horas ou mais
  - `(blank)`: Não aplicável

## `VDI4046` — Rendimento recebido em todas as fontes (habitual de todos os trabalhos e efetivo de outras fontes) (apenas para pessoas que receberam em dinheiro, produtos ou mercadorias em qualquer trabalho ou que receberam rendimentos em dinheiro de outras fontes) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 654 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI4047` — Rendimento efetivo recebido de programas sociais, seguro-desemprego, seguro-defeso, bolsa de estudos, rendimento de caderneta de poupança e outras aplicações financeiras (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 662 | **Length**: 8
- **Matched keywords**: UPA, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI4048` — Rendimento efetivo recebido de outras fontes (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 670 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI4052` — Rendimento recebido em todas as fontes (habitual de todos os trabalhos e efetivo de outras fontes) (apenas para pessoas que receberam em dinheiro, produtos, mercadorias, cartão/tíquete transporte ou alimentação em qualquer trabalho ou que receberam rendimentos em dinheiro de outras fontes) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 678 | **Length**: 8
- **Matched keywords**: rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5001` — Rendimento (efetivo) domiciliar (exclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 686 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5002` — Rendimento (efetivo) domiciliar per capita (exclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 694 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5003` — Faixa de rendimento (efetivo) domiciliar per capita (exclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 702 | **Length**: 1
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `1`: Até ¼ salário mínimo
  - `2`: Mais de ¼ até ½ salário mínimo
  - `3`: Mais de ½ até 1 salário mínimo
  - `4`: Mais de 1 até 2 salários mínimos
  - `5`: Mais de 2 até 3 salários mínimos
  - `6`: Mais de 3 até 5 salários mínimos
  - `7`: Mais de 5 salários mínimos
  - `9`: Ignorado
  - `(blank)`: Não aplicável

## `VDI5004` — Rendimento (efetivo) domiciliar (inclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 703 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5005` — Rendimento (efetivo) domiciliar per capita (inclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 711 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5006` — Faixa de rendimento (efetivo) domiciliar per capita (inclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 719 | **Length**: 1
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `1`: Até ¼ salário mínimo
  - `2`: Mais de ¼ até ½ salário mínimo
  - `3`: Mais de ½ até 1 salário mínimo
  - `4`: Mais de 1 até 2 salários mínimos
  - `5`: Mais de 2 até 3 salários mínimos
  - `6`: Mais de 3 até 5 salários mínimos
  - `7`: Mais de 5 salários mínimos
  - `9`: Ignorado
  - `(blank)`: Não aplicável

## `VDI5007` — Rendimento domiciliar (habitual de todos os trabalhos e efetivo de outras fontes) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 720 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5008` — Rendimento domiciliar per capita (habitual de todos os trabalhos e efetivo de outras fontes) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 728 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5009` — Faixa de rendimento domiciliar per capita (habitual de todos os trabalhos e efetivo de outras fontes) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 736 | **Length**: 1
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `1`: Até ¼ salário mínimo
  - `2`: Mais de ¼ até ½ salário mínimo
  - `3`: Mais de ½ até 1 salário mínimo
  - `4`: Mais de 1 até 2 salários mínimos
  - `5`: Mais de 2 até 3 salários mínimos
  - `6`: Mais de 3 até 5 salários mínimos
  - `7`: Mais de 5 salários mínimos
  - `9`: Ignorado
  - `(blank)`: Não aplicável

## `VDI5010` — Rendimento domiciliar (habitual de todos os trabalhos e efetivo de outras fontes) (inclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 737 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5011` — Rendimento domiciliar per capita (habitual de todos os trabalhos e efetivo de outras fontes) (inclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 745 | **Length**: 8
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `Valor`: R$
  - `(blank)`: Não aplicável
  - `99999999`: Ignorado

## `VDI5012` — Faixa de rendimento domiciliar per capita (habitual de todos os trabalhos e efetivo de outras fontes) (inclusive rendimentos em cartão/tíquete transporte ou alimentação) (exclusive o rendimento das pessoas cuja condição na unidade domiciliar era pensionista, empregado doméstico ou parente do empregado doméstico) (Variável com imputação para moradores de domicílios que estão nas entrevistas 2, 3 ou 4)
- **Sheet**: dicionário pnad contínua | **Position**: 753 | **Length**: 1
- **Matched keywords**: idade, rendimento
- **Categories**:
  - `1`: Até ¼ salário mínimo
  - `2`: Mais de ¼ até ½ salário mínimo
  - `3`: Mais de ½ até 1 salário mínimo
  - `4`: Mais de 1 até 2 salários mínimos
  - `5`: Mais de 2 até 3 salários mínimos
  - `6`: Mais de 3 até 5 salários mínimos
  - `7`: Mais de 5 salários mínimos
  - `9`: Ignorado
  - `(blank)`: Não aplicável

## `V1028001` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 754 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028002` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 769 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028003` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 784 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028004` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 799 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028005` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 814 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028006` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 829 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028007` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 844 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028008` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 859 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028009` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 874 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028010` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 889 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028011` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 904 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028012` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 919 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028013` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 934 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028014` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 949 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028015` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 964 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028016` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 979 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028017` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 994 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028018` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1009 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028019` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1024 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028020` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1039 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028021` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1054 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028022` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1069 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028023` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1084 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028024` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1099 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028025` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1114 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028026` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1129 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028027` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1144 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028028` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1159 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028029` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1174 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028030` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1189 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028031` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1204 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028032` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1219 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028033` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1234 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028034` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1249 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028035` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1264 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028036` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1279 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028037` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1294 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028038` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1309 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028039` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1324 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028040` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1339 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028041` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1354 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028042` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1369 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028043` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1384 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028044` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1399 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028045` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1414 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028046` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1429 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028047` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1444 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028048` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1459 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028049` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1474 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028050` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1489 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028051` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1504 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028052` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1519 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028053` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1534 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028054` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1549 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028055` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1564 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028056` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1579 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028057` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1594 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028058` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1609 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028059` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1624 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028060` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1639 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028061` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1654 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028062` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1669 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028063` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1684 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028064` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1699 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028065` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1714 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028066` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1729 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028067` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1744 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028068` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1759 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028069` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1774 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028070` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1789 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028071` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1804 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028072` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1819 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028073` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1834 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028074` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1849 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028075` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1864 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028076` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1879 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028077` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1894 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028078` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1909 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028079` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1924 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028080` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1939 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028081` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1954 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028082` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1969 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028083` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1984 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028084` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 1999 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028085` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2014 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028086` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2029 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028087` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2044 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028088` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2059 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028089` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2074 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028090` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2089 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028091` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2104 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028092` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2119 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028093` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2134 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028094` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2149 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028095` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2164 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028096` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2179 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028097` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2194 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028098` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2209 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028099` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2224 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028100` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2239 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028101` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2254 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028102` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2269 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028103` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2284 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028104` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2299 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028105` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2314 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028106` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2329 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028107` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2344 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028108` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2359 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028109` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2374 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028110` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2389 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028111` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2404 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028112` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2419 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028113` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2434 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028114` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2449 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028115` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2464 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028116` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2479 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028117` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2494 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028118` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2509 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028119` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2524 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028120` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2539 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028121` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2554 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028122` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2569 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028123` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2584 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028124` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2599 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028125` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2614 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028126` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2629 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028127` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2644 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028128` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2659 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028129` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2674 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028130` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2689 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028131` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2704 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028132` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2719 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028133` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2734 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028134` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2749 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028135` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2764 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028136` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2779 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028137` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2794 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028138` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2809 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028139` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2824 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028140` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2839 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028141` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2854 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028142` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2869 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028143` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2884 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028144` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2899 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028145` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2914 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028146` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2929 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028147` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2944 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028148` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2959 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028149` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2974 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028150` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 2989 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028151` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3004 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028152` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3019 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028153` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3034 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028154` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3049 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028155` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3064 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028156` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3079 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028157` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3094 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028158` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3109 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028159` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3124 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028160` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3139 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028161` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3154 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028162` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3169 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028163` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3184 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028164` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3199 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028165` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3214 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028166` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3229 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028167` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3244 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028168` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3259 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028169` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3274 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028170` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3289 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028171` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3304 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028172` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3319 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028173` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3334 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028174` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3349 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028175` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3364 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028176` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3379 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028177` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3394 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028178` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3409 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028179` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3424 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028180` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3439 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028181` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3454 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028182` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3469 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028183` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3484 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028184` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3499 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028185` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3514 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028186` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3529 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028187` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3544 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028188` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3559 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028189` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3574 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028190` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3589 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028191` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3604 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028192` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3619 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028193` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3634 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028194` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3649 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028195` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3664 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028196` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3679 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028197` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3694 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028198` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3709 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028199` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3724 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1028200` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3739 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral com correção de não entrevista com calibração pela projeção de população

## `V1038` — Projeção da população por sexo e idade (morador selecionado)
- **Sheet**: dicionário pnad contínua | **Position**: 3763 | **Length**: 9
- **Matched keywords**: idade, sexo
- **Categories**:
  - `(blank)`: Projeção da população do trimestre por sexo e idade (referência: mês do meio)

## `V1035` — Peso do morador selecionado
- **Sheet**: dicionário pnad contínua | **Position**: 3772 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista sem calibração pela projeção de população

## `V1036` — Peso do morador selecionado
- **Sheet**: dicionário pnad contínua | **Position**: 3787 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036001` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3802 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036002` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3817 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036003` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3832 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036004` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3847 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036005` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3862 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036006` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3877 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036007` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3892 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036008` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3907 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036009` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3922 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036010` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3937 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036011` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3952 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036012` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3967 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036013` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3982 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036014` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 3997 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036015` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4012 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036016` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4027 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036017` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4042 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036018` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4057 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036019` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4072 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036020` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4087 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036021` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4102 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036022` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4117 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036023` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4132 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036024` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4147 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036025` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4162 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036026` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4177 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036027` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4192 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036028` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4207 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036029` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4222 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036030` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4237 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036031` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4252 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036032` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4267 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036033` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4282 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036034` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4297 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036035` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4312 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036036` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4327 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036037` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4342 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036038` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4357 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036039` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4372 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036040` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4387 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036041` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4402 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036042` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4417 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036043` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4432 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036044` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4447 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036045` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4462 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036046` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4477 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036047` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4492 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036048` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4507 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036049` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4522 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036050` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4537 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036051` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4552 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036052` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4567 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036053` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4582 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036054` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4597 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036055` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4612 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036056` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4627 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036057` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4642 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036058` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4657 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036059` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4672 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036060` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4687 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036061` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4702 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036062` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4717 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036063` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4732 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036064` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4747 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036065` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4762 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036066` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4777 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036067` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4792 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036068` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4807 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036069` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4822 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036070` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4837 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036071` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4852 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036072` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4867 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036073` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4882 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036074` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4897 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036075` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4912 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036076` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4927 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036077` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4942 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036078` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4957 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036079` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4972 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036080` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 4987 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036081` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5002 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036082` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5017 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036083` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5032 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036084` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5047 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036085` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5062 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036086` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5077 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036087` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5092 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036088` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5107 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036089` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5122 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036090` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5137 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036091` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5152 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036092` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5167 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036093` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5182 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036094` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5197 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036095` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5212 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036096` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5227 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036097` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5242 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036098` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5257 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036099` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5272 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036100` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5287 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036101` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5302 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036102` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5317 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036103` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5332 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036104` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5347 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036105` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5362 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036106` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5377 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036107` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5392 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036108` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5407 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036109` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5422 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036110` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5437 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036111` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5452 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036112` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5467 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036113` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5482 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036114` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5497 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036115` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5512 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036116` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5527 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036117` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5542 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036118` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5557 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036119` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5572 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036120` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5587 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036121` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5602 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036122` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5617 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036123` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5632 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036124` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5647 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036125` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5662 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036126` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5677 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036127` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5692 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036128` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5707 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036129` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5722 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036130` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5737 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036131` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5752 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036132` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5767 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036133` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5782 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036134` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5797 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036135` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5812 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036136` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5827 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036137` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5842 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036138` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5857 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036139` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5872 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036140` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5887 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036141` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5902 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036142` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5917 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036143` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5932 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036144` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5947 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036145` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5962 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036146` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5977 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036147` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 5992 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036148` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6007 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036149` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6022 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036150` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6037 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036151` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6052 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036152` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6067 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036153` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6082 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036154` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6097 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036155` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6112 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036156` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6127 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036157` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6142 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036158` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6157 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036159` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6172 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036160` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6187 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036161` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6202 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036162` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6217 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036163` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6232 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036164` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6247 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036165` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6262 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036166` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6277 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036167` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6292 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036168` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6307 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036169` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6322 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036170` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6337 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036171` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6352 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036172` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6367 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036173` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6382 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036174` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6397 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036175` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6412 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036176` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6427 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036177` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6442 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036178` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6457 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036179` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6472 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036180` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6487 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036181` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6502 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036182` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6517 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036183` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6532 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036184` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6547 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036185` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6562 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036186` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6577 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036187` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6592 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036188` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6607 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036189` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6622 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036190` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6637 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036191` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6652 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036192` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6667 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036193` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6682 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036194` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6697 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036195` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6712 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036196` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6727 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036197` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6742 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036198` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6757 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036199` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6772 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população

## `V1036200` — Peso replicado do domicílio e das pessoas
- **Sheet**: dicionário pnad contínua | **Position**: 6787 | **Length**: 15
- **Matched keywords**: peso
- **Categories**:
  - `6 dígitos e 8 casas decimais`: Peso trimestral do morador selecionado com correção de não entrevista com calibração pela projeção de população
