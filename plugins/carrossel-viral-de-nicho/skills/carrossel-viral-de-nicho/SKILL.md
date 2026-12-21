---
name: "carrossel-viral-de-nicho"
description: "Transforma artigo acadêmico, post, documento ou livro em carrossel viral de nicho, sempre em português, para Instagram, TikTok e LinkedIn, com ganchos fortes, arte sacra/clássica em domínio público e design de estética sacra analógica."
---

# Carrossel Viral de Nicho

Objetivo: pegar um material denso (artigo acadêmico, postagem, documento, livro, sermão, transcrição, link) e entregar um carrossel pronto para publicar, que pare o scroll, prenda até o último slide e tenha design de nível profissional, na linguagem visual descrita na seção 5.

## REGRA ZERO: TUDO EM PORTUGUÊS
- **Todo carrossel é escrito em português do Brasil**: capa, slides, legenda, hashtags, CTA, textos alternativos, variações de capa. Sem exceção.
- Vale **mesmo quando a fonte está em inglês, alemão, grego, latim ou outro idioma**: leia no original, escreva em português. Traduza ideias, não frases; o texto deve soar como escrito originalmente em português.
- Citações bíblicas: use tradução em português (pergunte qual o usuário prefere; padrão: Almeida Revista e Corrigida, domínio público) e cite a referência.
- Termos técnicos sem tradução consagrada: termo em português e, se ajudar, o original entre parênteses uma vez.
- Títulos de obras e nomes próprios ficam no original; o resto, em português.
- Conversas, perguntas e relatórios ao usuário: também em português.
- Só mude o idioma se o usuário pedir explicitamente para aquele carrossel.

## Fluxo
1. Preparar o ambiente
2. Ler e destrinchar a fonte
3. Perguntas de alinhamento
4. Roteiro com arquitetura viral
5. Direção de arte (perfil de estilo)
6. Curadoria e tratamento de imagens
7. Produção
8. Revisão (de preferência por agente separado)
9. Entrega

Use a lista de tarefas (TaskCreate/TaskUpdate) para acompanhar.

---

## 1. Preparar o ambiente
Verifique o que existe e instale o que faltar (se a rede permitir). Se não der, siga com o que houver e avise em uma linha.
- **Python 3** com `pillow`, `numpy`, `requests` (grão, duotone, aberração cromática, recolor).
- **Playwright + Chromium** (`pip install playwright && playwright install chromium`) para exportar HTML → PNG. Alternativa: Chrome headless.
- Opcionais: `opencv-python` (blur de movimento, recorte inteligente), `rembg` (recorte de figuras), `colorthief` (paleta da obra).
- Fontes via Google Fonts no HTML; para exportar offline, baixar .ttf em `fonts/`.
- No desktop: uma pasta por carrossel, `carrosseis/AAAA-MM-DD-tema/` com `fonte/`, `imagens/originais/`, `imagens/tratadas/`, `slides/`, `export/`, `creditos.md`.
- Conectores/plugins úteis (sugerir sem travar): Google Drive/Notion (fontes e arquivo), navegador (Claude in Chrome) para sites de museus e referências, tipo de artefato **Design** se a sessão listar.

---

## 2. Ler e destrinchar a fonte
- Leia tudo (skills de PDF/DOCX; livros por capítulo). Material grande: **agentes em paralelo**, um por capítulo/seção, cada um devolvendo tese, 3 insights, dados citáveis com página e 1 frase marcante.
- Ficha interna: tese central (1 frase); 5–12 insights; ponto de tensão (o que contraria o senso comum); evidências com localização; vocabulário do nicho; **metáforas visuais** que a fonte sugere (cruz, cordeiro, coroa de espinhos, mar, montanha, jardim, deserto, luz).
- Nunca invente dados, citações, autores ou versículos.

---

## 3. Perguntas de alinhamento
Antes de escrever, use **AskUserQuestion** (até 4 por rodada, opções tiradas da fonte; mais rodadas se o usuário pedir). Banco:

