# Ficha · x-monisburst-501574

- **Fuente:** ~/Desktop/projects/Cloudflare/asset/Monisburst-2136501574864400384.mp4
- **Duración / formato:** 34.4 s · 3840x2160 (16:9) @ 60 fps · con música, sin VO
- **Cortes detectados:** 17 (plano medio 1.91 s) · música ~123 BPM (beat 0,488 s)
- **Ingerido:** carpeta con frames/, cuts/, strips/, contact.jpg, beats.json
- **Qué es:** concepto de lanzamiento (fan-made / spec) de un agente de IA "Muse by Meta". Copiamos gramática, nunca logo, mascota ni marca.

## En una línea
Manifiesto tipográfico sin voz: la frase se escribe en pantalla palabra por palabra (la palabra nueva llega en azul pálido y se asienta a tinta) y entre frases se intercalan pruebas cortas (UI, fotos con chips, órbita de integraciones). Se ve premium por la disciplina: un solo fondo lavanda con trama de puntos, una sola tipografía geométrica, un solo azul, y cada frase tiene un "truco" de texto distinto (caret gigante, texto detrás del sujeto, glifos que orbitan, serif cursiva de remate).

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 0–5 s solo texto (2 frases); de 8,4 s a 20 s alterna 1 frase ↔ 1 prueba cada ~1,2–1,9 s; 20–31 s planos de prueba más largos (slider 2 s, órbita 5 s); remate 31,3–33,2 s y logo 33,2–34,4 s. Varios cortes caen cerca de un golpe (9,47≈9,54; 10,68≈10,76; 12,17≈12,22; 15,73≈15,64), otros no: el ritmo lo marca el tecleo, no el beat. |
| Transiciones | Casi todo corte seco sobre el mismo fondo (se siente continuo). Salidas de texto por blur+fade (7,2–7,3 s "Your personal AI agent" se desenfoca ~10 px y se apaga). 1,5 s: la frase "Introducing Meta ai" se abre en dos y del hueco brota un collage de tarjetas. 2,25 s: las dos palabras se separan en diagonal, viran a azul y se desenfocan (falsa profundidad). 9,5 s: corte a blanco puro con un punto negro que se encoge y se vuelve el bullet de "Get things done.". |
| Cámara | Casi fija. Deriva lenta: "Introducing" entra ~1,35× con blur y en ~0,2 s queda nítido; luego sigue encogiendo despacio (~0,9×) hasta 0,75 s. La escena de la mascota (8,4–9,4 s) hace zoom-out + leve rotación. La órbita (25,4–31 s) gira continuo. |
| Easing / física | Entradas rápidas (2–4 frames a 60 fps para blur→nítido), luego deriva lineal lenta. El slider avanza $207→$249 en ~1 s con desaceleración. Sin overshoot visible en el texto. |
| Tipografía | Sans geométrica tipo Gilroy/Satoshi, regular/medium, tracking normal, tamaño pequeño (≈ 3–4 % del alto) para casi todo; UNA excepción gigante: "Work" a ≈ 40 % del alto con caret degradado negro→azul (15,7–16,5 s). Acento tipográfico: "answer" en serif cursiva caligráfica azul que cambia de trazo (4,25–4,75 s). Color: palabra nueva en azul claro (≈ #8AA4F0), vira a negro ~0,25 s después. |
| Composición | Texto centrado o a 1/4 izquierda; splits 1:1 (panel azul con titular a la izquierda, UI blanca a la derecha, 5,25–8,4 s). Marcos de selección tipo Figma (esquinas con handles de 4 px) alrededor de la frase ("Do more then just answer", "Browse the web"). Cruces finas (+) en esquinas de chips sobre fotos. |
| Color / textura | Fondo lavanda #E8EAF4→#CDD3EE en degradado vertical + trama de puntos de píxel tipo "datos" a ~20 % de opacidad. Azul único #1F5CE0 para logo, chips y acentos. Fotos cálidas/oscuras (stock lifestyle) con overlay de chips translúcidos. Sombras azuladas suaves bajo tarjetas. |
| Sonido | Pista electrónica ~123 BPM; no se analizaron SFX en detalle (no evaluado). |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0–1,5 | "Introducing" → "Introducing Meta ai" centrado | blur-in desde grande + deriva de encogido; palabra añadida | la frase se parte en dos |
| 2 | 1,5–3,0 | del hueco brota el logo + collage de tarjetas y mascota | frase que se abre para dejar pasar el objeto | palabras se separan en diagonal con blur azul → corte |
| 3 | 3,0–5,2 | "Do more then just *answer*" dentro de marco de selección; cursor entra | marco que crece con el texto; remate en serif cursiva | corte |
| 4 | 5,2–7,1 | split: "Meet Muse by Meta" (azul→negro por palabra) + grafo de nodos | split 1:1, cola de color por palabra | corte |
| 5 | 7,1–8,4 | "Your personal AI agent" + tarjeta "Connections" que suma íconos | idem | blur-out |
| 6 | 8,4–9,5 | mascota con chips flotantes (asana, slack, "Book it please!") | constelación de chips, zoom-out | corte a blanco |
| 7 | 9,5–10,7 | punto negro grande se encoge → "• Get things done." | punto que se vuelve bullet | corte |
| 8 | 10,7–12,2 | foto chica con celular + chips "Describe your goal / Reply mail" con cruces | chips de UI sobre foto | fade con blur |
| 9 | 12,2–13,8 | "Muse can break it down" → "into actionable [img] steps" | palabra reemplazada por imagen inline | corte |
| 10 | 13,8–15,7 | ventanas de UI apiladas con cursores "Muse agent 1/2/3" | multi-cursor de agentes | corte |
| 11 | 15,7–16,6 | caret gigante teclea "Work" (≈1 letra / 0,15–0,2 s) | excepción de escala con caret | corte a versión pequeña |
| 12 | 16,6–18,8 | "Work across all apps" pequeño se teclea, se vuelve input y brotan íconos de apps | texto que se vuelve campo | corte |
| 13 | 18,8–20,0 | "Browse the web" en marco de selección; la mano arrastra un conector | marco Figma + conector | corte |
| 14 | 20,0–22,0 | chica recortada; "Manage" / "everyday" gigantes pasan DETRÁS de ella | texto detrás del sujeto | la frase se achica a titular arriba-izq "Manage everyday ▢ task for you" |
| 15 | 22,0–25,4 | foto con chip "From organizing" → selector de horas con mano que toca 10:30 | prueba de UI | corte |
| 16 | 25,4–27,0 | slider "Shopping cart limit set" $207→$249 | control animado | fade a blanco |
| 17 | 27,0–28,1 | foto hombre + "planning your next trip" tecleado con cola azul | chip sobre foto | corte |
| 18 | 28,1–31,3 | órbita de ~14 íconos de apps alrededor de un círculo con foto | anillo de artefactos girando | corte |
| 19 | 31,3–32,1 | "built in safeguard" sobre código desenfocado | texto sobre textura de código | corte |
| 20 | 32,1–33,2 | "{[( You stay in control )]}" con glifos < > [ ( ) que orbitan alrededor | glifos que orbitan la frase | corte |
| 21 | 33,2–34,4 | logo azul centrado, fondo pasa de blanco a gris oscuro | fundido de fondo bajo logo | negro |

## Técnicas reutilizables → TECHNIQUES.md
- Cola de color por palabra (azul → tinta) — refina "Dictado con cola de color".
- Caret gigante como excepción de escala — refina "Una sola excepción de escala como puntuación".
- Texto gigante detrás del sujeto recortado (nueva).
- La frase se abre y deja pasar el objeto (nueva).
- Glifos de código que orbitan la frase (nueva).
- Marco de selección que abraza la frase — refina "Cursor que dibuja el contenedor y lo llena".

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Un solo sistema visual**: 1 fondo, 1 tipografía, 1 azul en 34 s. Medible: paleta ≤ 3 colores fuera de fotos; 1 familia tipográfica (+1 serif de acento usada una vez).
- **Cada frase tiene su truco** y ninguno se repite (split, cursiva, caret gigante, texto detrás, glifos). Medible: ≥ 5 tratamientos de texto distintos, ninguno dos veces.
- **Prueba después de cada promesa**: tras cada frase viene un plano de UI/foto de 1–2 s.
- **Débil (honesto)**: textos con erratas ("then" por "than", "limet"), texto muy pequeño para 9:16, mezcla de fotos stock de estilos dispares, el tramo 22–31 s pierde la energía tipográfica y se vuelve catálogo; el logo final no tiene animación propia (aparece y el fondo se oscurece). Sin VO, el mensaje depende de leer frases cortas.
