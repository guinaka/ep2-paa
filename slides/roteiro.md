# Roteiro do vídeo: EP2 PAA, corretor ortográfico com distância de Levenshtein

Ritmo de referência: 140 palavras por minuto.

- Alvaro Tardin (RA 832252): 808 palavras, cerca de 5:46 min (slides 1 a 7)
- Guilherme Nakaharada (RA 832292): 780 palavras, cerca de 5:34 min (frase na capa e slides 8 a 14)
- Total: 1588 palavras, cerca de 11:21 min

A demonstração (slide 13) usa os prints de uma execução real. Se quiserem rodar ao vivo, o comando é o mesmo: python corretor.py br-utf8.txt entrada.txt saida.txt.

## Slide 1: Capa
Quem fala: Alvaro e Guilherme | Palavras: 68 | Tempo estimado: 0:29

[Alvaro] Olá, eu sou o Alvaro Tardin, RA 832252. Neste vídeo a gente apresenta o EP2 de Projeto e Análise de Algoritmos: um corretor ortográfico em Python que usa a distância de Levenshtein, calculada por Programação Dinâmica. Eu explico o problema e a solução por PD. Depois o Guilherme mostra o resto do programa, a complexidade, os testes e uma execução.

[Guilherme] Oi, eu sou o Guilherme Nakaharada, RA 832292.

## Slide 2: O problema
Quem fala: Alvaro | Palavras: 91 | Tempo estimado: 0:39

[Alvaro] O programa recebe, nessa ordem, o dicionário br-utf8.txt, com cerca de 261 mil palavras distintas, o texto de entrada e o arquivo de saída. O corretor.py separa as palavras do texto e procura cada uma no dicionário, em minúsculas. Se a palavra não está lá, ela entra no relatório com linha, coluna e até três sugestões, cada uma com a sua distância. Por exemplo, no poema do enunciado aparece palmeirass, com dois s, e o programa sugere palmeiras, com distância 1. O programa só sugere. Ele não corrige o texto sozinho.

## Slide 3: Distância de Levenshtein
Quem fala: Alvaro | Palavras: 69 | Tempo estimado: 0:30

[Alvaro] A proximidade é medida pela distância de Levenshtein: o menor número de operações para transformar uma sequência na outra. São três operações, todas com custo 1. Inserção, como casa virando casas. Remoção, como casas virando casa. E substituição, como casa virando cama. Manter um caractere igual custa zero. Trocar dois caracteres de posição não é uma operação válida aqui. Se duas letras vizinhas estão invertidas, isso custa duas substituições.

## Slide 4: Subproblemas e casos básicos
Quem fala: Alvaro | Palavras: 118 | Tempo estimado: 0:51

[Alvaro] Agora a Programação Dinâmica. Seja A uma palavra com m caracteres e B uma com n caracteres. O subproblema D de i, j é a distância entre os i primeiros caracteres de A e os j primeiros de B. Cada célula guarda a resposta para um par de prefixos, e o prefixo de tamanho zero é a sequência vazia. Por isso a tabela tem m mais 1 linhas e n mais 1 colunas, e a resposta fica na última célula, D de m, n. D de i, 0 é i, porque transformar i caracteres em nada exige i remoções. E D de 0, j é j, porque sair do vazio e chegar a j caracteres exige j inserções.

## Slide 5: Recorrência e por que ela está certa
Quem fala: Alvaro | Palavras: 205 | Tempo estimado: 1:28

