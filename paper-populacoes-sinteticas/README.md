# Paper: O Custo de Parecer Humano

Artigo no formato IEEE (classe `IEEEtran`, modo `conference`), com a mesma organização do TCC: um arquivo principal, um arquivo por seção, tabelas separadas e bibliografia em BibTeX. O corpo está em português, com Resumo e Abstract.

## Estrutura

```
paper-populacoes-sinteticas/
├── src/
│   ├── main.tex            arquivo principal (é o único que se compila)
│   ├── referencias.bib     bibliografia
│   ├── sections/           uma seção por arquivo, na ordem do artigo
│   └── tables/             uma tabela por arquivo
├── images/                 figuras em PDF (geradas por scripts/figuras.py)
└── scripts/figuras.py      gera as figuras a partir de ../atividade-3/dados-salas/
```

## Compilar

```bash
cd paper-populacoes-sinteticas/src
latexmk -pdf -interaction=nonstopmode -outdir=build main.tex
```

O PDF sai em `src/build/main.pdf`. Para regenerar as figuras a partir dos dados das salas:

```bash
cd paper-populacoes-sinteticas
uv run --with matplotlib python scripts/figuras.py
```

Os números do texto podem ser conferidos com o script de análise do experimento:

```bash
cd atividade-3/dados-salas
uv run --with scipy python analise.py sala-TJCH.json alpha
uv run --with scipy python analise.py sala-BBGV.json vafs
```

## Antes de submeter

- **Autoria.** O professor Giordano Cabral entrou como segundo autor, com o e-mail `grec@cin.ufpe.br`. Confirmar com ele a autoria, a ordem dos autores e o e-mail.
- **Ética.** Confirmar se é preciso consentimento dos participantes para publicar e se o estudo precisa de parecer do comitê de ética da UFPE. Há um comentário `% A CONFIRMAR` no fim de `sections/ameacas-validade.tex`.
- **Local de submissão e idioma.** O texto está em português. Muitas conferências da SBC aceitam português, mas eventos internacionais pedem inglês. O limite de páginas também muda de evento para evento: hoje são 11 páginas, contando o apêndice.
- **Referências.** As entradas vieram das fontes do mapa de futuro e de buscas no arXiv. Confira volume, número e páginas onde faltam (Westwood, PNAS 2025) e complete a lista de autores das entradas com "and others".
- **Dados da R2.** O texto cita os números da sala JGHP (25/11), mas o arquivo dela não está em `atividade-3/dados-salas/`. Para que tudo possa ser reproduzido, vale copiar `sala-JGHP.json` para lá.
- **Uso de IA.** Os Agradecimentos declaram o uso do Claude no código, na análise e na primeira versão do texto. Verifique a política do evento escolhido.