**Conteúdo**: ângulo (3 opções da fonte); público (leigos, cristãos em geral, líderes, estudantes de teologia, acadêmicos); profundidade; objetivo (salvar, compartilhar, comentar, seguir, link); tom (profético/confrontador, contemplativo, didático, pastoral); opinião pessoal a incluir; tradução bíblica preferida.

**Formato**: plataformas (Instagram 4:5, TikTok 9:16, LinkedIn); nº de slides (padrão 8–10); post único ou série.

**Visual**: qual variante do estilo (seção 5.4) puxar mais; usar fotos do próprio usuário (pregando, retrato)?; @/assinatura.

Não repita perguntas já respondidas. Se o usuário não estiver presente, escolha a opção mais forte, declare no topo da entrega e siga.

---

## 4. Roteiro com arquitetura viral (em português)
Padrão: **8 a 10 slides** para artigos e posts; **10 a 14** para livros e temas densos (máx. 15).

### 4.0 Equilíbrio conteúdo × design
O carrossel precisa **ensinar de verdade**. O design serve ao conteúdo, não o substitui. Regra prática: no máximo **1 em cada 4 slides** pode ser só imagem + frase curta (pausa visual); todos os outros carregam explicação real da matéria. Quem lê o carrossel inteiro deve conseguir explicar o tema a outra pessoa.

### 4.1 Encadeamento (os slides conversam entre si)
Antes de escrever, monte o **fio narrativo**: uma única pergunta ou tensão que atravessa o carrossel do primeiro ao último slide (ex.: "por que Agostinho diz que o mal não tem substância?"). Cada slide responde a uma parte dessa pergunta e prepara a próxima.

Técnicas obrigatórias:
- **Ponte de entrada**: cada slide do miolo começa retomando o anterior em poucas palavras ("Se o mal não é uma coisa, então o que é?", "Mas isso gera um problema:", "É aqui que entra...", "Por isso...").
- **Ponte de saída**: o slide termina abrindo o próximo passo (uma pergunta, um "mas", uma consequência, "veja o porquê →").
- **Progressão lógica clara**, escolhendo um arco: problema → causa → explicação → exemplo → objeção → resposta → conclusão; ou conceito → origem histórica → desenvolvimento → aplicação hoje; ou mito → evidência → verdade → implicação.
- **Conceitos definidos antes de usados**: se um termo aparece (ex.: "privatio boni", "kenosis"), um slide anterior o explicou em linguagem simples.
- **Exemplos e analogias** em pelo menos 2 slides, para tornar o abstrato concreto.
- **Marcadores de percurso** (opcional): "1/3 do argumento", "o ponto central", "a objeção", ou um pequeno rótulo de seção no topo do slide (ex.: "I. O PROBLEMA", "II. A RESPOSTA").
- Antes de desenhar, leia o roteiro só pelas frases-ponte: elas devem formar, sozinhas, um resumo coerente do argumento. Se não formarem, reescreva.

Em livros: escolha **um eixo** (uma tese ou um capítulo-chave) em vez de resumir o livro todo; se houver mais de um eixo forte, proponha uma série (parte 1, 2, 3), cada parte com o seu próprio fio e a sua conclusão.

1. **Capa (gancho)**: frase curta e cortante, estilo aforismo/sentença. Padrões:
   - Confronto: "Pare de pedir a Deus que abençoe o que Ele nunca te pediu para fazer."
   - Contraste paralelo: "Um rótulo mora na sua bio. A fé mora nas suas escolhas."
   - Pergunta aberta: "O que acontece quando Jesus diz não?"
   - Frase incompleta que obriga a deslizar: "O maior presente que Deus pode te dar —"
   - Afirmação de identidade: "Você não é um acidente."
   - Dado/autoridade: "Um estudo de 80 anos descobriu ..."
   - Contradição: "Tudo que te ensinaram sobre X está errado."
