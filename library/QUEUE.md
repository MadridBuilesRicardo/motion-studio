# Cola de referencias por ingerir (priorizada para hackü)

Selección hecha a partir del dataset `_repos/awesome-opus-5-5-videos` (CC BY 4.0; likes del refresh 27-09-2026). Para ingerir: `python3 ~/.claude/skills/motion-studio/scripts/ref_ingest.py "<url>" [--cookies chrome]`.

| # | URL | Autor | Género / estilo | Por qué | Prompt/método disponible |
|---|---|---|---|---|---|
| 1 | https://x.com/addyosmani/status/2103009037164110327 | @addyosmani | Explicativo técnico (cómo funciona un navegador), azul-cian oscuro, 40 s | Proceso paso a paso: modelo para explicar agentes y automatizaciones | No |
| 2 | https://x.com/Ror_Fly/status/2102853258582880547 | @Ror_Fly | Receta en 6 pasos, íconos + timeline, fondo blanco, 30 s | Plantilla directa de microaprendizaje procedimental | Sí (prompt corto + imagen) |
| 3 | https://x.com/deedydas/status/2103174501345493197 | @deedydas | Manual IKEA → instructivo 3D narrado, 102 s | Documento fuente → lección (SOPs de clientes) | Pedido compacto |
| 4 | https://x.com/Miguel07Code/status/2102441708395041170 | @Miguel07Code | Lanzamiento de app con HyperFrames, UI real, claro, 58 s | Nuestro motor aplicado a un lanzamiento | No |
| 5 | https://x.com/leodev/status/2102781872107659270 | @leodev | Lanzamiento Social SDK, UI de chat, 56 s | Migró de Remotion a HyperFrames; dirección plano a plano | 7 lecciones: https://x.com/leodev/status/2102897952587133299 |
| 6 | https://x.com/twoclipping/status/2102554209166000267 | @twoclipping | Ad Hooklab: footage + UI + cifras, 120 BPM, 20 s | El prompt de ad más completo del dataset | Sí (en el post) |
| 7 | https://x.com/rexan_wong/status/2103707054108299437 | @rexan_wong | UI motion SaaS oscuro, 11 s | 487k vistas; método de 6 pasos contra el "one-shot" | Método en el post |
| 8 | https://x.com/deedydas/status/2102787937482252537 | @deedydas | Promo de startup, tipografía + charts + tarjetas UI, claro, 26 s | Top de ads × motion/UI (3.244 likes) | "Prompt corto" (verificar) |
| 9 | https://x.com/chhddavid/status/2102666619029999989 | @chhddavid | Ad "AI employee", motion/UI claro, 50 s | Lo más cercano temáticamente a hackü (agentes de IA) | Desconocido (autoría no verificada) |
| 10 | https://x.com/joaoli13/status/2102805376466891137 | @joaoli13 | Explicativo de ventana de contexto en PORTUGUÉS, 101 s | Tema IA en PT (hackü BR) | Sí: https://x.com/joaoli13/status/2102805381542220038 |
| 11 | https://x.com/devteamdrew/status/2102436464323661880 | @devteamdrew | Viaje de ciencia con mascota, flat cartoon, 32 s | 1,79M vistas; mascota que encadena escenas (microaprendizaje con personaje) | No |
| 12 | https://x.com/kimmonismus/status/2102844654169575547 | @kimmonismus | Historia de la IA como infografía, 180 s | Explicativo largo sin stock | Stack declarado |
| 13 | https://x.com/trq212/status/2102477340920152162 | @trq212 | Tráiler de rediseño web, 95 s | "Del changelog al video de lanzamiento" | Proceso descrito |
| 14 | https://x.com/pivi___/status/2103024907965612250 | @pivi___ | Promo de app en Remotion, ondas → UI, 32 s | Referencia troceada con ffmpeg + 4–7 keyframes por escena | Workflow: https://x.com/pivi___/status/2103110409397952580 |
| 15 | https://x.com/JurgenPloeger/status/2104131805175844923 | @JurgenPloeger | Lanzamiento: versión a mano vs. remake en código, 48 s | Calibra la crítica contra un original profesional | Nota: https://x.com/JurgenPloeger/status/2104132299222823272 |

Reservas: @jake11moran 2103237884564414633 (prompt por voz completo, HyperFrames) · @arambarnett 2104011150471917838 (cifras desde data slots) · @Lucas_IA_ 2103152093733253544 (skill + ElevenLabs/Whisper) · @kevin_t_ngo 2102437977435893771 (6.041 likes, dibujado a mano) · @Oscar_sanmillan 2103114698610683964 (artículo→video en español, H y V) · @WangYeruo 2103108551799632050 (4 temas × 2 idiomas).

## Launch films (motion-video-kit, 28 films del portafolio de Skale)
Fuente: echris6/motion-video-kit `launch-film-notes.md`. Los mecanismos ya están en `TECHNIQUES.md §I` como "sin ver". Al ingerir uno, revisa la ficha contra ese tiempo, afina la receta y marca la técnica con el slug. Prioridad = los más motion-first según el kit + cercanía a hackü.

