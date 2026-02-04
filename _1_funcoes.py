import streamlit as st
from textwrap import dedent


def show_introducao():
    """Página introdutória e bem leve sobre funções (matemáticas)."""

    st.title("📈 Introdução a Funções")
    st.write("Uma visão rápida, visual e intuitiva sobre o que é função.")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Ideia",
        "Exemplos",
        "Explorar",
        "Domínio, imagem e gráficos",
        "Tipos de funções",
    ])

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

    # --- Domínio, imagem e gráficos -------------------------------------
    with tab4:
        st.header("📊 Domínio e imagem")

        st.markdown(
            """
            - **Domínio**: conjunto de valores de $x$ para os quais a função está **definida**.
            - **Imagem**: conjunto de valores de $y$ que a função **pode assumir**.

            Exemplos:
            - $f(x) = 2x + 1$  → domínio: $\mathbb{R}$ (todos os reais); imagem: $\mathbb{R}$.
            - $g(x) = \dfrac{1}{x}$ → domínio: $\mathbb{R} \\ \{0\}$ (não pode dividir por zero).
            - $h(x) = x^2$ → domínio: $\mathbb{R}$; imagem: $[0, +\infty)$ (nunca fica negativa).
            """
        )

        st.divider()

        st.header("📈 Gráficos de funções")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown(
                """
                - Cada par $(x, y)$ que satisfaz $y = f(x)$ vira um **ponto** no plano.
                - Todos esses pontos juntos formam o **gráfico da função**.
                - No gráfico:
                  - O domínio aparece no **eixo x**.
                  - A imagem aparece no **eixo y**.
                """
            )

        with col2:
            st.info(
                """💡 Passo a passo simples:

1. Escolha alguns valores de $x$ (do domínio).
2. Calcule os valores de $f(x)$ (imagem).
3. Marque os pontos $(x, f(x))$.
4. Una a nuvem de pontos para ver o comportamento da função.
                """
            )

        st.subheader("🔍 Exemplo visual: $f(x) = x^2$")
        xs = [x for x in range(-4, 5)]  # mais pontos para o gráfico

        # Forma 1: list comprehension
        ys_comp = [x**2 for x in xs]

        # Forma 2: laço for tradicional
        ys_for = []
        for x in xs:
            ys_for.append(x**2)

        # Usamos uma das formas (equivalentes) para o gráfico
        st.line_chart({"x": xs, "f(x)": ys_comp}, x="x", y="f(x)")

        with st.expander("💻 Código Python:"):
            st.code(
                dedent(
                    """
                    import matplotlib.pyplot as plt

                    xs = [-2, -1, 0, 1, 2]

                    # Forma 1: list comprehension
                    ys = [x**2 for x in xs]

                    # Forma 2: laço for tradicional
                    ys_for = []
                    for x in xs:
                        ys_for.append(x**2)

                    plt.plot(xs, ys, marker="o")
                    plt.xlabel("x")
                    plt.ylabel("f(x)")
                    plt.title("Gráfico de f(x) = x^2")
                    plt.grid(True)
                    plt.show()
                    """
                ).strip(),
                language="python",
            )

    # --- Tipos de funções -----------------------------------------------
    with tab5:
        st.header("🧮 Funções polinomiais")
        st.markdown(
            """
            - Forma geral:
              $$f(x) = a_n x^n + \dots + a_1 x + a_0$$
            - Exemplos:
              - Linear: $f(x) = 2x + 1$.
              - Quadrática: $g(x) = x^2 - 4x + 3$.
            - Domínio típico: $\mathbb{R}$ (qualquer real funciona).
            """
        )

        xs_poly = [x for x in range(-4, 5)]
        ys_poly = [x**2 - 4 * x + 3 for x in xs_poly]
        st.line_chart({"x": xs_poly, "g(x)": ys_poly}, x="x", y="g(x)")
        st.caption("Exemplo visual de polinômio: $g(x) = x^2 - 4x + 3$.")

        st.divider()

        st.header("➗ Funções racionais")
        st.markdown(
            """
            - São **quocientes de polinômios**:
              $$f(x) = \dfrac{p(x)}{q(x)}$$
            - Exemplo: $f(x) = \dfrac{1}{x - 1}$.
            - Domínio: todos os reais **exceto** onde o denominador é zero.
            """
        )

        xs_rat = [-2, -1, 0, 0.5, 2, 3, 4, 5]
        ys_rat = [1 / (x - 1) for x in xs_rat]
        st.line_chart({"x": xs_rat, "f(x)": ys_rat}, x="x", y="f(x)")
        st.caption(
            "Função racional simples: $f(x) = \\dfrac{1}{x-1}$ (repare no salto perto de $x=1$).")

        st.divider()

        st.header("📈 Funções exponenciais")
        st.markdown(
            """
- Têm a forma $f(x) = a^x$, com $a > 0$ e $a \\neq 1$.
- Exemplo: $f(x) = 2^x$.
- Domínio: $\mathbb{R}$; imagem: $(0, +\infty)$.
- Usadas para **crescimento** e **decrescimento** (população, juros, etc.).
            """
        )

        xs_exp = [x for x in range(-4, 6)]
        ys_exp = [2**x for x in xs_exp]
        st.line_chart({"x": xs_exp, "f(x)": ys_exp}, x="x", y="f(x)")
        st.caption(
            "Função exponencial: $f(x) = 2^x$ (crescimento rápido para $x$ positivo).")

        st.divider()

        st.header("📉 Funções logarítmicas")
        st.markdown(
            """
- São inversas das exponenciais: $f(x) = \log_a x$, com $a > 0$ e $a \\neq 1$.
- Exemplo: $f(x) = \ln x$ (logaritmo natural, base $e$).
- Domínio: $(0, +\infty)$; imagem: $\mathbb{R}$.
- Aparecem em escalas como **decibéis**, **pH**, entre outras.
            """
        )

        xs_log = [0.25, 0.5, 1, 2, 3, 4, 5, 6]
        import math
        ys_log = [math.log(x) for x in xs_log]
        st.line_chart({"x": xs_log, "ln(x)": ys_log}, x="x", y="ln(x)")
        st.caption(
            "Função logarítmica: $f(x) = \\ln x$ (cresce devagar e só existe para $x>0$).")

        st.caption(
            "Esses tipos de funções aparecem o tempo todo em modelagem real.")
