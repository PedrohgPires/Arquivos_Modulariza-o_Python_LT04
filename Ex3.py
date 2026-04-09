# Declaração de variaveis 
dir: str = ''
arq: str = ''
nome: str = ''
n1: int = 0
fatorial: int = 1
somatoria: float = 0
i: int = 0
termo: int = 0

# Inicio
import os
def main():
    global somatoria,termo,n1

    pasta = '/tmp/exercicios'
    os.makedirs(pasta, exist_ok=True)
    os.chmod(pasta, 0o744)

    n1 = entrada()

    for i in range(1,n1+1,1):
        termo = divisao(i)
        somatoria += termo
        grava(i, termo)

    gravaFinal(somatoria)

def entrada():
    n = int(input("Digite um numero: "))
    return n

def divisao(i):
    fatorial = calcFatorial(i)
    return 1 / fatorial

def calcFatorial(n):
    fat = 1
    for i in range(1, n + 1):
        fat *= i
    return fat

def grava(cont, valor):
    global dir
    global arq

    dir = '/tmp/exercicios/'
    arq = 'ex36.txt'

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

def gravaFinal(soma):
    global dir
    global arq

    dir = '/tmp/exercicios/'
    arq = 'ex36.txt'

    file = dir + arq
    enc = 'utf-8'

    with open(file, 'a', encoding=enc) as f:
        f.write("Somatorio: " + str(soma) + "\n")

if __name__ == '__main__':
    main()

#Fim