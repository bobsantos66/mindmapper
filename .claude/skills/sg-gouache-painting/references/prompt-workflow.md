# Construção de prompts e revisão

## Estrutura recomendada (adaptar à foto)

Transform the supplied photograph into an authentic hand-painted opaque gouache artwork using [preset direction]. Treat the photo as the authoritative reference. Preserve [specific subject and identity landmarks], [pose and expression], [composition, perspective, camera framing and essential objects], and [required colors or brand details]. Render the scene through opaque water-based pigments, matte layered color masses, [brush size and edge treatment], [paper grain], and naturally varied brush pressure. Model light and shadow with pigment mixtures rather than photographic gloss. Apply [stylization intensity] with [detail priorities], keeping the reference recognizable. Maintain [aspect ratio and composition constraints]. Do not add, remove or replace essential elements unless explicitly requested. Avoid translucent watercolor washes as the dominant medium, glossy oil impasto, plastic CGI, airbrushed digital gradients, uniform vector edges, fake canvas filters, exaggerated facial features, distorted anatomy, invented lettering, watermarks and signatures.

Use the exclusion clause where negative prompts are unsupported. If a tool supports a separate negative prompt, transfer only the relevant exclusions to it; do not invent numeric knobs. Adapt to tool-specific input requirements, not assumed model syntax.

## Exemplos de execução

### Retrato corporativo
Pedido: “Transforme essa foto em guache realista, não mude meu rosto.”
Usar realista; fidelidade alta; intensidade equilibrada; pinceladas finas/mistas; grão fino. Inventariar traços faciais observáveis, idade aparente, cabelo, óculos, expressão, pele, roupa e recorte. Manter fundo e proporção, salvo pedido diverso. Conferir especialmente olhos, nariz, boca e mandíbula. Se houver alteração, solicitar reparo localizado preservando o restante.

### Imóvel em paisagem
Pedido: “Faça uma pintura em guache deste empreendimento para uma campanha.”
Usar arquitetônico como base, com massas de cor de paisagem quando pertinentes. Preservar volumetria, posição das aberturas, número de elementos visíveis, topografia e perspectiva. Não inserir amenidades ou alterar arquitetura. Reservar espaço para texto só se solicitado; verificar cores e elementos do empreendimento.

### Série de embalagens
Pedido: “Mesmo guache editorial nas cinco fotos.”
Fixar direção visual e paleta após a primeira versão aprovada, conservar proporções de cada produto e rótulos. Não alterar textos legais, quantidades ou marcas. Usar referência aprovada para coerência, quando o editor permitir. Validar cada arquivo separadamente e comparar a série.

### Sem foto ou sem ferramenta
Sem foto, pedir o arquivo para transformar. Se for um pedido de prompt genérico, devolver a estrutura personalizada sem alegar que a foto foi analisada. Sem editor de imagem disponível, devolver o prompt e esclarecer que não houve renderização. Uma ferramenta que gera imagens sem aceitar referência não garante transformação fiel da foto original.
