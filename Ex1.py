# Declaração de variaveis 
dir: str = ''
arq: str = ''
nome: str = ''
N: int = 0
maior: int = 0
menor: int = -1

# Inicio
import os
def main():
    os.makedirs('/tmp/exercicios/', exist_ok=True)
    entrada()

def entrada():
    global N, maior, menor
    for i in range(1,101,1):
        N = int(input("Digite o numero inteiro: "))
        N = verificacao(N)
        MaiorMenor(N)
        grava(i, N)   
    gravaFinal(maior, menor)

def verificacao(n):
    while n < 0:
        n = int(input("Digite um numero POSITIVO: "))
    return n

def MaiorMenor(n):
    global maior
    global menor

    if (menor == -1):
        menor = n

    if (n >= maior):
        maior = n

    if (n <= menor):
        menor = n

def grava(cont, valor):
    global dir
    global arq

    dir = '/tmp/exercicios/'
    arq = 'ex38.txt'

    file: str = ''
    tipo: str = ''
    enc: str = ''
    linha: str = ''

    linha = str(valor) + '\n'
    file = dir + arq

    if os.path.exists(dir) and os.path.isdir(dir):
        tipo = 'w'
        if os.path.exists(file) and cont > 1:
            tipo = 'a'
        enc = 'utf-8'
        with open(file, tipo, encoding=enc) as f:
            f.write(linha)

def gravaFinal(maior, menor):
    global dir
    global arq

    dir = '/tmp/exercicios/'
    arq = 'ex38.txt'

    file = dir + arq
    enc = 'utf-8'

    with open(file, 'a', encoding=enc) as f:
        f.write("maior: " + str(maior) + "\n")
        f.write("menor: " + str(menor) + "\n")

if __name__ == '__main__':
    main()
#Fim