# Roteiro do vídeo: EP2 PAA, corretor ortográfico com distância de Levenshtein

Ritmo de referência: 140 palavras por minuto.

- Guilherme Nakaharada (RA 832292): 808 palavras, cerca de 5:46 min (slides 1 a 7)
- Alvaro Tardin (RA 832252): 833 palavras, cerca de 5:57 min (frase na capa e slides 8 a 14)
- Total: 1641 palavras, cerca de 11:43 min

A demonstração (slide 13) usa os prints de uma execução real. Se quiserem rodar ao vivo, o comando é o mesmo: python corretor.py br-utf8.txt entrada.txt saida.txt.

## Slide 1: Capa
Quem fala: Guilherme e Alvaro | Palavras: 68 | Tempo estimado: 0:29

[Guilherme] Olá, eu sou o Guilherme Nakaharada, RA 832292. Neste vídeo a gente apresenta o EP2 de Projeto e Análise de Algoritmos: um corretor ortográfico em Python que usa a distância de Levenshtein, calculada por Programação Dinâmica. Eu explico o problema e a solução por PD. Depois o Alvaro mostra o resto do programa, a complexidade, os testes e uma execução.

[Alvaro] Oi, eu sou o Alvaro Tardin, RA 832252.

## Slide 2: O problema
Quem fala: Guilherme | Palavras: 91 | Tempo estimado: 0:39

[Guilherme] O programa recebe, nessa ordem, o dicionário br-utf8.txt, com cerca de 261 mil palavras distintas, o texto de entrada e o arquivo de saída. O corretor.py separa as palavras do texto e procura cada uma no dicionário, em minúsculas. Se a palavra não está lá, ela entra no relatório com linha, coluna e até três sugestões, cada uma com a sua distância. Por exemplo, no poema do enunciado aparece palmeirass, com dois s, e o programa sugere palmeiras, com distância 1. O programa só sugere. Ele não corrige o texto sozinho.

## Slide 3: Distância de Levenshtein
Quem fala: Guilherme | Palavras: 69 | Tempo estimado: 0:30

[Guilherme] A proximidade é medida pela distância de Levenshtein: o menor número de operações para transformar uma sequência na outra. São três operações, todas com custo 1. Inserção, como casa virando casas. Remoção, como casas virando casa. E substituição, como casa virando cama. Manter um caractere igual custa zero. Trocar dois caracteres de posição não é uma operação válida aqui. Se duas letras vizinhas estão invertidas, isso custa duas substituições.

## Slide 4: Subproblemas e casos básicos
Quem fala: Guilherme | Palavras: 118 | Tempo estimado: 0:51

[Guilherme] Agora a Programação Dinâmica. Seja A uma palavra com m caracteres e B uma com n caracteres. O subproblema D de i, j é a distância entre os i primeiros caracteres de A e os j primeiros de B. Cada célula guarda a resposta para um par de prefixos, e o prefixo de tamanho zero é a sequência vazia. Por isso a tabela tem m mais 1 linhas e n mais 1 colunas, e a resposta fica na última célula, D de m, n. D de i, 0 é i, porque transformar i caracteres em nada exige i remoções. E D de 0, j é j, porque sair do vazio e chegar a j caracteres exige j inserções.

## Slide 5: Recorrência e por que ela está certa
Quem fala: Guilherme | Palavras: 205 | Tempo estimado: 1:28