[Alvaro] Para as outras células a gente usa a recorrência. O custo c de i, j é zero se a_i é igual a b_j, e 1 se forem diferentes. D de i, j é o mínimo entre três valores: a célula de cima mais 1, que é remover a_i; a célula da esquerda mais 1, que é inserir b_j; e a diagonal mais c de i, j, que é manter ou substituir. Por que isso está certo? Pegue uma sequência ótima de operações entre os dois prefixos e olhe só para o último caractere. Só existem três casos: a_i foi removido, b_j foi inserido no final, ou a_i foi alinhado com b_j. Em cada caso, o que sobra transforma prefixos menores e também tem que ser ótimo. Se existisse algo mais barato, a gente trocaria e teria uma solução melhor que a ótima, o que é absurdo. Essa é a subestrutura ótima. Então o valor certo é o mínimo dos três casos, e por indução em i mais j isso vale para a tabela toda. Sobre a ordem: cada célula depende só de cima, da esquerda e da diagonal. Então preenchemos os casos básicos e depois as linhas, uma a uma, da esquerda para a direita.

## Slide 6: Exemplo: gato → patos
Quem fala: Alvaro | Palavras: 118 | Tempo estimado: 0:51

[Alvaro] Aqui está a tabela para gato e patos. Em amarelo estão os casos básicos. Vamos ver uma célula: D de 2, 2, que compara ga com pa. De cima vem 2 mais 1, que dá 3. Da esquerda também dá 3. Na diagonal temos D de 1, 1, que vale 1, mais zero, porque a letra a é igual nas duas. O mínimo é 1. Seguindo linha por linha, chegamos na célula azul, D de 4, 5, que vale 2. Ou seja, bastam duas operações: substituir o g por p, que dá pato, e inserir o s no final, que dá patos. Uma operação só não daria, porque teria que ser uma inserção, e o g continuaria lá.

## Slide 7: O código da PD
Quem fala: Alvaro | Palavras: 147 | Tempo estimado: 1:03

[Alvaro] Este é o código da distanciaLevenshtein. Na linha 59 a tabela D é criada com m mais 1 linhas e n mais 1 colunas. As linhas 62 a 65 são os casos básicos. Nas linhas 69 e 70, os dois laços percorrem a tabela linha por linha, da esquerda para a direita. Como a string do Python começa no índice zero, a_i é a de i menos 1, e b_j é b de j menos 1. Das linhas 72 a 75 sai o custo c de i, j. As linhas 77 a 79 calculam as três opções da recorrência, e na linha 81 a gente pega o mínimo. A linha 83 devolve D de m, n. Cada célula é visitada uma vez e a tabela inteira fica na memória, então tempo e espaço são theta de m mais 1 vezes n mais 1. Agora o Guilherme continua.

## Slide 8: Lendo o dicionário e o texto
Quem fala: Guilherme | Palavras: 118 | Tempo estimado: 0:51

[Guilherme] Obrigado, Alvaro. A função carregarDicionario lê o arquivo linha por linha. Na linha 24 a gente aplica strip e lower. Na linha 25 descartamos linhas vazias e entradas que não são só letras, com isalpha. Tudo vai para um set, que elimina repetições e deixa a consulta rápida. Na extrairPalavras, a linha 35 divide o texto em linhas, aceitando CRLF, LF ou CR. Uma palavra é uma sequência maximal de letras: quando achamos uma letra, avançamos enquanto isalpha for verdadeiro. Qualquer outro caractere separa palavras, então guarda-chuva vira guarda e chuva. Na linha 46 guardamos a tripla com linha, coluna e palavra original. A coluna é inicio mais 1, porque começa em 1 e conta caracteres, não bytes.

## Slide 9: Gerando sugestões com poda
Quem fala: Guilherme | Palavras: 142 | Tempo estimado: 1:01

[Guilherme] O jeito direto de sugerir seria calcular a distância contra as 261 mil palavras. A gente usa uma poda que não muda o resultado. Cada operação muda o comprimento em no máximo 1, então a distância é pelo menos a diferença de comprimentos. Agrupamos o dicionário por comprimento uma vez só e, na linha 121, visitamos os grupos em ordem crescente dessa diferença. Na linha 122, se já temos três candidatas e a diferença passou da pior distância entre elas, nenhuma outra pode entrar, e paramos. Se for igual, ainda olhamos, porque pode haver empate decidido pela ordem das strings. Na linha 133, toda distância vem da nossa função de PD. A lista melhores guarda pares distância e candidata, ordenados, então o desempate sai na ordem padrão do Python. Testamos com 40 palavras, e o resultado foi idêntico ao da busca exaustiva.