2. **Slide 2 (retenção)**: aprofunda a tensão; não entrega tudo.
3. **Miolo (5–10)**: um passo do argumento por slide, com **estrutura de slide explicativo**:
   - frase-ponte curta (retoma o anterior);
   - título forte (a ideia do slide);
   - **explicação de 2 a 4 frases** (o porquê, o como, a evidência, o exemplo);
   - fecho que abre o próximo slide.
   Recursos: antes/depois, mini-história, versículo ou citação curta com referência, dado em destaque, analogia. No máximo 1 em cada 4 slides é pausa visual (imagem + frase).
4. **Virada / clímax**: a frase mais forte do carrossel.
5. **Penúltimo slide (opcional)**: síntese salvável dos passos ("em 3 linhas") ou aplicação prática.
6. **ÚLTIMO SLIDE = CONCLUSÃO (sempre, obrigatório)**. Não é um CTA nem um "segue para mais". É o fechamento de tudo que o carrossel percorreu, retomando o fio narrativo do slide 1. Escolha o tipo pelo tema:
   - **Reflexão final**: para temas existenciais, espirituais, pastorais. Amarra o percurso numa ideia que fica com o leitor (pode terminar com uma pergunta ao leitor ou uma frase de peso).
   - **Conclusão didática ("em resumo, isso quer dizer...")**: para temas difíceis, técnicos, acadêmicos. Diz com clareza, em 3 a 5 frases, o que o leitor precisa ter entendido, sem jargão.
   Não precisa repetir a conclusão do autor/artigo: é a conclusão **do carrossel**, a que o percurso todo leva. Deve responder (ou ressignificar) a pergunta/tensão da capa.
   Crédito da fonte (autor, obra, ano) em letra pequena no rodapé desse slide. O CTA (salvar, comentar, compartilhar) vai na **legenda**, ou no máximo numa linha discreta no pé da conclusão, nunca como slide próprio depois dela.

Regras: frases claras e curtas, mas com conteúdo; capa ~12 palavras; slides explicativos **40 a 70 palavras**; conclusão 40 a 80 palavras; pausas visuais até 15; nada de clichê de IA ("no mundo de hoje", "vamos mergulhar", "jornada", "desvende"); poucos ou nenhum emoji; parafrasear a fonte; revisar ortografia, acentos e crase.

Mostre o roteiro slide a slide **com o fio narrativo no topo** (a pergunta que atravessa o carrossel) e siga para o design; ajustes depois.

---

## 5. Direção de arte: perfil de estilo "Sacro analógico"
O perfil abaixo define a linguagem visual do carrossel. **Inspire-se em referências, não copie**: nunca use logo, nome, fotos, frases ou artes específicas de outros criadores. O resultado tem que parecer do usuário.

### 5.1 Essência
Arte sacra e clássica (ícones, mosaicos bizantinos, pintura renascentista/barroca, iluminuras, tapeçarias florais, ornamentos) **relída como filme analógico**: grão pesado, cor saturada, recortes extremos, desfoque, vazamento de luz. Sensação: sagrado + cru + contemporâneo, como uma fotografia em 35 mm de um afresco, ou um pôster de show feito em risografia. Pouco texto, muito impacto.

### 5.2 Paleta
Cores chapadas e saturadas, quase sempre 2–3 por slide:
- **Vermelho sangue/cinabre** `#E3261F` (dominante; fundos, cruz, mantos)
- **Azul ultramar profundo** `#1B1F6B` / azul royal `#2440D8`
- **Preto quente** `#0B0A0A`
- **Amarelo-limão ácido** `#E4FF1A` / amarelo dourado `#F2E21B` (cor do texto e ornamentos)
- **Verde musgo** `#4E6B2E` (auréolas, vegetação)
- Apoio: dourado de mosaico, rosa pálido de luz quente, azul céu de filme.
Combinações-chave: vermelho + azul ultramar; vermelho + preto + amarelo; preto + amarelo-limão; vermelho + verde musgo.

