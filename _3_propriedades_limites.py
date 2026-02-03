import streamlit as st
from textwrap import dedent
import numpy as np
import matplotlib.pyplot as plt


def show_propriedades_limites():
    st.title("Propriedades dos Limites")
    st.write("Conteúdo sobre as propriedades fundamentais dos limites em cálculo.")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Limites de Polinômios", "Propriedades Operacionais", "Propriedades Avançadas", "Teorema do Confronto"])

    with tab1:
        # Teoria
        st.header("📚 Teoria - Propriedades Fundamentais")

        with st.expander("🎯 **Propriedade 1: Unicidade do Limite**"):
            st.markdown("""
            ### O limite, se existir, é único
            
            Isso significa que uma função não pode se aproximar de dois valores diferentes ao mesmo tempo 
            quando $x$ tende a um determinado ponto.
            
            **Em outras palavras:** Se o limite existe, ele é apenas **um** valor específico, não pode ser dois valores diferentes.
            
            **Matematicamente:**
            
            Se $\\lim_{x \\to a} f(x) = L_1$ e $\\lim_{x \\to a} f(x) = L_2$, então $L_1 = L_2$
            """)

            st.info("💡 **Exemplo prático:** Quando você se aproxima de casa, você chega em um único lugar (sua casa), não em dois lugares ao mesmo tempo!")

        with st.expander("🎯 **Propriedade 2: Limites de Funções Polinomiais**"):
            st.markdown("""
            ### Para funções polinomiais, basta substituir!
            
            Quando trabalhamos com funções **polinomiais** (como $x^2 + 3x + 1$, $5x - 2$, etc.), 
            calcular o limite é muito simples:
            
            **Basta substituir o valor de $x$ diretamente na função!**
            
            Isso funciona porque funções polinomiais são **contínuas** em todos os pontos.
            """)

            st.success(
                "✅ **Regra de Ouro:** Em polinômios, substituição direta sempre funciona!")

        st.divider()

        # Fórmula Principal
        st.header("📐 Fórmula Principal")

        st.markdown("""
        Para qualquer função polinomial $P(x)$:
        """)

        st.latex(r"\lim_{x \to a} P(x) = P(a)")

        st.markdown("""
        **Onde:**
        - $P(x)$ é uma função polinomial (soma de termos com potências de $x$)
        - $a$ é o ponto para o qual $x$ tende
        - $P(a)$ é o valor da função quando substituímos $x$ por $a$
        """)

        with st.expander("🔍 **O que é uma função polinomial?**"):
            st.markdown("""
            Uma função polinomial tem a forma geral:
            
            $$P(x) = a_n x^n + a_{n-1} x^{n-1} + \\ldots + a_2 x^2 + a_1 x + a_0$$
            
            **Exemplos:**
            - $P(x) = 3x - 1$ (polinômio de grau 1)
            - $P(x) = x^2 + 5x + 6$ (polinômio de grau 2)
            - $P(x) = x^5 - 3x^2 + 2$ (polinômio de grau 5)
            - $P(x) = 7$ (polinômio constante - grau 0)
            """)

        st.divider()

        # Exemplos Resolvidos
        st.header("✏️ Exemplos Resolvidos")

        # Exemplo A
        st.subheader("📌 Exemplo A")

        st.markdown("Calcular:")
        st.latex(r"\lim_{x \to 2} (3x - 1)")

        with st.expander("**📝 Solução Passo a Passo:**"):
            st.markdown("""
            **Passo 1:** Identificar a função
            
            Temos a função $P(x) = 3x - 1$, que é um **polinômio de grau 1** (função linear).
            """)

            st.markdown("""
            **Passo 2:** Aplicar a propriedade
            
            Como é um polinômio, podemos usar: $\\lim_{x \\to a} P(x) = P(a)$
            """)

            st.latex(r"\lim_{x \to 2} (3x - 1) = P(2)")

            st.markdown("""
            **Passo 3:** Substituir $x$ por $2$
            """)

            st.latex(r"P(2) = 3(2) - 1")

            st.markdown("""
            **Passo 4:** Calcular
            """)

            st.latex(r"P(2) = 6 - 1 = 5")

            st.markdown("""
            **Resposta Final:**
            """)

            st.latex(r"\lim_{x \to 2} (3x - 1) = 5")

            st.success("✅ **Resultado:** O limite é **5**")

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Exemplo A: lim (x → 2) (3x - 1)
                
                # Definir a função
                def P(x):
                    y = 3*x - 1
                    return y
                
                # Calcular o limite substituindo x por 2
                a = 2
                limite = P(a)
                
                print(f"P(x) = 3x - 1")
                print(f"lim (x → {a}) P(x) = P({a})")
                print(f"P({a}) = 3({a}) - 1")
                print(f"P({a}) = {3*a} - 1")
                print(f"P({a}) = {limite}")
                print(f"\\nResposta: {limite}")
                
                # Saída:
                # P(x) = 3x - 1
                # lim (x → 2) P(x) = P(2)
                # P(2) = 3(2) - 1
                # P(2) = 6 - 1
                # P(2) = 5
                #
                # Resposta: 5
                """), language="python")

        st.divider()

        # Exemplo B
        st.subheader("📌 Exemplo B")

        st.markdown("Calcular:")
        st.latex(r"\lim_{x \to 1} (x^5 - 3x^2 + 2)")

        with st.expander("**📝 Solução Passo a Passo:**"):
            st.markdown("""
            **Passo 1:** Identificar a função
            
            Temos a função $P(x) = x^5 - 3x^2 + 2$, que é um **polinômio de grau 5**.
            """)

            st.markdown("""
            **Passo 2:** Aplicar a propriedade
            
            Como é um polinômio, aplicamos: $\\lim_{x \\to a} P(x) = P(a)$
            """)

            st.latex(r"\lim_{x \to 1} (x^5 - 3x^2 + 2) = P(1)")

            st.markdown("""
            **Passo 3:** Substituir $x$ por $1$
            """)

            st.latex(r"P(1) = (1)^5 - 3(1)^2 + 2")

            st.markdown("""
            **Passo 4:** Calcular cada termo
            """)

            st.latex(r"P(1) = 1 - 3(1) + 2")
            st.latex(r"P(1) = 1 - 3 + 2")
            st.latex(r"P(1) = 0")

            st.markdown("""
            **Resposta Final:**
            """)

            st.latex(r"\lim_{x \to 1} (x^5 - 3x^2 + 2) = 0")

            st.success("✅ **Resultado:** O limite é **0**")

            st.info(
                "📝 **Observação:** Como o limite é zero, isso significa que $x = 1$ é uma **raiz** da função!")

        with st.expander("**💻 Código Python:**"):
            st.code(dedent("""
                # Exemplo B: lim (x → 1) (x⁵ - 3x² + 2)
                
                # Definir a função
                def P(x):
                    y = x**5 - 3*x**2 + 2
                    return y
                
                # Calcular o limite substituindo x por 1
                a = 1
                limite = P(a)
                
                print(f"P(x) = x⁵ - 3x² + 2")
                print(f"lim (x → {a}) P(x) = P({a})")
                print(f"P({a}) = ({a})⁵ - 3({a})² + 2")
                print(f"P({a}) = {a**5} - 3({a**2}) + 2")
                print(f"P({a}) = {a**5} - {3*a**2} + 2")
                print(f"P({a}) = {limite}")
                print(f"\\nResposta: {limite}")
                
                # Saída:
                # P(x) = x⁵ - 3x² + 2
                # lim (x → 1) P(x) = P(1)
                # P(1) = (1)⁵ - 3(1)² + 2
                # P(1) = 1 - 3(1) + 2
                # P(1) = 1 - 3 + 2
                # P(1) = 0
                #
                # Resposta: 0
                """), language="python")

        st.divider()

        # Resumo
        st.header("📋 Resumo")

        col1, col2 = st.columns(2)

        with col1:
            st.info("""
            **🎯 Propriedades Principais:**
            
            1. O limite é **único** (se existe)
            2. Para polinômios: **substitua diretamente**
            3. Não precisa de aproximações!
            """)

        with col2:
            st.success("""
            **✅ Fórmula Mágica:**
            
            $$\\lim_{x \\to a} P(x) = P(a)$$
            
            Válida para **qualquer** função polinomial!
            """)

        st.markdown("---")

        st.markdown("""
        ### 💡 Dica Final
        
        Sempre que você encontrar um limite de uma função polinomial (sem frações, raízes ou outras complicações), 
        a vida fica fácil: **apenas substitua o valor e calcule!**
        
        Essa propriedade só não funciona quando temos **indeterminações** (como $\\frac{0}{0}$) ou 
        funções que **não são contínuas** no ponto.
        """)

        st.subheader("⚠️ Exemplo de Indeterminação")

        st.markdown("""
        Calcular: $\\lim_{x \\to 1} \\frac{x^2 - 1}{x - 1}$
        
        Este é um caso **especial** onde a substituição direta **não funciona**!
        """)

        col_erro, col_correto = st.columns(2)

        with col_erro:
            st.error("❌ **Com ERRO - Substituição Direta:**")
            with st.expander("**💻 Código Python (ERRADO):**"):
                st.code(dedent("""
                    # Tentando calcular diretamente em x = 1
                    def f(x):
                        return (x**2 - 1) / (x - 1)
                    
                    x = 1
                    resultado = f(x)  # Isso dá ERRO!
                    print(f"Resultado: {resultado}")
                    
                    # Saída:
                    # ZeroDivisionError: division by zero
                    # 
                    # Por quê?
                    # f(1) = (1² - 1) / (1 - 1) = 0/0
                    # Indeterminação!
                    """), language="python")

        with col_correto:
            st.success("✅ **Sem ERRO - Aproximação:**")
            with st.expander("**💻 Código Python (CORRETO):**"):
                st.code(dedent("""
                    # Calcular valores PRÓXIMOS de x = 1
                    def f(x):
                        return (x**2 - 1) / (x - 1)
                    
                    # Valores se aproximando de 1
                    valores_x = [0.9, 0.99, 0.999, 1.001, 1.01, 1.1]
                    
                    print("x        | f(x)")
                    print("-----------------")
                    for x in valores_x:
                        print(f"{x:.3f}   | {f(x):.5f}")
                    
                    # Saída:
                    # x        | f(x)
                    # -----------------
                    # 0.900   | 1.90000
                    # 0.990   | 1.99000
                    # 0.999   | 1.99900
                    # 1.001   | 2.00100
                    # 1.010   | 2.01000
                    # 1.100   | 2.10000
                    #
                    # Conclusão: lim (x→1) f(x) = 2
                    """), language="python")

        st.markdown("""
        **📚 Explicação Matemática:**
        
        Podemos **fatorar** o numerador:
        """)

        st.latex(
            r"\frac{x^2 - 1}{x - 1} = \frac{(x+1)(x-1)}{x-1} = x + 1, \quad \text{para } x \neq 1")

        st.markdown("""
        Agora **sim** podemos substituir:
        """)

        st.latex(r"\lim_{x \to 1} (x + 1) = 1 + 1 = 2")

        st.info(
            "💡 **Moral da história:** Quando encontrar $\\frac{0}{0}$, procure simplificar a função antes de calcular o limite!")

    with tab2:
        st.header("⚙️ Propriedades Operacionais")

        st.markdown("""
        Estas propriedades permitem **decompor limites complexos** em limites mais simples.
        
        Considere que $\\lim_{x \\to a} f(x)$ e $\\lim_{x \\to a} g(x)$ existem.
        """)

        st.divider()

        # a) Limite da soma
        with st.expander("➕ **a) Limite da Soma (ou Diferença)**"):
            st.markdown("""
            ### Fórmula:
            """)

            st.latex(
                r"\lim_{x \to a} [f(x) \pm g(x)] = \lim_{x \to a} f(x) \pm \lim_{x \to a} g(x)")

            st.success("📌 **Regra:** O limite da soma é a soma dos limites.")

            st.markdown("""
            **Explicação:**
            
            Você pode calcular o limite de cada função separadamente e depois somar (ou subtrair) os resultados.
            
            **Exemplo prático:**
            """)

            st.latex(
                r"\lim_{x \to 2} (3x + x^2) = \lim_{x \to 2} 3x + \lim_{x \to 2} x^2 = 6 + 4 = 10")

        # b) Limite de constante vezes função
        with st.expander("✖️ **b) Limite de uma Constante vezes a Função**"):
            st.markdown("""
            ### Fórmula:
            """)

            st.latex(
                r"\lim_{x \to a} [c \cdot f(x)] = c \cdot \lim_{x \to a} f(x)")

            st.success("📌 **Regra:** A constante pode 'sair' do limite.")

            st.markdown("""
            **Explicação:**
            
            Quando você tem uma constante multiplicando uma função, pode colocar essa constante para fora do limite.
            
            **Exemplo prático:**
            """)

            st.latex(
                r"\lim_{x \to 3} (5 \cdot x^2) = 5 \cdot \lim_{x \to 3} x^2 = 5 \cdot 9 = 45")

        # c) Limite do produto e quociente
        with st.expander("🔢 **c) Limite do Produto (ou Quociente)**"):
            st.markdown("""
            ### Produto:
            """)

            st.latex(
                r"\lim_{x \to a} [f(x) \cdot g(x)] = \lim_{x \to a} f(x) \cdot \lim_{x \to a} g(x)")

            st.success(
                "📌 **Regra:** O limite do produto é o produto dos limites.")

            st.markdown("""
            ### Quociente:
            """)

            st.latex(
                r"\lim_{x \to a} \left[\frac{f(x)}{g(x)}\right] = \frac{\lim_{x \to a} f(x)}{\lim_{x \to a} g(x)}, \quad \text{se } \lim_{x \to a} g(x) \neq 0")

            st.warning(
                "📌 **Atenção:** No quociente, o limite do denominador não pode ser zero!")

            st.markdown("""
            **Exemplo de produto:**
            """)

            st.latex(
                r"\lim_{x \to 2} (x \cdot x^2) = \lim_{x \to 2} x \cdot \lim_{x \to 2} x^2 = 2 \cdot 4 = 8")

            st.markdown("""
            **Exemplo de quociente:**
            """)

            st.latex(
                r"\lim_{x \to 4} \frac{x^2}{x} = \frac{\lim_{x \to 4} x^2}{\lim_{x \to 4} x} = \frac{16}{4} = 4")

        # d) Limite de potência
        with st.expander("📊 **d) Limite de uma Potência**"):
            st.markdown("""
            ### Fórmula:
            """)

            st.latex(
                r"\lim_{x \to a} [f(x)]^n = \left[\lim_{x \to a} f(x)\right]^n")

            st.success("📌 **Regra:** O expoente pode ficar fora do limite.")

            st.markdown("""
            **Explicação:**
            
            Você pode primeiro calcular o limite da função e depois aplicar o expoente.
            
            **Exemplo prático:**
            """)

            st.latex(
                r"\lim_{x \to 2} (x + 1)^3 = \left[\lim_{x \to 2} (x + 1)\right]^3 = 3^3 = 27")

        st.divider()

        st.info("""
        ### 🎯 Resumo das Propriedades Operacionais
        
        Essas propriedades são **ferramentas poderosas** que permitem:
        - Dividir problemas complexos em partes simples
        - Trabalhar com cada termo separadamente
        - Combinar os resultados no final
        
        **Lembre-se:** Todas essas propriedades assumem que os limites individuais **existem**!
        """)

    with tab3:
        st.header("🔬 Propriedades Avançadas")

        st.markdown("""
        Estas propriedades envolvem **funções especiais** como raízes, logaritmos e trigonométricas.
        
        Considere que $\\lim_{x \\to a} f(x)$ existe.
        """)

        st.divider()

        # e) Limite da raiz
        with st.expander("√ **e) Limite da Raiz**"):
            st.markdown("""
            ### Fórmula:
            """)

            st.latex(
                r"\lim_{x \to a} \sqrt[n]{f(x)} = \sqrt[n]{\lim_{x \to a} f(x)}")

            st.success("📌 **Regra:** O limite pode entrar na raiz.")

            st.warning("""
            📌 **Atenção:** O valor dentro da raiz deve fazer sentido!
            - Se $n$ é par (raiz quadrada, quarta, etc.), o limite de $f(x)$ deve ser $\\geq 0$
            - Se $n$ é ímpar, qualquer valor é válido
            """)

            st.markdown("""
            **Exemplo com raiz quadrada:**
            """)

            st.latex(
                r"\lim_{x \to 5} \sqrt{x + 4} = \sqrt{\lim_{x \to 5} (x + 4)} = \sqrt{9} = 3")

            st.markdown("""
            **Exemplo com raiz cúbica:**
            """)

            st.latex(
                r"\lim_{x \to 3} \sqrt[3]{x^3 - 1} = \sqrt[3]{\lim_{x \to 3} (x^3 - 1)} = \sqrt[3]{26}")

        # f) Limite do logaritmo
        with st.expander("📈 **f) Limite do Logaritmo Natural**"):
            st.markdown("""
            ### Fórmula:
            """)

            st.latex(
                r"\lim_{x \to a} \ln(f(x)) = \ln\left(\lim_{x \to a} f(x)\right)")

            st.success("📌 **Regra:** O limite pode entrar no logaritmo.")

            st.warning(
                "📌 **Condição obrigatória:** $\\lim_{x \\to a} f(x) > 0$ (deve ser positivo!)")

            st.markdown("""
            **Explicação:**
            
            O logaritmo só existe para valores positivos, então o limite de $f(x)$ deve ser maior que zero.
            
            **Exemplo prático:**
            """)

            st.latex(
                r"\lim_{x \to 2} \ln(x^2 + 1) = \ln\left(\lim_{x \to 2} (x^2 + 1)\right) = \ln(5)")

        # g) Limite do seno
        with st.expander("〰️ **g) Limite das Funções Trigonométricas**"):
            st.markdown("""
            ### Fórmula para Seno:
            """)

            st.latex(
                r"\lim_{x \to a} \sin(f(x)) = \sin\left(\lim_{x \to a} f(x)\right)")

            st.success("📌 **Regra:** O limite pode entrar na função seno.")

            st.markdown("""
            ### Outras funções trigonométricas:
            
            O mesmo vale para:
            - **Cosseno:** $\\lim_{x \\to a} \\cos(f(x)) = \\cos\\left(\\lim_{x \\to a} f(x)\\right)$
            - **Tangente:** $\\lim_{x \\to a} \\tan(f(x)) = \\tan\\left(\\lim_{x \\to a} f(x)\\right)$ (quando existir)
            """)

            st.markdown("""
            **Exemplo prático:**
            """)

            st.latex(
                r"\lim_{x \to \frac{\pi}{6}} \sin(2x) = \sin\left(\lim_{x \to \frac{\pi}{6}} 2x\right) = \sin\left(\frac{\pi}{3}\right) = \frac{\sqrt{3}}{2}")

        # h) Limite da exponencial
        with st.expander("📉 **h) Limite da Função Exponencial**"):
            st.markdown("""
            ### Fórmula:
            """)

            st.latex(r"\lim_{x \to a} e^{f(x)} = e^{\lim_{x \to a} f(x)}")

            st.success("📌 **Regra:** O limite entra no expoente normalmente.")

            st.markdown("""
            **Explicação:**
            
            A função exponencial é contínua em todos os pontos, então o limite pode ser calculado no expoente.
            
            **Exemplo prático:**
            """)

            st.latex(
                r"\lim_{x \to 0} e^{2x + 1} = e^{\lim_{x \to 0} (2x + 1)} = e^1 = e")

            st.markdown("""
            **Outro exemplo:**
            """)

            st.latex(r"\lim_{x \to 2} e^{x^2} = e^{\lim_{x \to 2} x^2} = e^4")

        st.divider()

        st.info("""
        ### 🎯 Resumo das Propriedades Avançadas
        
        Estas propriedades são especialmente úteis quando trabalhamos com:
        - **Raízes:** Verifique sempre se o valor é válido (não negativo para raízes pares)
        - **Logaritmos:** O argumento deve ser positivo
        - **Trigonométricas:** Funcionam como funções contínuas
        - **Exponenciais:** Sempre definidas e contínuas
        
        **Dica importante:** Sempre verifique as **condições de existência** antes de aplicar essas propriedades!
        """)

    with tab4:
        st.header("🎯 Teorema do Confronto")

        st.markdown("""
        O **Teorema do Confronto** é uma ferramenta poderosa para calcular limites de funções que oscilam 
        ou são difíceis de calcular diretamente. A ideia é "prender" a função entre duas outras funções 
        cujos limites conhecemos.
        """)

        st.divider()

        # Parte 1 - Formal
        st.subheader("📘 Parte 1 - Abordagem Formal")

        with st.expander("📐 **Enunciado do Teorema**"):
            st.markdown("""
            ### Definição Matemática
            
            Se $f(x) \\leq g(x) \\leq h(x)$ para todo $x$ em um intervalo aberto contendo $a$, 
            
            e se
            """)

            st.latex(r"\lim_{x \to a} f(x) = \lim_{x \to a} h(x) = L")

            st.markdown("""
            então
            """)

            st.latex(r"\lim_{x \to a} g(x) = L")

            st.success("""
            **💡 Em palavras simples:**
            
            Se uma função $g(x)$ está sempre "espremida" entre duas outras funções $f(x)$ e $h(x)$, 
            e se essas duas funções das extremidades tendem ao **mesmo limite** $L$, 
            então a função do meio $g(x)$ também **deve** tender para $L$.
            
            É como um sanduíche: se o pão de cima e o pão de baixo vão para o mesmo lugar, 
            o recheio do meio vai junto!
            """)

        st.markdown("""
        ### 📝 Exemplo Resolvido (Método Formal)
        
        Calcular: $\\lim_{x \\to 0} x^2 \\cdot |\\sin(1/x)|$
        """)

        with st.expander("**Passo 1: Analisar a função seno**"):
            st.markdown("""
            ### Propriedade fundamental do seno
            
            O seno de qualquer ângulo $\\theta$ está **sempre** no intervalo $[-1, 1]$:
            """)

            st.latex(r"-1 \leq \sin(\theta) \leq 1")

            st.markdown("""
            No nosso caso, $\\theta = \\frac{1}{x}$, então:
            """)

            st.latex(r"-1 \leq \sin(1/x) \leq 1")

            st.info("""
            📊 **Visualize:** O gráfico de $y = \\sin(x)$ oscila constantemente entre -1 e 1, 
            como uma onda que nunca ultrapassa essas alturas.
            """)

        with st.expander("**Passo 2: Aplicar o valor absoluto**"):
            st.markdown("""
            Tomando o valor absoluto de todos os lados da desigualdade:
            """)

            st.latex(r"0 \leq |\sin(1/x)| \leq 1")

            st.markdown("""
            **Por quê?**
            - O valor absoluto de qualquer número entre -1 e 1 fica entre 0 e 1
            - $|\\sin(\\theta)|$ nunca é negativo (é sempre $\\geq 0$)
            - $|\\sin(\\theta)|$ nunca ultrapassa 1
            """)

        with st.expander("**Passo 3: Multiplicar por $x^2$**"):
            st.markdown("""
            Como $x^2 \\geq 0$ (sempre positivo), podemos multiplicar toda a desigualdade por $x^2$:
            """)

            st.latex(r"0 \leq x^2 |\sin(1/x)| \leq x^2")

            st.markdown("""
            Agora temos nossa função "espremida" (sanduíche):
            - **Função de baixo:** $f(x) = 0$
            - **Função do meio:** $g(x) = x^2|\\sin(1/x)|$ ← **nossa função!**
            - **Função de cima:** $h(x) = x^2$
            """)

        with st.expander("**Passo 4: Calcular os limites das extremidades**"):
            st.markdown("""
            ### Limite da função de baixo:
            """)

            st.latex(r"\lim_{x \to 0} 0 = 0")

            st.markdown("""
            ### Limite da função de cima:
            """)

            st.latex(r"\lim_{x \to 0} x^2 = 0^2 = 0")

            st.success("""
            ✅ **Ambos os limites são iguais a 0!**
            
            Pelo Teorema do Confronto, a função do meio também deve ter limite igual a 0.
            """)

        with st.expander("**Passo 5: Conclusão**"):
            st.markdown("""
            ### Resultado Final:
            """)

            st.latex(r"\lim_{x \to 0} x^2 |\sin(1/x)| = 0")

            st.success("""
            ✅ **Provado pelo Teorema do Confronto!**
            
            A função $x^2|\\sin(1/x)|$ está presa entre 0 e $x^2$, e ambos tendem a 0 quando $x \\to 0$.
            """)

        st.divider()

        # Parte 2 - Intuitiva
        st.subheader("📗 Parte 2 - Abordagem Intuitiva")

        st.markdown("""
        ### 🤔 Por que não podemos simplesmente separar o limite?
        
        Você pode se perguntar: por que não fazer assim?
        """)

        st.latex(
            r"\lim_{x \to 0} x^2 \cdot |\sin(1/x)| = \lim_{x \to 0} x^2 \cdot \lim_{x \to 0} |\sin(1/x)|")

        st.error("""
        ❌ **Isso NÃO funciona!**
        
        O problema é que $\\lim_{x \\to 0} \\sin(1/x)$ **não existe**.
        
        Quando $x \\to 0$, o valor $\\frac{1}{x}$ cresce muito (tende ao infinito), 
        fazendo $\\sin(1/x)$ oscilar infinitamente rápido entre -1 e 1, sem convergir para nenhum valor.
        """)

        st.markdown("""
        ### 💡 A Ideia Intuitiva
        
        Pense no que está acontecendo:
        """)

        col_int1, col_int2 = st.columns(2)

        with col_int1:
            st.info("""
            **📉 O que acontece com $x^2$?**
            
            Quando $x \\to 0$:
            - $x = 0.1 \\Rightarrow x^2 = 0.01$
            - $x = 0.01 \\Rightarrow x^2 = 0.0001$
            - $x = 0.001 \\Rightarrow x^2 = 0.000001$
            
            $x^2$ fica **cada vez menor**, tendendo a zero rapidamente!
            """)

        with col_int2:
            st.warning("""
            **〰️ O que acontece com $|\\sin(1/x)|$?**
            
            Quando $x \\to 0$:
            - $|\\sin(1/x)|$ oscila entre 0 e 1
            - Oscila muito rápido
            - Mas **nunca** passa de 1
            - E **nunca** fica negativo
            
            Está **limitado** no intervalo $[0, 1]$!
            """)

        st.success("""
        ### 🎯 Conclusão Intuitiva
        
        **O resultado é:**
        
        > Um número **muito pequeno** ($x^2 \\to 0$) 
        > 
        > multiplicado por 
        > 
        > algo **limitado** ($|\\sin(1/x)| \\leq 1$) 
        > 
        > = **zero**
        
        É como multiplicar um número minúsculo por algo que não passa de 1: o resultado é sempre minúsculo!
        
        Formalmente:
        """)

        st.latex(r"\lim_{x \to 0} x^2 |\sin(1/x)| = 0")

        st.divider()

        # Parte teórica essencial
        st.subheader("📐 Teoria Essencial: O Intervalo do Seno")

        st.markdown("""
        O seno é definido no **círculo trigonométrico** (círculo de raio 1). 
        Como o raio é 1, o seno (altura no círculo) sempre fica entre -1 e 1:
        """)

        st.latex(r"\sin(\theta) \in [-1, 1]")

        # Gráfico interativo do círculo trigonométrico
        st.markdown("### 🔵 Visualização Interativa do Círculo Trigonométrico")

        angulo_graus = st.slider(
            "Ajuste o ângulo (em graus):",
            min_value=0,
            max_value=3600,
            value=45,
            step=15,
            help="Veja como o seno varia conforme o ângulo muda"
        )

        angulo_rad = np.radians(angulo_graus)

        # Criar o círculo e o ponto
        fig_circ, ax_circ = plt.subplots(figsize=(8, 8))

        # Desenhar o círculo unitário
        theta_circle = np.linspace(0, 2*np.pi, 100)
        x_circle = np.cos(theta_circle)
        y_circle = np.sin(theta_circle)
        ax_circ.plot(x_circle, y_circle, 'b-', linewidth=2,
                     label='Círculo Unitário (raio = 1)')

        # Ponto no círculo
        x_ponto = np.cos(angulo_rad)
        y_ponto = np.sin(angulo_rad)
        ax_circ.plot(x_ponto, y_ponto, 'ro', markersize=15,
                     label=f'Ponto ({x_ponto:.2f}, {y_ponto:.2f})', zorder=5)

        # Linha do centro até o ponto (raio)
        ax_circ.plot([0, x_ponto], [0, y_ponto], 'r-', linewidth=2, alpha=0.7)

        # Destacar o seno (altura - linha vertical)
        ax_circ.plot([x_ponto, x_ponto], [0, y_ponto], 'g-',
                     linewidth=3, label=f'sen({angulo_graus}°) = {y_ponto:.3f}')
        ax_circ.plot([x_ponto, x_ponto], [0, y_ponto], 'go', markersize=8)

        # Destacar o cosseno (linha horizontal)
        ax_circ.plot([0, x_ponto], [0, 0], 'orange', linewidth=2, linestyle='--',
                     alpha=0.7, label=f'cos({angulo_graus}°) = {x_ponto:.3f}')

        # Linhas de referência
        ax_circ.axhline(y=0, color='k', linewidth=0.5)
        ax_circ.axvline(x=0, color='k', linewidth=0.5)
        ax_circ.axhline(y=1, color='r', linewidth=1,
                        linestyle=':', alpha=0.5, label='Máximo: sen = 1')
        ax_circ.axhline(y=-1, color='r', linewidth=1,
                        linestyle=':', alpha=0.5, label='Mínimo: sen = -1')

        # Configurações do gráfico
        ax_circ.set_xlim(-1.5, 1.5)
        ax_circ.set_ylim(-1.5, 1.5)
        ax_circ.set_aspect('equal')
        ax_circ.grid(True, alpha=0.3)
        ax_circ.legend(loc='upper right', fontsize=9)
        ax_circ.set_title(
            f'Círculo Trigonométrico - Ângulo: {angulo_graus}°', fontsize=14, weight='bold')
        ax_circ.set_xlabel('x (cosseno)', fontsize=11)
        ax_circ.set_ylabel('y (seno)', fontsize=11)

        st.pyplot(fig_circ)
        plt.close()

        col_info1, col_info2 = st.columns(2)

        with col_info1:
            st.info(f"""
            **📏 Medidas atuais:**
            - Ângulo: {angulo_graus}° ({angulo_rad:.3f} rad)
            - **Seno (altura):** {y_ponto:.3f}
            - Cosseno (largura): {x_ponto:.3f}
            """)

        with col_info2:
            st.success("""
            **✅ Observe que:**
            - O seno NUNCA passa de 1
            - O seno NUNCA fica abaixo de -1
            - O seno é a linha verde vertical
            """)

        st.success("""
        ### ✅ Por que isso é importante?
        
        O fato de $|\\sin(1/x)| \\leq 1$ garante que:
        1. A função está **limitada** (não vai ao infinito)
        2. Podemos criar a desigualdade: $0 \\leq x^2|\\sin(1/x)| \\leq x^2$
        3. O Teorema do Confronto funciona!
        """)

        with st.expander("**💻 Código Python - Visualizando o Comportamento**"):
            st.code(dedent("""
                import numpy as np
                import matplotlib.pyplot as plt
                
                # Criar valores de x próximos de 0 (evitando exatamente 0)
                x_pos = np.linspace(0.01, 0.5, 500)
                x_neg = np.linspace(-0.5, -0.01, 500)
                x = np.concatenate([x_neg, x_pos])
                
                # Calcular as três funções
                f_baixo = np.zeros_like(x)  # f(x) = 0
                g_meio = x**2 * np.abs(np.sin(1/x))  # nossa função
                h_cima = x**2  # h(x) = x²
                
                # Plotar
                plt.figure(figsize=(10, 6))
                plt.plot(x, f_baixo, 'b-', label='f(x) = 0 (limite inferior)', linewidth=2)
                plt.plot(x, h_cima, 'r-', label='h(x) = x² (limite superior)', linewidth=2)
                plt.plot(x, g_meio, 'g-', label='g(x) = x²|sin(1/x)| (função)', linewidth=1, alpha=0.7)
                
                plt.axhline(y=0, color='k', linestyle='--', alpha=0.3)
                plt.axvline(x=0, color='k', linestyle='--', alpha=0.3)
                plt.xlabel('x')
                plt.ylabel('y')
                plt.title('Teorema do Confronto: g(x) espremida entre f(x) e h(x)')
                plt.legend()
                plt.grid(True, alpha=0.3)
                plt.ylim(-0.05, 0.3)
                plt.show()
                
                # Verificar valores próximos de 0
                print("Valores próximos de x = 0:")
                print("x        | g(x) = x²|sin(1/x)|")
                print("-----------------------------------")
                for val_x in [0.1, 0.01, 0.001, 0.0001]:
                    val_g = val_x**2 * abs(np.sin(1/val_x))
                    print(f"{val_x:.4f}  | {val_g:.10f}")
                
                print("\\nConclusão: g(x) → 0 quando x → 0")
                
                # Saída:
                # Valores próximos de x = 0:
                # x        | g(x) = x²|sin(1/x)|
                # -----------------------------------
                # 0.1000  | 0.0054402111
                # 0.0100  | 0.0000506366
                # 0.0010  | 0.0000008268
                # 0.0001  | 0.0000000035
                #
                # Conclusão: g(x) → 0 quando x → 0
                """), language="python")

        st.info("""
        ### 🎓 Resumo Final - Teorema do Confronto
        
        **Quando usar o Teorema do Confronto:**
        - Quando a função **oscila** ou é difícil de calcular diretamente
        - Quando conseguimos "prender" a função entre duas outras funções mais simples
        - Especialmente útil com funções trigonométricas multiplicadas por funções que tendem a zero
        
        **Passos para aplicar:**
        1. Identifique as desigualdades que "prendem" sua função
        2. Calcule os limites das funções das extremidades
        3. Se os limites forem iguais, sua função tem o mesmo limite
        
        **Lembre-se:** $|\\sin(x)|$ e $|\\cos(x)|$ estão sempre no intervalo $[0, 1]$ - isso é fundamental!
        """)