| # | URL | Film | Momento a estudiar | Mecanismo |
|---|---|---|---|---|
| L1 | https://x.com/contraben/status/1968717444685394134 | Contra · Creative Arena | ~9.3–10.3 s | Foreground fly-through (el modelo del kit) |
| L2 | https://x.com/usewonder/status/2044099145997402272 | Wonder (2º video) ✅ ingerido 2026-12-14 → `x-usewonder-launch` | ~2.8–3.8 s (real: 2.5–4.0 s) | Selección → expansión, cursor como actor |
| L3 | https://x.com/interaction/status/2062575428213285352 | Poke · campaña 7 videos | ~3–6 s | Pedido → selector → confirmación ⭐ hackü · ✅ ingerida 2026-12-14 → `x-poke-campaign` (el post tiene 1 solo video de 42,9 s) |
| L4 | https://x.com/boltdotnew/status/2039024467846860972 | Bolt.new | ~19 s | Logo-portal; botón → estado "listo" |
| L5 | https://x.com/Replit/status/2049160182488576245 | Replit Slides | ~16.4 s | Resultado que se materializa |
| L6 | https://x.com/Replit/status/2060097656207413613 | Replit Canvas | ~21.7 s | Lienzo continuo con foco selectivo |
| L7 | https://x.com/Replit/status/2053891504989753817 | Replit Parallel Agents | ~42–45 s | Rieles persistentes |
| L8 | https://x.com/kushalbyatnal/status/2059278322287214750 | Extend | ~64–67 s | Descomposición registrada ⭐ hackü |
| L9 | https://x.com/contraben/status/1952725885146075406 | Contra · Indy | ~7 s | Muro → un actor, escaneo → resultados |
| L10 | https://x.com/MarkKnd/status/2022261281114468759 | Work Louder | ~12.9–13.9 s | Capas explotadas, corte duro coherente |
| L11 | https://x.com/hyojun_at/status/2069497198879048131 | AsideHQ | ~18 s | La acción causa la transición |
| L12 | https://x.com/aibek_design/status/1957856991608512898 | Wonder (1er video) | ~11–13 s | Cámara global + UI local acoplada |
| L13 | https://x.com/thaiscbranco_/status/2066912871649574945 | Taste | ~16.3 s | Anillo de artefactos |
| L14 | https://x.com/greynguyen/status/2048799663638171746 | Bevel | ~16 s | Pila de tarjetas |
| L15 | https://x.com/jehovahscript/status/2082868450847031354 | MadeThis | ~20 s | Carrusel con énfasis |
| L16 | https://x.com/AgentArcade/status/2077071110777029066 | AgentArcade | ~12.2 s | Pliegue en perspectiva |
| L17 | https://x.com/lancectk/status/2094830760410984550 | T:0 finance agent | ~16 s | Reordenar palabras + tachado a mano |
| L18 | https://x.com/budapp/status/2046605073741119800 | Buds | ~46 s | Resultados dentro de un workspace persistente |

Resto (menor prioridad: ritmo de charla/fundador o ya cubierto): TypeSafe https://x.com/completeskeptic/status/2099925682726002904 · Devin Voice https://x.com/cognition/status/2098142686486356185 · Poke × Cognition https://x.com/cognition/status/2080311229256540194 · Browserbase https://x.com/pk_iv/status/2041518621290266632 · Poke drones https://x.com/interaction/status/2034713714415608123 · ListenLabs https://x.com/itsalfredw/status/2011469284749594774 · Adaline https://x.com/arshdilbagi/status/2065826083224834345 · Pilot Protocol https://x.com/razvanr/status/2081756497814720657 · Tembo https://x.com/benjaminakar/status/1985754174911627546 · Conduit https://x.com/0xpunnk/status/2062598516544061537

## Lote "gaps motion-studio §5" (`_research/2026-12-gaps-motion-studio.md`) — procesado 28-dic-2026
Ingeridos (13): gh-heygen-hyperframes-launches (código) · x-hyperframes-hypereffects · x-hyperframes-autoedits · x-higgsfield-meta-ads · x-rezait-blender-pov · x-fokki-octopus-explode · x-nyxera-hummingbird · x-elvar-glass-octopus · x-mengto-home-office-3d · x-0chob-supercar-models · yt-hexmos-livereview-blender · x-emberxbt-blender-course (artículo) · gh-vibha-claude-video-effects (solo ideas). Descartado por el usuario: #11 Bloodshot.

Pendientes de ese lote:
- **Videos de los 3 lanzamientos de HeyGen** (claude-paper, texture, vfx-heygen-combined): pendiente: necesita el MP4. El repo no trae `renders/` y los enlaces `hyperframes.dev/viewer/…` ya no sirven video. Opción sin red: renderizar un tramo corto desde `_repos/hyperframes-launches` por `heavy.py` (no se hizo).
- **Posts que cita el curso de Ember** (no tienen video en el artículo; habría que ingerirlos uno por uno): ardilla de Daniel Zambrini (2.479 líneas, 10 h 40), postre de Dhruv Saroha, casa de Dan Fein, juego de demolición de Adil Alimzhanov, rally de Matthew, Jewel City de Higgsfield. Ids en `x-emberxbt-blender-course/article.md` ("post citado").
- **Sin URL de post todavía** (de motion-hunt.com): teclado mecánico de @heydevin (Blender + ElevenLabs) y explicativo Three.js de Uptimepage de @kevindatas.
