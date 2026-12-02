# Saúde, normas e incômodo: o que significam 65 dB vs 70 dB (diferença de 5 dB)

Status: PARCIALMENTE EXECUTADO. Valores abaixo marcados como [VERIFIED] foram lidos em páginas/PDFs nesta sessão (2026-12-02). O que não foi lido diretamente está em Gaps. Acesso: WebFetch falhou (hosts who.int, ncbi.nlm.nih.gov, cdc.gov fora da rede permitida: getaddrinfo ENOTFOUND); usei Firecrawl, que funcionou. Várias normas ABNT foram lidas em cópias hospedadas por terceiros (não no catálogo oficial da ABNT).

## 1. WHO Environmental Noise Guidelines for the European Region (2018): níveis recomendados e curvas dose-resposta (%HA)

### Takeaway
A WHO (2018) recomenda, para ruído médio, ficar abaixo de 53 dB Lden (tráfego rodoviário), 54 (ferrovia), 45 (aeronaves), 45 (eólicas, condicional) e, à noite, abaixo de 45/44/40 dB Lnight (rodovia/ferrovia/aeronaves). 65 e 70 dB Lden estão bem acima dessas recomendações. Nas curvas publicadas, de 65 para 70 dB Lden o %HA (altamente incomodados) sobe cerca de +7,5 pontos percentuais (rodovia: 20,9% para 28,4%).

### Cited Findings
- Documento: "Environmental noise guidelines for the European Region", WHO Regional Office for Europe, Copenhagen, 2018 (WHO/EURO:2018-3287-43046-60243). Texto completo lido via IRIS: [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download); página oficial do resumo executivo: [WHO Europe](https://www.who.int/europe/publications/i/item/WHO-EURO-2018-3287-43046-60243) (só aparece no resultado de busca; não lida na íntegra).
- Rodovia: "strongly recommends reducing noise levels produced by road traffic below 53 dB Lden" e "below 45 dB Lnight"; força: Strong — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Ferrovia: abaixo de 54 dB Lden e 44 dB Lnight (Strong) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Aeronaves: abaixo de 45 dB Lden e 40 dB Lnight (Strong) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Turbinas eólicas: "conditionally recommends" abaixo de 45 dB Lden; sem recomendação para Lnight (evidência de qualidade muito baixa) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Ruído de lazer: recomendação condicional de reduzir a média anual de todas as fontes de lazer a 70 dB LAeq,24h (para risco de perda auditiva); princípio de igual energia pode derivar outros tempos de média — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]. Nota: aqui o "70 dB" é para audição, enquanto 65 dB é muito abaixo disso.
- Rodovia, base do limite de 53 dB: nível de referência (benchmark) de 10% HA atingido em 53,3 dB Lden, arredondado a 53; benchmark de sono: 3% altamente perturbados (%HSD) em 45,4 dB Lnight (listado 2,9% a 45 dB) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Fórmula %HA rodovia (Guski et al. 2017, usada pela WHO): %HA = 78,9270 − 3,1162 × Lden + 0,0342 × Lden² — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]. Recalculei com Python e bate com a Tabela 10: 45 → 8,0; 50 → 8,6; 55 → 11,0; 60 → 15,1; 65 → 20,9; 70 → 28,4; 75 → 37,6; 80 → 48,5 (%HA).
- Tabela 20 (ferrovia), fórmula %HA = 38,1596 − 2,05538 × Lden + 0,0285 × Lden²: 60 → 17,4; 65 → 25,0; 70 → 33,9; 75 → 44,3 — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Tabela 30 (aeronaves): 60 → 36,0; 65 → 45,5; 70 → 55,5 (%HA) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED] (fórmula do avião não extraída; a WHO diz que a curva de aeronaves é de regressão quadrática, Fig. 13)
- Odds ratio de %HA por +10 dB: rodovia OR = 3,03 (IC95% 2,59–3,55), nível mínimo de exposição nos estudos 40 dB, evidência moderada; ferrovia OR = 3,53 (2,83–4,39); aeronaves OR = 4,78 (2,27–10,05) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Sono, rodovia (Tabela 12, %HSD vs Lnight): 55 → 6,0; 60 → 8,5; 65 → 12,0 (IC95% 6,59–17,36); OR = 2,13 (1,82–2,48) por +10 dB; evidência moderada. A tabela termina em 65 dB Lnight — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Cardiovascular, rodovia: RR de cardiopatia isquêmica (IHD) = 1,08 (IC95% 1,01–1,15) por +10 dB Lden, menor nível nos estudos 53 dB, evidência alta; hipertensão RR = 0,97 (0,90–1,05), evidência baixa (um só estudo) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Cognição: leitura e compreensão oral, rodovia, evidência muito baixa; aeronaves, atraso de 1–2 meses por +5 dB, em torno de 55 dB, evidência moderada — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- A própria WHO diz que a evidência de %HA para rodovia foi classificada como baixa qualidade global (limitações acústicas, estudos transversais, inconsistência) e que as ERFs de aeronaves e ferrovia precisam de revisão por meta-análise completa — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]

