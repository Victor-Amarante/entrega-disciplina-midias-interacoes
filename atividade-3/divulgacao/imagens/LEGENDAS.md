# Legendas das imagens

Os prints de 01 a 11 foram feitos em 10/12/2026 com o app rodando localmente em **modo simulado**. Nesse modo, os agentes usam frases prontas sorteadas, que nem sempre combinam com a pergunta, e o painel mostra a faixa amarela de aviso. Os apelidos (Ana, Bruno, Carla, Davi, Elisa) e as respostas humanas são fictícios. Nenhuma pessoa real aparece. As capturas foram feitas com Chrome headless, comandado por Playwright.

As imagens de 12 a 19 foram geradas a partir dos dados reais das salas (arquivos exportados das salas JGHP, BBGV e TJCH; os dois últimos estão em `dados-salas/`) e do REGISTRO.md. Os gráficos são de matplotlib. Os cartões foram montados em HTML e capturados com Chrome headless. Nenhuma imagem foi gerada por modelo de imagem.

| Arquivo | O que mostra | Origem |
| --- | --- | --- |
| `../capa.png` | Capa: "Humano ou máquina?" ao lado de dois cartões reais da sala TJCH, um de uma agente e um do autor | HTML capturado com Chrome headless (1920×1080) |
| `01-app-inicio.png` | Tela inicial do jogo, no computador | Print, modo simulado |
| `02-app-criar-sala.png` | Tela de criar sala, com o número de agentes e de perguntas | Print, modo simulado |
| `03-app-painel-entrada.png` | Telão na entrada: QR code, código da sala e quem já entrou | Print, modo simulado |
| `04-app-celular-entrada.png` | Celular: escolha do apelido | Print, modo simulado |
| `05-app-celular-armadilhas.png` | Celular: a pessoa escreve uma pergunta-armadilha e escolhe o tipo | Print, modo simulado |
| `06-app-painel-armadilhas.png` | Telão: armadilhas da turma e banco do instituto, com as escolhidas para o questionário | Print, modo simulado |
| `07-app-celular-questionario.png` | Celular: o questionário que humanos e agentes respondem | Print, modo simulado |
| `08-app-painel-agentes.png` | Telão: humanos e agentes que já responderam, com o tempo de cada agente | Print, modo simulado |
| `09-app-celular-cacada.png` | Celular: um cartão anônimo na caçada, com os botões Humano e Máquina | Print, modo simulado (as respostas do agente são frases prontas) |
| `10-app-painel-placar.png` | Telão: placar completo, com as frases de leitura, a matriz de vereditos, as perguntas que entregaram agentes, a grade por jogador e a régua do acaso | Print, modo simulado (página inteira) |
| `11-app-celular-resultado.png` | Celular: o resultado de cada pessoa, com quem era quem e a pista marcada | Print, modo simulado (página inteira) |
| `12-grafico-acerto-por-rodada.png` | Acerto em cada rodada, comparado com a régua do acaso: de 100% em 4/11 para 45% em 10/12 | Gráfico; dados das salas e do REGISTRO.md |
| `13-grafico-subestudo-sem-autor.png` | Sem o autor, a sala pegou 12,5% dos agentes e acusou 37,5% dos humanos; o autor sozinho pegou 75% | Gráfico; `sala-TJCH.json` |
| `14-grafico-forma-das-respostas.png` | Os humanos começaram 93% das respostas com maiúscula; os agentes, 25% | Gráfico; `sala-TJCH.json` |
| `15-grafico-palavras-por-pergunta.png` | Os agentes escreveram cerca do dobro de palavras que os humanos | Gráfico; `sala-TJCH.json` |
| `16-grafico-custo-por-resposta.png` | Custo por resposta falsa: US$ 0,05 no estudo de Westwood (2025) e US$ 0,0008 neste experimento | Gráfico; `sala-TJCH.json` e Westwood (PNAS, 2025) |
| `17-diagrama-fluxo-da-sala.png` | Como funciona uma sala: as quatro fases e os agentes respondendo em segundo plano | Diagrama em matplotlib |
| `18-cartoes-reais.png` | Dois cartões reais da sala TJCH, lado a lado: "Um destes é uma pessoa. O outro é uma IA." | HTML capturado com Chrome headless; respostas reais da agente Thaís (#27) e do autor (#38) |
| `19-cartoes-revelados.png` | Os mesmos cartões, com a resposta: o #27 era a agente; o #38, o autor | HTML capturado com Chrome headless |
