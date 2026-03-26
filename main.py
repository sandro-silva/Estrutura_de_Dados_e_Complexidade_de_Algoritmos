import sys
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


if __name__ == "__main__":
    # Validação dos parâmetros
    if len(sys.argv) != 3:
        print("Uso correto:")
        print("python main.py [selection|insertion] arquivo.txt")
        sys.exit(1)

    algoritmo = sys.argv[1].lower()
    arquivo = sys.argv[2]

    # Ler dados do arquivo
    dados = ler_arquivo(arquivo)

    # Escolher algoritmo
    if algoritmo == "selection":
        resultado = selection_sort(dados)
    elif algoritmo == "insertion":
        resultado = insertion_sort(dados)
    else:
        print("Erro: algoritmo inválido! Use 'selection' ou 'insertion'.")
        sys.exit(1)

    # Saída
    print("Entrada:", dados)
    print("Saída:", resultado)