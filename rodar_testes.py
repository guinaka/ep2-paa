# -*- coding: utf-8 -*-
"""Executa todos os testes por arquivo.
Uso (dentro da pasta com corretor.py, br-utf8.txt e a pasta testes/):
    python testes/rodar_testes.py
Para cada NN_nome_entrada.txt compara a saída do corretor com NN_nome_saida_esperada.txt
e verifica: totais, posições, distâncias, ordem das sugestões e ausência de repetidas."""
import glob, os, subprocess, sys, tempfile

aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.dirname(aqui)
corretor = os.path.join(raiz, "corretor.py")
dicionario = os.path.join(raiz, "br-utf8.txt")

def verificar_propriedades(saida):
    linhas = saida.split("\n")
    assert linhas[-1] == "", "falta quebra de linha final"
    linhas = linhas[:-1]
    assert "" not in linhas, "linha em branco no relatório"
    p = int(linhas[0].split()[0:2][1]) if linhas[0].startswith("TOTAL_PALAVRAS ") else None
    q = int(linhas[1].split()[1]) if linhas[1].startswith("TOTAL_DESCONHECIDAS ") else None
    assert p is not None and q is not None, "cabeçalho inválido"
    i, blocos = 2, 0
    ant = (0, 0)
    while i < len(linhas):
        l, c, _, s = linhas[i].split()
        l, c, s = int(l), int(c), int(s)
        assert (l, c) > ant, "blocos fora da ordem de leitura"
        ant = (l, c)
        assert l >= 1 and c >= 1 and s == 3
        sug = [(x.split()[0], int(x.split()[1])) for x in linhas[i + 1:i + 1 + s]]
        assert len(sug) == s
        assert len({x for x, _ in sug}) == s, "candidata repetida"
        assert [(d, x) for x, d in sug] == sorted((d, x) for x, d in sug), "ordem errada"
        i += 1 + s
        blocos += 1
    assert blocos == q, "TOTAL_DESCONHECIDAS não confere com os blocos"
    assert q <= p

falhas = 0
entradas = sorted(glob.glob(os.path.join(aqui, "*_entrada.txt")))
for ent in entradas:
    nome = os.path.basename(ent).replace("_entrada.txt", "")
    esp = ent.replace("_entrada.txt", "_saida_esperada.txt")
    with tempfile.TemporaryDirectory() as tmp:
        sai = os.path.join(tmp, "saida.txt")
        r = subprocess.run([sys.executable, corretor, dicionario, ent, sai],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print("FALHA", nome, "- erro de execução:", r.stderr.strip()); falhas += 1; continue
        obtido = open(sai, "rb").read()
    esperado = open(esp, "rb").read()
    try:
        assert obtido == esperado, "saída difere da esperada"
        verificar_propriedades(obtido.decode("utf-8"))
        print("OK   ", nome)
    except AssertionError as e:
        print("FALHA", nome, "-", e); falhas += 1
print("\n%d teste(s), %d falha(s)" % (len(entradas), falhas))
sys.exit(1 if falhas else 0)
