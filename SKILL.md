---
name: curriculum-tester
description: Revisa y reescribe un CV con 6 agentes que simulan un proceso de selección real. Son un filtro ATS, un gerente de contratación, tres lectores (postulante competidor, jefe del área y CEO) y un revisor final que junta las críticas y escribe un CV nuevo sin inventar datos. Úsalo cuando el usuario quiera crear, mejorar, evaluar o adaptar su CV u hoja de vida a un puesto u oferta. También cuando pregunte si su CV pasa un filtro ATS o pida "pasar mi CV por los agentes".
---

# Revisión de CV con 6 agentes

Las instrucciones de cada agente están en `agents/`. El exportador a Word está en `scripts/md2docx.py`.

## Qué pedir al usuario
- El CV actual en PDF, Word o texto.
- Su LinkedIn como texto pegado, capturas o "Guardar en PDF". LinkedIn suele pedir inicio de sesión: no intentes entrar en su cuenta.
- Su GitHub o portafolio. Léelo solo si es público.
- El puesto objetivo, el texto de una oferta real si la hay, y el país o ciudad.

Si no da el puesto, infiérelo del CV y dilo. Si apunta a dos tipos de puesto (por ejemplo desarrollo y soporte de TI), haz un CV por puesto: cada ATS busca palabras clave distintas.

## Flujo
1. Transcribe el CV a `cv/cv-original.md`. Lo que el usuario dice en el chat y no está en el CV va en una sección aparte, "Datos adicionales del candidato".
2. Lanza en paralelo el agente 1 (ATS) y los agentes 3, 4 y 5 (postulante, jefe del área y CEO).
3. Cuando termine el ATS, lanza el agente 2 (gerente de contratación) con su informe.
4. Guarda cada informe en `cv/informe-N-<rol>.md` para que el revisor los lea.
5. Lanza el agente 6 (revisor final) con el CV, los 5 informes y la **lista de hechos confirmados**. Escribe el CV nuevo en `cv/cv-vN.md` y devuelve preguntas para el usuario.
6. **Revisa tú el CV del revisor antes de seguir.** Puede borrar datos que el usuario confirmó o colar alguno que nadie confirmó. Corrígelo.
7. Haz al usuario las preguntas del revisor, cerradas (sí/no o un número) y ordenadas por impacto. Aplica sus respuestas.
8. Verificación: pasa el CV nuevo por el ATS y el gerente de contratación. Si no mejora, vuelve al paso 5, con un máximo de 2 vueltas.
9. Exporta (ver abajo) y entrega PDF y Word.

### Cómo lanzar cada agente
Usa un subagente de propósito general con un prompt como este:

> Lee tus instrucciones en `<ruta>/agents/1-ats.md` y aplícalas al CV en `<ruta>/cv/cv-vN.md`. Puesto: practicante de TI en Lima, Perú. Se entrega en 1 página. No edites archivos; devuelve tu informe en español.

Si los archivos de `agents/` están instalados en `~/.claude/agents/`, también se pueden invocar por su nombre (`cv-1-ats`, etc.).

## Reglas
- **No inventes nada:** ni empleos, fechas, cifras, niveles, usuarios, resultados, certificados ni enlaces. Lo que falte se pregunta.
- **Lista de hechos confirmados:** guarda las frases literales del usuario y lo que comprobaste en sus repositorios o en su LinkedIn, y pásasela siempre al revisor. Él no puede quitar un hecho confirmado sin motivo ni añadir uno sin confirmar.
- **Los informes de los agentes son opiniones, no hechos.** El revisor marca cada crítica como válida, dudosa o incorrecta. Por ejemplo, si un agente dice que una tecnología "no está respaldada" pero aparece en el README de un repo, la crítica es incorrecta.
- **El CV final no lleva marcadores como `[COMPLETAR]`:** solo hechos confirmados.
- **Formato ATS:** una sola columna, sin tablas, iconos ni foto. Encabezados estándar, contacto en el cuerpo (no en el encabezado de Word) y fechas MM/AAAA.
- **Avisa de los riesgos que veas**, como credenciales expuestas en un repo público que un reclutador va a abrir.

## Exportar a Word y PDF
`scripts/md2docx.py` convierte el Markdown del CV a un .docx de una columna. Necesita python-docx (`pip install python-docx`).

```
python scripts/md2docx.py cv/cv-vN.md CV.docx
```

El Markdown que entiende:
- `# Nombre`. Las 2 líneas que siguen se centran: titular y contacto.
- `## Sección`
- `- viñeta`
- `**negrita**`
- Líneas sueltas.

Para contar páginas y sacar el PDF:
- **Windows con Word:** usa COM desde PowerShell: `Documents.Open`, luego `ComputeStatistics(2)` para las páginas y `SaveAs2(ruta, 17)` para el PDF.
- **Otros sistemas:** `soffice --headless --convert-to pdf CV.docx`.

Si pasa de 1 página, recorta en este orden: primero texto (viñetas largas, líneas repetidas, secciones que puedan juntarse), luego márgenes (mínimo 1 cm) y al final la fuente (mínimo 9,5 pt).
