EP2 - Projeto e Análise de Algoritmos
Corretor ortográfico com distância de Levenshtein

Alvaro Tardin - 832252
Guilherme Nakaharada - 832292

Vídeo: https://www.youtube.com/watch?v=x-Oe4ac-QFU


== Arquivos ==

corretor.py     programa
br-utf8.txt     dicionário do enunciado, sem nenhuma alteração
README.txt      este arquivo
testes/         16 casos de teste (NN_nome_entrada.txt e
                NN_nome_saida_esperada.txt) e o script rodar_testes.py


== Como rodar ==

    python corretor.py br-utf8.txt entrada.txt saida.txt

Só usa a biblioteca padrão do Python. Os arquivos são lidos e gravados em
UTF-8 e o relatório sai com quebra de linha LF.

Para rodar todos os testes, na pasta do corretor.py:

    python testes/rodar_testes.py

O script roda o corretor em cada NN_nome_entrada.txt e compara a saída,
byte a byte, com o NN_nome_saida_esperada.txt correspondente. Além disso,
ele confere em cada relatório os totais (TOTAL_DESCONHECIDAS tem que
bater com o número de blocos), as posições e a ordem dos blocos, se todo
bloco tem s = 3, a ordem das sugestões, se não tem candidata repetida e se
não tem linha em branco. Tem que terminar com "16 teste(s), 0 falha(s)".
Demora uns 40 segundos.

Os casos são os que o enunciado pede: 01 texto vazio, 02 sem letras,
03 tudo reconhecido, 04 parágrafos e linhas vazias, 05 maiúsculas,
06 acentos, 07 pontuação, 08 números, hífens e apóstrofos, 09 espaços e
tabs, 10 palavra repetida (na mesma linha e em linhas diferentes),
11 inserção, remoção e substituição, 12 combinação de operações,
13 empate entre mais de 3 candidatas. Acrescentamos 14 quebras CRLF,
15 o exemplo do enunciado e 16 arquivo sem quebra de linha no final.

As saídas esperadas foram geradas por um programa separado, que compara a
palavra com o dicionário inteiro, sem a poda do corretor. A saída do caso
15 é igual à do enunciado.


== Como o código está dividido ==

carregarDicionario    lê o arquivo, faz strip e lower, joga fora linhas
                      vazias e o que não for só letra, e guarda num set.
extrairPalavras       quebra o texto em linhas (CRLF, LF ou CR) e anda
                      em cada linha juntando letras seguidas
                      (str.isalpha). Devolve (linha, coluna, palavra).
distanciaLevenshtein  a PD, explicada abaixo.
agruparPorComprimento separa o dicionário por tamanho de palavra. É feito
                      uma vez só.
sugerirCorrecoes      as 3 candidatas mais próximas, com a poda.
escreverRelatorio     grava o saida.txt.
main                  para cada palavra, olha primeiro se está no
                      dicionário. Se não estiver, pega as sugestões (com
                      cache) e no final grava o relatório.


== Distância de Levenshtein por Programação Dinâmica ==

Sejam A = a1...am e B = b1...bn. D[i][j] é a distância entre os i
primeiros caracteres de A e os j primeiros de B. A tabela tem m+1 linhas e
n+1 colunas, e a resposta fica em D[m][n].

Casos básicos: D[i][0] = i, porque para chegar na palavra vazia é preciso
remover os i caracteres. Do mesmo jeito, D[0][j] = j (j inserções).

Recorrência, para i e j de 1 em diante, com c(i,j) = 0 se ai = bj e 1 se
forem diferentes:

    D[i][j] = min( D[i-1][j]   + 1,       remove ai
                   D[i][j-1]   + 1,       insere bj
                   D[i-1][j-1] + c(i,j) ) mantém ou troca ai por bj

Por que funciona: pense numa sequência ótima de operações que transforma
A[1..i] em B[1..j] e olhe só para o último caractere de cada um. Ou ai foi
removido, ou bj foi inserido no fim, ou ai virou bj (de graça se já eram
iguais). Em cada caso, o que sobra é uma transformação entre prefixos
menores, e ela também tem que ser ótima, senão daria para trocar por uma
mais barata e melhorar a sequência toda. Então D[i][j] é o menor dos três
casos, que é a recorrência. Com os casos básicos, isso fecha por indução
em i + j. Troca de posição de duas letras não é operação permitida, por
isso não entra.

Ordem de preenchimento: cada célula usa a de cima, a da esquerda e a da
diagonal. Preenchemos a linha 0 e a coluna 0 primeiro e depois o resto,
linha por linha, da esquerda para a direita. Quando chega numa célula, as
três de que ela precisa já estão prontas.

Exemplo, gato -> patos:

          e   p   a   t   o   s
      e   0   1   2   3   4   5
      g   1   1   2   3   4   5
      a   2   2   1   2   3   4
      t   3   3   2   1   2   3
      o   4   4   3   2   1   2

