# Processo: como fiz o Caça ao respondente sintético

*CIN0055 · Tendências em Mídia e Interação · 2026.2 · Movimento 3 · Victor Amarante (vafs)*

Este é o caminho do projeto, etapa por etapa. As provas são commits (`git show <hash>`), arquivos do repositório e conversas da pasta [`conversas/`](conversas/). As conversas são identificadas pelo começo do nome do arquivo e pela hora em UTC:

- `dcb6981c`: 16 e 17/11
- `6dd180ed`: 25 e 26/11
- `fa53ca4f`: 10/12

Todo o trabalho foi feito com o Claude Code (modelo Opus 5.5) no terminal, dentro deste repositório. O projeto nasceu no git: o primeiro commit é de 09/09/2026.

## Etapa 0. Movimentos 1 e 2: varredura e mapa de futuro (setembro)

- **O que eu queria:** cumprir a varredura do Hiper Deep Research e escrever o mapa de futuro do tema *sociedades simuladas*.
- **O que pedi à IA:** declarei o "modo 3" (a IA executa, eu oriento), como está em `atividade-1/README.md`. A IA escreveu os coletores (`atividade-1/`, `atividade-2/`) e, com a skill `futurizacao-vafs`, o mapa `tendencia-sociedades-simuladas.md`.
- **Provas:** commits `12308a5` (09/09) e `03b0c42` (28/09).
- **Conversas:** não estão guardadas. Não encontrei no computador os arquivos dessas sessões.

## Etapa 1. Ideias do experimento (15/10)

- **O que eu queria:** três ideias de experimento, uma por ruptura do mapa.
- **O que pedi à IA:** um brainstorming com o mapa inteiro como contexto (Claude Code, Opus 5.5).
- **O que ela produziu:** 14 ideias, cinco filtros eliminatórios e três ideias selecionadas (`ideias-sociedades-simuladas.md`, commit `ce1d2e0`).
- **O que aceitei, e por quê:** escolhi a ideia 2, a caça ao respondente sintético. Era a mais simples de construir e a que mostra o resultado na tela, na hora.
- **O que ficou por fazer:** a seção sobre o confronto com o mapa do professor ficou marcada "[A PREENCHER]" e nunca foi preenchida.
- **Conversa:** não guardada.

## Etapa 2. Primeira versão e primeira rodada (até 4/11)

- **O que eu queria:** o jogo em dois atos: a caçada e uma enquete em que a turma via quantas respostas sintéticas viravam o resultado.
- **O que a IA produziu:** backend FastAPI, frontend Next.js, Dockerfile e README (commit `65bff1b`, 63 arquivos), publicados no Render (commit `82b4ec3`).
- **Como conferi:** testes locais com salas só minhas. As salas VWSD, KWYE, HZMR e RMBM ficaram em `src/backend/dados/`.
- **Rodada com a turma (4/11):** 5 pessoas, 4 agentes em Claude Haiku (2 com busca na web) e 5 perguntas. Todo mundo acertou tudo.
- **Conversa:** a da construção não está guardada.

## Etapa 3. Registro e primeiras mudanças (16/11)

Conversa `dcb6981c`.

1. **REGISTRO.md.**
    - **Pedi:** o registro em três partes, a partir das observações da aula de 4/11.
    - **A IA produziu:** o texto e uma lista do que tinha deduzido e eu precisava confirmar (23h47). Ajustei o texto (23h50).
    - **Prova:** commit `8962a22`.
2. **Tirar a enquete.**
    - **A IA produziu:** removeu `servicos/enquete.py`, as telas de votação e ataque, as rotas e o trecho do README (23h52).
    - **Aceitei:** a enquete não engajou na aula.
    - **Como conferi:** rodei localmente. Travei com "Failed to fetch": o backend estava sem `--host 0.0.0.0`, e eu acessava pelo IP da rede. A IA achou a causa (17/11, 00h01).
    - **Prova:** commit `06b7733`.
3. **Placar interpretável e auditável.**
    - **A IA produziu:** frases que explicam os números, a matriz de vereditos, a grade por jogador e a tela de resultado no celular.
    - **Como conferi:** a IA testou com uma partida simulada de 5 jogadores e 4 agentes no Chrome, e eu testei de novo localmente.
    - **Prova:** commit `06b7733`.
4. **Perguntas mais capciosas e agentes mais humanos.**
    - **Pedi:** inverter a lógica, com perguntas que a máquina responde fácil e a pessoa não. Também pedi agentes que abreviem e respondam curto.
    - **A IA produziu:** seis tipos de armadilha, entre eles "só máquina sabe" e "aqui na sala" (00h51).
    - **O que mudei depois:** em 25/11 eu mesmo recusei "aqui na sala", "contexto local" e "só máquina sabe" (ver a etapa 4).
    - **Prova:** commit `a584beb`.

