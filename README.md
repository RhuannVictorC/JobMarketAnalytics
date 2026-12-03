# Job Market Analytics
### Análise de Dados do Mercado de Trabalho Brasileiro com Python, SQL e Streamlit

Projeto de **Análise de Dados (Data Analytics)** do mercado de trabalho brasileiro, utilizando Python, Pandas, SQL, MySQL e Streamlit.

A solução coleta, transforma e analisa dados de oportunidades profissionais, explorando indicadores relacionados à demanda por profissionais, empresas contratantes, localização geográfica, modalidades de trabalho e informações salariais.

O objetivo é transformar dados brutos de vagas de emprego em informações estruturadas que permitam compreender características e tendências do mercado de trabalho.

## Objetivos do projeto

- Explorar a distribuição de oportunidades profissionais no mercado brasileiro.
- Identificar empresas com maior volume de vagas publicadas.
- Analisar a distribuição geográfica das oportunidades.
- Investigar modalidades de trabalho e níveis de senioridade.
- Explorar informações salariais disponíveis.
- Desenvolver indicadores e visualizações para facilitar a interpretação dos dados.
- Construir um processo ETL para automatizar a coleta e preparação dos dados utilizados nas análises.

## Arquitetura da solução

O projeto utiliza um pipeline ETL para preparar os dados que alimentam as análises e visualizações.

```text
API Joonow
    |
    v
Extração de dados (Python + Requests)
    |
    v
Arquivos JSON (Raw)
    |
    v
Transformação e limpeza (Pandas)
    |
    v
Arquivos CSV (Processed)
    |
    v
Banco de dados MySQL
    |
    v
Consultas e análises SQL
    |
    v
Dashboard interativo (Streamlit + Plotly)
```

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da solução e análises |
| Requests | Consumo da API de vagas |
| Pandas | Limpeza, transformação e exploração dos dados |
| SQL | Consultas e análises dos dados |
| MySQL | Armazenamento dos registros |
| SQLAlchemy | Integração entre Python e MySQL |
| PyMySQL | Driver de conexão com MySQL |
| Streamlit | Desenvolvimento do dashboard |
| Plotly | Visualizações interativas |
| Git e GitHub | Versionamento e documentação |

## Análises e funcionalidades

### Análise exploratória de dados

- Distribuição de vagas por localização.
- Identificação de empresas com maior número de oportunidades.
- Análise das modalidades de trabalho.
- Exploração dos níveis de senioridade.
- Análise da disponibilidade de informações salariais.
- Identificação de padrões e características das oportunidades profissionais.

### Extração de dados

- Consumo da API pública da Joonow.
- Paginação utilizando cursores.
- Controle do intervalo entre requisições.
- Armazenamento dos dados brutos em JSON.
- Suporte a consultas por período.

### Transformação de dados

- Normalização dos dados utilizando Pandas.
- Tratamento de valores ausentes.
- Padronização de informações textuais.
- Conversão e tratamento de campos de data.
- Tratamento de informações salariais.
- Remoção de registros duplicados utilizando o identificador da vaga.
- Exportação dos dados tratados em CSV.

### Armazenamento e integração

- Integração com MySQL utilizando SQLAlchemy.
- Inserção de registros em lotes.
- Operação UPSERT para atualizar registros existentes e inserir novos.
- Utilização de identificadores únicos para evitar duplicidades.

### Dashboard interativo

- Indicadores da quantidade de vagas disponíveis.
- Quantidade de empresas e estados representados.
- Identificação de vagas com informações salariais.
- Filtros para exploração dos dados.
- Gráficos interativos com Plotly.
- Execução do pipeline de atualização diretamente pelo dashboard.

## Estrutura do projeto

```text
JobMarketETLDashboard/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── __init__.py
│   │
│   ├── extraction/
│   │   ├── __init__.py
│   │   └── extract_jobs.py
│   │
│   ├── transformation/
│   │   ├── __init__.py
│   │   └── transform_jobs.py
│   │
│   └── database/
│       ├── __init__.py
│       ├── connection.py
│       └── load_jobs.py
│
├── dashboard/
│   ├── app.py
│   └── database.py
│
├── sql/
│   ├── company_analysis.sql
│   ├── exploratory_analysis.sql
│   ├── location_analysis.sql
│   └── salary_analysis.sql
│
├── tests/
│   └── test_api_periods.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/RhuannVictorC/JobMarketAnalytics.git
```

```bash
cd JobMarketAnalytics
```

### 2. Criar um ambiente virtual

```bash
python -m venv venv
```

Ativar no Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o banco de dados

Crie o banco de dados MySQL:

```sql
CREATE DATABASE job_market_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Configure as variáveis de conexão no arquivo `.env`, conforme os parâmetros utilizados em `src/database/connection.py`.

**Importante:** o arquivo `.env` contém credenciais e não deve ser publicado no GitHub.

### 5. Executar o dashboard

Na raiz do projeto, execute:

```bash
python -m streamlit run dashboard/app.py
```

O Streamlit disponibilizará o dashboard no navegador.

## Fonte dos dados

Os dados utilizados neste projeto são obtidos por meio da API da [Joonow](https://www.joonow.com/).

As informações das vagas são utilizadas para fins de estudo e análise do mercado de trabalho.

**Atribuição:** Vagas via Joonow.

Os links originais das oportunidades são disponibilizados pela fonte de dados.

## Próximas melhorias

- [ ] Implementar sincronização completa com validação de cobertura.
- [ ] Automatizar a atualização periódica dos dados.
- [ ] Aprimorar o sistema de logging e tratamento de erros.
- [ ] Desenvolver testes automatizados para as etapas do ETL.
- [ ] Implementar monitoramento da qualidade dos dados.
- [ ] Expandir as análises exploratórias e indicadores de mercado.
- [ ] Adicionar novas fontes de oportunidades profissionais.
- [ ] Containerizar a aplicação utilizando Docker.
-