[Guilherme] Para as outras células a gente usa a recorrência. O custo c de i, j é zero se a_i é igual a b_j, e 1 se forem diferentes. D de i, j é o mínimo entre três valores: a célula de cima mais 1, que é remover a_i; a célula da esquerda mais 1, que é inserir b_j; e a diagonal mais c de i, j, que é manter ou substituir. Por que isso está certo? Pegue uma sequência ótima de operações entre os dois prefixos e olhe só para o último caractere. Só existem três casos: a_i foi removido, b_j foi inserido no final, ou a_i foi alinhado com b_j. Em cada caso, o que sobra transforma prefixos menores e também tem que ser ótimo. Se existisse algo mais barato, a gente trocaria e teria uma solução melhor que a ótima, o que é absurdo. Essa é a subestrutura ótima. Então o valor certo é o mínimo dos três casos, e por indução em i mais j isso vale para a tabela toda. Sobre a ordem: cada célula depende só de cima, da esquerda e da diagonal. Então preenchemos os casos básicos e depois as linhas, uma a uma, da esquerda para a direita.

## Slide 6: Exemplo: gato → patos
Quem fala: Guilherme | Palavras: 118 | Tempo estimado: 0:51

[Guilherme] Aqui está a tabela para gato e patos. Em amarelo estão os casos básicos. Vamos ver uma célula: D de 2, 2, que compara ga com pa. De cima vem 2 mais 1, que dá 3. Da esquerda também dá 3. Na diagonal temos D de 1, 1, que vale 1, mais zero, porque a letra a é igual nas duas. O mínimo é 1. Seguindo linha por linha, chegamos na célula azul, D de 4, 5, que vale 2. Ou seja, bastam duas operações: substituir o g por p, que dá pato, e inserir o s no final, que dá patos. Uma operação só não daria, porque teria que ser uma inserção, e o g continuaria lá.

## Slide 7: O código da PD
Quem fala: Guilherme | Palavras: 147 | Tempo estimado: 1:03

[Guilherme] Este é o código da distanciaLevenshtein. Na linha 59 a tabela D é criada com m mais 1 linhas e n mais 1 colunas. As linhas 62 a 65 são os casos básicos. Nas linhas 69 e 70, os dois laços percorrem a tabela linha por linha, da esquerda para a direita. Como a string do Python começa no índice zero, a_i é a de i menos 1, e b_j é b de j menos 1. Das linhas 72 a 75 sai o custo c de i, j. As linhas 77 a 79 calculam as três opções da recorrência, e na linha 81 a gente pega o mínimo. A linha 83 devolve D de m, n. Cada célula é visitada uma vez e a tabela inteira fica na memória, então tempo e espaço são theta de m mais 1 vezes n mais 1. Agora o Alvaro continua.

## Slide 8: Lendo o dicionário e o texto
Quem fala: Alvaro | Palavras: 143 | Tempo estimado: 1:01

[Alvaro] Obrigado, Guilherme. A função carregarDicionario lê o arquivo uma linha de cada vez. Em cada linha a gente tira os espaços das pontas e passa tudo para minúsculas. Se a linha ficou vazia, ou se tem algo que não é letra, ela é descartada. O resto vai para um set, que já elimina as repetições e deixa a busca bem rápida.

Depois vem a extrairPalavras. Primeiro ela separa o texto em linhas, aceitando a quebra de linha do Windows e a do Linux. Aí ela percorre cada linha procurando letras. Quando acha uma, continua andando enquanto ainda for letra, e isso forma uma palavra. Espaço, número, hífen e pontuação separam as palavras, então guarda-chuva vira duas. Para cada palavra a gente guarda a linha, a coluna e o jeito que ela estava escrita. A coluna começa em 1 e conta caracteres, não bytes.

## Slide 9: Gerando sugestões com poda
Quem fala: Alvaro | Palavras: 165 | Tempo estimado: 1:11

[Alvaro] Agora as sugestões. O jeito mais direto seria calcular a distância para cada uma das 261 mil palavras do dicionário. Só que dá para evitar boa parte dessas contas. Cada operação muda o tamanho da palavra em no máximo uma letra. Então a distância nunca é menor que a diferença de tamanho entre as duas palavras.

