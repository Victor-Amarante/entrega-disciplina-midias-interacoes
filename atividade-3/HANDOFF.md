# Handoff: Caça ao respondente sintético

Para uma IA que vai continuar este projeto sem falar com o autor. Leia tudo antes de mexer no código. O que não está comprovado no repositório está marcado como **[a confirmar]**.

## 1. O que é

Um jogo de navegador, jogado pelo celular em sala de aula. Humanos e agentes de IA respondem ao mesmo questionário. Depois, cada humano recebe cartões anônimos, cada um com as respostas de um respondente, e diz se é gente ou máquina.

- **Disciplina:** CIN0055 Tendências em Mídia e Interação, CIn/UFPE, 2026.2.
- **Autor:** Victor Amarante (vafs).
- **Pergunta sobre o futuro:** quando uma resposta coerente deixar de provar que há um humano do outro lado, o que ainda distingue gente de máquina numa pesquisa? E quanto custa virar um resultado?
- **Base teórica:** a ruptura D3 do mapa `tendencia-sociedades-simuladas.md`, em que agentes com LLM respondem pesquisas sem ser detectados (Westwood, PNAS 2025).
- **No ar:** <https://caca-respondente.onrender.com/>. Para criar uma sala: `/host/`.
- **Para entender o resultado até aqui:** leia `RELATORIO-COMPLETO.md` (Parte I, seções V e VI) e `REGISTRO.md`.

## 2. Onde está cada coisa

Tudo o que importa está em `atividade-3/`. As pastas `atividade-1/` e `atividade-2/`, na raiz, são de outra etapa da disciplina; não mexa nelas.

| Caminho | Para que serve |
| --- | --- |
| `src/README.md` | Descrição para quem joga e para quem apresenta, e instruções de execução |
| `src/Dockerfile` | Imagem única: faz o build do frontend e serve o site e a API pelo backend |
| `src/backend/app/main.py` | App FastAPI; monta `/api` e serve `frontend/out` como site estático |
| `src/backend/app/config.py` | Variáveis de ambiente, preços por modelo, modo simulado |
| `src/backend/app/armazenamento.py` | Salas em memória com cópia em JSON (`PASTA_DADOS`, padrão `backend/dados/`) |
| `src/backend/app/dominio/modelos.py` | Modelos: `Sala`, `Participante`, `Pergunta`, `Respondente`, `Persona`, `Julgamento`; fases `lobby → armadilhas → respostas → cacada → placar`; `ConfigSala` (8 agentes, 6 perguntas e 8 cartões por juiz, por padrão) |
| `src/backend/app/api/host.py` | Rotas do apresentador (cabeçalho `X-Host-Token`) |
| `src/backend/app/api/participante.py` | Rotas do celular (cabeçalho `X-Participante-Token`) |
| `src/backend/app/servicos/jogo.py` | Fases, sorteio das perguntas por tipo, lançamento dos agentes, distribuição dos cartões |
| `src/backend/app/servicos/agentes.py` | Prompt de sistema, fila de dois (semáforo), anti-repetição, novas tentativas |
| `src/backend/app/servicos/llm.py` | Chamada à API compatível com a da OpenAI e custo por chamada |
| `src/backend/app/servicos/personas.py` | Geração combinatória das personas de desenvolvedor, com estilos de escrita |
| `src/backend/app/servicos/placar.py` | Métricas, régua do acaso, frases do placar e auditoria |
| `src/backend/app/servicos/simulado.py` | Respostas prontas quando não há chave de API |
| `src/backend/app/servicos/visoes.py` | O que o celular e o painel recebem em cada fase |
| `src/frontend/app/` | Páginas: `/` (início), `/host/` (criar sala), `/sala/?c=CODIGO` (celular), `/painel/?c=CODIGO` (telão) |
| `src/frontend/components/` | Telas por fase, do celular (`participante/`) e do telão (`painel/`) |
| `src/frontend/lib/` | Cliente da API, tipos, textos da interface, *polling* e tokens no `localStorage` |
| `REGISTRO.md` | O que a turma fez, o que mudou e o que não mudou. É entrega da disciplina: não reescreva sem pedido |
| `PROCESSO.md`, `RELATORIO-COMPLETO.md` | Histórico do projeto e análise dos resultados |
| `conversas/` | Transcrições do Claude Code, com segredos removidos |
| `dados-salas/` | Arquivos exportados das salas reais BBGV e TJCH e o `analise.py`, que recalcula os números do relatório |

## 3. Decisões que não se deve desfazer