(e é a palavra vazia.) Para D[2][2], "ga" contra "pa": de cima dá
D[1][2] + 1 = 3, da esquerda D[2][1] + 1 = 3, e da diagonal D[1][1] + 0 =
1, porque o "a" é igual. Fica 1. No fim, D[4][5] = 2: trocar g por p e
inserir o s.

No código, ai é a[i-1] e bj é b[j-1]. A tabela inteira é montada a cada
chamada, então uma distância custa Theta((m+1)(n+1)) de tempo e de espaço.
Funciona com string vazia também.


== Sugestões e otimizações ==

Para cada palavra desconhecida saem 3 candidatas, por distância e, no
empate, pela comparação normal de strings do Python (sem tirar acento). Não
tem limite de distância.

Poda por comprimento. Cada operação muda o tamanho da palavra em no máximo
1, então a distância é pelo menos |len(a) - len(b)|. Com o dicionário
separado por tamanho, olhamos primeiro as palavras de mesmo tamanho,
depois as com diferença 1, depois 2, e assim por diante. Quando já temos 3
candidatas e a diferença de tamanho passa da pior distância entre elas,
nenhuma outra palavra consegue entrar, e paramos. Se a diferença for
igual à pior distância, ainda olhamos, porque o empate pode ser decidido
pela ordem alfabética. Todas as distâncias continuam sendo calculadas pela
nossa PD; a poda só evita calcular as que não fariam diferença. Testamos
com 40 palavras curtas e o resultado foi o mesmo da comparação com o
dicionário inteiro.

Cache. As sugestões de cada palavra (em minúsculas) são calculadas uma vez
só. Se ela aparece de novo, reaproveitamos, mas cada ocorrência continua
tendo o seu bloco no relatório.

As 3 melhores ficam numa lista ordenada de pares (distância, candidata).
Uma candidata nova só entra se for menor que a última da lista, e aí toma
o lugar dela.


== Complexidade ==

T   tamanho do texto, em caracteres
P   ocorrências de palavras no texto
U   ocorrências desconhecidas; U' = desconhecidas distintas (U' <= U)
N   palavras distintas no dicionário (umas 261 mil)
S   soma dos tamanhos das N palavras
m   tamanho de uma palavra do texto; n = tamanho de uma candidata
k   número de sugestões (3)

Carregar o dicionário: O(S) de tempo (esperado, por ser um set) e de
espaço. Agrupar por tamanho: O(N), uma vez.

Percorrer o texto: passamos uma vez por cada caractere, O(T). A lista de
palavras ocupa O(T).

Consultar as palavras no set: O(m) esperado cada uma, O(T) no total.

Uma distância: Theta((m+1)(n+1)).

Sugestões para uma palavra: no pior caso calculamos a distância para todo
o dicionário, que soma O((m+1)(S+N)). Manter as 3 melhores custa O(1) por
candidata, porque k é constante. A poda reduz muito o número de
candidatas na prática, mas não muda o pior caso: se a palavra é muito
diferente de tudo, quase todos os tamanhos precisam ser visitados.

Escrever o relatório: O(U k) linhas, e as sugestões já saem ordenadas.

Total no pior caso: O(S + T + U'(m_max + 1)(S + N)), com m_max o maior
tamanho de palavra desconhecida. Por causa do cache, o termo grande depende
de U' e não de U.

Espaço: a tabela de uma distância é Theta((m+1)(n+1)) e é descartada ao
fim de cada chamada. Fora ela: dicionário O(S), agrupamento O(N), palavras
do texto O(T), cache O(U' k) e relatório O(U k).

Na prática, "cnta" e "aquu" levam menos de 0,2 segundo cada, porque logo
aparecem candidatas a distância 1 e a busca para cedo. Uma sequência longa
de letras aleatórias é o pior caso e leva alguns segundos. Sem a poda,
toda palavra desconhecida seria comparada com as 261 mil do dicionário.


== Outras decisões ==

Palavra é uma sequência máxima de letras (str.isalpha). Números, espaços,
tabs, pontuação, hífen e apóstrofo separam palavras, então guarda-chuva
vira guarda e chuva.

A busca e as distâncias usam a palavra em minúsculas, mas o relatório
mostra a palavra como estava no texto. Acento e cedilha são mantidos
(voce e você têm distância 1).

Linha e coluna começam em 1, a coluna conta caracteres (não bytes) e
linhas vazias também contam. Aceitamos CRLF, LF e CR.

Abrimos os arquivos com utf-8-sig, que lê UTF-8 normal e ignora o BOM se
ele existir. Com entrada vazia, o relatório tem só TOTAL_PALAVRAS 0 e
TOTAL_DESCONHECIDAS 0.


== Uso de IA ==

Usamos o Claude (Anthropic), pelo Claude Code, para revisar e reorganizar
o corretor.py para ficar mais legível, montar os casos de teste e o
rodar_testes.py, gerar as saídas esperadas com o programa de referência,
revisar este README e preparar os slides no Canva (com prints do nosso
código e de uma execução). Não usamos IA para gerar ou mexer no vídeo
(imagem e voz). Revisamos e testamos tudo, e entendemos o código e a
análise que estamos entregando.
