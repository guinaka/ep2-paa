Alvaro Tardin - 832252
Guilherme Nakaharada - 832292

Vídeo: https://COLOQUE-O-LINK-AQUI


---------------------------------------------------------------------
1. CONTEÚDO DA ENTREGA
---------------------------------------------------------------------
  corretor.py            programa principal (funções obrigatórias + main)
  br-utf8.txt            dicionário fornecido, SEM nenhuma alteração
  README.txt             este arquivo
  testes/                casos de teste por arquivo:
      NN_nome_entrada.txt          texto de entrada
      NN_nome_saida_esperada.txt   relatório esperado
      rodar_testes.py              executa e confere todos os testes


---------------------------------------------------------------------
2. COMO EXECUTAR
---------------------------------------------------------------------
Programa (Python 3, somente biblioteca padrão, sem internet):

    python corretor.py br-utf8.txt entrada.txt saida.txt

Os argumentos são, nessa ordem: dicionário, texto de entrada e relatório
de saída. Todos os arquivos são lidos e gravados em UTF-8. O relatório é
gravado com quebras de linha LF.

Testes (na pasta onde estão corretor.py, br-utf8.txt e testes/):

    python testes/rodar_testes.py

Para cada NN_nome_entrada.txt, o script executa o corretor, compara a saída
byte a byte com NN_nome_saida_esperada.txt e confere em cada relatório:
  - TOTAL_PALAVRAS e TOTAL_DESCONHECIDAS (o segundo deve ser igual ao número
    de blocos e não pode ser maior que o primeiro);
  - posições (linha e coluna >= 1) e ordem de leitura dos blocos;
  - s = 3 em todos os blocos;
  - ordem das sugestões (distância crescente; empates em ordem padrão de
    strings do Python);
  - ausência de candidatas repetidas em cada bloco;
  - ausência de linhas em branco.
O resultado esperado é: "16 teste(s), 0 falha(s)".

Casos de teste (todos usam o br-utf8.txt original; só a entrada varia):
  01 texto vazio                       09 espaços e tabulações
  02 texto sem letras                  10 palavra desconhecida repetida
  03 texto inteiramente reconhecido       (mesma linha e linhas diferentes)
  04 vários parágrafos e linhas vazias 11 inserção, remoção e substituição
  05 maiúsculas e minúsculas           12 combinação de operações
  06 palavras acentuadas               13 empates entre mais de 3 candidatas
  07 pontuação junto às palavras       14 quebras de linha CRLF (Windows)
  08 números, hífens e apóstrofos      15 exemplo do enunciado
     como separadores                  16 arquivo sem quebra de linha final

As saídas esperadas foram geradas por um programa de referência
independente do corretor.py (extração por expressão regular e busca
exaustiva em todo o dicionário, sem nenhuma otimização). O caso 15
coincide exatamente com a saída apresentada no enunciado.


---------------------------------------------------------------------
3. ORGANIZAÇÃO DO CÓDIGO
---------------------------------------------------------------------
Todo o programa está em corretor.py, nesta ordem:

  carregarDicionario(caminho)   lê o dicionário, aplica strip e lower,
                                descarta linhas vazias e entradas que não
                                são só letras, elimina repetições (set).
  extrairPalavras(texto)        devolve triplas (linha, coluna, palavra) em
                                ordem de leitura; separa o texto em linhas
                                (CRLF, LF ou CR) e percorre cada linha
                                agrupando letras consecutivas (str.isalpha).
  distanciaLevenshtein(a, b)    Programação Dinâmica com tabela completa D
                                de (m+1) x (n+1) (seção 4).
  agruparPorComprimento(dic)    auxiliar: devolve um dict {comprimento:
                                lista de palavras}. O resultado fica guardado
                                e o agrupamento é feito uma vez só.
  sugerirCorrecoes(p, dic, k)   devolve até k pares (candidata, distância),
                                usando o agrupamento e a poda da seção 5.
  escreverRelatorio(...)        auxiliar: grava o relatório em UTF-8 com LF.
  main                          verifica se cada palavra (em minúsculas)
                                está no dicionário; se não estiver, obtém as
                                sugestões (reaproveitadas via cache) e chama
                                escreverRelatorio.

O script testes/rodar_testes.py fica separado e só executa o corretor.py
como um programa externo, do mesmo jeito que na linha de comando.


---------------------------------------------------------------------
4. PROGRAMAÇÃO DINÂMICA: DISTÂNCIA DE LEVENSHTEIN
---------------------------------------------------------------------
4.1 Subproblemas e significado das células
  Sejam A = a1...am e B = b1...bn. D[i][j] é a distância de Levenshtein
  entre os i primeiros caracteres de A e os j primeiros de B (prefixos de
  comprimento 0 são a sequência vazia). A tabela tem (m+1) linhas e (n+1)
  colunas e a resposta é D[m][n].

4.2 Casos básicos
  D[i][0] = i : transformar i caracteres em nada exige i remoções.
  D[0][j] = j : transformar nada em j caracteres exige j inserções.