| Decisão | Motivo |
| --- | --- |
| Todos os agentes no modelo `abliterated-model-large-v2`, sem Claude e sem busca na web | É a hipótese da versão final. O autor recusou explicitamente misturar modelos (conversa `6dd180ed`, 26/11) |
| Nenhum tipo de pergunta que só um lado sabe responder ("aqui na sala", contexto local, evento impossível, "só máquina sabe") | Essas perguntas entregam o agente pelo conteúdo, e o jogo deixa de testar o jeito de escrever |
| Banco de 9 perguntas (3 pegadinhas, 3 sem filtro, 3 de experiência vivida), com uma de cada tipo sorteada por sala | Foi o autor que escolheu as perguntas |
| Fila de dois agentes; cada um vê as respostas dos anteriores e evita repeti-las | Sem isso, os agentes convergem na mesma resposta |
| Os agentes nunca veem as respostas dos humanos | Os humanos precisam ser a referência independente |
| Cada juiz recebe metade agentes e metade humanos, com os menos julgados primeiro, e nunca o próprio cartão | Mantém a régua do acaso em 50% a partir de 5 pessoas |
| O placar mostra a régua do acaso e avisa quando não há o que medir | Sem a régua, 60% de acerto parecia bom quando era pior que o acaso |
| A enquete (segundo ato) foi removida | Não engajou a turma |
| Sem comentários nem docstrings no código | Preferência explícita do autor: código limpo e legível, sem comentários |
| A chave se chama só `ABLITERATION_API_KEY` | O autor removeu o nome alternativo `ABLIT_KEY` |
| Personas de desenvolvedor de software, e não de estudante | Fica perto da realidade da turma, e o ofício é bem documentado para o modelo sustentar |

## 4. Como instalar e rodar do zero