### Inferences
- Leitura 65 vs 70 dB Lden (a partir das tabelas WHO): rodovia +7,5 p.p. (20,9% → 28,4%, ~+36% relativo); ferrovia +8,9 p.p. (25,0% → 33,9%); aeronaves +10,0 p.p. (45,5% → 55,5%). Ou seja, 5 dB movem cerca de 7 a 10 pontos percentuais de pessoas altamente incomodadas nessa faixa. Em Lden, cada fonte tem curva diferente: o mesmo nível incomoda mais por avião do que por rodovia.
- A curva rodoviária da WHO tem mínimo perto de 45 dB (8,0%) e sobe a partir daí: abaixo de ~50 dB a fórmula quadrática é pouco informativa. Por isso o benchmark de 10% HA cai em 53 dB.
- Se o RR de IHD for log-linear (suposição minha, não da WHO), 5 dB equivaleriam a RR ≈ 1,08^0,5 ≈ 1,04 [HYPOTHESIS/derivado].
- Importante: Lden não é o mesmo que LAeq instantâneo. Lden é um nível dia-entardecer-noite com penalidades (conhecimento geral: +5 dB no entardecer e +10 dB na noite); essa definição não foi verificada nesta sessão [UNVERIFIED nas fontes lidas; conhecimento geral]. Comparar "65 dB" de um medidor com "65 Lden" exige cautela.

### Gaps
- Fórmula numérica exata de %HA para aeronaves e a curva de eólicas não foi extraída (só a tabela de aeronaves).
- Não li a página who.int diretamente (host bloqueado para WebFetch); usei a cópia IRIS da WHO, via Firecrawl.
- WHO 1999 "Guidelines for Community Noise" (50–55 dBA diurno ao ar livre, 30 dB dormitório, 35 dB sala de aula etc.): os resultados de busca (ruidos.org, acousticstoday.org) não mostraram os valores nos trechos; não verifiquei. Marcar todos os números de 1999 como [UNVERIFIED]. URLs candidatas para o redator checar: https://www.ruidos.org/Noise/WHO_Noise_guidelines_5.html (aparece na busca; conteúdo não lido).

## 2. Limites ocupacionais e taxa de troca (exchange rate): NIOSH, OSHA, ACGIH, NR-15, NR-9; 65–70 dB e dano auditivo

### Takeaway
NIOSH: REL 85 dBA TWA 8 h, troca de 3 dB. OSHA: PEL 90 dBA, troca de 5 dB. NR-15 Anexo 1: 85 dB(A) por 8 h, com 90 dB(A) por 4 h (ou seja, troca de 5 dB). 65–70 dBA estão 15–20 dB abaixo desses limites; o limiar de perda auditiva em ruído ambiental de 24 h da EPA (1974) é 70 dB (Leq24).

