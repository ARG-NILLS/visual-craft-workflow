<p align="center">
  <img src="assets/visual-craft-workflow-banner.png" alt="Visual Craft Workflow de ARG-NILLS. Diseño, UX, interacción y marketing de producto con evidencia." width="100%">
</p>

<p align="center">
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-6352CB?style=for-the-badge" alt="Formato Agent Skills"></a>
  <a href="https://github.com/ARG-NILLS/visual-craft-workflow/releases/tag/v1.4.1"><img src="https://img.shields.io/badge/Versi%C3%B3n-v1.4.1-146B9F?style=for-the-badge" alt="Versión 1.4.1"></a>
  <a href="workflow.json"><img src="https://img.shields.io/badge/Recorridos-12-6848B8?style=for-the-badge" alt="12 recorridos"></a>
  <a href="#-guías"><img src="https://img.shields.io/badge/Gu%C3%ADas-8-007C73?style=for-the-badge" alt="8 guías"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licencia-MIT-946005?style=for-the-badge" alt="Licencia MIT"></a>
</p>

<h1 align="center">Visual Craft Workflow</h1>

<p align="center"><strong>Diseñá, auditá y mejorá productos digitales con tu IA.</strong><br>
Conservá la marca y las tecnologías del proyecto, incluso cuando cambiás de modelo.</p>

<p align="center">
  <a href="https://github.com/ARG-NILLS/visual-craft-workflow/releases/latest/download/Visual-Craft-Workflow-para-chat.md"><strong>💬&nbsp;Usar&nbsp;en&nbsp;un&nbsp;chat</strong></a> ·
  <a href="https://github.com/ARG-NILLS/visual-craft-workflow/releases/latest/download/visual-craft-workflow.zip"><strong>📦&nbsp;Descargar&nbsp;ZIP</strong></a> ·
  <a href="#-instalación"><strong>⚙️&nbsp;Instalar</strong></a> ·
  <a href="#-flujo-adaptable"><strong>▶️&nbsp;Ver&nbsp;demo</strong></a>
</p>

## 🚀 Probalo en un minuto

