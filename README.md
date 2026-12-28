# motion-studio

Skill de Claude Code para hacer videos de alto nivel con código: aprende de videos de referencia, arma el video con HyperFrames y lo revisa cuadro a cuadro hasta que cada criterio llegue a 8/10.

## Instalar (una vez)

```bash
git clone https://github.com/MadridBuilesRicardo/motion-studio ~/.claude/skills/motion-studio
bash ~/.claude/skills/motion-studio/install.sh
```

`install.sh` revisa lo que hace falta (ffmpeg, yt-dlp, Python, uv, Node 22, gh) y dice cómo instalar lo que falte. Opcional:
- `install.sh --kits`: baja los kits públicos que usa la skill (edición de talking heads, launch films).
- `install.sh --whisper`: instala el transcriptor local.

**Llaves (solo para pasos pagos: metraje con IA, recorte de objetos, voz):** cada persona usa la suya, guardada en un archivo, nunca en el chat ni en el código.
- fal: `~/.config/motion-studio/fal.key`
- ElevenLabs: `~/.config/motion-studio/elevenlabs.key`

### En Windows (app de Claude, pestaña Code)

Pega en tu sesión de Claude: «Agrega la skill de github.com/MadridBuilesRicardo/motion-studio y dime cómo la incorporamos al flujo». Claude la clona en `%USERPROFILE%\.claude\skills\motion-studio` y corre `install.ps1`, que revisa lo que falta y da el comando `winget` de cada cosa. El tope de memoria necesita `python -m pip install psutil`.

## Actualizar

```bash
git -C ~/.claude/skills/motion-studio pull
```

## Usar

Abre Claude Code en la carpeta de tu proyecto y pide en lenguaje normal. La skill se activa sola:
- **Aprender de una referencia:** «mira este video: <enlace>» → descarga, desarma y guarda la ficha y sus técnicas en la biblioteca.
- **Producir un video:** «haz un video de 30 s, vertical, sobre <tema>» → brief, guion de planos, animación, revisión por cuadros y crítica hasta 8/10.
- **Criticar un video:** «revisa este video» → hojas de contacto, puntaje en 8 criterios y los 3 peores problemas con su tiempo.
- **Talking head o reel:** «edita esta grabación» → cortes de silencios y errores, subtítulos.

## Qué trae

- `SKILL.md`: las instrucciones que sigue Claude (modos A a D).
- `references/`: recetas probadas (recortar a la persona, interfaz dentro del celular, objeto 3D con física, lecciones de HyperFrames, rúbrica de crítica).
- `scripts/`: herramientas (ingesta de referencias, revisiones por cuadro, presupuesto de fal, recortes).
- `templates/`: plantillas listas (demo de feature, tutorial, recorte, 3D con física).
- `library/`: la biblioteca de referencias en versión liviana (fichas, catálogo `TECHNIQUES.md`, hojas de contacto; sin videos).

## Reglas que ya trae

- Todo trabajo pesado va por `scripts/heavy.py`: uno a la vez y con tope de 6 GB de memoria.
- Tope de USD 5 por video en generación pagada.
- HyperFrames fijado en `0.10.79`.

## Aportar

¿Una referencia o una técnica nueva? Fork o rama + PR. Ricardo revisa qué entra. Nunca subas llaves, nombres de clientes ni videos de terceros.
