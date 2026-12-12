# Curriculum Tester

Un skill para [Claude Code](https://claude.com/claude-code) que revisa un CV con 6 agentes. Cada uno lo lee desde un papel distinto de un proceso de selección real, y al final se escribe un CV nuevo **sin inventar datos**.

```
CV ──► 1. ATS (filtro automático: palabras clave, formato, puntuación)
   ├─► 2. Gerente de contratación (¿lo llamo a entrevista?)
   ├─► 3. Postulante competidor (¿destaca entre 200 CVs?)
   ├─► 4. Jefe del área (¿resuelve mi problema hoy?)
   └─► 5. CEO (¿qué valor aporta al negocio?)
                    │
                    ▼
        6. Revisor final: verifica cada crítica, escribe el CV nuevo
                    │
                    ▼
        Verificación: ATS + gerente otra vez → Word y PDF
```

## Instalación

Copia esta carpeta en tu carpeta de skills de Claude Code:

- Windows: `%USERPROFILE%\.claude\skills\curriculum-tester\`
- macOS / Linux: `~/.claude/skills/curriculum-tester/`

Opcional: para invocar cada agente por su nombre (`cv-1-ats`, `cv-2-gerente-contratacion`, …), copia también los archivos de `agents/` a `~/.claude/agents/`.

Para exportar a Word hace falta Python con python-docx:

```
pip install python-docx
```

## Uso

En Claude Code, dile algo como:

> Quiero mejorar mi CV para prácticas de desarrollo en Lima. Aquí está mi PDF y mi LinkedIn.

O directamente:

> Pasa mi CV por los 6 agentes.

Claude transcribe tu CV, lanza los agentes, te hace preguntas cerradas sobre lo que falta y te entrega el CV en Word y PDF. Si apuntas a dos tipos de puesto, por ejemplo desarrollo y soporte de TI, hace un CV para cada uno.

## Contenido

| Archivo | Qué es |
|---|---|
| `SKILL.md` | Instrucciones para Claude: flujo, reglas y exportación |
| `agents/1-ats.md` … `agents/6-revisor-final.md` | Instrucciones de cada agente |
| `scripts/md2docx.py` | Convierte el CV en Markdown a un .docx de una columna, listo para ATS |

## Reglas clave

- Nunca inventa empleos, fechas, cifras ni certificados. Lo que falta, lo pregunta.
- Las críticas de los agentes se verifican antes de aplicarlas. No se aceptan a ciegas.
- El formato es apto para ATS: una columna, sin tablas, iconos ni foto, y con el contacto en el cuerpo del documento.