4.3 Recorrência (1 <= i <= m, 1 <= j <= n)
  c(i,j) = 0 se a_i = b_j, e 1 caso contrário.
  D[i][j] = min( D[i-1][j]   + 1       (remoção de a_i),
                 D[i][j-1]   + 1       (inserção de b_j),
                 D[i-1][j-1] + c(i,j)  (manutenção ou substituição) )

4.4 Ordem de preenchimento
  Cada célula depende só de D[i-1][j] (acima), D[i][j-1] (esquerda) e
  D[i-1][j-1] (diagonal superior esquerda). Primeiro preenchemos a linha 0
  e a coluna 0 (casos básicos); depois as demais linhas, uma a uma, da
  esquerda para a direita. Assim, ao calcular uma célula, as três
  dependências já estão prontas.

4.5 Justificativa de correção
  Considere uma sequência ótima de operações que transforma A[1..i] em
  B[1..j] (i, j >= 1) e observe o que acontece com o último caractere de
  A[1..i] e o último de B[1..j]. Só há três possibilidades:
    (a) a_i é removido: o restante da sequência transforma A[1..i-1] em
        B[1..j]; custo total = 1 + (custo do restante);
    (b) b_j é inserido ao final: o restante transforma A[1..i] em
        B[1..j-1]; custo total = 1 + (custo do restante);
    (c) a_i é alinhado com b_j (mantido se iguais, substituído se
        diferentes): o restante transforma A[1..i-1] em B[1..j-1]; custo
        total = c(i,j) + (custo do restante).
  Em cada caso o "restante" é uma transformação válida entre prefixos
  menores e deve ser ótima: se existisse uma mais barata, substituí-la
  geraria uma sequência melhor que a ótima, o que é absurdo (subestrutura
  ótima). Logo o valor ótimo é o mínimo entre os três casos, que é
  exatamente a recorrência. Os casos básicos são imediatos, e a indução
  sobre i + j conclui a prova. A troca de posição de dois caracteres não é
  operação permitida, e a recorrência não a considera.

4.6 Exemplo: A = gato, B = patos
          e   p   a   t   o   s
      e   0   1   2   3   4   5
      g   1   1   2   3   4   5
      a   2   2   1   2   3   4
      t   3   3   2   1   2   3
      o   4   4   3   2   1   2
  Exemplo de célula: D[2][2] (prefixos "ga" e "pa"): remoção = D[1][2]+1
  = 3; inserção = D[2][1]+1 = 3; diagonal = D[1][1] + c(a,a) = 1 + 0 = 1.
  O mínimo é 1. A resposta é D[4][5] = 2: substituir g por p e inserir s
  ao final. (No código, a_i = a[i-1] e b_j = b[j-1].)

4.7 Custo de uma distância
  A tabela completa é construída e preenchida: tempo e espaço
  Theta((m+1)(n+1)). A tabela é local à função e liberada ao final.
  Funciona com sequências vazias (tabela de uma linha ou uma coluna).


---------------------------------------------------------------------
5. SUGESTÕES E OTIMIZAÇÕES (todas exatas)
---------------------------------------------------------------------
Regra: até 3 candidatas, ordenadas por distância crescente e, nos
empates, pela comparação padrão de strings do Python (sem remover acentos
e sem depender da localidade). Não há limite máximo de distância.

Otimização 1 - poda por comprimento (resultado idêntico ao da busca
completa). Cada operação altera o comprimento em no máximo 1; logo
D(a,b) >= |len(a) - len(b)|. As candidatas são agrupadas por comprimento
e visitadas em ordem crescente de delta = |len(p) - len(candidata)|. Quando
já temos k candidatas e delta é MAIOR que a pior distância entre elas,
nenhuma candidata restante pode entrar entre as k melhores e a busca para.
Quando delta é IGUAL à pior distância, ainda avaliamos a candidata, pois um
empate pode ser decidido pela ordem lexicográfica. Toda distância
efetivamente calculada usa a nossa distanciaLevenshtein (PD com tabela
completa); a poda apenas evita chamadas desnecessárias.
Verificação: para 40 palavras curtas (30 palavras do dicionário com uma
ou duas operações aleatórias e 10 sequências aleatórias de letras), o
resultado com a poda foi idêntico ao da busca exaustiva sobre todo o
dicionário.

Otimização 2 - cache. Para cada palavra distinta em minúsculas, as
sugestões são calculadas uma única vez; todas as ocorrências aparecem no
relatório (cada uma em seu bloco, com sua linha e coluna originais).

Seleção das k melhores: mantemos uma lista de no máximo k pares
(distância, candidata), sempre ordenada. Enquanto ela tem menos de k
pares, a candidata entra direto; depois, só entra se o par for menor que
o último, que é substituído, e a lista é reordenada. Como k = 3 é
constante, cada inserção custa O(1) (tuplas comparadas em tempo
proporcional ao comprimento das strings).


