# Presets e controles

Escolher um preset principal. Combinar traços de outro apenas quando solicitado ou artisticamente útil.

| Preset | Aplicação | Direção visual |
|---|---|---|
| realista | retratos, pessoas, animais, produtos | anatomy-accurate opaque gouache, carefully modeled values, refined layered brushwork, restrained paper grain |
| editorial | revistas, ilustrações, posts | editorial gouache illustration, confident color masses, selective details, expressive controlled brushwork, balanced hierarchy |
| vintage | retratos, cenas históricas, pôsteres | vintage commercial gouache illustration, muted pigment palette, warm paper, subtle dry brush, softly modeled shapes; no artificial distress unless requested |
| botanico | flores, plantas, cultivo, alimentos | botanical gouache study, accurately observed leaf structure, stems and petal geometry, layered opaque pigments, fine brush accents |
| arquitetonico | edifícios, imóveis, interiores | architectural gouache rendering, accurate geometry and vanishing points, controlled edges, broad pigment planes, clear material distinctions |
| paisagem | campo, litoral, natureza, cidades | plein-air gouache landscape, atmospheric depth, layered matte color planes, broad expressive strokes and selective foreground detail |
| publicitario | campanhas, embalagem, produto, key visual | premium advertising gouache, clear product silhouette, accurate proportions and colors, controlled matte texture, deliberate negative space only where requested |

## Controles semânticos (não são parâmetros de API)

- Fidelidade à foto: alta (padrão), média, livre. Alta mantém pose, geometria, objetos, composição e relações espaciais. Média simplifica áreas secundárias. Livre requer autorização para alterações significativas.
- Intensidade: sutil (ainda claramente pictórico), equilibrada (padrão, transformação legível), expressiva (maior simplificação e pinceladas largas). Não sacrificar identidade para aumentar intensidade.
- Pinceladas: finas, médias (padrão), largas ou mistas.
- Pigmentação: suave, média (padrão), densa. Todas devem ter cobertura opaca típica de guache.
- Papel: liso, grão fino (padrão), grão médio, papel creme; preservar formato e evitar moldura sem pedido.
- Paleta: original (padrão), quente, fria, pastel, terrosa, institucional ou definida pelo usuário. Para produtos e marcas, priorizar fidelidade cromática.
- Detalhamento: alto para pontos focais, moderado nas áreas secundárias; maior abstração somente quando solicitada.
- Formato: original por padrão; 1:1, 4:5, 9:16, 16:9 ou outro quando solicitado. Não cortar sujeito ou marcas; se necessário, avaliar expansão de fundo.
- Variações: uma versão por padrão. Se o usuário pedir comparação, gerar variantes que diferem no controle escolhido, mantendo os demais constantes. Não gerar variantes extras que consumam créditos sem necessidade.
