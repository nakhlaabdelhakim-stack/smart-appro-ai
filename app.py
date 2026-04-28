import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(
    page_title="Smart Approvisionnement AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown('<h1 style="text-align: center; color: #1f77b4;">🧠 Smart Approvisionnement AI</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666;">Système intelligent d\'aide à la décision pour la gestion des stocks</p>', unsafe_allow_html=True)
st.markdown("---")

with st.sidebar:
    st.header("⚙️ Paramètres")
    st.selectbox("Catégorie", ["Tous", "Électronique", "Alimentaire", "Textile"])
    st.date_input("Période", value=(datetime.now() - timedelta(days=30), datetime.now()))
    st.markdown("---")
    st.success("✅ Application en ligne")
    st.info("👨‍🎓 PFE - Génie Informatique")

col1, col2, col3, col4 = st.columns(4)
col1.metric("📦 Produits", "1,234", "12% ↑")
col2.metric("⚠️ Stock Critique", "56", "-8% ↓", delta_color="inverse")
col3.metric("🚚 Commandes", "89", "23% ↑")
col4.metric("💰 Valeur Stock", "2.4M MAD", "5% ↑")

st.markdown("---")

col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("📈 Évolution Ventes vs Stock")
    df = pd.DataFrame({
        'Mois': ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Juin'],
        'Ventes': [120, 135, 98, 145, 160, 175],
        'Stock': [300, 280, 320, 290, 310, 295]
    })
    fig = px.line(df, x='Mois', y=['Ventes', 'Stock'], markers=True)
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("🎯 Alertes")
    alertes = pd.DataFrame({
        'Produit': ['Laptop HP', 'Souris', 'Clavier Dell'],
        'Stock': [5, 8, 3],
        'Statut': ['🔴 Critique', '🟡 Faible', '🔴 Critique']
    })
    st.dataframe(alertes, use_container_width=True, hide_index=True)

st.markdown("---")
st.caption("👨‍🎓 **PFE** - Développé par Abdelhakim Dazzaz | 2024-2025")