## Etapa 4. A versão final (25 e 26/11)

Conversa `6dd180ed`.

1. **Modelo sem filtros.**
    - **Pedi:** um modelo *abliterated*, que eu achava que escreveria com mais variação, e tirar as perguntas que só os humanos da sala sabem responder (26/11, 00h06).
    - **A IA produziu:** metade dos agentes no *abliterated* e metade no Claude Haiku, como referência, com comparação entre os modelos no placar.
    - **Recusei a mistura (00h38):** "todos os agentes precisam estar no abliterated". Também mandei tirar as perguntas que dependem de pesquisa na internet.
    - **Por quê:** queria testar o modelo sem filtros, e a comparação dividia a sala em grupos pequenos demais.
    - **A IA então:** tirou o Claude, a busca na web e o tipo "contexto local".
    - **Prova:** commit `7b9a67a`.
2. **Chave da API.**
    - **Onde travei:** a chave que criei era recusada.
    - **A IA leu a documentação do abliteration.ai** e mostrou que a chave de uso começa com `ak_`, e a minha era de outro tipo (00h30). Criei a chave certa.
    - **Dois problemas do teste real, corrigidos pela IA:** a resposta vinha vazia com `include_reasoning: false`, e o modelo às vezes pulava uma pergunta (00h32).
3. **Código limpo.**
    - **Decidi:** tirei o nome alternativo `ABLIT_KEY` e pedi para remover todos os comentários do código (00h48), porque prefiro código legível sem comentários.
    - **A IA fez:** removeu os comentários com `tokenize` e `ast`, para não mexer em strings.
    - **Como conferi:** sala completa com agentes reais e o build do frontend.
    - **Prova:** commit `7b9a67a`.
4. **Deploy.**
    - **O que aconteceu:** subi o commit, mas o servidor continuou em modo simulado, porque a variável no Render tinha o nome antigo. A IA notou pela rota `/api/saude` (00h56). Corrigi no Render e a IA confirmou `"simulado": false` (02h19).
5. **Ícone.**
    - **Mandei** uma imagem. A IA recortou a margem e gerou `icon.png` e `apple-icon.png`.
    - **Prova:** commit `7dea34e`.
6. **Leitura do painel e endurecimento da caçada.**
    - **Pedi:** que a IA lesse a sala JGHP (o teste com Mira) e explicasse o painel.
    - **Pedi também** que a caçada ficasse mais difícil, e mandei as 9 perguntas que eu queria no banco (01h38).
    - **A IA produziu:** o banco com sorteio por tipo, estilos de escrita por agente, a fila contra repetição e respostas sem esforço em pergunta boba.
    - **Prova:** commits `80db768` e `a50db05`.
7. **Régua do acaso.**
    - **Pedi** uma explicação curta no fim do placar (01h54). A régua muda com o tamanho da sala.
    - **Encontrei uma frase errada (02h11):** com uma pessoa só, o placar dizia que "os agentes se disfarçaram bem". A IA confirmou o erro e corrigiu: agora o placar avisa que não há o que medir.
    - **Prova:** commit `050982a`.
8. **Apresentação de 26/11.**
    - **Pedi:** um deck curto no design system da plataforma (02h25).
    - **Pedi** as mudanças da versão nova no último slide, e a IA fez uma tabela "antes × agora" (10h56). **Voltei atrás** (11h02): a tabela dizia como os agentes escrevem agora e entregaria a caçada à turma. Pedi só uma fala para mim, sem pistas.
9. **Rodada em sala (26/11, sala BBGV).**
    - **Só três pessoas vieram.** Perguntei quantos agentes usar.
    - **Achei que a IA tinha errado a tabela** ("você colocou 2 pessoas"). Ela estava certa: cada pessoa julga só os outros dois humanos (11h11).
    - **Resultado:** 53% de acerto, contra uma régua de 60%.
    - **REGISTRO.md atualizado:** commits `a50db05` e `d9f6453`.

## Etapa 5. Rodada final, relatório e entrega (10/12)

Conversa `fa53ca4f`.

1. **Conferência da entrega de 03/12.** A IA leu o enunciado na origem da página da disciplina e comparou com o repositório.
    - **Achou** dois detalhes no README: uma frase que ainda descreve a rodada 1 e um erro de digitação.
    - **Recomendou** não commitar depois do prazo de 03/12 só por causa deles. Não commitei.
2. **Dúvidas de conceito para a apresentação:** respondente sintético contra gêmeo, checagem de atenção, a pergunta sobre o futuro e como funciona a fila contra repetição.
3. **Configuração da sala.**
    - **A IA recomendou** 8 agentes e 6 perguntas para 7 pessoas.
    - **Vieram 5** (sala TJCH).
