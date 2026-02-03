import streamlit as st
from textwrap import dedent
import pandas as pd


def show_limites_intuicao():
    st.title("Limites e Intuição")
    st.write("Conteúdo sobre limites e intuição em cálculo.")

    tab1, tab2 = st.tabs(["Intuição", "Em Função"])

    with tab1:
        st.header("📚 Entendendo Limites através de Sequências")

        # Exemplo 1
        st.subheader("(1) Sequência crescente sem limitação")

        st.latex("1, 2, 3, 4, 5, \\ldots")
        col1, col2 = st.columns([1, 1])
        with col1:
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to +\\infty$")
        with col2:
            with st.expander("**Observação:**"):
                st.info(
                    "Os valores crescem indefinidamente. Não existe um valor finito para o qual a sequência se aproxima.")
        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Sequência crescente: 1, 2, 3, 4, 5, ...
                n = 20  # Quantidade de termos
                sequencia = []

                for i in range(1, n+1):
                    sequencia.append(i)

                # Exibir primeiros termos
                print(sequencia[0:5])
                # Saída: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, ...]
                """), language="python")

        st.divider()

        # Exemplo 2
        st.subheader("(2) Sequência convergente")

        st.latex(
            r"\frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \frac{4}{5}, \frac{5}{6}, \ldots")
        col1, col2 = st.columns([1, 1])
        with col1:
            with st.expander("**Anotações:**"):
                st.markdown("""
                - $\\frac{1}{2} = 0,5$
                - $\\frac{2}{3} \\approx 0,666\\ldots$
                - $\\frac{3}{4} = 0,75$
                - $\\frac{4}{5} = 0,8$
                """)
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to 1$")
        with col2:
            with st.expander("**Observação:**"):
                st.success(
                    "Os valores se aproximam cada vez mais de 1, mas nunca chegam exatamente a 1. Dizemos que o limite é 1.")

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Sequência convergente: 1/2, 2/3, 3/4, 4/5, ...
                n = 20
                sequencia = []

                for i in range(1, n+1):
                    termo = i / (i + 1)
                    sequencia.append(termo)

                # Exibir primeiros termos
                print(sequencia[0:5])
                # Saída: [0.5, 0.666..., 0.75, 0.8, 0.833...]
                """), language="python")

        st.divider()

        # Exemplo 3
        st.subheader("(3) Sequência decrescente sem limitação")

        st.latex(r"1, 0, -1, -2, -3, -4, \ldots")
        col1, col2 = st.columns([1, 1])
        with col1:
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to -\\infty$")
        with col2:
            with st.expander("**Observação:**"):
                st.info(
                    "Os valores decrescem indefinidamente para o infinito negativo.")

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Sequência decrescente: 1, 0, -1, -2, -3, ...
                n = 20
                sequencia = []

                for i in range(n):
                    termo = 1 - i
                    sequencia.append(termo)

                # Exibir primeiros termos
                print(sequencia[0:10])
                # Saída: [1, 0, -1, -2, -3, -4, -5, -6, -7, -8]
                """), language="python")

        st.divider()

        # Exemplo 4
        st.subheader("(4) Sequência oscilante")

        st.latex(r"1, \frac{1}{2}, 2, \frac{2}{3}, 3, \frac{3}{4}, \ldots")
        col1, col2 = st.columns([1, 1])
        with col1:
            with st.expander("**Comportamento:**"):
                st.markdown("**Não tem limite**")
        with col2:
            with st.expander("**Observação:**"):
                st.warning(
                    "A sequência oscila entre valores inteiros crescentes (1, 2, 3, 4...) e frações que se aproximam de 1 (2/3, 4/5, 6/7...). Não há convergência para um único valor.")

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Sequência oscilante: 1, 1/2, 2, 2/3, 3, 3/4, ...
                n = 20
                sequencia = []
                for i in range(1, n+1):
                    if i % 2 == 1:  # Ímpar: inteiro
                        sequencia.append((i+1)//2)
                    else:  # Par: fração
                        sequencia.append(i/(i+1))

                # Exibir primeiros termos
                print(sequencia[0:8])
                # Saída: [1, 0.666..., 2, 0.8, 3, 0.857..., 4, 0.888...]
                """), language="python")

        st.markdown("---")

        st.info("""
        ### 🎯 Resumo - Comportamento de Sequências
        
        Ao analisar sequências, identificamos três comportamentos principais:
        - **Limite finito:** A sequência se aproxima de um valor específico (Exemplo 2)
        - **Limite infinito:** A sequência cresce ou decresce indefinidamente (Exemplos 1 e 3)
        - **Sem limite:** A sequência oscila sem convergir (Exemplo 4)
        """)

    with tab2:
        st.header("📊 Limites em Função")

        st.markdown("""
        ### Analisando a função $y = \\frac{1}{x}$

        Vamos investigar o comportamento da função quando $x$ tende ao infinito positivo e negativo.
        """)

        # Valores positivos
        st.subheader("📈 Valores Positivos")

        st.latex(r"y = \frac{1}{x}")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos:**"):
                st.latex(r"x = 1 \Rightarrow y = \frac{1}{1} = 1")
                st.latex(r"x = 2 \Rightarrow y = \frac{1}{2} = 0{,}5")
                st.latex(r"x = 10 \Rightarrow y = \frac{1}{10} = 0{,}1")
                st.latex(r"x = 100 \Rightarrow y = \frac{1}{100} = 0{,}01")
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to +\\infty \\Rightarrow y \\to 0$")
                st.latex(r"\lim_{x \to +\infty} \frac{1}{x} = 0")
        with col2:
            with st.expander("**Observação:**"):
                st.info("""
                Conforme $x$ aumenta, o valor de $y$ diminui, aproximando-se de zero.

                Quanto maior o denominador, menor o resultado da divisão.
                """)

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função y = 1/x para valores positivos
                valores_x = [1, 2, 10, 100]
                valores_y = []

                for x in valores_x:
                    y = 1 / x
                    valores_y.append(y)
                    print(f"x = {x} => y = {y}")

                # Saída:
                # x = 1 => y = 1.0
                # x = 2 => y = 0.5
                # x = 10 => y = 0.1
                # x = 100 => y = 0.01
                """), language="python")

        st.divider()

        # Valores negativos
        st.subheader("📉 Valores Negativos")

        st.latex(r"y = \frac{1}{x}")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos:**"):
                st.latex(r"x = -1 \Rightarrow y = \frac{1}{-1} = -1")
                st.latex(r"x = -2 \Rightarrow y = \frac{1}{-2} = -0{,}5")
                st.latex(r"x = -10 \Rightarrow y = -0{,}1")
                st.latex(r"x = -100 \Rightarrow y = -0{,}01")
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to -\\infty \\Rightarrow y \\to 0$")
                st.latex(r"\lim_{x \to -\infty} \frac{1}{x} = 0")
        with col2:
            with st.expander("**Observação:**"):
                st.info("""
                Conforme $x$ diminui (torna-se mais negativo), o valor de $y$ se aproxima de zero pelo lado negativo.

                O comportamento é similar, mas com valores negativos.
                """)

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função y = 1/x para valores negativos
                valores_x = [-1, -2, -10, -100]
                valores_y = []

                for x in valores_x:
                    y = 1 / x
                    valores_y.append(y)
                    print(f"x = {x} => y = {y}")

                # Saída:
                # x = -1 => y = -1.0
                # x = -2 => y = -0.5
                # x = -10 => y = -0.1
                # x = -100 => y = -0.01
                """), language="python")

        st.divider()

        st.subheader("Gráfico da Função")
        with st.expander("**Visualização Gráfica:**"):
            X = st.slider("Ajuste o intervalo de x para visualizar o gráfico:", -
                          100, 100, (1, 10), key="X_range")

            valores_x = []
            valores_y = []

            for x in range(X[0], X[1] + 1):
                if x != 0:
                    valores_x.append(x)
                    valores_y.append(1 / x)

            df = pd.DataFrame({
                'x': valores_x,
                'y = 1/x': valores_y
            })

            st.line_chart(df, x='x', y='y = 1/x')

        st.info("""
        ### 🎯 Resumo - Função $y = \\frac{1}{x}$

        Comportamento da função:
        - Quando $x \\to +\\infty$, a função se aproxima de zero por cima ($y \\to 0^+$)
        - Quando $x \\to -\\infty$, a função se aproxima de zero por baixo ($y \\to 0^-$)
        - Em ambos os casos, o limite é zero
        """)

        st.divider()

        st.markdown("""
        ### Analisando a função $f(x) = x^2 - 3x + 2$
        
        Vamos investigar o comportamento da função quando $x$ tende ao infinito positivo, negativo e quando $x$ tende a 1.
        """)

        # Limite quando x tende a +infinito
        st.subheader("📈 Limite quando $x \\to +\\infty$")

        st.latex(r"f(x) = x^2 - 3x + 2")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos:**"):
                st.latex(r"x = 1 \Rightarrow f(1) = 1^2 - 3(1) + 2 = 0")
                st.latex(r"x = 10 \Rightarrow f(10) = 100 - 30 + 2 = 72")
                st.latex(r"x = 100 \Rightarrow f(100) = 10000 - 300 + 2 = 9702")
                st.latex(
                    r"x = 1000 \Rightarrow f(1000) = 1000000 - 3000 + 2 = 997002")
            with st.expander("**Comportamento:**"):
                st.markdown(
                    "$x \\to +\\infty \\Rightarrow f(x) \\to +\\infty$")
                st.latex(r"\lim_{x \to +\infty} (x^2 - 3x + 2) = +\infty")
        with col2:
            with st.expander("**Observação:**"):
                st.info("""
                Conforme $x$ aumenta, o termo $x^2$ domina a função.
                
                Como $x^2$ cresce muito mais rápido que $3x$, a função tende ao infinito positivo.
                """)
        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função f(x) = x^2 - 3x + 2 para valores positivos grandes
                valores_x = [1, 10, 100, 1000]
                valores_y = []
                
                for x in valores_x:
                    y = x**2 - 3*x + 2
                    valores_y.append(y)
                    print(f"x = {x} => f(x) = {y}")
                
                # Saída:
                # x = 1 => f(x) = 0
                # x = 10 => f(x) = 72
                # x = 100 => f(x) = 9702
                # x = 1000 => f(x) = 997002
                """), language="python")

        st.divider()

        # Limite quando x tende a -infinito
        st.subheader("📉 Limite quando $x \\to -\\infty$")

        st.latex(r"f(x) = x^2 - 3x + 2")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos:**"):
                st.latex(r"x = -1 \Rightarrow f(-1) = 1 + 3 + 2 = 6")
                st.latex(r"x = -10 \Rightarrow f(-10) = 100 + 30 + 2 = 132")
                st.latex(r"x = -100 \Rightarrow f(-100) = 10000 + 300 + 2 = 10302")
                st.latex(
                    r"x = -1000 \Rightarrow f(-1000) = 1000000 + 3000 + 2 = 1003002")
            with st.expander("**Comportamento:**"):
                st.markdown(
                    "$x \\to -\\infty \\Rightarrow f(x) \\to +\\infty$")
                st.latex(r"\lim_{x \to -\infty} (x^2 - 3x + 2) = +\infty")
        with col2:
            with st.expander("**Observação:**"):
                st.info("""
                Quando $x$ é negativo e grande em módulo, $x^2$ é sempre positivo e domina.
                
                Como $x^2$ cresce quadraticamente, a função também tende ao infinito positivo.
                """)

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função f(x) = x^2 - 3x + 2 para valores negativos grandes
                valores_x = [-1, -10, -100, -1000]
                valores_y = []
                
                for x in valores_x:
                    y = x**2 - 3*x + 2
                    valores_y.append(y)
                    print(f"x = {x} => f(x) = {y}")
                
                # Saída:
                # x = -1 => f(x) = 6
                # x = -10 => f(x) = 132
                # x = -100 => f(x) = 10302
                # x = -1000 => f(x) = 1003002
                """), language="python")

        st.divider()

        # Limite quando x tende a 1
        st.subheader("🎯 Limite quando $x \\to 1$")

        st.latex(r"f(x) = x^2 - 3x + 2")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos aproximando pela esquerda:**"):
                st.latex(
                    r"x = 0{,}9 \Rightarrow f(0{,}9) = 0{,}81 - 2{,}7 + 2 = 0{,}11")
                st.latex(
                    r"x = 0{,}99 \Rightarrow f(0{,}99) = 0{,}9801 - 2{,}97 + 2 = 0{,}0101")
                st.latex(
                    r"x = 0{,}999 \Rightarrow f(0{,}999) \approx 0{,}001")
            with st.expander("**Cálculos aproximando pela direita:**"):
                st.latex(
                    r"x = 1{,}1 \Rightarrow f(1{,}1) = 1{,}21 - 3{,}3 + 2 = -0{,}09")
                st.latex(
                    r"x = 1{,}01 \Rightarrow f(1{,}01) = 1{,}0201 - 3{,}03 + 2 = -0{,}0099")
                st.latex(
                    r"x = 1{,}001 \Rightarrow f(1{,}001) \approx -0{,}001")
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to 1 \\Rightarrow f(x) \\to 0$")
                st.latex(r"\lim_{x \to 1} (x^2 - 3x + 2) = 0")
        with col2:
            with st.expander("**Observação:**"):
                st.success("""
                Tanto pela esquerda quanto pela direita, os valores se aproximam de $0$.
                
                Como $f(1) = 1 - 3 + 2 = 0$, o limite é simplesmente o valor da função no ponto.
                
                Esta é uma função contínua, então o limite é igual ao valor da função.
                """)

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função f(x) = x^2 - 3x + 2 quando x tende a 1
                # Aproximando pela esquerda
                valores_esquerda = [0.9, 0.99, 0.999]
                # Aproximando pela direita
                valores_direita = [1.1, 1.01, 1.001]
                
                print("Aproximando pela esquerda:")
                for x in valores_esquerda:
                    y = x**2 - 3*x + 2
                    print(f"x = {x} => f(x) = {y:.4f}")
                
                print("\\nAproximando pela direita:")
                for x in valores_direita:
                    y = x**2 - 3*x + 2
                    print(f"x = {x} => f(x) = {y:.4f}")
                
                # Valor exato em x = 1
                x = 1
                y = x**2 - 3*x + 2
                print(f"\\nValor em x = {x}: f(x) = {y}")
                
                # Saída:
                # Aproximando pela esquerda:
                # x = 0.9 => f(x) = 0.1100
                # x = 0.99 => f(x) = 0.0101
                # x = 0.999 => f(x) = 0.0010
                #
                # Aproximando pela direita:
                # x = 1.1 => f(x) = -0.0900
                # x = 1.01 => f(x) = -0.0099
                # x = 1.001 => f(x) = -0.0010
                #
                # Valor em x = 1: f(x) = 0
                """), language="python")

        st.divider()

        st.subheader("Gráfico da Função")
        with st.expander("**Raízes da função (Relações de Vieta):**"):
            st.markdown("""
                Para $f(x) = x^2 - 3x + 2 = (x-1)(x-2)$:
                
                - **Raízes:** $x_1 = 1$ e $x_2 = 2$
                - **Soma das raízes:** $x_1 + x_2 = 3 = -\\frac{b}{a}$
                - **Produto das raízes:** $x_1 \\times x_2 = 2 = \\frac{c}{a}$
                
                A função é zero em $x = 1$ e $x = 2$, positiva fora desse intervalo e negativa entre as raízes.
                """)

        with st.expander("**Visualização Gráfica:**"):
            X2 = st.slider("Ajuste o intervalo de x para visualizar o gráfico:", -
                           100, 100, (0, 6), key="X2_range")

            valores_x = []
            valores_y = []

            for x in range(X2[0]*10, X2[1]*10 + 1):
                x_val = x / 10
                valores_x.append(x_val)
                valores_y.append(x_val**2 - 3*x_val + 2)

            df2 = pd.DataFrame({
                'x': valores_x,
                'f(x) = x² - 3x + 2': valores_y
            })

            st.line_chart(df2, x='x', y='f(x) = x² - 3x + 2')

        st.info("""
        ### 🎯 Resumo - Função $f(x) = x^2 - 3x + 2$
        
        Comportamento da função quadrática:
        - Quando $x \\to +\\infty$, a função tende ao infinito positivo ($f(x) \\to +\\infty$)
        - Quando $x \\to -\\infty$, a função também tende ao infinito positivo ($f(x) \\to +\\infty$)
        - Quando $x \\to 1$, a função se aproxima de $0$ ($f(x) \\to 0$)
        
        **Observação:** Esta é uma parábola com concavidade para cima, por isso tende ao infinito positivo em ambas as direções. Note que $x = 1$ é uma das raízes.
        """)

        st.divider()

        st.markdown("""
        ### Analisando a função $g(x) = \\frac{2x + 1}{x - 1}$
        
        Vamos investigar o comportamento da função racional quando $x$ tende ao infinito e quando $x$ se aproxima de 1.
        """)

        # Limite quando x tende a +infinito
        st.subheader("📈 Limite quando $x \\to +\\infty$")

        st.latex(r"g(x) = \frac{2x + 1}{x - 1}")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos:**"):
                st.latex(
                    r"x = 10 \Rightarrow g(10) = \frac{21}{9} \approx 2{,}333")
                st.latex(
                    r"x = 100 \Rightarrow g(100) = \frac{201}{99} \approx 2{,}030")
                st.latex(
                    r"x = 1000 \Rightarrow g(1000) = \frac{2001}{999} \approx 2{,}003")
                st.latex(
                    r"x = 10000 \Rightarrow g(10000) = \frac{20001}{9999} \approx 2{,}0003")
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to +\\infty \\Rightarrow g(x) \\to 2$")
                st.latex(r"\lim_{x \to +\infty} \frac{2x + 1}{x - 1} = 2")
        with col2:
            with st.expander("**Observação:**"):
                st.info("""
                Conforme $x$ aumenta, a função se aproxima de 2.
                
                A reta $y = 2$ é uma **assíntota horizontal**.
                """)
            with st.expander("🔍 **Propriedade - Dividindo tudo por $x$:**"):
                st.success("""
                **Técnica:** Dividir numerador e denominador por $x$ (maior grau):
                
                $$g(x) = \\frac{2x + 1}{x - 1} = \\frac{\\frac{2x}{x} + \\frac{1}{x}}{\\frac{x}{x} - \\frac{1}{x}} = \\frac{2 + \\frac{1}{x}}{1 - \\frac{1}{x}}$$
                
                **Análogo à primeira função** $y = \\frac{1}{x}$, sabemos que quando $x$ aumenta para $+\\infty$:
                - $\\frac{1}{x} \\to 0$
                
                Logo:
                $$\\lim_{x \\to +\\infty} \\frac{2 + \\frac{1}{x}}{1 - \\frac{1}{x}} = \\frac{2 + 0}{1 - 0} = \\frac{2}{1} = 2$$
                """)

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função g(x) = (2x + 1)/(x - 1) para valores positivos grandes
                valores_x = [10, 100, 1000, 10000]
                valores_y = []
                
                for x in valores_x:
                    y = (2*x + 1) / (x - 1)
                    valores_y.append(y)
                    print(f"x = {x} => g(x) = {y:.4f}")
                
                # Saída:
                # x = 10 => g(x) = 2.3333
                # x = 100 => g(x) = 2.0303
                # x = 1000 => g(x) = 2.0030
                # x = 10000 => g(x) = 2.0003
                """), language="python")

        st.divider()

        # Limite quando x tende a -infinito
        st.subheader("📉 Limite quando $x \\to -\\infty$")

        st.latex(r"g(x) = \frac{2x + 1}{x - 1}")
        col1, col2 = st.columns([1, 1])

        with col1:
            with st.expander("**Cálculos:**"):
                st.latex(
                    r"x = -10 \Rightarrow g(-10) = \frac{-19}{-11} \approx 1{,}727")
                st.latex(
                    r"x = -100 \Rightarrow g(-100) = \frac{-199}{-101} \approx 1{,}970")
                st.latex(
                    r"x = -1000 \Rightarrow g(-1000) = \frac{-1999}{-1001} \approx 1{,}997")
                st.latex(r"x = -10000 \Rightarrow g(-10000) \approx 1{,}9997")
            with st.expander("**Comportamento:**"):
                st.markdown("$x \\to -\\infty \\Rightarrow g(x) \\to 2$")
                st.latex(r"\lim_{x \to -\infty} \frac{2x + 1}{x - 1} = 2")
        with col2:
            with st.expander("**Observação:**"):
                st.info("""
                O comportamento é o mesmo para valores negativos grandes.
                
                A função se aproxima de 2 por ambos os lados.
                """)
            with st.expander("🔍 **Propriedade - Dividindo tudo por $x$:**"):
                st.success("""
                **Técnica:** Usando a mesma simplificação:
                
                $$g(x) = \\frac{2x + 1}{x - 1} = \\frac{2 + \\frac{1}{x}}{1 - \\frac{1}{x}}$$
                
                **Análogo à primeira função** $y = \\frac{1}{x}$, sabemos que quando $x$ tende a $-\\infty$:
                - $\\frac{1}{x} \\to 0$ (também tende a zero pelo lado negativo)
                
                Logo:
                $$\\lim_{x \\to -\\infty} \\frac{2 + \\frac{1}{x}}{1 - \\frac{1}{x}} = \\frac{2 + 0}{1 - 0} = \\frac{2}{1} = 2$$
                
                **Conclusão:** O limite é $2$ tanto para $+\\infty$ quanto para $-\\infty$.
                """)

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Função g(x) = (2x + 1)/(x - 1) para valores negativos grandes
                valores_x = [-10, -100, -1000, -10000]
                valores_y = []
                
                for x in valores_x:
                    y = (2*x + 1) / (x - 1)
                    valores_y.append(y)
                    print(f"x = {x} => g(x) = {y:.4f}")
                
                # Saída:
                # x = -10 => g(x) = 1.7273
                # x = -100 => g(x) = 1.9703
                # x = -1000 => g(x) = 1.9970
                # x = -10000 => g(x) = 1.9997
                """), language="python")

        st.divider()

        st.subheader("Gráfico da Função")
        with st.expander("**Características da função:**"):
            st.markdown("""
                Para $g(x) = \\frac{2x + 1}{x - 1}$:
                
                **📍 Domínio (onde a função existe):**
                - A função existe para todos os números reais, **exceto $x = 1$**
                - Em $x = 1$, o denominador é zero: $1 - 1 = 0$ → divisão por zero (indefinido!)
                - Notação matemática: $\\mathbb{R} - \\{1\\}$
                
                **🔴 Assíntota Vertical (linha invisível que a função não pode cruzar):**
                - A reta $x = 1$ é uma "barreira vertical"
                - Quando $x$ se aproxima de 1, os valores de $g(x)$ disparam para $+\\infty$ ou $-\\infty$
                - Por isso o gráfico tem uma "quebra" em $x = 1$
                
                **🔵 Assíntota Horizontal (linha que a função se aproxima nos extremos):**
                - A reta $y = 2$ é o "destino final" da função
                - Quando $x$ vai para $+\\infty$ ou $-\\infty$, a função se aproxima cada vez mais de $y = 2$
                - É como um limite superior/inferior que a função tenta alcançar, mas nunca chega perfeitamente
            
                """)

        with st.expander("**Visualização Gráfica:**"):
            X3 = st.slider("Ajuste o intervalo de x para visualizar o gráfico:", -
                           100, 100, (-5, 5), key="X3_range")

            valores_x = []
            valores_y = []
            for x in range(X3[0]*10, X3[1]*10 + 1):
                x_val = x / 10
                if x_val != 1:  # Evitar divisão por zero
                    valores_x.append(x_val)
                    valores_y.append((2*x_val + 1) / (x_val - 1))

            df3 = pd.DataFrame({
                'x': valores_x,
                'g(x) = (2x+1)/(x-1)': valores_y
            })

            st.line_chart(df3, x='x', y='g(x) = (2x+1)/(x-1)')

            st.info("**Observe no gráfico:**\n- A assíntota vertical em x = 1\n- A assíntota horizontal em y = 2\n- O comportamento oposto dos dois lados de x = 1")

        st.info("""
        ### 🎯 Resumo - Função $g(x) = \\frac{2x + 1}{x - 1}$
        
        Comportamento da função racional:
        - Quando $x \\to +\\infty$, a função se aproxima de $2$ ($g(x) \\to 2$)
        - Quando $x \\to -\\infty$, a função também se aproxima de $2$ ($g(x) \\to 2$)
        
        **Características importantes:** 
        - Função racional com descontinuidade infinita em $x = 1$
        - Possui **assíntota vertical** em $x = 1$ e **assíntota horizontal** em $y = 2$
        """)