**Requisitos:** Python 3.12 com [uv](https://docs.astral.sh/uv/) e Node 22.

**Atenção à chave do autor.** No computador do autor, `src/backend/.env` já tem uma chave real, e o `config.py` carrega esse arquivo sozinho (`load_dotenv`). Sem `MODO_SIMULADO=1`, cada sala gasta crédito do autor.

**Para testar, use sempre o modo simulado e uma pasta de dados temporária.**

- **`MODO_SIMULADO=1`** liga o modo simulado, que não gasta créditos. O painel mostra uma faixa amarela.
- **`PASTA_DADOS`** apontando para uma pasta temporária evita misturar as suas salas com as que já estão em `backend/dados/`. O backend carrega essas salas antigas ao iniciar.
- **O que o modo simulado testa:** os agentes sorteiam frases prontas por tipo de pergunta, sem ler a pergunta. Uma pegadinha qualquer pode receber "tem 3 letras a", por exemplo. Serve para testar o fluxo do jogo, mas não diz nada sobre a qualidade dos agentes.
- **Quando o modo simulado liga:** quando `MODO_SIMULADO=1` ou quando a variável `ABLITERATION_API_KEY` não existe ou está vazia. O valor de exemplo `ak_...` do `.env.example` **desliga** o modo simulado, e os agentes falham com erro 401. Não copie o `.env.example` sem colar uma chave real.

### Opção A. Um servidor só (mais simples)

```bash
cd atividade-3/src/frontend
npm ci                     # versões exatas do package-lock, como no Dockerfile
npm run build              # gera frontend/out

cd ../backend
MODO_SIMULADO=1 PASTA_DADOS=/tmp/caca-dados uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

A Opção A gera `frontend/node_modules`, `frontend/out` e `backend/.venv`. Os três estão no `.gitignore`.

Abra <http://localhost:8000>. A rota <http://localhost:8000/api/saude> deve responder `"simulado": true`.

### Opção B. Desenvolvimento com recarga

Abra dois terminais.

```bash
# terminal 1
cd atividade-3/src/backend
MODO_SIMULADO=1 uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

```bash
# terminal 2
cd atividade-3/src/frontend
npm install
npm run dev                # porta 3000; em modo dev, chama a API na porta 8000 do mesmo host
```

Abra <http://localhost:3000>.

### Como jogar sozinho para testar

1. No navegador A, crie a sala em `/host/`. O painel abre e mostra o código.
2. Em janelas anônimas ou em outros navegadores, entre como participantes em `/sala/?c=CODIGO`. Use **pelo menos 2**, idealmente 5: com uma pessoa só, todos os cartões são de agentes e o placar avisa que não há o que medir.
3. Avance as fases pelo botão do painel.

O painel só funciona no navegador que criou a sala, porque o token fica no `localStorage`.

### Jogar uma sala inteira pela API

```bash
API=http://localhost:8000/api
curl -s -X POST $API/salas -H 'Content-Type: application/json' -d '{}'
#   → {"codigo": "ABCD", "host_token": "..."}
H="X-Host-Token: <host_token>"
curl -s -X POST $API/salas/ABCD/entrar -H 'Content-Type: application/json' -d '{"apelido":"ana"}'
#   → {"participante_id": "...", "token": "..."}; repita para cada jogador
P="X-Participante-Token: <token>"
curl -s -X POST $API/salas/ABCD/fase -H "$H" -H 'Content-Type: application/json' -d '{"fase":"armadilhas"}'
curl -s -X POST $API/salas/ABCD/armadilhas -H "$P" -H 'Content-Type: application/json' -d '{"texto":"Quantas letras a tem em abacate?","tipo":"pegadinha"}'
curl -s -X POST $API/salas/ABCD/fase -H "$H" -H 'Content-Type: application/json' -d '{"fase":"respostas"}'
curl -s $API/salas/ABCD/eu -H "$P"                      # traz "perguntas": [{"id", "texto"}]
curl -s -X POST $API/salas/ABCD/respostas -H "$P" -H 'Content-Type: application/json' -d '{"respostas":{"<id>":"..."}}'
curl -s $API/salas/ABCD/painel -H "$H"                  # "agentes": espere todos com status "pronto"
curl -s -X POST $API/salas/ABCD/fase -H "$H" -H 'Content-Type: application/json' -d '{"fase":"cacada"}'
curl -s $API/salas/ABCD/eu -H "$P"                      # traz "cartoes"; este GET sorteia os cartões do juiz
curl -s -X POST $API/salas/ABCD/julgamentos -H "$P" -H 'Content-Type: application/json' -d '{"respondente_id":"<id do cartão>","veredito":"maquina","pista_id":"<id da pergunta ou null>"}'
curl -s -X POST $API/salas/ABCD/fase -H "$H" -H 'Content-Type: application/json' -d '{"fase":"placar"}'
curl -s $API/salas/ABCD/painel -H "$H"                  # "placar": métricas e frases
curl -s $API/salas/ABCD/dados -H "$H"                   # exportação da sala, sem tokens
```

A fase muda por nome, com `POST /fase`; não existe um "avançar". Os cartões de um juiz só são sorteados no primeiro `GET /eu` dele durante a caçada.

### Com a chave real

```bash
cd atividade-3/src/backend
cp .env.example .env
```

Cole no `.env` a chave do abliteration.ai. Ela começa com `ak_`. Uma chave com outro prefixo é recusada com erro 401.

### Docker e Render

```bash
cd atividade-3/src
docker build -t caca-respondente .
docker run -p 8000:8000 --env-file backend/.env caca-respondente
```

No Render: *Web Service* com Docker, *Root Directory* `atividade-3/src` e a variável `ABLITERATION_API_KEY`.

## 5. Estado atual

- **Funciona:** o jogo completo (entrada, armadilhas, questionário, caçada e placar), os agentes reais e simulados, a exportação da sala em JSON e o deploy no Render.
- **Pela metade:**
    - a seção "O que é" do `src/README.md` ainda diz que metade dos agentes pesquisa na web, o que só valia na rodada 1;
    - a seção "[A PREENCHER]" de `ideias-sociedades-simuladas.md` está vazia;
    - não há testes automatizados.
- **Com problema conhecido:**
    - as salas se perdem quando o Render reinicia, porque o disco do plano gratuito é temporário;
    - o modelo usado não fica gravado no JSON da sala;
    - o painel não abre fora do navegador que criou a sala;
    - o semáforo dos agentes vale para o servidor inteiro, então duas salas ao mesmo tempo dividem a mesma fila de dois.

## 6. Próximos passos, em ordem

1. Gravar na sala o modelo, a temperatura e o esforço de raciocínio usados (`config.py` e `dominio/modelos.py`), e incluí-los na exportação.
2. Persistir as salas fora do disco temporário, por exemplo com um disco persistente ou um banco gerenciado, para não perder rodadas.
3. Rodar um teste que separe os efeitos: o mesmo questionário com o modelo comercial e com o *abliterated*, e com e sem estilo de escrita. É a principal lacuna apontada no relatório (Parte I, seção VI-D).
    - **Uma sala por condição, nunca modelos misturados na mesma sala.** A seção 3 continua valendo.
    - **Faltam peças no código:**
        - não há como desligar o estilo de escrita;
        - o `llm.py` aceita uma única URL e uma única chave;
        - um modelo fora de `PRECOS` (`config.py`) usa calado o preço do *abliterated*, e o custo sai errado.
    - **Antes de rodar, confirme o desenho com o autor.** [a confirmar]
4. Corrigir duas frases do `src/README.md`:
    - a que diz que metade dos agentes pesquisa na web, que só valia na rodada 1;
    - a que diz que, sem chave, o app roda em modo simulado. O valor de exemplo `ak_...` desliga o modo simulado.
5. Escrever testes para `servicos/placar.py` (régua do acaso) e `servicos/jogo.py` (distribuição dos cartões), que são a parte mais sensível a erro.

## 7. Armadilhas conhecidas

- **O Render gratuito dorme.** O primeiro acesso leva cerca de um minuto, e as salas somem quando ele reinicia. Exporte os dados (botão **⬇ Dados**) ao fim de cada rodada.
- **Variável no Render com nome errado.** O servidor cai em modo simulado sem avisar ninguém além da faixa amarela. Confira `/api/saude` antes de cada aula.
- **`include_reasoning`** precisa ser `true` com saída em JSON, ou a API do abliteration.ai devolve resposta vazia.
- **Backend sem `--host 0.0.0.0`** gera "Failed to fetch" quando se acessa pelo IP da rede local, como fazem os celulares.
- **A régua do acaso depende do tamanho da sala.** Com 2 pessoas e 8 agentes, ela vai a 88%. Não compare acertos de salas de tamanhos diferentes sem a régua.
- **Não commite `.env` nem `backend/dados/`.** Os dois estão no `.gitignore`.

## 8. Contas e chaves

| Conta | Para quê | Onde fica a credencial |
| --- | --- | --- |
| abliteration.ai | Os agentes reais | `ABLITERATION_API_KEY`, no `backend/.env` (fora do git) e nas variáveis do Render. A chave é do autor; peça uma própria |
| Render | Hospedagem do link público | Conta do autor [a confirmar o acesso] |
| GitHub | Repositório `Victor-Amarante/entrega-disciplina-midias-interacoes` | Conta do autor |

Sem a variável `ABLITERATION_API_KEY`, ou com `MODO_SIMULADO=1`, tudo funciona em modo simulado. O valor de exemplo `ak_...` não conta como ausência: ele desliga o modo simulado (seção 4).

**Os dados das rodadas reais estão em `dados-salas/`.** São as salas BBGV (26/11) e TJCH (10/12), com o script `analise.py`, que recalcula os números do relatório (veja o `dados-salas/LEIA-ME.md`). A rodada de 4/11 não tem arquivo; os dados dela estão no `REGISTRO.md`. O teste de 25/11 (sala JGHP) não está no repositório.

**Dependência com nome incomum:** o backend usa `httpx2`, e não `httpx`. Está no `uv.lock` e funciona.

## 9. Teste do handoff

**Quem testou:** um agente novo do Claude Code (Opus 5.5), em 10/12/2026, sem nenhum contexto desta conversa. Recebeu só o caminho do repositório e o pedido "Leia o HANDOFF.md, rode o projeto e proponha o próximo passo", com a regra de não gastar créditos nem alterar o repositório.

**O que ele conseguiu:**

- Subiu o app pela Opção A, numa cópia de `src/` fora do repositório, em modo simulado. A rota `/api/saude` respondeu `"simulado": true`.
- Jogou pela API uma sala inteira até o placar: 5 jogadores, 8 agentes e 40 vereditos aleatórios. O acerto foi de 57,5%, contra uma régua de 50%, como a seção 7 prevê para 5 pessoas.
- Exportou a sala e confirmou que o modelo não fica gravado.
- Levou cerca de 4 minutos.

**Onde ele se perdeu, e o que corrigi no texto:**

1. **A chave real no `.env` do autor.** O texto não avisava que ela existe e é carregada sozinha. Entrou o aviso no começo da seção 4.
2. **A frase "Sem chave, tudo funciona em modo simulado" estava errada.** O valor de exemplo `ak_...` desliga o modo simulado. Corrigi nas seções 4 e 8. A mesma frase do `src/README.md` continua errada; ficou como próximo passo.
3. **A Opção A misturava as salas de teste com as salas antigas de `backend/dados/`.** Entrou `PASTA_DADOS` com uma pasta temporária.
4. **"Também dá para jogar pela API" não trazia nenhum exemplo.** Ele precisou ler seis arquivos para descobrir o fluxo. Entrou a seção "Jogar uma sala inteira pela API", com os `curl` na ordem.
5. **O modo simulado estava descrito como "frases prontas"**, sem dizer que as respostas ignoram a pergunta. Corrigi.
6. **A seção 3 parecia contradizer o próximo passo 3**, porque comparar modelos é diferente de misturá-los na mesma sala. O passo 3 agora diz que é uma sala por condição e lista as peças que faltam no código.
7. **Os dados das rodadas reais não estavam no repositório.** O autor acrescentou as salas BBGV e TJCH em `dados-salas/`, com o script de análise, e a seção 8 diz onde estão.
8. **`npm install` no texto contra `npm ci` no Dockerfile.** Troquei por `npm ci`. A dependência `httpx2` agora é mencionada.

**Próximo passo que ele propôs:** gravar na sala o modelo, a temperatura, o esforço e a URL da API usados, com um teste mínimo da exportação. É o passo 1 da seção 6, e o motivo que ele deu é o mesmo do relatório: sem isso, nenhuma comparação entre modelos produz dados confiáveis.