---------------------------------------------------------------------
6. ANÁLISE DE COMPLEXIDADE
---------------------------------------------------------------------
Variáveis:
  T  = número de caracteres do texto de entrada
  P  = número de ocorrências de palavras no texto
  U  = número de ocorrências desconhecidas (U <= P)
  U' = número de palavras desconhecidas distintas em minúsculas (U' <= U)
  N  = número de palavras distintas do dicionário (cerca de 261 mil)
  S  = soma dos comprimentos das N palavras (tamanho do dicionário em
       caracteres); L = S/N é o comprimento médio
  m  = comprimento de uma palavra do texto; n = comprimento de candidata
  k  = 3 (número de sugestões)

Carregar o dicionário: leitura, strip, lower, isalpha e inserção no
conjunto custam O(comprimento) por entrada; total O(S) em tempo (esperado,
por causa do hashing) e O(S) em espaço.

Percorrer o texto (extrairPalavras): uma passagem por cada caractere,
O(T) em tempo. A lista de triplas ocupa O(T) em espaço (a soma dos
comprimentos das palavras não passa de T, mais P triplas).

Consultar as palavras: uma busca em conjunto por ocorrência, O(m) esperado
cada; total O(T) esperado.

Distância de um par: Theta((m+1)(n+1)) em tempo e em espaço.

Sugestões para uma palavra desconhecida (sem poda): uma distância por
candidata, ou seja, soma sobre as N candidatas de (m+1)(n+1) =
O((m+1)(S+N)), mais a seleção das k melhores, O(N k log k) = O(N) pois
k = 3. Agrupar as candidatas por comprimento custa O(N) uma única vez (as
listas guardam referências às mesmas strings, espaço adicional O(N)).
Com a poda, o número de candidatas avaliadas cai muito na prática (ver
abaixo), mas o pior caso assintótico não muda: se as k melhores distâncias
forem grandes (palavra muito diferente de tudo), quase todos os
comprimentos precisam ser visitados.

Seleção/ordenação final: cada bloco do relatório já sai ordenado; a
escrita custa O(U k) linhas.

Custo total (tempo):
  O(S + T + U' (m_max + 1)(S + N))   no pior caso, onde m_max é o maior
  comprimento de palavra desconhecida; o cache garante que o termo
  dominante depende de U' (distintas) e não de U (ocorrências).

Espaço:
  - tabela de uma distância: Theta((m+1)(n+1)), liberada a cada chamada
    (no máximo (m_max+1)(l_max+1), onde l_max é o maior comprimento do
    dicionário);
  - dicionário: O(S); agrupamento por comprimento: O(N);
  - lista de triplas do texto: O(T);
  - cache de sugestões: O(U' k) pares, cada um com uma string de
    comprimento até l_max;
  - relatório (se mantido em memória antes da escrita): O(U k).

Efeito prático das otimizações: sem poda, uma palavra desconhecida exigiria
calcular distância contra todas as ~261 mil entradas; com a poda, palavras
que têm vizinhas muito próximas (ex.: "cnta", "aquu") avaliam apenas
candidatas de comprimentos próximos e terminam em menos de 0,2 segundo.
Palavras muito diferentes de qualquer entrada (ex.: sequências aleatórias
longas) são o pior caso e levam alguns segundos cada. O cache evita
recalcular palavras repetidas.


---------------------------------------------------------------------
7. DECISÕES SOBRE O TEXTO E O DICIONÁRIO
---------------------------------------------------------------------
  - Palavra = sequência maximal de caracteres para os quais str.isalpha()
    é verdadeiro. Dígitos, espaços, tabulações, pontuação, hífens e
    apóstrofos separam palavras (guarda-chuva = guarda + chuva).
  - A consulta e as distâncias usam lower(); o relatório preserva a grafia
    original da palavra e a candidata sai em minúsculas.
  - Acentos e cedilha são preservados (voce e você têm distância 1).
  - Colunas contam caracteres (não bytes), a partir de 1, na linha
    original; cada espaço ou tabulação conta como 1. Linhas vazias entram
    na numeração. CRLF, LF e CR isolado são aceitos como quebra de linha.
  - Arquivos são abertos com codificação utf-8-sig, que lê UTF-8 normal e
    ignora uma marca BOM, caso exista.
  - Arquivo de entrada vazio gera apenas TOTAL_PALAVRAS 0 e
    TOTAL_DESCONHECIDAS 0.


---------------------------------------------------------------------
8. USO DE FERRAMENTAS DE INTELIGÊNCIA ARTIFICIAL
---------------------------------------------------------------------
O grupo usou o Claude (Anthropic), pelo Claude Code, como apoio para:
  - revisar e reorganizar o corretor.py para ficar mais legível;
  - montar a bateria de testes por arquivo e o script rodar_testes.py;
  - gerar as saídas esperadas com um programa de referência independente
    (busca exaustiva em todo o dicionário);
  - revisar este README;
  - preparar os slides no Canva, com imagens do próprio código e da
    execução do programa.

Não foi usada IA para gerar ou manipular o vídeo (imagem e voz dos
integrantes). O grupo revisou, testou e entende todo o código e a análise
entregues.
