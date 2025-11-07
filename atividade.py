def ati1():
    print(f"""
    Primeira atividade:
    
    """)
    def livro(livro = input("Qual o nome do livro: ")
              ,qtdPaginas = int(input("Quantas paginas o livro possui: ")),
              autor = input("Qual o nome do autor: "),
              preco= float(input('preço do livro: '))):
        print(f"""
            Olá bem Vindo!
            O nome do autor: {autor}
            O nome do livro: {livro}
            O livro possui {qtdPaginas} paginas
            O valor do livro é de {preco}
        """)
    livro()

def ati2():
    print(f"""
    Segunda atividade:
""")
    aluno = input("Qual o nome do aluno: ")
    matricula = int(input("Qual a matricula do aluno: "))
    altera = input(f"""
    Olá {aluno} sua matricula: {matricula}
    deseja alterar algum dado (s/n)? 
""")
    def alteraNome():
        global aluno
        aluno = input("Qual o nome do aluno: ")
        print(f"Nome do aluno alterado para {aluno}")
    def alteraMatricula():
        global matricula
        matricula = input("Qual a matricula do aluno: ")
        print(f"Matricula do aluno alterado para {matricula}")
    if altera == "s" or altera == "S":
        while True:
            escolha = input("Ok, Qual dado voce gostaria de alterar?\n 1- para nome\n 2- para matricula: ")
            if escolha == "1":
                alteraNome()
                break
            elif escolha == "2":
                alteraMatricula()
                break
            else:
                print('escolha invalida')

def ati3():
    print(f"""
    Terceira atividade:
    """)
    def soma(n1=float(input("digite o primeiro numero: ")),
             n2=float(input("digite o segundo numero: ")),
             n3=float(input("digite o terceiro numero: "))):
        global resultado
        resultado = float(n1 + n2 + n3)
        print(f"""
        A soma dos valores é de {float(resultado)}
        """)
    soma()
    def media():
        oque = input("Você deseja utulizar o resultado da soma anterior(1) ou uma nova soma(2): ")
        if oque == "1":
            media = resultado/3
            print(media)
        elif oque == "2":
            n1 = float(input("digite o primeiro numero: "))
            n2 = float(input("digite o segundo numero: "))
            n3 = float(input("digite o terceiro numero: "))
            media = (n1 + n2 + n3) / 3
            print(media)
    media()


qualAti=input(f"""
    Olá bem Vindo!
        Qual atividade voce gostaria de testar: 
        1 - Para a primeira
        2 - Para a segunda
        3 - Para a terceira 
""")
if qualAti == "1":
    ati1()
elif qualAti == "2":
    ati2()
elif qualAti == "3":
    ati3()
else:
    print('escolha invalida')
