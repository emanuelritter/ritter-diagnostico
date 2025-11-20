import streamlit as st
import time

st.set_page_config(page_title="Ritter Digital | Diagnóstico", page_icon="📊", layout="centered")

# Estilo Visual
st.markdown("""
    <style>
    .main {background-color: #f9f9f9;}
    h1 {color: #0E1117; font-family: 'Helvetica', sans-serif;}
    .stButton>button {background-color: #000000; color: white; border-radius: 5px; width: 100%;}
    </style>
    """, unsafe_allow_html=True)

# Cabeçalho
st.title("RITTER DIGITAL")
st.caption("ESTRATÉGIA & INFRAESTRUTURA | DIAGNÓSTICO EMPRESARIAL")
st.markdown("---")

st.write("**Diagnóstico de Maturidade Digital v1.0**")
st.info("Responda às perguntas abaixo para gerar seu Índice de Eficiência.")

pontuacao = 0

with st.form("diagnostico_form"):
    
    st.subheader("1. Visibilidade")
    p1 = st.radio("O que aparece no Google ao buscar seu serviço?", 
        ["Nada/Desatualizado", "Apenas Redes Sociais", "Google Maps sem site", "Site Oficial Completo"])
    
    st.subheader("2. Credibilidade")
    p2 = st.radio("O que você envia para um cliente novo?", 
        ["Texto no WhatsApp", "Link do Instagram", "PDF Anexo", "Link do Site Oficial"])
    
    st.subheader("3. Conversão")
    p3 = st.radio("Como o cliente pede orçamento?", 
        ["Salva numero e chama", "Direct", "Linktree na bio", "Botão WhatsApp no Site"])
    
    st.subheader("4. Segurança")
    p4 = st.radio("Se o Instagram cair hoje?", 
        ["Vendas param", "Vendas caem muito", "Vendas continuam (tenho site/lista)"])

    st.subheader("5. Profissionalismo")
    p5 = st.radio("Seu e-mail comercial:", 
        ["Não uso", "Pessoal (@gmail)", "Corporativo (@suaempresa)"])

    submitted = st.form_submit_button("GERAR RELATÓRIO")

if submitted:
    with st.spinner('Processando análise Ritter AI...'):
        time.sleep(1.5)
    
    # Calculo simples para teste
    if p1 == "Site Oficial Completo": pontuacao += 10
    if p2 == "Link do Site Oficial": pontuacao += 10
    if p3 == "Botão WhatsApp no Site": pontuacao += 10
    if p4 == "Vendas continuam (tenho site/lista)": pontuacao += 10
    if p5 == "Corporativo (@suaempresa)": pontuacao += 10
    
    # Ajuste de pontuação intermediária
    if pontuacao < 10: pontuacao += 5 # Apenas para não zerar no teste

    st.markdown("---")
    st.metric(label="Índice de Maturidade", value=f"{pontuacao}/50")
    
    if pontuacao < 30:
        st.error("DIAGNÓSTICO: RISCO ALTO. Sua empresa está invisível ou dependente.")
    else:
        st.success("DIAGNÓSTICO: ALTA PERFORMANCE. Foco em escala.")