Adjuntá la [guía para chat](https://github.com/ARG-NILLS/visual-craft-workflow/releases/latest/download/Visual-Craft-Workflow-para-chat.md) junto con una captura o un enlace que tu IA pueda abrir. Si ya instalaste la skill, pedila por su nombre.

> Usá visual-craft-workflow. Auditá el registro desde el boletín hasta la confirmación del alta. Conservá la campaña actual. No edites ni envíes nada. Decime qué pudiste verificar y cómo probarías lo que falta.

**Así se lee el resultado del [ejemplo de registro](examples/registro.json)**

- ✅ **Comprobado.** El enlace del ejemplo conserva el plan, la campaña y la posición del formulario.
- 🟡 **Pendiente.** Falta confirmar que la herramienta de analítica reciba una sola alta.
- 🧪 **Siguiente prueba.** Completá un registro autorizado en un entorno de prueba y contrastá el evento con la campaña.

Es un ejemplo con datos ficticios. Si solo tenés una captura, la revisión puede evaluar la jerarquía visual. El foco, la navegación y la medición quedan pendientes hasta probarlos.

## 🧭 Flujo adaptable

El pedido define el recorrido. Una auditoría se limita a observar. Un ajuste conserva el resto del producto. Un rediseño puede incluir estrategia, composición, interacción y pruebas.

<p align="center">
  <a href="assets/flujo-de-pedido-en-cuatro-etapas.png"><img src="assets/flujo-de-pedido-en-cuatro-etapas.png" alt="Seis ejemplos de pedidos, cada uno con su primera etapa, el trabajo según el alcance y el cierre con evidencia." width="100%"></a>
</p>

<details>
<summary><strong>▶️ Ver el recorrido animado · 16,5 segundos</strong></summary>

![Ejemplo animado de cómo cambia el recorrido según el pedido](assets/recorrido.gif)

[Descargá el video original en 4K](https://github.com/ARG-NILLS/visual-craft-workflow/releases/latest/download/Visual-Craft-Workflow-ejemplo.webm) · [WebM en el repositorio](assets/Visual-Craft-Workflow-ejemplo.webm) · [Diagrama estático](assets/flujo-de-pedido-en-cuatro-etapas.png)

La animación muestra una selección de recorridos. El archivo de rutas contiene la lista completa.

</details>

<details>
<summary><strong>🔀 Explorar los 12 recorridos</strong></summary>

| Pedido | Qué hace la skill |
| --- | --- |
| Auditoría | Reúne evidencia y prioriza hallazgos sin editar. |
| Ajuste puntual | Corrige lo autorizado y verifica el área afectada. |
| Proyecto nuevo | Define público, dirección, estados y tarea principal. |
| Rediseño | Compara alternativas con el mismo criterio y reutiliza componentes. |
| Movimiento | Prueba interrupciones, reapertura y movimiento reducido. |
| Material visual | Revisa legibilidad y controles con y sin efectos de vidrio. |
| Marketing | Conecta objetivo, audiencia, mensaje, canal y recursos. |
| Medición | Revisa eventos, privacidad y continuidad de las etiquetas UTM. |
| Trabajo combinado | Alinea la experiencia, la promesa y el evento que mide el resultado. |
| Repositorio | Contrasta portada, documentación, ejemplos y versión publicada. |
| Diagrama | Verifica el origen, la condición y el destino de cada conexión. |
| Fuera de alcance | Deriva la tarea sin agregar etapas visuales innecesarias. |

[Definición de rutas en JSON](workflow.json) · [16 casos de evaluación](evals/evals.json)

</details>

## 📥 Instalación

Podés usar la edición de chat sin instalar programas. Para un agente que admita [Agent Skills](https://agentskills.io/specification), descomprimí el [ZIP](https://github.com/ARG-NILLS/visual-craft-workflow/releases/latest/download/visual-craft-workflow.zip) y conservá la carpeta `visual-craft-workflow` con su [SKILL.md](SKILL.md) y las referencias.

**Si ya la tenés**, comprobá qué carpeta abre tu agente y qué versión figura en el manifiesto. Actualizá desde el mismo canal, conservá tus ajustes y evitá una segunda copia.

<details>
<summary><strong>Codex · instalación personal</strong></summary>

En PowerShell, para una instalación nueva con Git, ejecutá lo siguiente.

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
git clone https://github.com/ARG-NILLS/visual-craft-workflow.git "$HOME/.agents/skills/visual-craft-workflow"
```

Abrí una sesión nueva si la skill todavía no aparece. [Ubicaciones de skills en Codex](https://developers.openai.com/codex/skills/).

</details>

<details>
<summary><strong>Gemini CLI · instalación desde GitHub</strong></summary>

```sh
gemini skills install https://github.com/ARG-NILLS/visual-craft-workflow.git
```

Revisá el origen antes de aceptar. Comprobá la instalación con `/skills list` en una sesión interactiva. [Documentación de Gemini CLI](https://geminicli.com/docs/cli/skills/).

</details>

<details>
<summary><strong>MiniMax Code · instalación por proyecto</strong></summary>

Desde la raíz del proyecto, en PowerShell, ejecutá lo siguiente.

```powershell
New-Item -ItemType Directory -Force ".minimax/skills" | Out-Null
git clone https://github.com/ARG-NILLS/visual-craft-workflow.git ".minimax/skills/visual-craft-workflow"
```

Volvé a abrir la sesión y revisá las skills disponibles. [Directorios admitidos en MiniMax Code](https://github.com/MiniMax-AI/minimax-code/blob/main/docs/tui-capabilities.md#skill-directory-links).

</details>

La detección, las herramientas y los permisos dependen del cliente. Estas rutas están documentadas. La validación de la versión cubre el paquete y el ejemplo local.

## 🔁 Continuá en otra IA

Guardá el objetivo, las decisiones, la evidencia y la próxima prueba en una [ficha de traspaso](references/portable-workflow.md). Sacá credenciales y datos privados. Volvé a confirmar los permisos en la nueva sesión.

| Control | Pregunta |
| --- | --- |
| **Inicio** | ¿Qué necesita lograr la persona y qué hay que preservar? |
| **Antes de actuar** | ¿La acción y su destino están autorizados? |
| **Entrega** | ¿Qué mejoró, qué empeoró y qué falta comprobar? |

Podés hacer los tres controles en texto o conectarlos como hooks desde una aplicación compatible. La instalación no activa hooks automáticamente.

<details>
<summary><strong>🧪 Probar el validador local y entender sus resultados</strong></summary>

Con Python 3.10 o posterior, desde la raíz del paquete, ejecutá estos comandos. Usan la biblioteca estándar.

```sh
python -B scripts/validar_flujo.py examples/registro.json --evento inicio
python -B scripts/validar_flujo.py examples/registro.json --evento antes_de_actuar
python -B scripts/validar_flujo.py examples/registro.json --evento entrega
```

- **0** · La ficha es coherente para ese control.
- **2** · Hay un error de formato o una acción fuera del alcance declarado.
- **3** · La entrega tiene fallas, evidencia pendiente o cobertura insuficiente.

En el ejemplo obtenés **0, 0 y 3**. Falta verificar el evento de alta. El [validador](scripts/validar_flujo.py) revisa lo declarado. No ejecuta las acciones ni comprueba permisos de una cuenta.

Para correr las pruebas del paquete, usá `python -B -m unittest discover -s tests`. [Ver la integración continua](https://github.com/ARG-NILLS/visual-craft-workflow/actions/workflows/validar.yml).

</details>

## 🧩 Guías

| Cuando necesitás… | Consultá |
| --- | --- |
| Definir composición, tipografía o diagramas | [Dirección visual](references/visual-direction.md) |
| Elegir componentes y revisar estados | [Interfaces](references/ui-tooling.md) |
| Trabajar gestos, ritmo y accesibilidad | [Movimiento](references/motion.md) |
| Aplicar reflejos y transparencias legibles | [Vidrio líquido](references/liquid-glass-style.md) |
| Planificar un lanzamiento y medir campañas | [Marketing de producto](references/marketing-workflow.md) |
| Priorizar fallas con evidencia | [Revisión de calidad](references/quality-review.md) |
| Presentar un proyecto y preparar su versión | [Repositorios](references/repository-visual.md) |
| Pasar el trabajo a otra IA | [Continuidad entre modelos](references/portable-workflow.md) |

<details>
<summary><strong>📣 Ejemplo de marketing y atribución con UTM</strong></summary>

La guía cubre estrategia, contenido, adquisición, conversión, retención y medición. Activá solo lo que necesitás. Una mejora esperada sigue siendo una hipótesis hasta medirla.

Para identificar visitas desde un boletín externo, mantené la convención de la campaña existente.

```text
https://example.com/alta?utm_campaign=Abri2026&plan=pyme&utm_source=boletin&utm_medium=email#formulario
```

Comprobá que cada redirección conserve los valores y que el evento se registre una sola vez. Evitá datos personales en los parámetros. Preparar un enlace no autoriza enviar una campaña ni gastar presupuesto.

</details>

---

Creado y mantenido por [**ARG-NILLS**](https://github.com/ARG-NILLS) · [Notas de versión](https://github.com/ARG-NILLS/visual-craft-workflow/releases/latest) · [Historial](CHANGELOG.md) · [Licencia MIT](LICENSE)

Al redistribuir el proyecto, conservá el aviso de autoría y el texto de la licencia. Los recursos y dependencias de terceros mantienen sus condiciones de uso.
