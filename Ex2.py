
# Declaração de variaveis 
dir_origem : str = ''
arq_origem : str = ''
arq_origem : str = ''
arq_destino : str = ''

# Inicio
import os
dir_origem = '/tmp/exercicios/'
arq_origem = 'ex38.txt'
dir_destino = '/tmp/exercicios/'
arq_destino = 'multiplos.txt'

def main():
    os.makedirs(dir_origem, exist_ok=True)
    ler_e_processar()

def ler_e_processar():
    caminho_total = dir_origem + arq_origem
    
    if os.path.exists(caminho_total):
        with open(caminho_total, 'r', encoding='utf-8') as arq:
            for linha in arq:
                conteudo = linha.strip()
                
                if "maior" not in conteudo and "menor" not in conteudo and conteudo != "":
                    numero = int(conteudo) 
                    
                    if numero % 5 == 0:
                        gravar_multiplo(numero)
    else:
        print("Arquivo ex38.txt não existe")

def gravar_multiplo(num):
    file = dir_destino + arq_destino
    tipo = 'a'
    if not os.path.exists(file):
        tipo = 'w' 

    with open(file, tipo, encoding='utf-8') as arq:
        arq.write(str(num) + "\n")

if __name__ == '__main__':
    main()
#Fim