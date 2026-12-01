# Nova rodada auditável de 21 mensagens — 23/11/2026

Rodada distinta do ensaio relatado em 18/11/2026. Protocolo e gabarito foram gravados antes das chamadas; uma execução por caso, com restauração da despensa de 16 itens. Não houve alteração do gabarito ou dos prompts durante a rodada.

**Resultado:** 21/21 acertos marcados pelo avaliador; média 1.44 s; mediana 0.78 s; P95 de 3,82 s pelo método do posto mais próximo.

O resumo inicial da execução indicava P95 de 2,36 s porque a fórmula usada selecionava o 19º valor ordenado. Para esta versão, o P95 foi recalculado diretamente dos 21 tempos de `execucoes.jsonl` pelo método do posto mais próximo (posição ceil(0,95 × 21) = 20), resultando em 3,82 s.

A fórmula dos scripts foi corrigida após esta execução; os hashes registrados em `protocolo.json` continuam identificando as versões efetivamente usadas no ensaio.

O modelo principal `gemini-3.1-flash-lite` respondeu 19 casos. Em dois casos houve falha da chamada principal e resposta do modelo alternativo `gemini-3.5-flash-lite`; as tentativas e os textos brutos estão no JSONL. O conjunto continua pequeno, elaborado pelos autores e com uma única execução por caso; 21/21 não estima desempenho geral em uso real. No caso N16, o gabarito contém `morango: 1` e o estado observado contém `bandeja de morango: 1`; a função `comparar()` aceita essa correspondência parcial. Assim, 21/21 é o resultado segundo o critério declarado, embora os dicionários completos não sejam textualmente idênticos em todos os casos.

| Caso | Ações esperadas | Ações obtidas | Estado final igual ao esperado | Modelo respondente | Tempo (s) |
|---|---|---|---|---|---:|
| N01 | consultar | consultar | sim | `gemini-3.1-flash-lite` | 0.97 |
| N02 | consultar | consultar | sim | `gemini-3.1-flash-lite` | 0.56 |
| N03 | consultar | consultar | sim | `gemini-3.1-flash-lite` | 0.62 |
| N04 | consultar | consultar | sim | `gemini-3.1-flash-lite` | 7.03 |
| N05 | consultar | consultar | sim | `gemini-3.1-flash-lite` | 0.59 |
| N06 | consumir | consumir | sim | `gemini-3.1-flash-lite` | 2.36 |
| N07 | consumir | consumir | sim | `gemini-3.1-flash-lite` | 1.51 |
| N08 | consumir | consumir | sim | `gemini-3.1-flash-lite` | 0.65 |
| N09 | consumir | consumir | sim | `gemini-3.1-flash-lite` | 0.73 |
| N10 | adicionar | adicionar | sim | `gemini-3.1-flash-lite` | 0.70 |
| N11 | adicionar | adicionar | sim | `gemini-3.1-flash-lite` | 0.66 |
| N12 | adicionar | adicionar | sim | `gemini-3.1-flash-lite` | 0.93 |
| N13 | adicionar | adicionar | sim | `gemini-3.1-flash-lite` | 3.82 |
| N14 | adicionar / consumir | adicionar / consumir | sim | `gemini-3.5-flash-lite` | 1.27 |
| N15 | adicionar / consultar | adicionar / consultar | sim | `gemini-3.1-flash-lite` | 0.78 |
| N16 | adicionar / consumir | adicionar / consumir | sim | `gemini-3.1-flash-lite` | 0.69 |
| N17 | adicionar | adicionar | sim | `gemini-3.1-flash-lite` | 2.21 |
| N18 | consumir | consumir | sim | `gemini-3.1-flash-lite` | 0.79 |
| N19 | duvida_geral | duvida_geral | sim | `gemini-3.5-flash-lite` | 2.15 |
| N20 | consultar | consultar | sim | `gemini-3.1-flash-lite` | 0.59 |
| N21 | consumir | consumir | sim | `gemini-3.1-flash-lite` | 0.57 |

## Integridade e rastreabilidade

- `execucoes.jsonl` — SHA-256 do arquivo disponível no checkout com finais de linha LF `a18acc41699ce836ea27c14cf07ddb9f911780d44e75e3e16ee8e646a8337658`; 21 registros com estado inicial, esperado e observado, chamadas aos modelos, intenção interpretada e saída do sistema.
- `protocolo.json` — data e versão Git de base, hashes dos arquivos de código, prompt e gabarito, modelos configurados, critérios e estado inicial.
- `quadro_para_orientador.csv` — projeção legível dos dados originais para conferência, gerada após a execução.
- `resumo.json` — indicadores recalculados dos 21 registros, incluindo o P95 pelo posto mais próximo.

O hash f52c5b735caadd52be44402483ac5511ae71b061c7bb6a03f4f1d2022cbd9fce, registrado anteriormente, corresponde ao mesmo conteúdo serializado com finais de linha CRLF. O arquivo do repositório usa LF, conforme `.gitattributes`; por isso, o hash correto do arquivo disponível é `a18acc41699ce836ea27c14cf07ddb9f911780d44e75e3e16ee8e646a8337658`.

Houve uma tentativa anterior nesta sessão, abortada por indisponibilidade de DNS no ambiente restrito após três casos. Seus arquivos foram preservados em `nova_rodada_20261123_225810` e não entram nos indicadores acima.

## Texto sugerido para a monografia

“Em 23 de novembro de 2026, foi realizada uma nova rodada dos 21 casos, distinta da execução relatada em 18 de novembro. O protocolo, os hashes dos arquivos de código e gabarito e os registros individuais foram preservados. Cada caso partiu da mesma despensa de 16 itens. O avaliador registrou 21 acertos em 21 execuções, com média de 1,44 s, mediana de 0,78 s e percentil 95 de 3,82 s, calculado pelo método do posto mais próximo a partir dos 21 tempos registrados. O modelo principal respondeu 19 casos e o modelo alternativo respondeu dois após falha da chamada principal. Para cada caso, o arquivo bruto contém a intenção interpretada, a resposta do modelo e os estados completos esperado e observado. Em N16, a correspondência parcial de nome aceita pelo avaliador considera “morango” e “bandeja de morango” equivalentes. O resultado descreve somente este conjunto de casos, com uma execução por mensagem, e não permite generalização para outros usuários ou solicitações.”
