# Análise Exploratória: Microdados da Educação Básica (Censo Escolar 2024)

## 📌 Visão Geral
Este projeto realiza uma Análise Exploratória de Dados (EDA) fundamentada nos microdados públicos do Censo Escolar da Educação Básica (INEP). O objetivo é extrair insights acionáveis sobre infraestrutura escolar, distribuição demográfica e a qualidade do ambiente de aprendizado (medida pela relação aluno e professor).

Os dados originais consistem em um amplo conjunto de registros (+215 mil escolas e variáveis de infraestrutura). Para analisar esse alto volume de dados, foi implementado um pipeline de leitura com eficiência de memória e processamento utilizando a biblioteca `pandas`.

---

## 🛠️ Tecnologias Utilizadas
- **Python 3**: Linguagem e motor da análise.
- **Pandas & NumPy**: Otimização de leitura, ETL, limpeza e engenharia de variáveis (Feature Engineering).
- **Matplotlib & Seaborn**: Geração e customização avançada de visualizações.

---

## 🔍 Metodologia Aplicada
1. **Coleta e Preparação (Data Wrangling)**: 
   - Leitura seletiva de colunas críticas (`usecols`) do CSV para otimizar alocação de memória RAM.
   - Tratamento de valores inválidos ou faltantes e preenchimento de nulos numéricos (Imputation).
   - Conversão de variáveis categóricas originalmente codificadas numericamente (ex: `TP_LOCALIZACAO` 1 e 2 para "Urbana/Rural").
2. **Engenharia de Variáveis (Feature Engineering)**:
   - Criação de uma métrica sintética **Relação Aluno/Professor** derivada do cruzamento entre as matrículas vinculadas à escola (`QT_MAT_BAS`) e o número de docentes alocados (`QT_DOC_BAS`).
3. **Análise Visual**:
   - Criação de gráficos limpos e direto-ao-ponto simulando apresentações executivas.

---

## 📊 Principais Insights e Visualizações

### 1. Desigualdade na Distribuição de Escolas (Urbano x Rural)
Pelo gráfico gerado, a região **Nordeste** concentra a maior quantidade absoluta de instituições e apresenta uma fortíssima representação de escolas rurais comparada às outras regiões. No Sul e Sudeste, a escolarização é predominantemente urbana, o que facilita o acesso a recursos e a mobilidade urbana escolar.

![Escolas por Região](./graficos/escolas_por_regiao.png)

### 2. Acesso à Internet: O Abismo Digital
A conectividade é primordial na adoção de tecnologias e metodologias ativas:
- As escolas **Urbanas** desfrutam de taxas quase completas de cobertura de acesso à internet.
- A **Zona Rural** apresenta um fosso tecnológico imenso. Uma proporção gigantesca dessas escolas atua "offline", o que escancara sérias barreiras de implantação de plataformas educacionais remotas ou adoção de lousas digitais e computadores conectados.

![Acesso à Internet](./graficos/internet_por_localizacao.png)

### 3. Carga e Qualidade: Relação Aluno/Professor
A superlotação das salas de aula impacta no acompanhamento individual do discente. 
- O Boxplot gerado aponta a presença de dispersão e diversos *outliers* na base (escolas operando com mais alunos por professor que a normalidade estatística tolerada). Regionalmente, as medianas são relativamente consistentes, indicando que o problema das "salas cheias" atinge polos em todas as regiões, mas não se apresenta como um padrão geral irrestrito e sim de gestões locais específicas.

![Aluno por Professor](./graficos/aluno_professor_regiao.png)

---

## 💡 Conclusão Analítica e Próximos Passos
Esta análise de Microdados dimensiona, por meio de evidências, a assimetria tecnológica (Urbano vs Rural) que pauta a gestão educacional pública básica no Brasil. Além de mostrar o comportamento da massa de docentes.

**Como recomendação de negócio (gestão pública):**
Qualquer projeto nacional que objetive implementar o ensino híbrido esbarrará necessariamente no *Gargalo de Infraestrutura Rural* ilustrado pelo Gráfico 2. 

**Próximos passos desta EDA:**
- Sugere-se cruzar esta base com o Censo da Educação Superior ou as avaliações do sistema SAEB / IDEB para criar um modelo de predição (regressão) que responda: *O quão determinante é a internet rural e a taxa aluno/professor para a nota média de português e matemática da escola?*
