import streamlit as st
from textwrap import dedent

def show_introducao():
    """Página introdutória e bem leve sobre funções (matemáticas)."""

    st.title("📈 Introdução a Funções")
    st.write("Uma visão rápida, visual e intuitiva sobre o que é função.")

    tab1, tab2, tab3 = st.tabs(["Ideia", "Exemplos", "Explorar"])

    # --- Ideia básica -----------------------------------------------------
    with tab1:
        st.header("🧠 Ideia em poucas palavras")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(
                """
				Pense em **função** como:

				- Uma **máquina** 🛠️
				- Você coloca um **x** (entrada)
				- A máquina devolve um **y** (saída)
				- **Cada x** tem **no máximo um y** associado
				"""
            )

        with col2:
            st.info(
                """📌 Exemplo verbal:
                
- x = número de horas estudadas
- y = nota na prova

A função liga **horas estudadas** ➜ **nota**.
				"""
            )

        st.divider()

        st.subheader("Notação")
        st.latex(r"y = f(x)")
        st.markdown("""
		- **x**: variável de entrada (independente)
		- **y**: variável de saída (dependente)
		- **f**: regra que transforma x em y
		""")

    # --- Exemplos numéricos simples --------------------------------------
    with tab2:
        st.header("🔢 Exemplos rápidos")

        st.markdown("### 1. Função linear simples")
        st.latex(r"f(x) = 2x + 1")

        st.markdown("""
		Para alguns valores de x:
		""")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.latex(r"x = 0 \Rightarrow f(0) = 1")
        with col2:
            st.latex(r"x = 1 \Rightarrow f(1) = 3")
        with col3:
            st.latex(r"x = 2 \Rightarrow f(2) = 5")

        with st.expander("💻 Ver em Python"):
            st.code(
                dedent(
                    """
					def f(x):
						return 2*x + 1

					for x in [0, 1, 2]:
						print(x, f(x))
					# Saída: (0, 1), (1, 3), (2, 5)
					"""
                ).strip(),
                language="python",
            )

        st.divider()

        st.markdown("### 2. Função quadrática")
        st.latex(r"g(x) = x^2")
        st.markdown("""
		- x = -2 → g(x) = 4
		- x = -1 → g(x) = 1
		- x = 0 → g(x) = 0
		- x = 1 → g(x) = 1
		- x = 2 → g(x) = 4
		""")

        st.info("💡 Note que g(x) = x² nunca dá valores negativos.")

    # --- Exploração interativa bem simples -------------------------------
    with tab3:
        st.header("🎮 Explore uma função linear")

        st.markdown("""
		Ajuste os valores abaixo e veja como a função muda.
        
		Estamos usando a forma geral:
		""")
        st.latex(r"f(x) = ax + b")

        col_a, col_b = st.columns(2)
        with col_a:
            a = st.slider("Coeficiente a (inclinação)", -5, 5, 2)
        with col_b:
            b = st.slider("Coeficiente b (termo constante)", -5, 5, 1)

        st.markdown("### Alguns valores de f(x)")

        xs = [-2, -1, 0, 1, 2]
        dados = {"x": [], "f(x)": []}
        for x in xs:
            y = a * x + b
            dados["x"].append(x)
            dados["f(x)"].append(y)

        st.table(dados)

        st.caption(
            "Observe como mudar **a** altera a inclinação e mudar **b** move a reta para cima/baixo."
        )
