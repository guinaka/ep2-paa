"""
Alvaro Tardin - 832252
Guilherme Nakaharada - 832292
"""

import re
import sys
from collections import defaultdict

def carregarDicionario(caminho):
    palavras = set()
    with open(caminho, "r", encoding="utf-8-sig", newline="") as f:
        for linha in f:
            p = linha.strip().lower()
            if p and p.isalpha():
                palavras.add(p)
    return palavras

_QUEBRA = re.compile(r"\r\n|\n|\r")

def extrairPalavras(texto):
    resultado = []
    for num_linha, linha in enumerate(_QUEBRA.split(texto), start=1):
        n = len(linha)
        i = 0
        while i < n:
            if linha[i].isalpha():
                ini = i
                while i < n and linha[i].isalpha():
                    i += 1
                resultado.append((num_linha, ini + 1, linha[ini:i]))
            else:
                i += 1
    return resultado

def distanciaLevenshtein(a, b):
    m, n = len(a), len(b)
    D = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        D[i][0] = i
    for j in range(n + 1):
        D[0][j] = j

    for i in range(1, m + 1):
        ai = a[i - 1]
        Di = D[i]
        Dc = D[i - 1]
        for j in range(1, n + 1):
            custo = 0 if ai == b[j - 1] else 1
            remocao = Dc[j] + 1
            insercao = Di[j - 1] + 1
            diagonal = Dc[j - 1] + custo
            melhor = remocao
            if insercao < melhor:
                melhor = insercao
            if diagonal < melhor:
                melhor = diagonal
            Di[j] = melhor
    return D[m][n]

_cache_buckets = {}

def _buckets_por_tamanho(dicionario):
    chave = (id(dicionario), len(dicionario))
    if chave not in _cache_buckets:
        b = defaultdict(list)
        for p in dicionario:
            b[len(p)].append(p)
        _cache_buckets.clear()
        _cache_buckets[chave] = (b, max(b) if b else 0)
    return _cache_buckets[chave]

def sugerirCorrecoes(palavra, dicionario, k=3):
    buckets, maxlen = _buckets_por_tamanho(dicionario)
    m = len(palavra)
    melhores = []
    pior = None

    for delta in range(0, max(m, maxlen) + 1):
        if pior is not None and delta > pior:
            break
        for tam in {m - delta, m + delta}:
            if tam < 0 or tam not in buckets:
                continue
            for cand in buckets[tam]:
                d = distanciaLevenshtein(palavra, cand)
                if pior is not None and d > pior:
                    continue
                par = (d, cand)
                if len(melhores) < k or par < melhores[-1]:
                    melhores.append(par)
                    melhores.sort()
                    if len(melhores) > k:
                        melhores.pop()
                    if len(melhores) == k:
                        pior = melhores[-1][0]
    return [(c, d) for d, c in melhores]

def main(argv):
    if len(argv) != 4:
        print("Uso: python corretor.py br-utf8.txt entrada.txt saida.txt")
        return 1
    caminho_dic, caminho_ent, caminho_sai = argv[1], argv[2], argv[3]

    dicionario = carregarDicionario(caminho_dic)
    with open(caminho_ent, "r", encoding="utf-8-sig", newline="") as f:
        texto = f.read()

    palavras = extrairPalavras(texto)
    cache = {}
    desconhecidas = []
    for linha, coluna, original in palavras:
        minus = original.lower()
        if minus in dicionario:
            continue
        if minus not in cache:
            cache[minus] = sugerirCorrecoes(minus, dicionario, 3)
        desconhecidas.append((linha, coluna, original, cache[minus]))

    with open(caminho_sai, "w", encoding="utf-8", newline="\n") as out:
        out.write("TOTAL_PALAVRAS %d\n" % len(palavras))
        out.write("TOTAL_DESCONHECIDAS %d\n" % len(desconhecidas))
        for linha, coluna, original, sugs in desconhecidas:
            out.write("%d %d %s %d\n" % (linha, coluna, original, len(sugs)))
            for cand, dist in sugs:
                out.write("%s %d\n" % (cand, dist))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))