# EP2 PAA: corretor ortográfico com distância de Levenshtein

Alvaro Tardin (832252) e Guilherme Nakaharada (832292).

Slides da apresentação (Canva): https://www.canva.com/d/fi8fxqnZYQFFM98

## Conteúdo do repositório

- `corretor.py`: programa principal. Uso: `python corretor.py br-utf8.txt entrada.txt saida.txt`
- `br-utf8.txt`: dicionário fornecido, sem alteração
- `testes/`: 16 casos de teste. Rodar com `python testes/rodar_testes.py` (resultado esperado: `16 teste(s), 0 falha(s)`)
- `README.txt`: documentação da entrega (análise de PD, complexidade, testes, uso de IA)
- `slides/`: roteiro das falas (`roteiro.md`) e prints usados nos slides
- `GUIA.md`: passo a passo para gravar e entregar

## Antes de enviar

1. Gravar o vídeo com a câmera ligada (os dois aparecem e se identificam). As falas estão nas notas do apresentador no Canva e em `slides/roteiro.md`.
2. Publicar o vídeo (YouTube não listado serve).
3. Trocar `https://COLOQUE-O-LINK-AQUI` pelo link do vídeo:
   - `corretor.py`, linha 7
   - `README.txt`, linha 7
4. Rodar `python testes/rodar_testes.py` uma última vez e conferir `16 teste(s), 0 falha(s)`.
5. Fazer commit e push dessa alteração.
6. Opcional: no slide 2 do Canva, igualar a fonte dos subtítulos dos cartões.

## O que enviar no AVA

Só um integrante envia. Um .zip com:

- `corretor.py`
- `br-utf8.txt`
- `README.txt`
- `testes/` (a pasta inteira), com:
  - `rodar_testes.py`
  - `01_vazio_entrada.txt` e `01_vazio_saida_esperada.txt`
  - `02_sem_letras_entrada.txt` e `02_sem_letras_saida_esperada.txt`
  - `03_tudo_reconhecido_entrada.txt` e `03_tudo_reconhecido_saida_esperada.txt`
  - `04_paragrafos_linhas_vazias_entrada.txt` e `04_paragrafos_linhas_vazias_saida_esperada.txt`
  - `05_maiusculas_entrada.txt` e `05_maiusculas_saida_esperada.txt`
  - `06_acentuadas_entrada.txt` e `06_acentuadas_saida_esperada.txt`
  - `07_pontuacao_entrada.txt` e `07_pontuacao_saida_esperada.txt`
  - `08_separadores_entrada.txt` e `08_separadores_saida_esperada.txt`
  - `09_espacos_tabs_entrada.txt` e `09_espacos_tabs_saida_esperada.txt`
  - `10_repetida_entrada.txt` e `10_repetida_saida_esperada.txt`
  - `11_operacoes_entrada.txt` e `11_operacoes_saida_esperada.txt`
  - `12_combinacao_entrada.txt` e `12_combinacao_saida_esperada.txt`
  - `13_empates_entrada.txt` e `13_empates_saida_esperada.txt`
  - `14_crlf_entrada.txt` e `14_crlf_saida_esperada.txt`
  - `15_exemplo_enunciado_entrada.txt` e `15_exemplo_enunciado_saida_esperada.txt`
  - `16_sem_quebra_final_entrada.txt` e `16_sem_quebra_final_saida_esperada.txt`

Informar o link do vídeo também no campo de texto do AVA. Não precisa enviar `slides/`, `GUIA.md`, `README.md`, `.gitattributes` nem `.gitignore`.

Montem o .zip a partir da pasta local ou de um clone do GitHub. O `.gitattributes` impede que o git troque as quebras de linha, então o dicionário e os testes ficam idênticos aos originais.
