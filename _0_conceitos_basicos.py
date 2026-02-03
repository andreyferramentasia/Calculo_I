import streamlit as st
from textwrap import dedent


def show_conceitos_basicos():
    st.title("Conceitos Básicos de Programação")
    st.write("Conteúdo introdutório sobre os conceitos básicos de programação.")

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["Variáveis", "Listas e Tuplas", "Dicionários", "Função for", "Funções"])

    with tab1:
        # Tipos de váriaveis
        st.header("🔤 Tipos de Variáveis")

        st.write("Em Python, temos diferentes tipos de variáveis:")

        st.code(dedent("""
            x = 'strings'  # String (texto) 
            y = 2          # Integer (número inteiro)
            z = 2.2        # Float (número decimal)
            k = True       # Boolean (verdadeiro/falso)
            """), language="python")

        st.divider()

        st.subheader(
            "🧪 Digite um valor e descubra o tipo da variável em Python:")

        user_input = st.text_input(
            "Digite um valor:", placeholder="Ex: 42, 3.14, Olá, True")

        def verify_type(value):
            if user_input:
                try:
                    # Tenta int
                    valor = int(user_input)
                    tipo = "int (número inteiro)"
                except ValueError:
                    try:
                        # Tenta float
                        valor = float(user_input)
                        tipo = "float (número decimal)"
                    except ValueError:
                        # Tenta boolean
                        if user_input.lower() in ['true', 'false']:
                            valor = user_input.lower() == 'true'
                            tipo = "bool (booleano)"
                        else:
                            # É string
                            valor = user_input
                            tipo = "str (texto/string)"
                return valor, tipo

        resultado = verify_type(user_input)
        if resultado:
            valor, tipo = resultado
            st.success(f"O valor digitado é do tipo: **{tipo}**")
            st.code(
                f"valor = {repr(valor)}\ntype(valor) = {type(valor).__name__}", language="python")

        st.divider()
        st.info(
            "💡 **Dica:** Python determina automaticamente o tipo da variável baseado no valor atribuído!")

        with tab2:
            st.header("📋 Listas e Tuplas")
            st.write(
                "Estruturas que armazenam múltiplos valores. A diferença principal: **listas podem ser modificadas**, **tuplas não!**")

            st.divider()

            with st.expander("▶ **Criar uma lista**"):
                st.write(
                    "Listas usam colchetes `[]` e podem ter qualquer tipo de dado:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana', 'laranja']
                    numeros = [1, 2, 3, 4, 5]
                    misturado = [1, 'texto', 3.14, True]
                    print(frutas)
                """).strip(), language="python")
                st.info("**Resultado:** ['maçã', 'banana', 'laranja']")

            with st.expander("▶ **Acessar elementos da lista**"):
                st.write("Use o índice (posição) começando do 0:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana', 'laranja']
                    print(frutas[0])  # Primeiro elemento
                    print(frutas[1])  # Segundo elemento
                    print(frutas[-1]) # Último elemento
                """).strip(), language="python")
                st.info("**Resultado:** maçã, banana, laranja")

            with st.expander("▶ **Adicionar elementos à lista**"):
                st.write(
                    "Use `.append()` para adicionar no final ou `.insert()` para posição específica:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana']
                    frutas.append('laranja')  # Adiciona no final
                    print(frutas)
                    
                    frutas.insert(1, 'uva')   # Adiciona na posição 1
                    print(frutas)
                """).strip(), language="python")
                st.info(
                    "**Resultado:** ['maçã', 'banana', 'laranja'] → ['maçã', 'uva', 'banana', 'laranja']")

            with st.expander("▶ **Remover elementos da lista**"):
                st.write("Várias formas de remover itens:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana', 'laranja', 'uva']
                    
                    frutas.remove('banana')  # Remove pelo valor
                    print(frutas)
                    
                    frutas.pop()             # Remove o último
                    print(frutas)
                    
                    frutas.pop(0)            # Remove pela posição
                    print(frutas)
                """).strip(), language="python")
                st.info("**Resultado:** Remove banana, depois uva, depois maçã")

            with st.expander("▶ **Tamanho e verificar se existe**"):
                st.write(
                    "Use `len()` para tamanho e `in` para verificar se existe:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana', 'laranja']
                    
                    print(len(frutas))           # Tamanho da lista
                    print('banana' in frutas)    # Verifica se existe
                    print('uva' in frutas)       # Verifica se existe
                """).strip(), language="python")
                st.info("**Resultado:** 3, True, False")

            with st.expander("▶ **Fatiar listas (slicing)**"):
                st.write("Pegue pedaços da lista usando `[início:fim]`:")
                st.code(dedent("""
                    numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                    
                    print(numeros[2:5])      # Do índice 2 até 4
                    print(numeros[:3])       # Do início até índice 2
                    print(numeros[7:])       # Do índice 7 até o fim
                    print(numeros[::2])      # De 2 em 2
                """).strip(), language="python")
                st.info(
                    "**Resultado:** [2, 3, 4], [0, 1, 2], [7, 8, 9], [0, 2, 4, 6, 8]")

            with st.expander("▶ **Tuplas - A lista imutável**"):
                st.write(
                    "Tuplas usam parênteses `()` e **não podem ser modificadas** após criadas:")
                st.code(dedent("""
                    coordenadas = (10, 20)
                    rgb = (255, 0, 128)
                    
                    print(coordenadas[0])    # Acessa como lista
                    print(rgb)
                    
                    # coordenadas[0] = 30    # Isso daria ERRO!
                """).strip(), language="python")
                st.info(
                    "**Resultado:** 10, (255, 0, 128). Tuplas são úteis para dados que não devem mudar!")

            with st.expander("▶ **Converter entre lista e tupla**"):
                st.write("Use `list()` e `tuple()` para converter:")
                st.code(dedent("""
                    minha_lista = [1, 2, 3]
                    minha_tupla = tuple(minha_lista)  # Lista → Tupla
                    print(minha_tupla)
                    
                    nova_lista = list(minha_tupla)    # Tupla → Lista
                    print(nova_lista)
                """).strip(), language="python")
                st.info("**Resultado:** (1, 2, 3), [1, 2, 3]")

        with tab3:
            st.header("📖 Dicionários")
            st.write("Dicionários armazenam pares **chave: valor**, como um dicionário real onde você procura uma palavra (chave) e encontra seu significado (valor).")

            st.divider()

            with st.expander("▶ **Criar um dicionário**"):
                st.write("Use chaves `{}` com pares `chave: valor`:")
                st.code(dedent("""
                    pessoa = {
                        'nome': 'João',
                        'idade': 25,
                        'cidade': 'São Paulo'
                    }
                    print(pessoa)
                """).strip(), language="python")
                st.info(
                    "**Resultado:** {'nome': 'João', 'idade': 25, 'cidade': 'São Paulo'}")

            with st.expander("▶ **Acessar valores**"):
                st.write("Use a chave entre colchetes ou `.get()`:")
                st.code(dedent("""
                    pessoa = {'nome': 'João', 'idade': 25}
                    
                    print(pessoa['nome'])        # Acesso direto
                    print(pessoa.get('idade'))   # Acesso com .get()
                    print(pessoa.get('email', 'Não cadastrado'))  # Com valor padrão
                """).strip(), language="python")
                st.info("**Resultado:** João, 25, Não cadastrado")

            with st.expander("▶ **Adicionar ou modificar valores**"):
                st.write("Simplesmente atribua um valor à chave:")
                st.code(dedent("""
                    pessoa = {'nome': 'João', 'idade': 25}
                    
                    pessoa['email'] = 'joao@email.com'  # Adiciona nova chave
                    pessoa['idade'] = 26                 # Modifica valor existente
                    
                    print(pessoa)
                """).strip(), language="python")
                st.info(
                    "**Resultado:** {'nome': 'João', 'idade': 26, 'email': 'joao@email.com'}")

            with st.expander("▶ **Remover itens**"):
                st.write("Use `del` ou `.pop()`:")
                st.code(dedent("""
                    pessoa = {'nome': 'João', 'idade': 25, 'cidade': 'São Paulo'}
                    
                    del pessoa['cidade']         # Remove pela chave
                    print(pessoa)
                    
                    idade = pessoa.pop('idade')  # Remove e retorna o valor
                    print(f"Idade removida: {idade}")
                    print(pessoa)
                """).strip(), language="python")
                st.info("**Resultado:** Remove cidade, depois idade")

            with st.expander("▶ **Verificar se chave existe**"):
                st.write("Use `in` para verificar se uma chave existe:")
                st.code(dedent("""
                    pessoa = {'nome': 'João', 'idade': 25}
                    
                    print('nome' in pessoa)      # Verifica se existe
                    print('email' in pessoa)     # Verifica se existe
                """).strip(), language="python")
                st.info("**Resultado:** True, False")

            with st.expander("▶ **Percorrer um dicionário (for)**"):
                st.write("Várias formas de iterar sobre dicionários:")
                st.code(dedent("""
                    pessoa = {'nome': 'João', 'idade': 25, 'cidade': 'SP'}
                    
                    # Apenas as chaves
                    for chave in pessoa:
                        print(chave)
                    
                    # Apenas os valores
                    for valor in pessoa.values():
                        print(valor)
                    
                    # Chaves e valores ao mesmo tempo
                    for chave, valor in pessoa.items():
                        print(f"{chave}: {valor}")
                """).strip(), language="python")
                st.info("**Resultado:** Mostra chaves, valores, ou ambos")

            with st.expander("▶ **Métodos úteis**"):
                st.write("Principais métodos de dicionários:")
                st.code(dedent("""
                    pessoa = {'nome': 'João', 'idade': 25}
                    
                    print(pessoa.keys())      # Todas as chaves
                    print(pessoa.values())    # Todos os valores
                    print(pessoa.items())     # Pares (chave, valor)
                    print(len(pessoa))        # Quantidade de itens
                    
                    pessoa.clear()            # Limpa o dicionário
                    print(pessoa)
                """).strip(), language="python")
                st.info(
                    "**Resultado:** dict_keys(['nome', 'idade']), dict_values(['João', 25]), etc.")

        with tab4:
            st.header("🔄 Laço de Repetição for")
            st.write(
                "O `for` é usado para repetir uma ação várias vezes. Vamos ver alguns exemplos práticos!")

            st.divider()

            with st.expander("▶ **Básico: Contar de 0 até 4**"):
                st.write("Quando você só quer repetir algo X vezes:")
                st.code(dedent("""
                    for i in range(5):
                        print(i)
                """).strip(), language="python")
                st.info("**Resultado:** 0, 1, 2, 3, 4")

            with st.expander("▶ **Escolher onde começar e terminar**"):
                st.write(
                    "Quer começar do 1 em vez de 0? Use dois números no `range()`:")
                st.code(dedent("""
                    for i in range(1, 6):
                        print(i)
                """).strip(), language="python")
                st.info("**Resultado:** 1, 2, 3, 4, 5")

            with st.expander("▶ **Pular números (de 2 em 2, de 3 em 3...)**"):
                st.write("Ótimo para números pares, ímpares, etc:")
                st.code(dedent("""
                    for i in range(1, 10, 2):
                        print(i)
                """).strip(), language="python")
                st.info("**Resultado:** 1, 3, 5, 7, 9 (só os ímpares!)")

            with st.expander("▶ **Contagem regressiva**"):
                st.write("Quer contar de trás pra frente? Use número negativo:")
                st.code(dedent("""
                    for i in range(10, 0, -1):
                        print(i)
                """).strip(), language="python")
                st.info("**Resultado:** 10, 9, 8, 7, 6, 5, 4, 3, 2, 1")

            with st.expander("▶ **Percorrer uma lista - Jeito simples**"):
                st.write("A forma mais fácil quando você só quer os valores:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana', 'laranja']
                    for fruta in frutas:
                        print(fruta)
                """).strip(), language="python")
                st.info("**Resultado:** maçã, banana, laranja")

            with st.expander("▶ **Ver a posição e o valor ao mesmo tempo**"):
                st.write(
                    "Use `enumerate()` quando precisar saber o índice também:")
                st.code(dedent("""
                    frutas = ['maçã', 'banana', 'laranja']
                    for i, fruta in enumerate(frutas):
                        print(f"Posição {i}: {fruta}")
                """).strip(), language="python")
                st.info(
                    "**Resultado:** Posição 0: maçã, Posição 1: banana, Posição 2: laranja")

            with st.expander("▶ **Acessar pelo índice (jeito mais trabalhoso)**"):
                st.write(
                    "Útil quando você precisa modificar a lista ou fazer operações complexas:")
                st.code(dedent("""
                    numeros = [10, 20, 30]
                    for i in range(len(numeros)):
                        print(f"Índice {i} tem o valor {numeros[i]}")
                """).strip(), language="python")
                st.info(
                    "**Resultado:** Índice 0 tem o valor 10, Índice 1 tem o valor 20, Índice 2 tem o valor 30")

        with tab5:
            st.header("🔧 Funções")
            st.write(
                "Funções são blocos de código reutilizáveis que executam uma tarefa específica. Pense nelas como 'mini-programas' dentro do seu programa!")

            st.divider()

            with st.expander("▶ **Criar uma função simples**"):
                st.write(
                    "Use a palavra-chave `def` seguida do nome da função e parênteses:")
                st.code(dedent("""
                    def saudacao():
                        print("Olá, bem-vindo!")
                    
                    # Chamar a função
                    saudacao()
                """).strip(), language="python")
                st.info("**Resultado:** Olá, bem-vindo!")

            with st.expander("▶ **Função com parâmetros**"):
                st.write(
                    "Funções podem receber valores (parâmetros) para trabalhar:")
                st.code(dedent("""
                    def saudacao_personalizada(nome):
                        print(f"Olá, {nome}! Como vai?")
                    
                    saudacao_personalizada("Maria")
                    saudacao_personalizada("João")
                """).strip(), language="python")
                st.info(
                    "**Resultado:** Olá, Maria! Como vai? / Olá, João! Como vai?")

            with st.expander("▶ **Função com múltiplos parâmetros**"):
                st.write("Você pode passar vários valores separados por vírgula:")
                st.code(dedent("""
                    def apresentacao(nome, idade, cidade):
                        print(f"{nome} tem {idade} anos e mora em {cidade}")
                    
                    apresentacao("Ana", 25, "São Paulo")
                    apresentacao("Carlos", 30, "Rio de Janeiro")
                """).strip(), language="python")
                st.info(
                    "**Resultado:** Ana tem 25 anos e mora em São Paulo / Carlos tem 30 anos e mora em Rio de Janeiro")

            with st.expander("▶ **Função que retorna valores**"):
                st.write(
                    "Use `return` para devolver um resultado que pode ser usado depois:")
                st.code(dedent("""
                    def soma(a, b):
                        resultado = a + b
                        return resultado
                    
                    total = soma(5, 3)
                    print(f"5 + 3 = {total}")
                    
                    print(f"10 + 20 = {soma(10, 20)}")
                """).strip(), language="python")
                st.info("**Resultado:** 5 + 3 = 8 / 10 + 20 = 30")

            with st.expander("▶ **Função com parâmetros padrão**"):
                st.write("Defina valores padrão para parâmetros opcionais:")
                st.code(dedent("""
                    def potencia(base, expoente=2):
                        return base ** expoente
                    
                    print(potencia(5))        # Usa expoente padrão (2)
                    print(potencia(5, 3))     # Usa expoente fornecido (3)
                    print(potencia(2, 4))     # 2⁴
                """).strip(), language="python")
                st.info("**Resultado:** 25, 125, 16")

            with st.expander("▶ **Função com retorno múltiplo**"):
                st.write("Funções podem retornar mais de um valor usando tuplas:")
                st.code(dedent("""
                    def operacoes(a, b):
                        soma = a + b
                        subtracao = a - b
                        multiplicacao = a * b
                        divisao = a / b
                        return soma, subtracao, multiplicacao, divisao
                    
                    s, sub, m, d = operacoes(10, 2)
                    print(f"Soma: {s}, Subtração: {sub}")
                    print(f"Multiplicação: {m}, Divisão: {d}")
                """).strip(), language="python")
                st.info(
                    "**Resultado:** Soma: 12, Subtração: 8 / Multiplicação: 20, Divisão: 5.0")

            with st.expander("▶ **Escopo de variáveis (local vs global)**"):
                st.write(
                    "Variáveis dentro da função são locais (só existem dentro dela):")
                st.code(dedent("""
                    x = 10  # Variável global
                    
                    def minha_funcao():
                        x = 5  # Variável local (diferente da global)
                        print(f"Dentro da função: x = {x}")
                    
                    minha_funcao()
                    print(f"Fora da função: x = {x}")
                """).strip(), language="python")
                st.info(
                    "**Resultado:** Dentro da função: x = 5 / Fora da função: x = 10")
                st.warning(
                    "⚠️ A variável `x` dentro da função é diferente da `x` fora dela!")

            with st.expander("▶ **Docstrings - Documentando funções**"):
                st.write(
                    "Use docstrings (aspas triplas) para documentar o que a função faz:")
                st.code(dedent("""
                    def calcular_area_retangulo(largura, altura):
                        \"\"\"\nCalcula a área de um retângulo.
                        
                        Parâmetros:
                            largura (float): A largura do retângulo
                            altura (float): A altura do retângulo
                        
                        Retorna:
                            float: A área do retângulo
                        \"\"\"\nreturn largura * altura
                    
                    area = calcular_area_retangulo(5, 3)
                    print(f"Área: {area}")
                    
                    # Ver a documentação da função
                    print(calcular_area_retangulo.__doc__)
                """).strip(), language="python")
                st.info("**Resultado:** Área: 15 (e mostra a documentação)")

            with st.expander("▶ **Lambda - Funções anônimas**"):
                st.write(
                    "Funções pequenas e simples em uma linha usando `lambda`:")
                st.code(dedent("""
                    # Função normal
                    def quadrado(x):
                        return x ** 2
                    
                    # Mesma função com lambda
                    quadrado_lambda = lambda x: x ** 2
                    
                    print(quadrado(5))
                    print(quadrado_lambda(5))
                    
                    # Lambda com múltiplos parâmetros
                    soma = lambda a, b: a + b
                    print(soma(3, 7))
                """).strip(), language="python")
                st.info("**Resultado:** 25, 25, 10")

            with st.expander("▶ **Exemplo prático: Calculadora**"):
                st.write("Juntando tudo em um exemplo útil:")
                st.code(dedent("""
                    def calculadora(operacao, num1, num2):
                        \"\"\"\nCalculadora simples com 4 operações básicas.
                        \"\"\"\nif operacao == '+':
                            return num1 + num2
                        elif operacao == '-':
                            return num1 - num2
                        elif operacao == '*':
                            return num1 * num2
                        elif operacao == '/':
                            if num2 != 0:
                                return num1 / num2
                            else:
                                return "Erro: divisão por zero!"
                        else:
                            return "Operação inválida!"
                    
                    print(calculadora('+', 10, 5))
                    print(calculadora('*', 7, 3))
                    print(calculadora('/', 20, 4))
                    print(calculadora('/', 10, 0))
                """).strip(), language="python")
                st.info("**Resultado:** 15, 21, 5.0, Erro: divisão por zero!")
