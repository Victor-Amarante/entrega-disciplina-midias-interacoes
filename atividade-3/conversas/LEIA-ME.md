# Conversas com IA

Transcrições das sessões do Claude Code (modelo Opus 5.5) que fizeram o experimento. São arquivos `.jsonl` copiados de `~/.claude/projects/-Users-victor-Desktop-projects-midias-interacoes/`. Cada linha é uma mensagem ou uma chamada de ferramenta, com data e hora em UTC.

| Arquivo | Período (UTC) | O que aconteceu |
| --- | --- | --- |
| `dcb6981c-a0ff-4d8e-b94a-382709ae5121.jsonl` | 16/11, 19h44, a 17/11, 00h56 | Primeiro REGISTRO.md, remoção da enquete, placar auditável, novos tipos de pergunta e prompt mais humano |
| `6dd180ed-be32-4cf7-b706-2d3f2e3e2f05.jsonl` | 25/11, 23h57, a 26/11, 11h42 | Modelo *abliterated*, chave da API, remoção de comentários, deploy, ícone, banco de perguntas, estilos e fila dos agentes, régua do acaso, deck de 26/11 e análise da sala BBGV |
| `fa53ca4f-5e36-4b70-8c29-bfc1c72e4710.jsonl` | 10/12 | Conferência da entrega, dúvidas de conceito, análise da sala TJCH com o subestudo sem o autor, relatório e entrega final |

## O que foi removido

Antes de copiar, um script trocou por `[REDIGIDO]`:

- tudo o que tinha forma de chave de API (prefixos `sk-`, `sk_`, `ak_`, `ghp_`, `AKIA` e tokens JWT);
- valores de atribuições como `API_KEY=…`, `token: …` e `password=…`;
- endereços de e-mail, exceto os institucionais `@cin.ufpe.br` e o de atribuição `@anthropic.com`.

Depois da troca, nenhuma sequência com forma de chave sobrou com mais de 10 caracteres. As que sobraram são menções como `ak_...` ou a chave mascarada que o próprio console mostra (`sk_…8Ae2`).

Os caminhos locais, como `/Users/victor/...`, e os apelidos usados nas salas de teste foram mantidos.

## O que não está aqui

- **Sessões de setembro a 4/11**, com os movimentos 1 e 2, o brainstorming das ideias e a construção da primeira versão do app. Os arquivos dessas sessões não estão no computador. [a confirmar com o autor se há links ou exportações]
- **Artifacts do claude.ai criados nas conversas:**
    - deck da apresentação de 26/11: <https://claude.ai/artifact/62b9e2pJaobM3m2z13zijF>
    - relatório editável: <https://claude.ai/artifact/H8LTHMH8g9kCkemjjA3eVD>

  Os dois são privados até serem compartilhados pelo menu Share.