### 5.3 Tipografia (sempre amarela-limão, branca ou na cor de acento)
Alterne entre estas famílias, uma por carrossel como principal (+ no máx. uma secundária):
1. **Sem serifa condensada fina e alta** (`Antonio` 300, `Oswald` 200/300, `Big Shoulders Display` 300): frases grandes, entrelinha apertada (0.9), justificada com espaços largos entre palavras, às vezes sobrepondo a foto.
2. **Capitulares serifadas clássicas/lapidares** (`Cinzel`, `Forum`, `Marcellus`, `Cormorant SC`): caixa alta, **justificada em bloco** com grandes vãos entre palavras, como inscrição; também títulos pequenos empilhados entre ornamentos.
3. **Grotesca bold "anos 2000"** (`Arimo`/`Archivo` bold, tracking negativo) em amarelo-esverdeado com contorno escuro/sombra: tom irônico, estilo cartaz de TV antiga.
4. **Sem serifa pequena e discreta** (`Inter` 500, branca, ~28–34 px) centralizada sobre paisagem escura: frase íntima, muito espaço vazio.
5. **Palavra única gigante** em cor chapada com contorno (ex.: "ALEGRIA" em azul), quase como recorte de papel.
Recursos: texto pode **vazar pela borda** do slide; palavras cortadas pelo enquadramento; texto sobre o rosto/figura (mas sem esconder olhos em retratos). Nunca mais de 2 famílias no mesmo carrossel.

### 5.4 Tipos de slide (variantes do estilo)
- **A. Recorte abstrato**: detalhe extremo de uma obra (braço da cruz, coroa de espinhos, ornamento) até virar forma gráfica; cores chapadas, grão pesado. Ótimo para capas sem texto ou com uma palavra.
- **B. Ícone/mosaico + tipografia**: figura sacra frontal (anjo de mosaico, Madona, santos com auréola) com texto grande amarelo sobreposto, cortando as bordas.
- **C. Pintura renascentista sobre fundo escuro**: Cristo, apóstolos, cordeiro; luz dramática; pequenos ornamentos lineares amarelos nos cantos.
- **D. Moldura ornamental**: bordas de iluminura/arabescos vermelhos sobre preto emoldurando um detalhe (mão, rosto) ou o texto.
- **E. Natureza de filme**: mar batendo em rochas, montanha com vazamento de luz arco-íris, campo de flores tipo tapeçaria (millefleur), grama ao vento; frase curta branca e pequena.
- **F. Foto do usuário** (se ele fornecer): pregando/retrato com luz quente; texto condensado amarelo-limão grande sobre a foto, ou capitulares justificadas.
- **G. Colagem pop**: forma recortada (estrela, cruz) chapada em cor primária sobre foto granulada + palavra única.
- **H. Ironia retrô**: imagem fotográfica antiga (céu, globo, paisagem) com texto grotesco bold amarelo-esverdeado contornado.
- **I. Slide explicativo** (o mais usado no miolo): imagem tratada em sangria total, mas com uma **área de leitura** escurecida/recolorida (metade inferior, um terço lateral ou um bloco de cor chapada) onde fica o texto: rótulo de seção pequeno em capitulares, título em condensada grande amarelo-limão, explicação em sem serifa legível (Inter/Manrope 32–38 px, branco ou creme, entrelinha 1.35, alinhada à esquerda, máx. ~45 caracteres por linha). Mantém o grão, a paleta e os ornamentos: denso de conteúdo, mas ainda com a estética.
- **J. Conclusão**: fundo mais calmo (preto quente, vermelho chapado ou detalhe escuro de obra), rótulo "EM RESUMO" / "PARA TERMINAR" / "O QUE ISSO SIGNIFICA" em capitulares pequenas, texto da conclusão em tamanho médio e bem legível, um ornamento fino de fechamento (cruz pequena, ◆◆◆, linha) e crédito da fonte no rodapé. Visualmente deve sentir-se como o "amém" do carrossel.

Um carrossel usa 3–4 variantes de imagem + a variante I no miolo + a J no fim, sempre com a mesma paleta e o mesmo tratamento de filme. Capa: de preferência A, B ou F.

