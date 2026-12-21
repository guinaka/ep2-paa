"""
EP2 - Projeto e Análise de Algoritmos
Alvaro Tardin - 832252
Guilherme Nakaharada - 832292

Executa todos os testes por arquivo. Uso, na pasta onde estão corretor.py,
br-utf8.txt e testes/:

    python testes/rodar_testes.py

Para cada NN_nome_entrada.txt, roda o corretor, compara a saída byte a byte
com NN_nome_saida_esperada.txt e confere totais, posições, ordem de leitura,
s = 3, ordem das sugestões, candidatas repetidas e linhas em branco.
"""

import glob
import os
import subprocess
import sys
import tempfile

PASTA_TESTES = os.path.dirname(os.path.abspath(__file__))
PASTA_PROJETO = os.path.dirname(PASTA_TESTES)
CORRETOR = os.path.join(PASTA_PROJETO, "corretor.py")
DICIONARIO = os.path.join(PASTA_PROJETO, "br-utf8.txt")


def ler_bytes(caminho):
    with open(caminho, "rb") as arquivo:
        return arquivo.read()


def executar_corretor(caminho_entrada):
    """Roda o corretor e devolve (saida_em_bytes, None) ou (None, erro)."""
    with tempfile.TemporaryDirectory() as pasta_temporaria:
        caminho_saida = os.path.join(pasta_temporaria, "saida.txt")
        comando = [sys.executable, CORRETOR, DICIONARIO, caminho_entrada, caminho_saida]
        resultado = subprocess.run(comando, capture_output=True, text=True)
        if resultado.returncode != 0:
            return None, resultado.stderr.strip()
        return ler_bytes(caminho_saida), None


def verificar_relatorio(texto):
    """Confere a estrutura do relatório. Levanta AssertionError se algo falhar."""
    linhas = texto.split("\n")
    assert linhas[-1] == "", "falta quebra de linha final"
    linhas = linhas[:-1]
    assert "" not in linhas, "linha em branco no relatório"

    # Cabeçalho com os dois totais
    assert linhas[0].startswith("TOTAL_PALAVRAS "), "cabeçalho inválido"
    assert linhas[1].startswith("TOTAL_DESCONHECIDAS "), "cabeçalho inválido"
    total_palavras = int(linhas[0].split()[1])
    total_desconhecidas = int(linhas[1].split()[1])

    # Blocos: "linha coluna palavra s" seguido de s linhas "candidata distancia"
    i = 2
    blocos = 0
    posicao_anterior = (0, 0)
    while i < len(linhas):
        linha, coluna, _, s = linhas[i].split()
        linha = int(linha)
        coluna = int(coluna)
        s = int(s)

        assert linha >= 1 and coluna >= 1, "posição inválida"
        assert (linha, coluna) > posicao_anterior, "blocos fora da ordem de leitura"
        assert s == 3, "s diferente de 3"
        posicao_anterior = (linha, coluna)

        sugestoes = []
        for linha_sugestao in linhas[i + 1:i + 1 + s]:
            candidata, distancia = linha_sugestao.split()
            sugestoes.append((int(distancia), candidata))
        assert len(sugestoes) == s, "faltam sugestões no bloco"

        candidatas = [candidata for _, candidata in sugestoes]
        assert len(set(candidatas)) == s, "candidata repetida"
        assert sugestoes == sorted(sugestoes), "ordem errada"

        i += 1 + s
        blocos += 1

    assert blocos == total_desconhecidas, "TOTAL_DESCONHECIDAS não confere com os blocos"
    assert total_desconhecidas <= total_palavras, "mais desconhecidas que palavras"


def rodar_teste(caminho_entrada):
    """Roda um teste e devolve None se passou ou a mensagem de falha."""
    caminho_esperado = caminho_entrada.replace("_entrada.txt", "_saida_esperada.txt")
    obtido, erro = executar_corretor(caminho_entrada)
    if erro is not None:
        return "erro de execução: " + erro

    esperado = ler_bytes(caminho_esperado)
    try:
        assert obtido == esperado, "saída difere da esperada"
        verificar_relatorio(obtido.decode("utf-8"))
    except AssertionError as falha:
        return str(falha)
    return None


def main():
    entradas = sorted(glob.glob(os.path.join(PASTA_TESTES, "*_entrada.txt")))
    falhas = 0
    for caminho_entrada in entradas:
        nome = os.path.basename(caminho_entrada).replace("_entrada.txt", "")
        mensagem = rodar_teste(caminho_entrada)
        if mensagem is None:
            print("OK   ", nome)
        else:
            print("FALHA", nome, "-", mensagem)
            falhas += 1

    print()
    print("%d teste(s), %d falha(s)" % (len(entradas), falhas))
    if falhas > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
