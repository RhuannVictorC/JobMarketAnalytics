# Job Market Analytics
### Pipeline ETL e Dashboard de Análise do Mercado de Trabalho

Projeto de Engenharia de Dados desenvolvido para coletar, transformar, armazenar e analisar informações sobre vagas de emprego no Brasil, utilizando um pipeline ETL e um dashboard interativo.

O objetivo é transformar dados de oportunidades profissionais em informações estruturadas que permitam explorar características do mercado de trabalho, como distribuição de vagas, empresas contratantes, localização, modalidades de trabalho e informações salariais.

## Objetivo do projeto

Desenvolver uma solução de dados que automatize as principais etapas de um processo ETL:

- **Extract:** coleta de vagas por meio da API da Joonow.
- **Transform:** limpeza, padronização, tratamento de valores ausentes e remoção de duplicidades utilizando Pandas.
- **Load:** armazenamento e atualização dos registros em um banco de dados MySQL.
- **Analytics:** consulta e visualização dos dados por meio de um dashboard interativo.

## Arquitetura

```text
API Joonow
    |
    v
Extração de dados
    |
    v
Arquivos JSON (Raw)
    |
    v
Transformação com Pandas
    |
    v
Arquivos CSV (Processed)
    |
    v
Banco de dados MySQL
    |
    v
Consultas SQL
    |
    v
Dashboard Streamlit + Plotly
```

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento do pipeline |
| Requests | Consumo da API |
| Pandas | Transformação e limpeza dos dados |
| MySQL | Armazenamento dos registros |
| SQLAlchemy | Integração Python com MySQL |
| PyMySQL | Driver de conexão |
| Streamlit | Desenvolvimento do dashboard |
| Plotly | Visualizações interativas |
| Git e GitHub | Versionamento do projeto |

## Funcionalidades implementadas

### Extração
- Consumo da API pública da Joonow.
- Paginação utilizando cursores.
- Controle do intervalo entre requisições.
- Armazenamento dos dados brutos em JSON.
- Suporte a consultas incrementais por período.

### Transformação
- Normalização dos dados com Pandas.
- Tratamento de valores ausentes.
- Padronização de informações textuais.
- Conversão de campos de data.
- Tratamento de informações salariais.
- Remoção de registros duplicados utilizando o identificador da vaga.
- Exportação dos dados tratados em CSV.

### Carga
- Integração com MySQL utilizando SQLAlchemy.
- Inserção de registros em lotes.
- Operação UPSERT para atualizar registros existentes e inserir novos.
- Utilização de identificadores únicos para evitar duplicidades.

### Dashboard
- Visualização da quantidade de vagas.
- Indicadores de empresas e estados.
- Identificação de vagas com informações salariais.
- Filtros para exploração dos dados.
- Gráficos interativos.
- Botões para executar o pipeline de atualização.

## Estrutura do projeto

```text
JobMarketETLDashboard/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── extraction/
│   │   └── extract_jobs.py
│   │
│   ├── transformation/
│   │   └── transform_jobs.py
│   │
│   └── database/
│       ├── connection.py
│       └── load_jobs.py
│
├── dashboard/
│   ├── app.py
│   └── database.py
│
├── sql/
├── tests/
├── config/
├── logs/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/JobMarketETLDashboard.git
```

```bash
cd JobMarketETLDashboard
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

Na raiz do projeto:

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
- [ ] Adicionar novas fontes de oportunidades profissionais.
- [ ] Containerizar a aplicação utilizando Docker.
- [ ] Melhorar a documentação e disponibilizar uma demonstração online.

## Autor

Projeto desenvolvido como parte de um portfólio de estudos em Engenharia de Dados, com foco em Python, SQL, processos ETL, modelagem de dados e visualização de informações.