4. **Relatório.**
    - **Pedi** um relatório completo no formato do meu TCC, com a análise da sala TJCH e um subestudo sem o jogador *alpha*.
    - **Por quê:** o *alpha* sou eu, e eu conhecia o funcionamento dos agentes.
    - **A IA produziu:** o documento no claude.ai, com a análise feita em Python sobre o JSON da sala.
    - **Erros que a própria IA achou e corrigiu na revisão:**
        - uma afirmação sobre Westwood que não estava nas fontes;
        - a descrição do trabalho de Arditi et al., que remove a direção da recusa das ativações, e não dos pesos (conferido no arXiv);
        - uma resposta atribuída como pista a uma acusação que não a usou;
        - uma contagem errada de agentes;
        - a sala BBGV, que ela tinha chamado de teste de ajuste quando foi uma rodada em sala.
5. **Entrega final.**
    - **A IA produziu:** o RELATORIO-COMPLETO.md, este PROCESSO.md, o HANDOFF.md, a pasta `conversas/` com os segredos removidos e a pasta `divulgacao/`.
    - **Os prints** são do app rodando localmente em modo simulado, com apelidos fictícios.
    - **Os gráficos** foram feitos com matplotlib sobre os dados reais.
    - **Como conferi o HANDOFF.md:** um agente novo do Claude Code, sem contexto, leu o arquivo, rodou o projeto em modo simulado e propôs o próximo passo. Ele achou oito falhas no texto, e todas foram corrigidas. A principal: o arquivo não avisava que já existe uma chave real no `.env`. O relato está na seção 9 do HANDOFF.md.

## Ferramentas e custo

| Ferramenta | Para quê | Pago? | Custo |
| --- | --- | --- | --- |
| Claude Code, Opus 5.5 | Todo o código, os textos e as análises | Assinatura | [a confirmar: plano e valor] |
| claude.ai Artifacts | Deck de 26/11 e o relatório editável | Incluído na assinatura | — |
| abliteration.ai, `abliterated-model-large-v2` | Os agentes da versão final | Sim, pré-pago | US$ 5 de crédito. A sala TJCH custou US$ 0,0385. Os testes de 26/11 custaram cerca de US$ 0,10. [a confirmar: saldo final] |
| API da Anthropic, Claude Haiku | Os agentes da rodada 1 | Sim | Não registrado |
| Render | Hospedagem | Plano gratuito | US$ 0 |
| GitHub | Repositório | Gratuito | US$ 0 |

A cota acabou em algum momento? [a confirmar]

## O que não foi para a IA, e o que foi

- **Foi, e talvez não devesse:**
    - **A chave da API.** O Claude Code leu o `backend/.env` com a chave do abliteration.ai, ao conferir se ela estava certa (conversa `6dd180ed`, 26/11). A chave nunca foi para o repositório. Nas cópias da pasta `conversas/`, chaves e e-mails foram trocados por `[REDIGIDO]`. Vale revogar essa chave no fim da disciplina.
    - **Os dados da turma.** Os arquivos das salas JGHP, BBGV e TJCH foram dados à IA para análise. Eles têm apelidos e respostas dos colegas, sem nome completo nem contato.
- **Não foi:** nenhum dado pessoal além dos apelidos, nenhuma senha e nenhuma foto de colegas.

## Desafios

- **Fazer o agente parecer gente sem virar caricatura.** Pedir erro de digitação e gíria demais deixava os agentes fáceis de pegar. Pedir respostas certinhas também. O que funcionou foi pedir pouco esforço.
- **Ler o placar.** Entender que 60% de acerto pode ser pior do que o acaso me tomou uma noite, e virou o cartão "Como ler o acerto".
- **Pouca gente.** As três rodadas da versão final tiveram 2, 3 e 5 pessoas.
- **O que eu faria diferente:**
    - exportar e guardar o arquivo de toda rodada no repositório;
    - gravar o modelo usado em cada sala;
    - mudar uma coisa por vez entre as rodadas, para saber o que causou a queda na detecção.

## O que ainda não sei sobre o próprio projeto

- Se a queda na detecção veio do modelo sem filtros, do estilo de escrita ou das perguntas novas. Mudei tudo ao mesmo tempo.
- Se algum juiz da sala TJCH jogou a rodada 1 e levou a regra "texto limpo é máquina".
- Como o Render publicou o app antes do commit `65bff1b`, que é de 4/11 às 22h57, mesmo dia da rodada 1. [a confirmar]
- A origem exata das 9 perguntas do banco, que colei na conversa de 26/11. [a confirmar]
- **Quanto confio na resposta à pergunta sobre o futuro:** moderadamente.
    - A direção se repetiu em três rodadas: a detecção caiu, e quem não conhecia o sistema acusou humanos.
    - Mas foram 5 juízes na maior sala, numa turma de computação que sabia que havia máquinas no meio.
