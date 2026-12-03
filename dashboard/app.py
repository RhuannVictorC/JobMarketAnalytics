
import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_jobs

from src.extraction.extract_jobs import extract_jobs
from src.transformation.transform_jobs import transform_jobs
from src.database.load_jobs import load_jobs as load_jobs_to_database


st.set_page_config(
    page_title="Job Market Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Job Market Dashboard")
st.caption("Análise de vagas de emprego no mercado brasileiro")


# Exibir mensagem de sucesso após a atualização
if st.session_state.get("etl_success"):
    st.success(st.session_state["etl_success"])
    del st.session_state["etl_success"]


# Carregamento dos dados do MySQL com cache
@st.cache_data(ttl=300)
def load_dashboard_data():
    return get_jobs()



# Botões para atualização dos dados
col1, col2 = st.columns(2)

with col1:
    update_recent = st.button(
        "🔄 Atualizar vagas recentes",
        use_container_width=True
    )

with col2:
    full_sync = st.button(
        "📦 Sincronização completa",
        use_container_width=True
    )


if update_recent or full_sync:
    try:
        with st.spinner("Executando pipeline ETL... Aguarde."):

            # 1. Extração
            if update_recent:
                raw_file = extract_jobs(days=2)
            else:
                raw_file = extract_jobs()

            # 2. Transformação
            processed_file = transform_jobs(raw_file)

            # 3. Carga no MySQL
            total_loaded = load_jobs_to_database(processed_file)

        load_dashboard_data.clear()

        st.session_state["etl_success"] = (
            f"Pipeline concluído! {total_loaded} vagas "
            "processadas e carregadas no banco de dados."
        )

        st.rerun()

    except Exception as error:
        st.error(
            f"Erro durante a execução do pipeline ETL: {error}"
        )


if "etl_success" in st.session_state:
    st.success(st.session_state["etl_success"])
    del st.session_state["etl_success"]



# Carregar os dados do banco
try:
    df = load_dashboard_data()
except Exception as error:
    st.error(f"Erro ao carregar os dados: {error}")
    st.stop()

if df.empty:
    st.warning("Nenhuma vaga encontrada no banco de dados.")
    st.stop()


# Indicadores gerais
total_jobs = len(df)
total_companies = df["company_name"].nunique()
total_states = df["location_region"].nunique()
jobs_with_salary = df["salary_min"].notna().sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total de vagas", total_jobs)
col2.metric("Empresas", total_companies)
col3.metric("Estados", total_states)
col4.metric("Vagas com salário", jobs_with_salary)

st.divider()


# Filtros
st.subheader("Filtros")

filter_col1, filter_col2, filter_col3 = st.columns(3)

with filter_col1:
    selected_states = st.multiselect(
        "Estado",
        options=sorted(df["location_region"].dropna().unique()),
        default=sorted(df["location_region"].dropna().unique())
    )

with filter_col2:
    selected_cities = st.multiselect(
        "Cidade",
        options=sorted(df["location_city"].dropna().unique()),
        default=sorted(df["location_city"].dropna().unique())
    )

with filter_col3:
    selected_companies = st.multiselect(
        "Empresa",
        options=sorted(df["company_name"].dropna().unique()),
        default=sorted(df["company_name"].dropna().unique())
    )


filter_col4, filter_col5, filter_col6 = st.columns(3)

with filter_col4:
    selected_seniority = st.multiselect(
        "Senioridade",
        options=sorted(df["seniority"].dropna().unique()),
        default=sorted(df["seniority"].dropna().unique())
    )

with filter_col5:
    selected_work_model = st.multiselect(
        "Modelo de trabalho",
        options=sorted(df["work_model"].dropna().unique()),
        default=sorted(df["work_model"].dropna().unique())
    )

with filter_col6:
    selected_employment = st.multiselect(
        "Tipo de contratação",
        options=sorted(df["employment_type"].dropna().unique()),
        default=sorted(df["employment_type"].dropna().unique())
    )


# Aplicação dos filtros
filtered_df = df[
    df["location_region"].isin(selected_states)
    & df["location_city"].isin(selected_cities)
    & df["company_name"].isin(selected_companies)
    & df["seniority"].isin(selected_seniority)
    & df["work_model"].isin(selected_work_model)
    & df["employment_type"].isin(selected_employment)
]


st.divider()

st.subheader("Resultados filtrados")
st.metric("Vagas encontradas", len(filtered_df))