Por isso a gente separa o dicionário por tamanho. Começamos pelas palavras do mesmo tamanho, depois as que têm uma letra a mais ou a menos, depois duas, e assim por diante. Quando já temos três candidatas e a diferença de tamanho passa da pior distância entre elas, nenhuma palavra que falta consegue entrar, e a busca para. Se a diferença for igual, a gente ainda olha, porque pode haver um empate decidido pela ordem alfabética.

Toda distância continua sendo calculada pela nossa PD. A poda só pula contas que não mudariam o resultado, e a gente conferiu isso em 40 palavras: deu igual à busca completa em todas.

## Slide 10: Programa principal e cache
Quem fala: Alvaro | Palavras: 74 | Tempo estimado: 0:32

[Alvaro] Aqui está o main. Para cada palavra do texto, a gente passa para minúsculas e primeiro verifica se ela está no dicionário. Só quando ela não está é que pedimos sugestões. E tem um cache: se a mesma palavra aparecer de novo, reaproveitamos o que já foi calculado. Mesmo assim, cada ocorrência entra no relatório com a sua linha, a sua coluna e a grafia original. No final, o relatório é gravado em UTF-8.

## Slide 11: Complexidade
Quem fala: Alvaro | Palavras: 182 | Tempo estimado: 1:18

[Alvaro] Agora a complexidade. T é o tamanho do texto, N é o número de palavras do dicionário e S é a soma dos tamanhos delas. U linha é o número de palavras desconhecidas diferentes, e m e n são os tamanhos das duas palavras comparadas.

Carregar o dicionário custa O de S. Percorrer o texto custa O de T, e procurar as palavras no set também fica em O de T, em média. Uma distância custa theta de m mais um vezes n mais um, que é o tamanho da tabela.

A parte cara são as sugestões. No pior caso, uma palavra é comparada com o dicionário inteiro, e isso dá O de m mais um vezes S mais N. A poda ajuda muito na prática, mas não muda esse pior caso. Como o cache calcula cada palavra uma vez só, o total fica O de S mais T mais U linha vezes m máximo mais um vezes S mais N.

Na memória, a tabela é descartada depois de cada cálculo. O que fica é o dicionário, o texto e o cache.

## Slide 12: Testes
Quem fala: Alvaro | Palavras: 97 | Tempo estimado: 0:42

[Alvaro] Para testar, a gente montou 16 casos, todos com o dicionário original. Eles cobrem o que o enunciado pede, como texto vazio, acentos, pontuação, palavra repetida e empates. Também colocamos quebra de linha do Windows e o próprio exemplo do enunciado. O rodar_testes.py executa o corretor em cada caso e compara a saída, byte a byte, com a esperada. Ele também confere os totais, as posições, a ordem das sugestões e se tem candidata repetida. As saídas esperadas vieram de um programa separado, que compara com o dicionário inteiro, sem poda. No fim, os 16 testes passam.

## Slide 13: Demonstração
Quem fala: Alvaro | Palavras: 101 | Tempo estimado: 0:43

[Alvaro] E aqui está uma execução. Do lado esquerdo está a entrada, que é o poema do enunciado com três erros, e o comando que a gente rodou. Do lado direito está a saída. O texto tem 17 palavras, e 4 não estão no dicionário. Palmeirass, com dois s, sugere palmeiras, com uma remoção. Cnta sugere anta, canta e cata, todas a uma operação de distância, e canta é a inserção do a. Aquu sugere aqui, trocando o u pelo i. E Sabiá aparece mesmo estando certa, porque sabiá em minúsculas não está no dicionário. Essa saída é igual à do enunciado.

## Slide 14: Uso de IA e encerramento
Quem fala: Alvaro | Palavras: 63 | Tempo estimado: 0:27

[Alvaro] Por último, o uso de IA. A gente usou o Claude, da Anthropic, pelo Claude Code, para revisar e organizar o código, montar os testes e as saídas esperadas e preparar estes slides no Canva. No vídeo não teve IA nenhuma: a imagem e a voz são nossas. E a gente revisou e entende todo o código que está entregando. Obrigado pela atenção.
