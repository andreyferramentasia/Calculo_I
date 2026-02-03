import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from textwrap import dedent


def show_definicao_limites():
    st.title("Definição Formal de Limites")

    # Introdução
    st.markdown("""
    O limite é um conceito fundamental no cálculo que descreve o comportamento de uma função 
    quando a variável independente se aproxima de um determinado valor.
    """)

    st.divider()

    # Definição formal
    st.header("📐 Definição Matemática")

    st.markdown("""
    Dizemos que o **limite de $f(x)$ quando $x$ tende a $a$ é $L$**, e escrevemos:
    """)

    st.latex(r"\lim_{x \to a} f(x) = L")

    st.markdown("""
    Se para todo $\\varepsilon > 0$ (epsilon, número positivo arbitrariamente pequeno), 
    existe um $\\delta > 0$ (delta) tal que:
    """)

    st.latex(r"0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon")

    with st.expander("🔍 **O que isso significa na prática?**"):
        st.markdown("""
        - **$x \\to a$**: $x$ se aproxima de $a$ (mas não é igual a $a$)
        - **$f(x) \\to L$**: os valores de $f(x)$ se aproximam de $L$
        - **$\\delta$** (delta): distância permitida de $x$ até $a$ no eixo horizontal
        - **$\\varepsilon$** (epsilon): distância permitida de $f(x)$ até $L$ no eixo vertical
        - **Importante**: O limite **NÃO depende** do valor de $f(a)$!
        """)

    st.divider()

    # Visualização Interativa
    st.header("🎮 Visualização Interativa: Tipos de Continuidade")

    st.markdown("""
    Ajuste os controles abaixo para explorar os **três casos** de continuidade:
    - **🔴 Bolinha Fechada**: quando f(a) = L (função contínua)
    - **⚪ Bolinha Aberta**: quando f(a) não existe mas L existe (buraco)
    - **❌ Ponto Fora**: quando f(a) existe mas f(a) ≠ L (salto)
    """)

    col_ctrl1, col_ctrl2, col_ctrl3 = st.columns(3)

    with col_ctrl1:
        a_interativo = st.slider(
            "Posição horizontal do ponto (a)",
            min_value=0.5,
            max_value=3.5,
            value=2.0,
            step=0.1,
            help="Move o ponto horizontalmente no eixo x"
        )

    with col_ctrl2:
        delta_interativo = st.slider(
            "Delta (δ) - distância horizontal",
            min_value=0.1,
            max_value=1.0,
            value=0.5,
            step=0.05,
            help="Controla a largura da faixa verde ao redor de 'a'"
        )

    with col_ctrl3:
        epsilon_interativo = st.slider(
            "Epsilon (ε) - distância vertical",
            min_value=0.1,
            max_value=1.5,
            value=0.6,
            step=0.05,
            help="Controla a altura da faixa azul ao redor de 'L'"
        )

    tipo_ponto = st.radio(
        "Tipo de ponto em x = a",
        options=["🔴 Bolinha Fechada (f(a) = L)",
                 "⚪ Bolinha Aberta (f(a) não existe)",
                 "❌ Ponto Fora (f(a) ≠ L)"],
        help="Escolha o tipo de descontinuidade",
    )

    # Calcular L baseado na função
    def func_interativa(x):
        return 0.5 * x + 2

    L_interativo = func_interativa(a_interativo)

    # Se for ponto fora, permitir ajustar f(a)
    if "Ponto Fora" in tipo_ponto:
        f_a_interativo = st.slider(
            "Posição vertical de f(a)",
            min_value=0.5,
            max_value=5.0,
            value=min(L_interativo + 1.5, 5.0),
            step=0.1,
            help="Ajuste onde o ponto realmente está (diferente do limite)"
        )
    else:
        f_a_interativo = L_interativo

    # Criar gráfico interativo
    fig_int, ax_int = plt.subplots(figsize=(10, 7))

    # Plotar a função
    x_plot = np.linspace(0, 4, 500)
    y_plot = func_interativa(x_plot)

    if "Bolinha Aberta" in tipo_ponto:
        # Dividir o gráfico com um buraco
        x_left_plot = x_plot[x_plot < a_interativo - 0.02]
        x_right_plot = x_plot[x_plot > a_interativo + 0.02]
        ax_int.plot(x_left_plot, func_interativa(x_left_plot),
                    'b-', linewidth=2.5, label='f(x) = 0.5x + 2')
        ax_int.plot(x_right_plot, func_interativa(
            x_right_plot), 'b-', linewidth=2.5)
    else:
        ax_int.plot(x_plot, y_plot, 'b-', linewidth=2.5,
                    label='f(x) = 0.5x + 2')

    # Plotar o ponto baseado no tipo
    if "Bolinha Fechada" in tipo_ponto:
        # Bolinha fechada - função definida e igual ao limite
        ax_int.plot(a_interativo, L_interativo, 'ro', markersize=16,
                    markeredgecolor='red', markeredgewidth=2, zorder=10,
                    label=f'f(a) = L = {L_interativo:.2f} ✓')
        tipo_desc = "Função Contínua"
        cor_titulo = 'green'

    elif "Bolinha Aberta" in tipo_ponto:
        # Bolinha aberta - função não definida, mas limite existe
        ax_int.plot(a_interativo, L_interativo, 'o', markersize=16,
                    markerfacecolor='white', markeredgecolor='red',
                    markeredgewidth=3, zorder=10,
                    label=f'f(a) não existe, mas L = {L_interativo:.2f}')
        tipo_desc = "Descontinuidade Removível (Buraco)"
        cor_titulo = 'orange'

    else:  # Ponto Fora
        # Bolinha aberta no limite
        ax_int.plot(a_interativo, L_interativo, 'o', markersize=14,
                    markerfacecolor='white', markeredgecolor='blue',
                    markeredgewidth=3, zorder=9,
                    label=f'Limite L = {L_interativo:.2f}')
        # Bolinha fechada em f(a)
        ax_int.plot(a_interativo, f_a_interativo, 'ro', markersize=16,
                    markeredgecolor='red', markeredgewidth=2, zorder=10,
                    label=f'f(a) = {f_a_interativo:.2f} ✓')
        # Seta mostrando o salto
        if abs(f_a_interativo - L_interativo) > 0.1:
            ax_int.annotate('', xy=(a_interativo, f_a_interativo),
                            xytext=(a_interativo, L_interativo),
                            arrowprops=dict(arrowstyle='<->', color='red', lw=2.5))
            ax_int.text(a_interativo + 0.15, (L_interativo + f_a_interativo)/2,
                        'Salto', fontsize=11, color='red', weight='bold',
                        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
        tipo_desc = "Descontinuidade por Salto"
        cor_titulo = 'red'

    # Linhas de referência
    ax_int.axvline(x=a_interativo, color='gray',
                   linestyle='--', linewidth=1.5, alpha=0.5)
    ax_int.axhline(y=L_interativo, color='gray',
                   linestyle='--', linewidth=1.5, alpha=0.5)

    if "Ponto Fora" in tipo_ponto:
        ax_int.axhline(y=f_a_interativo, color='red',
                       linestyle=':', linewidth=1.5, alpha=0.5)

    # Região epsilon-delta - SEMPRE MOSTRAR
    # Faixa delta (vertical - verde)
    ax_int.axvspan(a_interativo - delta_interativo, a_interativo + delta_interativo,
                   alpha=0.2, color='green', label=f'δ = {delta_interativo:.2f}', zorder=1)
    ax_int.axvline(x=a_interativo - delta_interativo,
                   color='green', linestyle=':', linewidth=1.5)
    ax_int.axvline(x=a_interativo + delta_interativo,
                   color='green', linestyle=':', linewidth=1.5)

    # Faixa epsilon (horizontal - azul)
    ax_int.axhspan(L_interativo - epsilon_interativo, L_interativo + epsilon_interativo,
                   alpha=0.2, color='blue', label=f'ε = {epsilon_interativo:.2f}', zorder=1)
    ax_int.axhline(y=L_interativo - epsilon_interativo,
                   color='blue', linestyle=':', linewidth=1.5)
    ax_int.axhline(y=L_interativo + epsilon_interativo,
                   color='blue', linestyle=':', linewidth=1.5)

    # Anotações epsilon e delta
    ax_int.text(a_interativo - delta_interativo, -0.15, f'a-δ', fontsize=10,
                ha='center', color='green', weight='bold')
    ax_int.text(a_interativo + delta_interativo, -0.15, f'a+δ', fontsize=10,
                ha='center', color='green', weight='bold')
    ax_int.text(0.05, L_interativo - epsilon_interativo, f'L-ε', fontsize=10,
                va='center', color='blue', weight='bold')
    ax_int.text(0.05, L_interativo + epsilon_interativo, f'L+ε', fontsize=10,
                va='center', color='blue', weight='bold')

    # Anotações principais
    ax_int.text(a_interativo, -0.45, f'a = {a_interativo:.1f}', fontsize=13, ha='center',
                bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8))
    ax_int.text(4.0, L_interativo, f'L = {L_interativo:.2f}', fontsize=12, va='center',
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))

    if "Ponto Fora" in tipo_ponto and abs(f_a_interativo - L_interativo) > 0.1:
        ax_int.text(4.0, f_a_interativo, f'f(a) = {f_a_interativo:.2f}', fontsize=12, va='center',
                    bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.8))

    ax_int.set_xlabel('x', fontsize=13)
    ax_int.set_ylabel('f(x)', fontsize=13)
    ax_int.set_title(f'{tipo_desc} em x = {a_interativo:.1f}',
                     fontsize=15, weight='bold', color=cor_titulo)
    ax_int.legend(loc='upper left', fontsize=10)
    ax_int.grid(True, alpha=0.3)
    ax_int.set_xlim(-0.2, 4.5)
    ax_int.set_ylim(-0.6, 5.5)

    st.pyplot(fig_int)
    plt.close()

    # Explicação do caso atual
    if "Bolinha Fechada" in tipo_ponto:
        st.success(
            f"✅ **Função Contínua**: $f({a_interativo:.1f}) = {L_interativo:.2f} = L$ → A função está definida no ponto e é igual ao limite!")
        st.info("📝 Este é o caso ideal: a função é contínua em $x = a$.")

    elif "Bolinha Aberta" in tipo_ponto:
        st.warning(
            f"⚪ **Buraco na Função**: $f({a_interativo:.1f})$ não existe, mas $\\lim_{{x \\to {a_interativo:.1f}}} f(x) = {L_interativo:.2f}$")
        st.info("📝 O limite existe, mas a função tem um buraco removível no ponto. Podemos 'tapar' o buraco definindo $f(a) = L$.")

    else:  # Ponto Fora
        st.error(
            f"❌ **Descontinuidade por Salto**: $f({a_interativo:.1f}) = {f_a_interativo:.2f}$ mas $\\lim_{{x \\to {a_interativo:.1f}}} f(x) = {L_interativo:.2f}$")
        st.info(
            f"📝 A função 'salta' de {L_interativo:.2f} para {f_a_interativo:.2f}. O limite aponta para um valor, mas a função está em outro!")

    # Tabela de valores próximos
    st.markdown("### 📊 Valores Próximos ao Ponto")
    col_esq, col_meio, col_dir = st.columns(3)

    with col_esq:
        st.markdown("**→ Esquerda**")
        x_esq = [a_interativo - 0.1, a_interativo - 0.01]
        df_esq = pd.DataFrame({
            'x': [f"{val:.2f}" for val in x_esq],
            'f(x)': [f"{func_interativa(val):.3f}" for val in x_esq]
        })
        st.dataframe(df_esq, hide_index=True, use_container_width=True)

    with col_meio:
        st.markdown("**• Ponto a**")
        if "Bolinha Aberta" in tipo_ponto:
            val_ponto = "∄ (não existe)"
        elif "Ponto Fora" in tipo_ponto:
            val_ponto = f"{f_a_interativo:.3f}"
        else:
            val_ponto = f"{L_interativo:.3f}"

        df_meio = pd.DataFrame({
            'x': [f"{a_interativo:.2f}"],
            'f(x)': [val_ponto]
        })
        st.dataframe(df_meio, hide_index=True, use_container_width=True)

    with col_dir:
        st.markdown("**← Direita**")
        x_dir = [a_interativo + 0.01, a_interativo + 0.1]
        df_dir = pd.DataFrame({
            'x': [f"{val:.2f}" for val in x_dir],
            'f(x)': [f"{func_interativa(val):.3f}" for val in x_dir]
        })
        st.dataframe(df_dir, hide_index=True, use_container_width=True)

    st.divider()

    st.info("""
    ### 🎯 Resumo - Definição Formal de Limites
    
    **Conceitos fundamentais:**
    - O limite descreve o comportamento de $f(x)$ quando $x$ se aproxima de $a$
    - A definição $\\varepsilon$-$\\delta$ formaliza matematicamente a ideia de "aproximação"
    - O limite **não depende** do valor de $f(a)$ - apenas do comportamento ao redor de $a$
    
    **Três tipos de continuidade:**
    - **🔴 Função Contínua:** $f(a) = L$ → função definida e igual ao limite
    - **⚪ Buraco Removível:** $f(a)$ não existe, mas $\\lim_{x \\to a} f(x) = L$ existe
    - **❌ Descontinuidade por Salto:** $f(a)$ existe mas $f(a) \\neq L$
    
    **Importante:** Para que o limite exista, a função deve se aproximar do **mesmo valor** tanto pela esquerda quanto pela direita!
    """)
