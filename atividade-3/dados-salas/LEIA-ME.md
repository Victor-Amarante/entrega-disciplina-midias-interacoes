# Dados das salas

Arquivos exportados pelo botão **⬇ Dados** do painel. Eles guardam tudo o que aconteceu na sala:

- as armadilhas e o questionário;
- as respostas de humanos e agentes;
- as personas e o custo de cada agente;
- os vereditos, com a pista marcada;
- o placar.

Os tokens de acesso não vão na exportação. Os humanos aparecem só pelo apelido que escolheram.

| Arquivo | Data | Rodada | Pessoas | Agentes | Vereditos |
| --- | --- | --- | --- | --- | --- |
| `sala-BBGV.json` | 26/11/2026 | Rodada em sala, já com as mudanças da versão final | 3 (b, vafs e sf) | 3 | 15 |
| `sala-TJCH.json` | 10/12/2026 | Rodada final em sala | 5 (Mateus, alpha, vjmm, Sf e Bonc) | 8 | 40 |

Nas duas salas, o autor do experimento jogou: como `vafs` na BBGV e como `alpha` na TJCH.

**O que não está aqui:**

- A rodada de 4/11 não tem arquivo. Os dados dela estão no `REGISTRO.md`.
- O teste com duas pessoas de 25/11 (sala JGHP) também não está nesta pasta. Os números dele estão no relatório, seção V-B.

## Reproduzir a análise

O `analise.py` recalcula as métricas do relatório:

- acerto, régua do acaso, detecção e falsa acusação;
- intervalos de Wilson, teste binomial, teste de Fisher e d′;
- os números por juiz, por respondente e por pista;
- o custo dos agentes e os traços de forma das respostas.

Ele recebe o arquivo da sala e o apelido do jogador que fica de fora do subestudo.

```bash
cd atividade-3/dados-salas
uv run --with scipy python analise.py sala-TJCH.json alpha
uv run --with scipy python analise.py sala-BBGV.json vafs
```
