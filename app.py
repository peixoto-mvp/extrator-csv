import streamlit as st
import pandas as pd
import io

st.set_page_config(
    page_title="Extrator de Dados Excel",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Extrator de Dados Excel")
st.markdown("Faça o upload de uma planilha Excel para extrair e baixar os dados como CSV.")

# ── Upload ────────────────────────────────────────────────────────────────────
arquivo = st.file_uploader(
    "Coloque seu documento aqui",
    type=["xlsx", "xls"],
    help="Formatos aceitos: .xlsx e .xls",
)

if arquivo is None:
    st.info("Aguardando upload de arquivo Excel (.xlsx ou .xls).")
    st.stop()

# ── Leitura do arquivo ────────────────────────────────────────────────────────
try:
    excel = pd.ExcelFile(arquivo)
    abas = excel.sheet_names

    if len(abas) > 1:
        aba_selecionada = st.selectbox("Selecione a aba da planilha:", abas)
    else:
        aba_selecionada = abas[0]

    df = excel.parse(aba_selecionada)

except Exception as e:
    st.error(
        f"Não foi possível ler o arquivo. Verifique se ele é uma planilha Excel válida (.xlsx ou .xls).\n\nDetalhe: {e}"
    )
    st.stop()

# ── Resumo do arquivo ─────────────────────────────────────────────────────────
st.subheader("📋 Resumo do arquivo")
col1, col2, col3 = st.columns(3)
col1.metric("Arquivo", arquivo.name)
col2.metric("Linhas", df.shape[0])
col3.metric("Colunas", df.shape[1])

st.markdown("**Primeiras 5 linhas:**")
st.dataframe(df.head(5), use_container_width=True)

# ── Seleção de colunas ────────────────────────────────────────────────────────
st.subheader("🔧 Configurar extração")
colunas_disponiveis = df.columns.tolist()
colunas_selecionadas = st.multiselect(
    "Selecione as colunas para extrair:",
    options=colunas_disponiveis,
    default=colunas_disponiveis,
)

if not colunas_selecionadas:
    st.warning("Selecione ao menos uma coluna para continuar.")
    st.stop()

df_trabalho = df[colunas_selecionadas].copy()

# ── Filtros opcionais ─────────────────────────────────────────────────────────
with st.expander("🔍 Aplicar filtro (opcional)"):
    coluna_filtro = st.selectbox("Coluna para filtrar:", ["(nenhum)"] + colunas_selecionadas)

    if coluna_filtro != "(nenhum)":
        # Detecta se a coluna é numérica
        eh_numerica = pd.api.types.is_numeric_dtype(df_trabalho[coluna_filtro])

        if eh_numerica:
            tipo_filtro = st.selectbox(
                "Tipo de filtro:", ["Maior que (>)", "Menor que (<)", "Igual a (=)"]
            )
            valor_filtro = st.number_input("Valor:", value=0.0)

            if tipo_filtro == "Maior que (>)":
                df_trabalho = df_trabalho[df_trabalho[coluna_filtro] > valor_filtro]
            elif tipo_filtro == "Menor que (<)":
                df_trabalho = df_trabalho[df_trabalho[coluna_filtro] < valor_filtro]
            else:
                df_trabalho = df_trabalho[df_trabalho[coluna_filtro] == valor_filtro]
        else:
            valor_filtro = st.text_input("Texto que a coluna deve conter:")
            if valor_filtro:
                df_trabalho = df_trabalho[
                    df_trabalho[coluna_filtro]
                    .astype(str)
                    .str.contains(valor_filtro, case=False, na=False)
                ]

# ── Prévia do resultado ───────────────────────────────────────────────────────
st.subheader("👁️ Prévia do resultado")
st.caption(f"{len(df_trabalho)} linhas encontradas · exibindo até 20")
st.dataframe(df_trabalho.head(20), use_container_width=True)

# ── Download CSV ──────────────────────────────────────────────────────────────
st.subheader("💾 Baixar resultado")

# UTF-8 com BOM para o Excel abrir corretamente com acentos
csv_bytes = df_trabalho.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")

nome_base = arquivo.name.rsplit(".", 1)[0]
nome_saida = f"extracao_{nome_base}.csv"

st.download_button(
    label="⬇️ Baixar CSV",
    data=csv_bytes,
    file_name=nome_saida,
    mime="text/csv",
)