### 5.5 Tratamento de imagem (obrigatório em toda imagem)
- **Grão de filme** forte (ruído monocromático 8–18%, granulação visível no celular).
- **Saturação e contraste altos**, pretos levemente esmagados, cores "de impressão".
- **Desfoque/blur de movimento** e foco suave em partes da imagem.
- **Aberração cromática** (deslocar canais R/B 3–8 px) e **vazamento de luz** (light leak arco-íris, halo quente).
- **Recolor**: trocar cores originais para a paleta (ex.: fundo de ícone vira vermelho chapado, auréola vira verde musgo, céu vira azul ultramar). Duotone vermelho/azul ou vermelho/preto.
- **Textura de impressão**: risografia, leve desalinhamento de camadas, papel/tecido escaneado, vinheta sutil.
- **Enquadramento**: crop muito fechado e inesperado; formas cortadas pela borda.
- Ornamentos: linhas finas amarelas (cetros, ramos, losangos ◆◆◆, pequenas cruzes, estrela de 8 pontas) desenhadas em SVG, discretas, em cantos ou laterais.

### 5.6 Sistema de layout
- Formatos: 1080×1350 (4:5). TikTok 1080×1920 (9:16) com área segura (sem texto nos 150 px do topo, 350 px da base, 120 px da direita).
- Imagem quase sempre em **sangria total** (ocupa o slide inteiro).
- Texto: na capa e nas pausas visuais, **enorme** (50–80% da área, justificado) ou **minúsculo** (frase única). Nos slides explicativos e na conclusão, hierarquia clara de 3 níveis (rótulo pequeno → título grande → explicação média legível) dentro de uma área de leitura com contraste garantido.
- Margens 60–90 px quando o texto não vaza.
- Legibilidade: texto sobre imagem precisa de contraste (escurecer/recolor a área, ou amarelo-limão sobre tons escuros). Corpo nunca abaixo de 28 px.
- Numeração/@ discretos (pequenos, mesma cor do texto) ou ausentes, de acordo com a preferência do usuário.
- Continuidade entre slides: uma obra ou forma que atravessa dois slides (panorama fatiado) pelo menos uma vez no carrossel.
- Proibido: gradientes de template, ícones genéricos, sombras "de Canva", visual limpo/corporativo demais, fotos de banco com cara de stock sem tratamento, logos e personagens de terceiros, fotos de pessoas famosas.

---

## 6. Curadoria de imagens
O usuário quer imagens da internet e obras de arte, com muita criatividade (troca de cores, recortes, colagens).

### 6.1 Onde buscar (ordem)
Domínio público / CC0 com download em alta:
1. **The Met Open Access** — API `collectionapi.metmuseum.org/public/collection/v1/search?hasImages=true&isPublicDomain=true&q=...`
2. **Art Institute of Chicago** — `api.artic.edu/api/v1/artworks/search?q=...` (filtrar `is_public_domain`), imagens IIIF.
3. **Rijksmuseum** (CC0), **National Gallery of Art** (Open Access), **Smithsonian Open Access** (CC0), **Cleveland Museum of Art** (CC0), **SMK**, **Paris Musées**.
4. **Wikimedia Commons** — confira a licença de cada arquivo (ícones bizantinos, mosaicos de Ravena, iluminuras, tapeçarias).
5. **Biblioteca Nacional Digital / Brasiliana Fotográfica** para acervo brasileiro.
6. **Google Arts & Culture**: ótimo para descobrir obras e detalhes, mas nem tudo é domínio público e não há download livre. Ache a obra lá, baixe do museu ou do Wikimedia com licença confirmada.
7. Fotos de natureza/texturas: **Unsplash**, **Pexels** (licença livre).

Buscas úteis (em inglês nos acervos): "Byzantine icon", "mosaic angel", "Agnus Dei", "crown of thorns", "Ecce Homo", "Book of Hours border", "millefleur tapestry", "halo saints", "Crucifixion detail", "Madonna and Child icon", "illuminated manuscript ornament".