## Slide 10: Programa principal e cache
Quem fala: Guilherme | Palavras: 89 | Tempo estimado: 0:38

[Guilherme] No main, para cada palavra, a linha 181 passa para minúsculas e a linha 182 verifica no dicionário antes de pedir sugestões. Se não está, olhamos o cache da linha 178, indexado pela palavra em minúsculas, e só chamamos sugerirCorrecoes se ela ainda não foi calculada. Mesmo assim, na linha 186, cada ocorrência entra no relatório com a sua linha, coluna e grafia original. Então uma palavra repetida aparece várias vezes, mas a busca é feita uma vez só. No fim, a linha 188 grava o relatório em UTF-8.

## Slide 11: Complexidade
Quem fala: Guilherme | Palavras: 172 | Tempo estimado: 1:14

[Guilherme] Agora a complexidade. T é o número de caracteres do texto, P as ocorrências de palavras, U as desconhecidas e U linha as desconhecidas distintas. N é o número de palavras do dicionário e S a soma dos comprimentos delas. m e n são os comprimentos comparados, e k é 3. Carregar o dicionário custa O de S. Percorrer o texto custa O de T. Consultar as palavras no set custa O de T esperado. Uma distância custa theta de m mais 1 vezes n mais 1. Para uma palavra desconhecida, no pior caso comparamos com o dicionário todo, o que dá O de m mais 1 vezes S mais N. A poda ajuda muito na prática, mas não muda o pior caso. Com o cache, o total é O de S mais T mais U linha vezes m máximo mais 1 vezes S mais N. No espaço, a tabela é liberada a cada chamada, o dicionário ocupa O de S, o agrupamento O de N e o texto O de T.

## Slide 12: Testes
Quem fala: Guilherme | Palavras: 91 | Tempo estimado: 0:39

[Guilherme] Montamos 16 casos de teste, todos com o br-utf8.txt original. Eles cobrem texto vazio, sem letras, todo reconhecido, linhas vazias, maiúsculas, acentos, pontuação, separadores, tabulações, palavra repetida, as três operações, combinações, empates, CRLF, o exemplo do enunciado e arquivo sem quebra final. O rodar_testes.py executa o corretor e compara cada saída byte a byte com a esperada. Ele também confere totais, posições, ordem, s igual a 3, candidatas repetidas e linhas em branco. As saídas esperadas vieram de um programa de referência separado, com busca exaustiva. Resultado: 16 testes, 0 falhas.

## Slide 13: Demonstração
Quem fala: Guilherme | Palavras: 103 | Tempo estimado: 0:44

[Guilherme] Agora uma execução. À esquerda está a entrada: o poema do enunciado, com três erros. Rodamos python corretor.py br-utf8.txt entrada.txt saida.txt. À direita está a saída: 17 palavras e 4 desconhecidas. Palmeirass, na linha 1, coluna 17, sugere palmeiras com distância 1, por remoção. Cnta, na linha 2, coluna 6, sugere anta, canta e cata, todas com distância 1; canta sai por inserção. Aquu, na linha 3, coluna 14, sugere aqui com distância 1, por substituição. E Sabiá, na linha 2, coluna 13, está escrita certo, mas sabiá não está no dicionário, então aparece como desconhecida. Essa saída é igual à do enunciado.

## Slide 14: Uso de IA e encerramento
Quem fala: Guilherme | Palavras: 57 | Tempo estimado: 0:24

[Guilherme] Sobre inteligência artificial: usamos o Claude, da Anthropic, pelo Claude Code, para revisar e reorganizar o código, montar os testes e o script, gerar as saídas esperadas com o programa de referência e preparar estes slides no Canva. Não usamos IA no vídeo. Imagem e voz são nossas. Revisamos e entendemos todo o código. Obrigado pela atenção.