# Gráficos
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Vagas por estado")

    state_data = (
        filtered_df.groupby("location_region")
        .size()
        .reset_index(name="total_jobs")
        .sort_values("total_jobs", ascending=False)
    )

    if not state_data.empty:
        fig_state = px.bar(
            state_data,
            x="location_region",
            y="total_jobs",
            labels={
                "location_region": "Estado",
                "total_jobs": "Quantidade de vagas"
            },
            title="Distribuição por estado"
        )

        st.plotly_chart(fig_state, use_container_width=True)
    else:
        st.info("Nenhuma vaga encontrada para os filtros selecionados.")


with chart_col2:
    st.subheader("Vagas por senioridade")

    seniority_data = (
        filtered_df.groupby("seniority")
        .size()
        .reset_index(name="total_jobs")
    )

    if not seniority_data.empty:
        fig_seniority = px.pie(
            seniority_data,
            names="seniority",
            values="total_jobs",
            title="Distribuição por senioridade"
        )

        st.plotly_chart(fig_seniority, use_container_width=True)
    else:
        st.info("Nenhuma vaga encontrada para os filtros selecionados.")


# Análise salarial
st.divider()
st.subheader("Distribuição salarial")

salary_df = filtered_df.dropna(
    subset=["salary_min"]
).copy()

# Considerar somente salários em reais com periodicidade mensal
salary_chart_df = salary_df[
    (salary_df["salary_currency"] == "BRL")
    & (salary_df["salary_period"] == "Month")
].copy()

if not salary_chart_df.empty:

    salary_chart_df["job_label"] = (
        salary_chart_df["title"]
        + " - "
        + salary_chart_df["company_name"]
    )

    fig_salary = px.bar(
        salary_chart_df,
        x="job_label",
        y="salary_min",
        hover_data={
            "salary_max": ":.2f",
            "salary_currency": True,
            "salary_period": True
        },
        labels={
            "job_label": "Vaga",
            "salary_min": "Salário mínimo",
            "salary_max": "Salário máximo",
            "salary_currency": "Moeda",
            "salary_period": "Periodicidade"
        },
        title="Salário mínimo mensal informado por vaga"
    )

    fig_salary.update_layout(
        yaxis_tickprefix="R$ ",
        yaxis_tickformat=",.2f"
    )

    st.plotly_chart(
        fig_salary,
        use_container_width=True
    )

elif not salary_df.empty:
    st.info(
        "Existem salários informados, mas nenhum corresponde "
        "a valores em BRL com periodicidade mensal."
    )

else:
    st.info(
        "Não existem vagas com salário informado "
        "para os filtros selecionados."
    )


# Tabela de vagas
st.divider()
st.subheader("Vagas disponíveis")

display_df = filtered_df[
    [
        "title",
        "company_name",
        "location_city",
        "location_region",
        "seniority",
        "work_model",
        "employment_type",
        "salary_min",
        "salary_max",
        "salary_currency",
        "apply_url"
    ]
].copy()


# Formatação dos salários
def format_salary(row):
    minimum = row["salary_min"]
    maximum = row["salary_max"]
    currency = row["salary_currency"]

    if pd.isna(minimum):
        return "Não informado"

    def format_value(value):
        return (
            f"{value:,.2f}"
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )

    prefix = "R$ " if currency == "BRL" else f"{currency} "

    if pd.isna(maximum) or minimum == maximum:
        return prefix + format_value(minimum)

    return (
        prefix
        + format_value(minimum)
        + " – "
        + format_value(maximum)
    )


display_df["salary"] = display_df.apply(format_salary, axis=1)

display_df = display_df[
    [
        "title",
        "company_name",
        "location_city",
        "location_region",
        "seniority",
        "work_model",
        "employment_type",
        "salary",
        "apply_url"
    ]
]

display_df = display_df.rename(columns={
    "title": "Vaga",
    "company_name": "Empresa",
    "location_city": "Cidade",
    "location_region": "Estado",
    "seniority": "Senioridade",
    "work_model": "Modelo de trabalho",
    "employment_type": "Tipo de contratação",
    "salary": "Salário",
    "apply_url": "Candidatura"
})

st.dataframe(
    display_df,
    column_config={
        "Candidatura": st.column_config.LinkColumn(
            "Candidatura",
            display_text="Acessar vaga"
        )
    },
    use_container_width=True,
    hide_index=True
)


# Fonte dos dados
st.caption(
    "Fonte dos dados: "
    "[Vagas via Joonow](https://www.joonow.com/pt-br/vagas)"
)
