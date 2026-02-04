import streamlit as st
from _0_conceitos_basicos import show_conceitos_basicos
from _1_funcoes import show_introducao
from _3_definicao_limites import show_definicao_limites
from _2_limites_intuicao import show_limites_intuicao
from _4_propriedades_limites import show_propriedades_limites
from _5_limite_lateral import show_limite_lateral

from calculo_I import ementa


def navbar():

    pages = {
        "Cálculo I":    [
            st.Page(ementa,
                    title="Ementa do Curso de Matemática Aplicada e Cálculo Diferencial e Integral I", icon="📚"),
        ],

        "Conceitos Básicos": [
            st.Page(show_conceitos_basicos,
                    title="Conceitos Básicos de Programação", icon="💻"),
        ],

        "Aulas": [
            st.Page(show_introducao,
                    title="Funções", icon="📈"),
            st.Page(show_limites_intuicao,
                    title="Limites e Intuição", icon="📐"),
            st.Page(show_definicao_limites,
                    title="Definição de Limites", icon="📏"),
            st.Page(show_propriedades_limites,
                    title="Propriedades dos Limites", icon="⚡"),
            st.Page(show_limite_lateral,
                    title="Limites Laterais", icon="↔️"),
        ]
    }

    nav = st.navigation(pages, position="sidebar")

    with st.sidebar:
        st.markdown("### 👨‍💻 Desenvolvimento e autoria")
        st.info("""
        **Prof. Dr. Andrey Gaspar Sorrilha Rodrigues**
        
        📧 andreygaspar.agsr@gmail.com
        """)
        st.caption("Matemática Aplicada e Cálculo Diferencial e Integral I - 2026")

    return nav.run()
