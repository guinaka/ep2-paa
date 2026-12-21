"""
EP2 - Projeto e Análise de Algoritmos
Corretor ortográfico por distância de Levenshtein (Programação Dinâmica)

Alvaro Tardin - 832252
Guilherme Nakaharada - 832292
Vídeo: https://www.youtube.com/watch?v=x-Oe4ac-QFU

Lê um texto, procura cada palavra no dicionário e, para as que não estão
nele, sugere as 3 palavras mais próximas.
Uso: python corretor.py br-utf8.txt entrada.txt saida.txt
"""

import re
import sys


def carregarDicionario(caminho):
    """Lê o dicionário e devolve o conjunto de palavras em minúsculas.
    Linhas vazias e entradas que não são só letras são descartadas."""
    palavras = set()
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()
            if palavra != "" and palavra.isalpha():
                palavras.add(palavra)
    return palavras


def extrairPalavras(texto):
    """Devolve triplas (linha, coluna, palavra) em ordem de leitura.
    Linha e coluna começam em 1 e a palavra mantém a grafia original."""
    palavras = []
    # Aceita quebras de linha CRLF, LF e CR
    linhas = re.split(r"\r\n|\n|\r", texto)

    for numero_linha, linha in enumerate(linhas, start=1):
        i = 0
        while i < len(linha):
            if linha[i].isalpha():
                # Uma palavra é uma sequência maximal de letras
                inicio = i
                while i < len(linha) and linha[i].isalpha():
                    i += 1
                palavra = linha[inicio:i]
                palavras.append((numero_linha, inicio + 1, palavra))
            else:
                i += 1
    return palavras


def distanciaLevenshtein(a, b):
    """Distância de Levenshtein entre a e b, por Programação Dinâmica."""
    m = len(a)
    n = len(b)

    # D[i][j] = distância entre os i primeiros caracteres de a e os
    # j primeiros caracteres de b. A tabela tem (m+1) linhas e (n+1) colunas.
    D = [[0] * (n + 1) for _ in range(m + 1)]

    # Casos básicos: coluna 0 (i remoções) e linha 0 (j inserções)
    for i in range(m + 1):
        D[i][0] = i
    for j in range(n + 1):
        D[0][j] = j

    # Preenche linha por linha, da esquerda para a direita. Assim as células
    # de cima, da esquerda e da diagonal já estão prontas.
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            # a_i é a[i-1] e b_j é b[j-1]
            if a[i - 1] == b[j - 1]:
                custo_substituicao = 0
            else:
                custo_substituicao = 1

            remocao = D[i - 1][j] + 1          # remove a_i
            insercao = D[i][j - 1] + 1         # insere b_j
            substituicao = D[i - 1][j - 1] + custo_substituicao  # mantém ou troca

            D[i][j] = min(remocao, insercao, substituicao)

    return D[m][n]


# O dicionário é o mesmo em todas as chamadas de sugerirCorrecoes,
# então o agrupamento por comprimento é feito uma vez só e guardado aqui.
_cache_agrupamento = {"dicionario": None, "grupos": None}


def agruparPorComprimento(dicionario):
    """Devolve um dict {comprimento: lista das palavras com esse comprimento}."""
    if _cache_agrupamento["dicionario"] is not dicionario:
        grupos = {}
        for palavra in dicionario:
            comprimento = len(palavra)
            if comprimento not in grupos:
                grupos[comprimento] = []
            grupos[comprimento].append(palavra)
        _cache_agrupamento["dicionario"] = dicionario
        _cache_agrupamento["grupos"] = grupos
    return _cache_agrupamento["grupos"]


def sugerirCorrecoes(palavra, dicionario, k=3):
    """Devolve até k pares (candidata, distancia), em ordem crescente de
    distância e, nos empates, pela ordem padrão de strings do Python."""
    grupos = agruparPorComprimento(dicionario)
    tamanho_palavra = len(palavra)
    maior_comprimento = 0
    if grupos:
        maior_comprimento = max(grupos)

    melhores = []           # pares (distancia, candidata) ordenados, no máximo k
    pior_distancia = None   # maior distância entre as k melhores

    # Poda: a distância é pelo menos |len(palavra) - len(candidata)|.
    # Visitamos os comprimentos em ordem crescente dessa diferença e paramos
    # quando ela passa da pior distância entre as k melhores. Se for igual,
    # ainda olhamos, porque um empate pode ser decidido pela ordem das strings.
    for diferenca in range(max(tamanho_palavra, maior_comprimento) + 1):
        if pior_distancia is not None and diferenca > pior_distancia:
            break

        comprimentos = [tamanho_palavra - diferenca]
        if diferenca > 0:
            comprimentos.append(tamanho_palavra + diferenca)

        for comprimento in comprimentos:
            if comprimento not in grupos:
                continue
            for candidata in grupos[comprimento]:
                distancia = distanciaLevenshtein(palavra, candidata)
                par = (distancia, candidata)

                if len(melhores) < k:
                    melhores.append(par)
                    melhores.sort()
                elif par < melhores[-1]:
                    melhores[-1] = par
                    melhores.sort()

                if len(melhores) == k:
                    pior_distancia = melhores[-1][0]

    sugestoes = []
    for distancia, candidata in melhores:
        sugestoes.append((candidata, distancia))
    return sugestoes


def escreverRelatorio(caminho, total_palavras, desconhecidas):
    """Grava o relatório em UTF-8, com quebras de linha LF."""
    with open(caminho, "w", encoding="utf-8", newline="\n") as saida:
        saida.write("TOTAL_PALAVRAS %d\n" % total_palavras)
        saida.write("TOTAL_DESCONHECIDAS %d\n" % len(desconhecidas))
        for linha, coluna, original, sugestoes in desconhecidas:
            saida.write("%d %d %s %d\n" % (linha, coluna, original, len(sugestoes)))
            for candidata, distancia in sugestoes:
                saida.write("%s %d\n" % (candidata, distancia))


def main(argv):
    if len(argv) != 4:
        print("Uso: python corretor.py br-utf8.txt entrada.txt saida.txt")
        return 1
    caminho_dicionario = argv[1]
    caminho_entrada = argv[2]
    caminho_saida = argv[3]

    dicionario = carregarDicionario(caminho_dicionario)
    with open(caminho_entrada, "r", encoding="utf-8-sig", newline="") as arquivo:
        texto = arquivo.read()

    palavras = extrairPalavras(texto)

    # Sugestões já calculadas, por palavra em minúsculas
    cache_sugestoes = {}
    desconhecidas = []
    for linha, coluna, original in palavras:
        minuscula = original.lower()
        if minuscula in dicionario:
            continue
        if minuscula not in cache_sugestoes:
            cache_sugestoes[minuscula] = sugerirCorrecoes(minuscula, dicionario, 3)
        desconhecidas.append((linha, coluna, original, cache_sugestoes[minuscula]))

    escreverRelatorio(caminho_saida, len(palavras), desconhecidas)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
