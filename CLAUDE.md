# Regras do projeto

## Skills: usar as que já estão instaladas, por padrão

As skills do Painel SG (https://claude.ai/artifact/5TJZRv3FnEFc31GdUnghts) já ficam disponíveis nas sessões,
mas com **prefixo no nome**. O Painel usa o nome solto; a ferramenta `Skill` exige o nome completo.

**Antes de buscar skills fora (`npx skills find`, skills.sh) ou de pesquisar "na unha":**
1. Procure a skill na lista de skills da sessão (nome do Painel ou com prefixo `xxx:`).
2. Chame com a ferramenta `Skill` usando o nome completo.
3. `npx skills find` só quando o usuário pedir skill NOVA de fora. Nunca para achar as que ele já tem.

Para qualquer skill do Painel que não esteja na tabela abaixo: procure na lista da sessão por nome terminando em `:<nome>`.

## Regra fixa de resposta
- Chamar `anthropic-skills:sg-truth-protocol` em toda sessão antes de responder (preferência do usuário).
- Responder em português do Brasil, direto, sem enrolação.

## Memória do projeto no Google Drive (sem provedor)

A memória durável fica em arquivos na pasta "Memória SG" do Drive do usuário (hoje existe só a pasta de teste
"Memória SG (teste)"; a pasta definitiva ainda não foi criada). Não usar o `claude-mem` (decisão do usuário: sem provedor).

- **Início de tarefa em um projeto:** procurar a memória do projeto no Drive (`search_files` por título) e ler antes de trabalhar. Se não existir, dizer isso; não inventar.
- **Fim de tarefa:** se houve decisão, fato durável, restrição ou lição, **propor** a atualização com o texto exato e **esperar aprovação**. Nunca gravar sem o "sim" do usuário.
- **Formato:** um Google Doc por arquivo de memória. Editar no lugar pela ferramenta do Google Docs (`insertText` / `replaceAllText`). O `.md` puro não é editável no lugar pelo Drive (`update_file` só muda metadados); não usar para memória que muda.
- **Nunca gravar:** segredos, chaves, tokens, senhas ou dados pessoais/sensíveis de clientes.
- O conector do Drive pode recusar alterar arquivos que não foram criados por ele. Se recusar, avisar o usuário em vez de contornar.
- Se a sessão não tiver as ferramentas do Drive, avisar e propor o texto da memória no chat para o usuário colar.

## Mapa Painel -> nome real (tema 09 Pesquisa e Educação, conferido na sessão de 2026-12-02)

Pesquisa na web:
- deep-research -> `anthropic-skills:deep-research`
- deep-research-synthesizer -> `anthropic-skills:deep-research-synthesizer`
- last30days -> `anthropic-skills:last30days`
- account-research -> `anthropic-skills:account-research`
- firecrawl, firecrawl-search, -scrape, -crawl, -map, -download, -monitor, -parse, -agent, -research-index -> `firecrawl:<nome>`
- apify-ultimate-scraper -> `apify:apify-ultimate-scraper`
- felo-web-fetch, felo-x-search -> `felo-skills:<nome>` (status "testando")
- voz-do-cliente -> `copyos:voz-do-cliente`

Checagem e pensamento crítico:
- fact-checker -> `anthropic-skills:fact-checker`
- checagem-de-alegacoes -> `copyos:checagem-de-alegacoes`
- discernment-nudge -> `anthropic-skills:discernment-nudge`
- SG Truth Protocol -> `anthropic-skills:sg-truth-protocol`

Documentos:
- doc-extract -> `anthropic-skills:doc-extract`
- adobe-document-review -> `adobe-for-creativity:adobe-document-review`
- open (PDF Viewer), view-pdf -> `pdf-viewer:open`, `pdf-viewer:view-pdf`
- felo-livedoc -> `felo-skills:felo-livedoc` (status "testando")

Estudo:
- academy-guide -> `anthropic-skills:academy-guide`

Sem equivalente na sessão: `skille43`. Desativadas no Painel: `file-reading`, `pdf-reading`. `Manim` não é skill.

## Atenção
- `/deep-research` e outros comandos do Painel (status "testando") não existem como slash command aqui. Use a skill pelo nome completo.
- Prompts do Painel são textos para colar, não skills.
