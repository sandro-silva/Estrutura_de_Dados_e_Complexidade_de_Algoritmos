import sys
import os
import time

from src.selection_sort import selection_sort
from src.insertion_sort import insertion_sort


def ler_arquivo(caminho):
    try:
        with open(caminho, 'r') as f:
            return list(map(int, f.read().split()))
    except FileNotFoundError:
        print(f"Erro: arquivo '{caminho}' não encontrado.")
        sys.exit(1)
    except ValueError:
        print("Erro: o arquivo deve conter apenas números inteiros.")
        sys.exit(1)


def executar_algoritmo(algoritmo, arquivo):

    dados = ler_arquivo(arquivo)
    inicio = time.time()
    resultado = selection_sort(dados)
    fim = time.time()
    print(f"Tempo: {fim - inicio:.6f}s")

    if algoritmo == "selection":
        resultado = selection_sort(dados)

    elif algoritmo == "insertion":
        resultado = insertion_sort(dados)

    else:
        print("Erro: algoritmo inválido!")
        print("Use: selection ou insertion")
        sys.exit(1)

    print(f"\nArquivo: {arquivo}")
    print("Entrada:", dados)
    print("Saída:", resultado)


def executar_todos(algoritmo, pasta="data"):
    print("\nExecutando todas as bases da pasta 'data'...\n")

    arquivos = sorted([
        f for f in os.listdir(pasta)
        if f.endswith(".in")
    ])

    for nome_arquivo in arquivos:
        caminho = os.path.join(pasta, nome_arquivo)
        executar_algoritmo(algoritmo, caminho)


if __name__ == "__main__":

    # ===============================
    # Tratamento dos parâmetros
    # ===============================

    if len(sys.argv) == 1:
        # IDE → roda TODAS as bases
        algoritmo = "selection"
        executar_todos(algoritmo)

    elif len(sys.argv) == 2:
        # roda todas usando algoritmo escolhido
        algoritmo = sys.argv[1].lower()
        executar_todos(algoritmo)

    elif len(sys.argv) == 3:
        algoritmo = sys.argv[1].lower()
        arquivo = sys.argv[2]
        executar_algoritmo(algoritmo, arquivo)

    else:
        print("Uso correto:")
        print("python main.py [selection|insertion] [arquivo.in]")
        sys.exit(1)