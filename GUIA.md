# Guia de entrega do EP2

Este arquivo diz o que está pronto, o que falta vocês fazerem e em que ordem.

## 1. O que está pronto

| Item | Onde | Situação |
|---|---|---|
| Programa | `corretor.py` | Final. Cabeçalho com nomes, RAs e linha do vídeo. |
| Dicionário | `br-utf8.txt` | Idêntico ao original do professor (conferido byte a byte). |
| Testes | `testes/` | 16 casos (entrada + saída esperada) e `rodar_testes.py`. Resultado: 16 testes, 0 falhas. |
| README da entrega | `README.txt` | Execução, testes, análise de PD, complexidade e uso de IA. |
| Slides | Canva (links abaixo) | 14 slides, com as falas nas notas do apresentador. |
| Roteiro das falas | `slides/roteiro.md` | Mesmo texto das notas, com tempo por slide. |
| Prints usados nos slides | `slides/img/` | Código real e uma execução real. |

Slides no Canva:

- Editar: https://www.canva.com/d/rl2ZdvbUtiXNCe8
- Visualizar: https://www.canva.com/d/fi8fxqnZYQFFM98

## 2. Conferir em 1 minuto

Na pasta do projeto, no terminal do VS Code:

```
python testes/rodar_testes.py
```

Leva uns 40 segundos e deve terminar com `16 teste(s), 0 falha(s)`.

Para rodar o exemplo do enunciado:

```
copy testes\15_exemplo_enunciado_entrada.txt entrada.txt
python corretor.py br-utf8.txt entrada.txt saida.txt
type saida.txt
```

## 3. Tempo de fala

| Quem | Slides | Palavras | Tempo estimado |
|---|---|---|---|
| Alvaro | 1 a 7 | 808 | cerca de 5:46 |
| Guilherme | frase na capa + 8 a 14 | 780 | cerca de 5:34 |

A estimativa usa 140 palavras por minuto. Se um de vocês fala mais rápido, ensaiem uma vez com cronômetro: abaixo de 5 minutos, falem com mais calma nos slides de código (7, 9 e 10).

## 4. Gravar o vídeo

1. No Canva, abra a apresentação no modo "Apresentador" para ver as notas enquanto fala.
2. Gravem com a câmera ligada. O enunciado exige que todos apareçam e se identifiquem (a fala da capa já faz isso).
3. A demonstração está no slide 13, com prints de uma execução real (mesma entrada e saída do enunciado), e o slide 12 mostra os testes passando. Assim não é preciso gravar a tela.

Um aviso honesto sobre o item 3: o enunciado diz "é obrigatório demonstrar pelo menos uma execução do programa, mostrando a entrada utilizada e a saída produzida". Os prints mostram exatamente isso, mas um professor mais rígido pode esperar ver o programa rodando. Se quiserem eliminar esse risco, gastem uns 20 segundos depois do slide 13 rodando os três comandos da seção 2 no terminal. Cabe no tempo do Guilherme.

4. Publiquem o vídeo (YouTube não listado serve).

## 5. Depois de publicar o vídeo

Troquem `https://COLOQUE-O-LINK-AQUI` pelo link real em dois lugares:

- `corretor.py`, linha 7
- `README.txt`, linha 7

Depois:

```
git add corretor.py README.txt
git commit -m "Link do video"
git push
```

## 6. O que enviar no AVA (Moodle)

Só um de vocês envia. Mandem um .zip com:

- `corretor.py`
- `br-utf8.txt`
- `README.txt`
- a pasta `testes/` inteira

Não precisa mandar `slides/`, `GUIA.md` nem `README.md`. Informem o link do vídeo também no campo de texto do AVA.

Cuidado ao baixar o projeto do GitHub em outro computador Windows: o arquivo `.gitattributes` impede que o git troque as quebras de linha (LF por CRLF). Sem ele o dicionário deixa de ser idêntico ao original e os testes falham na comparação byte a byte. Ele já está no repositório; não apaguem.

## 7. Ajustes pequenos que podem fazer no Canva

- Slide 2: os subtítulos dos dois cartões ficaram em fonte monoespaçada, diferentes do cartão "entrada.txt". É só selecionar e trocar a fonte.
- O slide 14 já declara o uso de IA (código, testes e slides) e que o vídeo não usa IA. Isso também está na seção 8 do `README.txt`.