### Cited Findings
- NIOSH 1998, "Criteria for a Recommended Standard: Occupational Noise Exposure, Revised Criteria 1998", DHHS (NIOSH) Pub. 98-126: REL = 85 dBA como TWA de 8 h; NIOSH estimou 8% de risco excedente de perda auditiva ocupacional em 40 anos de exposição ao REL; "scientific evidence supports the use of a 3-dB exchange rate" — [NIOSH Criteria PDF (trecho de busca)](https://www.cdc.gov/niosh/docs/98-126/pdfs/CriteriaDoc_98-126.pdf?id=10.26616%2FNIOSHPUB98126); página de catálogo [NIOSH 98-126](https://www.cdc.gov/niosh/publications/numbered/98-126.html) e resumo [CDC Stacks](https://stacks.cdc.gov/view/cdc/6376) (REL 85 dBA, reafirma o REL de 1972). Li apenas trechos de busca e a página de catálogo; PDF completo não lido. [VERIFIED para REL, 8% e 3 dB; trecho de busca]
- A página NIOSH informa que o guia de derating de protetores auditivos do Cap. 1/6 foi substituído por NIOSH 2025-104 (fit-testing individual) — [NIOSH 98-126](https://www.cdc.gov/niosh/publications/numbered/98-126.html) [VERIFIED] (fora do escopo de 65–70 dB).
- OSHA 29 CFR 1910.95, Tabela G-16: 8 h → 90 dBA; 6 h → 92; 4 h → 95; 3 h → 97 (slow response) — [eCFR 1910.95](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-G/section-1910.95), [eCFR Subpart G](https://www.ecfr.gov/current/title-29/part-1910/subpart-G) [VERIFIED em trechos de busca]. Apêndice A: referência 90 dBA = 8 h; 95 dBA = 4 h — [OSHA App A](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.95AppA) [VERIFIED]. Ou seja, troca de 5 dB (cada +5 dB reduz o tempo pela metade).
- NR-15 Anexo 1 (Ministério do Trabalho e Emprego), "Limites de tolerância para ruído contínuo ou intermitente": 85 dB(A) → 8 h; 89 → 4 h 30 min; 90 → 4 h; 114 → 8 min — [gov.br NR-15 Anexo 1](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-15-anexo-01.pdf) [VERIFIED em trecho de busca]. Observação: 85→8 h e 90→4 h confirmam a troca de 5 dB (q = 5). Fonte secundária (TRT4): níveis abaixo de 85 dB(A) não entram no cálculo da dose — [TRT4](https://www.trt4.jus.br/portais/escola/modulos/noticias/421216) [fonte secundária].
- EPA 1974 "Information on Levels of Environmental Noise Requisite to Protect Public Health and Welfare with an Adequate Margin of Safety" (EPA 550/9-74-004): o documento identifica exposição de 24 h de 70 dB como o nível de ruído ambiental que previne qualquer perda auditiva mensurável ao longo da vida; 70 dB é identificado para todas as áreas, com a ressalva de que ruídos ocasionais maiores são compatíveis se houver silêncio relativo suficiente no restante do período — [EPA archive](https://www.epa.gov/archive/epa/aboutepa/epa-identifies-noise-levels-affecting-health-and-welfare.html) [VERIFIED em trecho de busca]; documento original listado em [NEPIS](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000L3LN.TXT) (não lido).
- WHO 2018 usa 70 dB LAeq,24h para ruído de lazer (item 1) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED].

### Inferences
- Taxa de troca: sob NIOSH (q = 3), cada +3 dB divide o tempo permitido por 2; sob OSHA/NR-15 (q = 5), cada +5 dB. Portanto, 5 dB equivalem a um fator 2 de tempo na OSHA/NR-15, mas a ~3,2× em energia/tempo na NIOSH (2^(5/3) ≈ 3,17) [cálculo próprio].
- 65 e 70 dBA, em termos ocupacionais, ficam 15–20 dB abaixo do REL (85) e 20–25 dB abaixo do PEL (90): extrapolando a regra de 3 dB do NIOSH, 70 dBA corresponderia a ~256 h por dia, ou seja, sem limite prático [extrapolação minha; não é valor publicado]. A NR-15 e o PEL da OSHA nem sequer computam níveis abaixo de 85/90 [TRT4 é fonte secundária para NR-15; para OSHA, a Tabela G-16 só começa em 90].
- A diferença 65 vs 70 dB não é relevante para risco de perda auditiva em ruído ambiental; importa para incômodo, sono e comunicação.

### Gaps
- ACGIH TLV (85 dBA, 8 h, troca de 3 dB): não verifiquei [UNVERIFIED]. Fonte oficial é paga (ACGIH).
- NR-9/PGR: não pesquisei [UNVERIFIED]. NR-15 Anexo 1: li só o trecho de busca (tabela parcial 85/89/90/114); recomendo o redator abrir o PDF do gov.br.
- Texto integral do NIOSH 98-126 (capítulos sobre exchange rate e risco) e do EPA 550/9-74-004: não lidos (blocos de rede / só trechos).
- Não confirmei na fonte original a afirmação "WHO ~70 dBA/24 h para dano auditivo" além da recomendação de lazer de 70 dB LAeq,24h.

## 3. Normas brasileiras: ABNT NBR 10151:2019 e NBR 10152

### Takeaway
NBR 10151:2019 (ambiente externo, áreas habitadas) fixa limites RLAeq por tipo de área e período; 65 dB é o limite diurno de áreas mistas com atividades culturais, lazer e turismo, e 70 dB o de área predominantemente industrial (diurno). À noite, nenhuma área urbana admite 65 dB, e só a industrial chega a 60. NBR 10152 (interno) mira ~35 dB em dormitórios.

### Cited Findings
- ABNT NBR 10151:2019 ("Acústica: Medição e avaliação de níveis de pressão sonora em áreas habitadas, aplicação de uso geral"), Tabela 3, lida em cópia hospedada pela biblioteca UESB (arquivo de impressão gerado em 29/10/2021) — [UESB, cópia da NBR 10151](https://www2.uesb.br/biblioteca/wp-content/uploads/2022/03/ABNT-NBR10151-AC%C3%9ASTICA-MEDI%C3%87%C3%83O-E-AVALIA%C3%87%C3%83O-DE-N%C3%8DVEL-SONORO-EM-%C3%81REA-HABITADAS.pdf): RLAeq limites (diurno/noturno), dB:
  - Área de residências rurais: 40 / 35
  - Área estritamente residencial urbana ou de hospitais ou de escolas: 50 / 45
  - Área mista predominantemente residencial: 55 / 50
  - Área mista com predominância de atividades comerciais e/ou administrativa: 60 / 55
  - Área mista com predominância de atividades culturais, lazer e turismo: 65 / 55
  - Área predominantemente industrial: 70 / 60
  [VERIFIED em texto; cópia de terceiros, não do catálogo ABNT]. Os mesmos valores aparecem em [Acesso Verde](https://www.acessoverde.com.br/conteudos/ruido-areas-habitadas) e [LL Ambiental](https://www.llambiental.com/ruido-ambiental/nbr-10151/) (fontes secundárias, concordantes).
- NBR 10152 (níveis de pressão sonora em ambientes internos a edificações; versão 2017, corrigida 2020): dormitório residencial RLAeq 35 dB, RLASmax 40 dB, RLNC 30; sala de aula 35; sala de reunião 35; biblioteca 40; segundo blog, sala de estar 40 / 45 — [UGREEN (blog comercial)](https://www.ugreen.com.br/nbr-10152-quanto-ruido-a-norma-aceita-em-cada-ambiente-e-como-e-medido/), [Volk do Brasil](https://blog.volkdobrasil.com.br/niveis-de-ruido-nbr-10152/), [Acesso Verde](https://www.acessoverde.com.br/conteudos/ruido-ambientes-internos). Fonte primária: [cópia UESB da NBR 10152](https://www2.uesb.br/biblioteca/wp-content/uploads/2022/03/ABNT-NBR10152-AC%C3%9ASTICA-N%C3%8DVEIS-DE-PRESS%C3%83O-SONORA-EM-AMBIENTES-INTERNOS-E-EDIFICA%C3%87%C3%95ES.pdf) apareceu na busca; NÃO lida. Valores NBR 10152 = [UNVERIFIED na norma, só em fontes secundárias concordantes].

### Inferences
- Os limites NBR 10151 pulam de 5 em 5 dB entre tipos de área (50, 55, 60, 65, 70 de dia), então a diferença 65 vs 70 corresponde, na norma, a "área de lazer/turismo" vs "área industrial" (diurno), e a noite: 55 vs 60. O degrau regulatório de 5 dB é um incremento de classe de uso do solo.
- A NBR 10151 compara RLAeq (descritor LAeq,T com correções) com limites por período; o descritor é diferente de Lden da WHO. Comparação direta com a WHO exige conversão [HYPOTHESIS].

### Gaps
- Definição exata de diurno/noturno na NBR 10151:2019 (horários) e ajustes por tonalidade/impulsividade (correções): não extraí.
- Página do catálogo ABNT (abnt.org.br / abntcatalogo) não consultada; versão vigente em 2026 não confirmada (há 10151:2019 e sua Errata/Versão corrigida? não verifiquei) [UNVERIFIED].
- Resolução CONAMA 01/1990 e legislação municipal (p.ex., lei do silêncio): não pesquisadas.

## 4. Comunicação de fala: nível de voz, interferência, ruído de fundo

### Takeaway
Não consegui verificar fatos citáveis sobre níveis de voz (normal ~60 dB a 1 m; elevada ~65–70) nem sobre SIL/SII nesta sessão. O ponto aplicável, com fonte, é que a WHO 2018 liga ruído aeronáutico a prejuízo de leitura/compreensão oral em crianças (~55 dB), e a NBR 10152 mira 35 dB em salas de aula.

### Cited Findings
- WHO 2018: evidência moderada de atraso de 1–2 meses em leitura/compreensão oral por +5 dB de ruído de aeronaves, em torno de 55 dB Lden — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- NBR 10152 (ver item 3): sala de aula e sala de reunião RLAeq 35 dB (fonte secundária) — [UGREEN](https://www.ugreen.com.br/nbr-10152-quanto-ruido-a-norma-aceita-em-cada-ambiente-e-como-e-medido/) [UNVERIFIED na norma].

### Inferences
- Se a fala normal ficar em torno de 60 dB a 1 m (valor não verificado), ruído de fundo de 65–70 dB já supera a fala normal, obrigando voz elevada; isso é aritmética sobre um número não verificado [HYPOTHESIS].

### Gaps
- Níveis de voz (normal, elevada, gritada) com fonte: não encontrado/verificado. Sugestões de fonte a procurar: ANSI S3.5 / ISO 9921, EPA 1974 Levels Document (tabelas de interferência de fala), WHO 1999 (35 dB LAeq para inteligibilidade em salas de aula). Todos [UNVERIFIED].
- SIL / SII: não verificado.

## 5. Incômodo, cognição, sono e risco cardiovascular na faixa 55–70 dB (associação vs causalidade)

### Takeaway
As evidências da WHO (2018) mostram associações dose-resposta já a partir de ~45–55 dB (incômodo, sono, IHD), com qualidade de evidência que varia de muito baixa a alta. Em 65–70 dB Lden a fração de altamente incomodados é de ~21–28% (rodovia) e, para sono noturno, 12% de altamente perturbados a 65 dB Lnight. A WHO descreve essas relações como associações em estudos observacionais; a evidência é majoritariamente transversal para incômodo.

### Cited Findings
- Incômodo (ver item 1): rodovia 20,9% (65) → 28,4% (70) %HA; ferrovia 25,0 → 33,9; aeronaves 45,5 → 55,5 — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- Sono: 60 → 65 dB Lnight: %HSD 8,5 → 12,0 (rodovia) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]. Revisão sistemática de sono feita para a WHO (primeiro autor M. Basner, 2018) — [PMC5877064](https://pmc.ncbi.nlm.nih.gov/articles/PMC5877064/) (aparece na busca; só título/ resumo; não lido na íntegra).
- IHD: RR 1,08 por 10 dB Lden (rodovia), evidência alta, estudos a partir de 53 dB; hipertensão: sem associação significativa em rodovia (RR 0,97) — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]
- A WHO classificou a evidência de %HA para rodovia como de baixa qualidade global, com "association" e não "causation" como linguagem usada nas recomendações ("is associated with adverse health effects") — [WHO IRIS PDF](https://iris.who.int/bitstreams/f53c45ba-11d3-4502-a424-c1cf49f5a053/download) [VERIFIED]

### Inferences
- Sono: cada +5 dB em Lnight na faixa 60–65 acrescenta ~3,5 p.p. de pessoas altamente perturbadas (8,5 → 12,0), enquanto de 45 → 50 acrescenta 1,3 p.p.; a curva é convexa. Cuidado: Lnight (nível do período noturno, fachada externa) difere de dB no quarto.
- Vale distinguir população exposta (probabilidade) de efeito individual: os números são prevalências de %HA/%HSD por nível, não risco certo para uma pessoa.

### Gaps
- EEA (Environmental noise in Europe 2020 / relatórios posteriores) e WHO/JRC "Burden of disease from environmental noise" (2011): não consultados [UNVERIFIED].
- Münzel et al. (revisões cardiovasculares): não consultado [UNVERIFIED].
- Estudos brasileiros de incômodo/ruído urbano: não pesquisados.

## Observações de qualidade das fontes
- Fontes primárias lidas no texto: WHO 2018 (IRIS), NBR 10151:2019 (cópia UESB, formatação OCR ruidosa mas tabela legível), eCFR/OSHA (trechos), NIOSH (trechos + página catálogo), EPA archive (trecho), gov.br NR-15 (trecho).
- Fontes secundárias/comerciais (blogs, TRT4): usadas só para corroborar; sinalizadas.
- Correção interna: tentei brevemente URLs que eu mesmo chutei (NCBI NBK535980 era um documento WHO sobre uterotônicos; PMC6427563 era um artigo sobre cisticercose); ambos irrelevantes e descartados, nada deles usado.