### 6.2 Regras
- Só imagem com licença verificada. Na dúvida, não use.
- `creditos.md`: título, artista, ano, acervo, link, licença. Crédito discreto no slide final ou na legenda.
- Sem fotos de pessoas reais identificáveis atuais (exceto o próprio usuário, se ele enviar), logos, capas, personagens.
- Obra em domínio público pode ser recolorida, cortada e combinada à vontade; cite a original.
- A imagem deve reforçar a ideia do slide (metáfora visual), não decorar.
- Muitos slides: agentes em paralelo para curadoria (3 opções por slide, com link, licença e motivo).

### 6.3 Receitas de tratamento (Python/PIL + numpy)
Crie um script `tratar.py` reutilizável com funções:
- `grao(img, intensidade=0.12)` — soma ruído gaussiano monocromático.
- `aberracao(img, desloc=5)` — desloca canal R para a esquerda e B para a direita.
- `recolor(img, [cor_sombra, cor_meio, cor_luz])` — mapa de gradiente pela luminância.
- `duotone(img, c1, c2)`.
- `light_leak(img)` — gradiente radial quente/arco-íris em `screen`.
- `blur_movimento(img, k=25, angulo)` em uma máscara parcial.
- `satura(img, 1.4)`, `contraste(img, 1.25)`, `vinheta(img)`.
Aplique sempre: recolor/saturação → blur parcial → aberração → grão. CSS (`mix-blend-mode`, `filter`) serve para variações rápidas, mas o grão final deve estar no PNG.

---

## 7. Produção
- Se a sessão listar o tipo de artefato **Design**, crie por ele (editável/exportável).
- Senão: HTML único com cada slide em `<section>` 1080×1350, Google Fonts, imagens tratadas (base64 ou caminho relativo), ornamentos em SVG inline, + página de prévia deslizável publicada como artefato.
- Exportar PNG por slide com Playwright (viewport 1080×1350; screenshot por elemento): `01-capa.png`, `02-...`. Gerar PDF com todos (LinkedIn). Versão 9:16 reposicionando, não esticando.

### Agentes (quando valer a pena)
- Extração da fonte (um por capítulo) · curadoria de imagens · tratamento de imagens · você orquestra roteiro, direção de arte e montagem · **revisor independente** no fim.
Carrossel curto e simples: faça direto, sem agentes.

---

## 8. Revisão
Screenshot de cada slide e checklist (idealmente com revisor independente):
- [ ] **Todo o texto em português**, sem erros de ortografia, acento ou crase?
- [ ] A capa funciona sozinha, em miniatura no feed?
- [ ] Cada slide dá motivo para deslizar? Há clímax?
- [ ] **Encadeamento**: cada slide retoma o anterior e abre o próximo? Lendo só as frases-ponte, o argumento faz sentido?
- [ ] **Conteúdo suficiente**: os slides explicam de fato (40–70 palavras), com no máx. 1 em 4 sendo pausa visual? Termos técnicos foram explicados antes de usados?
- [ ] **O último slide é uma conclusão** (reflexão final ou "em resumo") que responde à tensão da capa, e não um CTA?
- [ ] Dados, citações e versículos corretos e da fonte?
- [ ] Estética fiel ao perfil 5: grão visível, paleta saturada, crops ousados, tipografia da lista?
- [ ] Contraste legível; nada cortado sem intenção; área segura no TikTok?
- [ ] Consistência do primeiro ao último slide?
- [ ] Imagens com licença verificada e creditadas?
- [ ] Nada copiado de outros criadores (frases, fotos, logo)?
Corrija e revise até passar.

---

## 9. Entrega (em português)
1. Prévia (artefato) + PNGs (4:5 e, se pedido, 9:16) + PDF.
2. **Legenda**: gancho na 1ª linha, 3–6 linhas de valor, CTA, créditos.
3. **3 variações de capa** (texto) para teste A/B.
4. **Hashtags**: 3–6 de nicho em português.
5. **Texto alternativo** por slide.
6. **TikTok**: texto do 1º segundo, tipo de áudio sugerido (instrumental ambiente, coral, tendência), legenda curta.
7. `creditos.md`.
8. Decisões tomadas sozinho: uma linha cada.
Feche oferecendo ajustes (ângulo, variante visual, obras, nº de slides).