import streamlit as st
from textwrap import dedent
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def show_limite_lateral():
    st.title("Limites Laterais")
    st.write(
        "Entendendo limites pela direita e pela esquerda de forma simples e didática.")

    tab1, tab2 = st.tabs(["Conceito", "Exemplo Prático"])

    with tab1:
        st.header("📚 O que são Limites Laterais?")

        st.markdown("""
        Quando estudamos limites, às vezes precisamos analisar o comportamento de uma função 
        se aproximando de um ponto **por diferentes direções**:
        
        - **Pela esquerda** (valores menores que o ponto)
        - **Pela direita** (valores maiores que o ponto)
        """)

        st.divider()

        # Explicação dos sinais
        st.subheader("🎯 Notação e Significado")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            ### Limite pela Direita
            
            **Notação:** $\\lim_{x \\to a^+} f(x)$
            
            **Sinal:** O símbolo **+** (mais) indica que estamos nos aproximando do ponto $a$ 
            **vindo da direita**, ou seja, com valores **maiores** que $a$.
            """)

            st.latex(r"x \to a^+ \quad \text{significa} \quad x > a")

            st.info(
                "💡 **Exemplo:** Se $a = 3$, aproximamos com valores como 3.1, 3.01, 3.001...")

        with col2:
            st.markdown("""
            ### Limite pela Esquerda
            
            **Notação:** $\\lim_{x \\to a^-} f(x)$
            
            **Sinal:** O símbolo **-** (menos) indica que estamos nos aproximando do ponto $a$ 
            **vindo da esquerda**, ou seja, com valores **menores** que $a$.
            """)

            st.latex(r"x \to a^- \quad \text{significa} \quad x < a")

            st.info(
                "💡 **Exemplo:** Se $a = 3$, aproximamos com valores como 2.9, 2.99, 2.999...")

        st.divider()

        # Condição de existência do limite
        st.header("✅ Quando o Limite Existe?")

        st.markdown("""
        Para que o limite **exista** em um ponto $a$, os limites laterais devem ser **iguais**:
        """)

        st.latex(
            r"\lim_{x \to a} f(x) = L \quad \Leftrightarrow \quad \lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L")

        with st.expander("🔍 **O que isso significa?**"):
            st.markdown("""
            - Se os limites pela **esquerda** e pela **direita** são **iguais**, o limite existe
            - Se os limites laterais são **diferentes**, o limite **não existe**
            - O valor de $f(a)$ não importa para a existência do limite!
            """)

    with tab2:
        st.header("📊 Exemplo Prático: $f(x) = 1 + \\sqrt{x-3}$")

        st.markdown("""
        Vamos analisar o comportamento da função quando $x$ tende a 3 pelas duas direções.
        """)

        st.latex(r"f(x) = 1 + \sqrt{x-3}")

        st.divider()

        # Limite pela direita
        st.subheader("➡️ Limite pela Direita: $x \\to 3^+$")

        st.markdown("""
        Vamos nos aproximar de $x = 3$ **vindo da direita** (valores maiores que 3):
        """)

        # Tabela de valores pela direita
        valores_direita = [3.1, 3.01, 3.001, 3.0001]
        resultados_direita = []

        for x in valores_direita:
            fx = 1 + np.sqrt(x - 3)
            resultados_direita.append(fx)

        df_direita = pd.DataFrame({
            'x': valores_direita,
            'f(x) = 1 + √(x-3)': resultados_direita
        })

        st.dataframe(df_direita, use_container_width=True)

        with st.expander("**🔢 Cálculos Detalhados:**"):
            st.markdown("""
            Substituindo os valores na função:
            """)
            st.latex(
                r"f(3.1) = 1 + \sqrt{3.1 - 3} = 1 + \sqrt{0.1} \approx 1.316")
            st.latex(
                r"f(3.01) = 1 + \sqrt{3.01 - 3} = 1 + \sqrt{0.01} = 1 + 0.1 = 1.1")
            st.latex(r"f(3.001) = 1 + \sqrt{0.001} \approx 1.032")
            st.latex(r"f(3.0001) = 1 + \sqrt{0.0001} = 1 + 0.01 = 1.01")

        with st.expander("**📊 Observação:**"):
            st.success("""
            **Conclusão:** Quando $x$ se aproxima de 3 pela direita, $f(x)$ se aproxima de **1**.
            
            Conforme $x$ fica mais próximo de 3 (mas sempre maior que 3), a raiz quadrada de $(x-3)$ 
            fica cada vez menor, aproximando-se de 0, e portanto $f(x)$ se aproxima de $1 + 0 = 1$.
            """)

        st.latex(r"\lim_{x \to 3^+} (1 + \sqrt{x-3}) = 1")

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                import math
                
                # Função f(x) = 1 + sqrt(x - 3)
                def f(x):
                    return 1 + math.sqrt(x - 3)
                
                # Valores aproximando de 3 pela direita
                valores_x = [3.1, 3.01, 3.001, 3.0001]
                
                print("Aproximando de 3 pela DIREITA (x > 3):")
                for x in valores_x:
                    resultado = f(x)
                    print(f"f({x}) = {resultado:.6f}")
                
                # Saída:
                # f(3.1) = 1.316228
                # f(3.01) = 1.100000
                # f(3.001) = 1.031623
                # f(3.0001) = 1.010000
                """), language="python")

        with st.expander("**💻 Código Python (usando linspace):**"):
            st.code(dedent("""
import numpy as np

# linspace cria um array de valores entre 3 e 3.1
xs = np.linspace(3.1, 3, 5)

def f(x):
    return 1 + np.sqrt(x - 3)

# aplicamos a função em todo o array xs de uma vez
ys = f(xs)

print("x:", xs)
print("f(x):", ys)
                """), language="python")

        st.divider()

        # Limite pela esquerda
        st.subheader("⬅️ Limite pela Esquerda: $x \\to 3^-$")

        st.markdown("""
        Agora vamos tentar nos aproximar de $x = 3$ **vindo da esquerda** (valores menores que 3):
        """)

        st.warning("""
        ⚠️ **Atenção:** Quando $x < 3$, temos que $(x - 3) < 0$.
        
        Não podemos calcular a raiz quadrada de um número negativo nos números reais!
        
        Portanto, a função **não está definida** para valores menores que 3.
        """)

        with st.expander("**🔍 Por que não existe?**"):
            st.markdown("""
            Vamos tentar calcular:
            """)
            st.latex(
                r"f(2.9) = 1 + \sqrt{2.9 - 3} = 1 + \sqrt{-0.1} \quad \text{❌ INDEFINIDO!}")
            st.latex(
                r"f(2.99) = 1 + \sqrt{2.99 - 3} = 1 + \sqrt{-0.01} \quad \text{❌ INDEFINIDO!}")

            st.error("""
            Como $(x - 3)$ é negativo quando $x < 3$, não podemos calcular $\\sqrt{x-3}$ 
            nos números reais.
            
            **Conclusão:** O limite pela esquerda **não existe** neste caso.
            """)

        st.latex(r"\lim_{x \to 3^-} (1 + \sqrt{x-3}) \quad \text{NÃO EXISTE}")

        with st.expander("**💻 Código Python - Tentativa:**"):
            st.code(dedent("""
                import math
                
                # Função f(x) = 1 + sqrt(x - 3)
                def f(x):
                    return 1 + math.sqrt(x - 3)
                
                # Valores aproximando de 3 pela esquerda
                valores_x = [2.9, 2.99, 2.999]
                
                print("Tentando aproximar de 3 pela ESQUERDA (x < 3):")
                for x in valores_x:
                    try:
                        resultado = f(x)
                        print(f"f({x}) = {resultado}")
                    except ValueError:
                        print(f"f({x}) = ERRO! Raiz de número negativo!")
                
                # Saída:
                # f(2.9) = ERRO! Raiz de número negativo!
                # f(2.99) = ERRO! Raiz de número negativo!
                # f(2.999) = ERRO! Raiz de número negativo!
                """), language="python")

        st.divider()

        # Conclusão final
        st.header("🎯 Conclusão Final")

        col1, col2 = st.columns(2)

        with col1:
            st.success("""
            **Limite pela Direita:**
            
            $\\lim_{x \\to 3^+} (1 + \\sqrt{x-3}) = 1$
            
            ✅ Existe!
            """)

        with col2:
            st.error("""
            **Limite pela Esquerda:**
            
            $\\lim_{x \\to 3^-} (1 + \\sqrt{x-3})$ 
            
            ❌ Não existe!
            """)

        st.warning("""
        ### ⚠️ Limite Geral
        
        Como os limites laterais **não coincidem** (um existe e outro não), 
        o limite **não existe** em $x = 3$:
        """)

        st.latex(r"\lim_{x \to 3} (1 + \sqrt{x-3}) \quad \text{NÃO EXISTE}")

        st.info("""
        💡 **Lembrete:** Para que o limite exista, ambos os limites laterais devem existir 
        e ser iguais!
        """)

        st.divider()

        # Visualização Gráfica
        st.header("📈 Visualização Gráfica")

        with st.expander("**Ver Gráfico da Função:**"):
            # Criar valores para o gráfico
            x_vals = np.linspace(3.01, 8, 500)
            y_vals = 1 + np.sqrt(x_vals - 3)

            # Criar o gráfico
            fig, ax = plt.subplots(figsize=(10, 6))

            # Plotar a função
            ax.plot(x_vals, y_vals, 'b-', linewidth=2,
                    label='$f(x) = 1 + \\sqrt{x-3}$')

            # Marcar o ponto (3, 1)
            ax.plot(3, 1, 'ro', markersize=10, label='Ponto limite $(3, 1)$')

            # Linha vertical em x=3 (assíntota vertical à esquerda)
            ax.axvline(x=3, color='red', linestyle='--', alpha=0.5,
                       label='$x = 3$ (função não existe à esquerda)')

            # Linha horizontal em y=1
            ax.axhline(y=1, color='green', linestyle='--', alpha=0.3)

            # Configurações do gráfico
            ax.set_xlabel('x', fontsize=12)
            ax.set_ylabel('f(x)', fontsize=12)
            ax.set_title('Gráfico de $f(x) = 1 + \\sqrt{x-3}$', fontsize=14)
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=10)
            ax.set_xlim([1, 8])
            ax.set_ylim([0, 4])

            st.pyplot(fig)

            st.markdown("""
            **Observe no gráfico:**
            - A função **só existe para** $x \\geq 3$ (lado direito)
            - Para $x < 3$ (lado esquerdo), a função não está definida
            - Quando $x$ se aproxima de 3 pela direita, $f(x)$ se aproxima de 1
            - A bolinha vermelha marca o ponto onde o limite pela direita converge
            """)



