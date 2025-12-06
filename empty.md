Esto es parte del proyecto "GeminiAgentPlaywright" que captura el objetivo: replicar el algoritmo de un video de YouTube (adaptado de Claude a Gemini). Incluyo la explicación adjunta para contextualizar la intención del proyecto.

Leer context.md en esta misma ruta para tener el proceso de desarrollo más en detalle.

# 📝 Notas Detalladas del Video

## (00:00:00) H1: El Problema: Agentes de IA "Ciegos" en el Desarrollo Front-End

### (00:00:08) H2: El "90% Faltante" de las Capacidades de la IA de Código
* (00:00:09) El presentador, Patrick Ellis, introduce un flujo de trabajo que, según él, desbloquea el "90% faltante" de las capacidades de diseño de Claude Code.
* (00:00:14) Esto se aplica a Claude Code, Cursor y otros agentes de codificación para el desarrollo front-end.
* (00:00:22) **El Problema Común:** Los desarrolladores piden a la IA un "diseño moderno y atractivo" (se muestra el prompt: `> Plz make this look REALLY good and modern`).
* (00:00:26) **El Resultado Común:** La IA produce una "UI genérica de ShadCN púrpura" que es funcional pero visualmente insípida (se muestra un ejemplo de una aplicación de aprendizaje de idiomas).
* (00:00:32) Se siente imposible lograr refinamientos "píxel perfect" y se termina en círculos tratando de convencer al modelo.

### (00:00:39) H2: La Metáfora de la "Venda en los Ojos"
* (00:00:39) **Cita Clave:** "No es culpa del modelo. Es el entorno en el que estás colocando a esos agentes".
* (00:00:47) El problema central es que los desarrolladores están "tomando una inteligencia increíble de nivel de doctorado y la están forzando a diseñar... esencialmente con los ojos vendados".
* (00:00:52) (Efecto visual de código verde sobre los ojos del presentador para ilustrar la "venda").
* (00:00:55) Los modelos de IA no pueden *ver* sus propios diseños; solo pueden ver el código que escriben.
* (00:01:00) **Término Clave:** Solo están utilizando el lado de **texto** de su modalidad, no el lado de **visión**.

## (00:01:04) H1: La Solución: Playwright MCP (Model Context Protocol)

### (00:01:07) H2: Dando "Ojos" a la IA
* (00:01:08) La solución es una única herramienta que le da a la IA "ojos para ver".
* (00:01:14) **Herramienta Clave:** **Playwright MCP** (Model Context Protocol).
* (00:01:16) Esto permite a los agentes de IA controlar el navegador, tomar capturas de pantalla, iterar en sus diseños y autocorregirse.

### (00:01:21) H2: El Flujo de Trabajo de "Superpoderes de Diseño"
* (00:01:23) El presentador explica que demostrará su flujo de trabajo exacto, que incluye:
    * (00:01:29) **Subagentes (Subagents)**
    * (00:01:31) **Comandos de Barra Diagonal (Slash Commands)**
    * (00:01:32) **Configuración de MCP (MCP Config)**
    * (00:01:37) **CLAUDE.md** (El archivo de configuración de Claude)
* (00:01:43) También cubrirá los "modelos mentales y tácticas" más poderosos.
* (00:01:44) (Visual: Se muestran 5 diagramas que se explicarán más adelante: "Iteration (Agentic) Loop", "Playwright MCP Capabilities", "Model's Training Data", "Playwright MCP Workflows", "Orchestration Layer").
* (00:01:55) (El presentador se presenta: Patrick Ellis, CTO y Cofundador de Snapbar).
* (00:02:03) (Visual: Se muestra una comparación "Antes" y "Después" de su sitio web personal, rediseñado usando este flujo de trabajo. El "Después" es significativamente más pulido y moderno).

## (00:02:27) H1: Inmersión Profunda: ¿Qué es Playwright?

### (00:02:27) H2: Definición y Contexto
* (00:02:30) **Definición: Playwright** es un framework desarrollado por Microsoft.
* (00:02:32) Su propósito principal es para **Pruebas Web (Web Testing) y Automatización**.
* (00:02:44) (Visual: Diapositiva "What is Playwright?").
* (00:02:45) **Recurso:** `https://github.com/microsoft/playwright`
* (00:02:45) **Recurso:** `https://github.com/microsoft/playwright-mcp`
* (00:02:47) (Visual: Se muestra la página de GitHub de Playwright, destacando sus 75.9k estrellas).
* (00:02:53) Permite la automatización entre navegadores (cross-browser), soportando Chromium, Firefox y WebKit.

### (00:02:59) H2: ¿Qué es Playwright MCP (Model Context Protocol)?
* (00:02:59) (Visual: Se muestra la página de GitHub de `playwright-mcp`).
* (00:03:04) **Definición: MCP (Model Context Protocol)** es un servidor que proporciona capacidades de automatización del navegador a los LLM (Modelos de Lenguaje Grandes) usando Playwright.
* (00:03:05) **Función Clave:** Permite a los LLM interactuar con páginas web a través de **instantáneas de accesibilidad estructuradas**, evitando la necesidad de entradas basadas en píxeles o modelos de visión complejos.
* (00:03:04) **Características Clave de MCP:**
    * **Rápido y ligero**: Utiliza el árbol de accesibilidad de Playwright, no entradas basadas en píxeles.
    * **Amigable con LLM (LLM-friendly)**: No se necesitan modelos de visión; opera puramente sobre datos estructurados.
    * **Aplicación determinista**: Evita la ambigüedad de los enfoques basados en capturas de pantalla.
* (00:03:05) **Requisitos:**
    * Node.js 18 o más reciente.
    * Un cliente MCP (ej. VS Code, Cursor, Windsurf, Claude Desktop, Goose, Gemini CLI, etc.).
* (00:03:10) (Visual: Muestra cómo instalar para "Claude Code" usando el comando CLI: `claude mcp add playwright npx @playwright/mcp@latest`).

## (00:03:29) H1: Modelos Conceptuales para Flujos de Trabajo Agénticos

### (00:03:30) H2: Modelo 1: La Capa de Orquestación (Orchestration Layer)
* (00:03:30) (Visual: Diagrama titulado "Orchestration Layer").
* (00:03:34) **Concepto Clave:** Debes poner a Claude Code (el "cerebro") en un framework o base para que tenga éxito.
* (00:03:38) Este framework se compone de 3 pilares:
    * (00:04:02) 1. **Contexto (Context):** Los prompts, documentos y la base de código (`prompts, docs, codebase`).
    * (00:03:59) 2. **Herramientas (Tools):** Herramientas que la IA puede usar, como `grep`, búsqueda web y MCPs (incluyendo Playwright).
    * (00:03:55) 3. **Validadores (Validators):** Definiciones claras de éxito, como criterios de aceptación, guías de estilo y maquetas de UI (`acceptance criteria, style guides, UI mocks`).
* (00:04:05) Este modelo (Contexto + Herramientas + Validadores) es cómo se obtienen resultados 10x.

### (00:04:16) H2: Modelo 2: El Bucle de Iteración (Agéntico)
* (00:04:17) (Visual: Diagrama de flujo titulado "Iteration (Agentic) Loop").
* (00:04:19) Esto se describe como el "santo grial" de la productividad.
* (00:04:22) El bucle permite a los agentes ejecutarse durante períodos más largos (ej. 30 minutos, 1 hora) e iterar para lograr un resultado mucho mejor.
* (00:04:27) **Descripción del Bucle:**
    1.  **Claude Code** recibe una **Especificación (Spec)** (ej. guía de estilo, maqueta de UI).
    2.  (Implícito) Claude Code escribe código.
    3.  **Claude Code** realiza una **Verificación de Herramienta (Tool Check)** (ej. `Playwright Screenshot`).
    4.  La herramienta devuelve la información (la captura de pantalla) a **Claude Code**.
    5.  **Claude Code** compara la salida de la herramienta con la **Especificación** original.
    6.  El bucle se repite, permitiendo a la IA **autocorregirse**.

## (00:05:51) H1: Capacidades y Flujos de Trabajo de Playwright MCP

### (00:05:51) H2: Modelo 3: Datos de Entrenamiento del Modelo
* (00:05:52) (Visual: Diagrama de pastel titulado "Model's Training Data").
* (00:05:56) La gran mayoría de los datos de entrenamiento de un LLM son **Texto / Common Crawl**.
* (00:05:59) Una porción más pequeña es **Código (Code)**.
* (00:06:01) Una porción aún más pequeña son **Imágenes (Images)**.
* (00:06:03) **Punto Clave:** Sin Playwright, cuando se usa Claude Code solo en la terminal, se está "dejando sobre la mesa" toda la inteligencia visual del modelo (la porción de Imágenes).
* (00:06:18) Al usar Playwright MCP para proporcionar capturas de pantalla, se desbloquea esta modalidad visual y la inteligencia asociada a ella.

### (00:07:28) H2: Capacidades Detalladas de Playwright MCP
* (00:07:29) (Visual: Diapositiva enumerando "Playwright MCP Capabilities").
* (00:07:34) 1. **Captura automática de capturas de pantalla** (La más importante para el diseño).
* (00:08:06) 2. **Lectura de registros de la consola del navegador** (Reading browser console logs).
* (00:08:12) 3. **Lectura de registros de la red del navegador** (Reading browser network logs).
* (00:08:21) 4. **Emulación de dispositivos y varios tamaños de navegador** (Para pruebas responsivas).
* (00:08:34) 5. **Navegación por el navegador** (Navigating the browser) (ej. hacer clic, desplazarse, escribir texto).

### (00:08:48) H2: Flujos de Trabajo Detallados de Playwright MCP
* (00:08:49) (Visual: Diapositiva enumerando "Playwright MCP Workflows").
* (00:08:51) 1. **Iterar agénticamente en el Front-End** mediante capturas de pantalla/registros (produciendo UIs mucho mejores).
* (00:09:01) 2. **Corregir agénticamente errores de UI** y errores de consola.
* (00:09:05) 3. **Navegar por el navegador** para reproducir estados de error, buscar errores, obtener contexto adicional o enviar datos de formularios.
* (00:09:30) 4. **Renderizar visualmente (y capturar/extraer) URLs de referencia** (para inspiración de diseño).
* (00:09:54) 5. **Automatizar pruebas / auditoría de accesibilidad**.
* (00:10:03) 6. **Pruebas de diseño responsivo móvil**.
* (00:10:17) 7. **Extracción de datos (Data scraping)** / flujos de trabajo de navegador automatizados.
* (00:10:45) 8. **Convierte a Claude Code en un agente de navegador** (¡Este es el punto principal!).

## (00:11:13) H1: Demostración Práctica: Instalación y Configuración de Agentes

### (00:11:14) H2: Revisión de la Documentación y Configuración de MCP
* (00:11:33) (Visual: Se muestra el `README.md` de `playwright-mcp` en GitHub).
* (00:11:33) Se pueden pasar varios argumentos de configuración a Playwright.
* (00:11:37) Ejemplo: `--browser <browser>` permite especificar `chrome`, `firefox`, `webkit`, `msedge`.
* (00:11:53) Ejemplo: `--device <device>` permite emular un dispositivo (ej. "iPhone 15").
* (00:11:59) Ejemplo: `--headless` ejecuta el navegador en modo sin cabeza (sin UI). Por defecto es `headed` (visible).
* (00:12:08) (Visual: Se muestra la sección "Getting Started" > "Claude Code").
* (00:12:12) **Comando de Instalación:** `claude mcp add playwright npx @playwright/mcp@latest`

### (00:12:16) H2: Demostración en la Terminal: Añadiendo el Servidor MCP
* (00:12:17) (Visual: El presentador ejecuta el comando de instalación en su terminal).
* (00:12:18) (Salida: `MCP server playwright already exists in local config`).
* (00:12:22) El presentador inicia Claude (`claude`).
* (00:12:25) Escribe el comando `/mcp` para gestionar los servidores MCP.
* (00:12:27) (Visual: Muestra los servidores MCP conectados: `context`, `firecrawl`, `playwright`).
* (00:12:37) (Visual: Muestra los detalles del servidor Playwright: Estado: conectado).
* (00:12:42) (Visual: Muestra las 24 herramientas que Playwright pone a disposición de Claude, como `browser.close`, `evaluate.javascript`, `take.screenshot`, `click`, `Maps.to`, etc.).

### (00:13:08) H2: Configuración de Agentes y Contexto (`CLAUDE.md`)
* (00:13:09) (Visual: Se muestra el explorador de archivos de VS Code y el archivo `CLAUDE.md`).
* (00:13:12) **Concepto Clave:** El archivo `CLAUDE.md` es el "cerebro" o la memoria persistente para Claude Code en un repositorio específico. Contiene configuración del proyecto, comandos, arquitectura, etc.
* (00:14:12) (Visual: Se muestra el archivo `design-review.md`). Esto se identifica como un **Subagente**.
* (00:14:19) (Visual: Se muestra el archivo `design-principles.md`). Esto se identifica como un **Archivo de Contexto**.
* (00:14:26) (Visual: Se muestra `CLAUDE.md` de nuevo). La sección "Design Principles" enlaza a los archivos de contexto.
* (00:14:30) Ejemplo: `Comprehensive design checklist in /context/design-principles.md`
* (00:14:31) Ejemplo: `Brand style guide in /context/style-guide.md`
* (00:14:38) (Visual: Se muestra el archivo `design-principles.md`). Contiene principios de diseño de alto nivel (Filosofía de Diseño, Tokens de Diseño, etc.).
* (00:15:37) H2: Comandos de Barra Diagonal vs. Subagentes
* (00:15:38) (Visual: Se muestra `design-review-unpublished-commits.md`). Esto es un **Comando de Barra Diagonal (Slash Command)**.
* (00:15:47) **Propósito:** Tareas rápidas y específicas. Este comando revisa los cambios de diseño en los commits no publicados.
* (00:15:50) (Visual: La lista de verificación del comando instruye explícitamente a la IA para que use Playwright: "2. **Navigate to affected pages** - Use `mcp_playwright_browser_navigate`...").
* (00:16:08) Esto demuestra cómo integrar las herramientas de MCP directamente en los flujos de trabajo de los comandos.
* (00:16:43) (Visual: Se muestra `design-review.md`). Esto es un **Subagente**. Los subagentes se guardan en la carpeta `.claude/agents/`.
* (00:17:15) **Recurso de Plantilla:** El presentador basó su agente en el agente `claude-code-security-review` del repositorio de GitHub de Anthropic.
* (00:17:39) (Visual: Se muestra el archivo `security-review.md` de Anthropic. Es un prompt muy largo y detallado que define un rol, herramientas permitidas (comandos de bash/git), objetivos y una metodología de informe).

### (00:18:44) H2: Anatomía de un Subagente (`design-review.md`)
* (00:18:51) (Visual: Se muestra el agente `design-review.md` personalizado del presentador).
* (00:19:25) `name: design-review` (El nombre para invocar al agente).
* (00:19:26) `description:` (Una descripción de alto nivel de lo que hace el agente).
* (00:19:33) `Tools:` (Una lista explícita de las herramientas que el agente puede usar, incluyendo una larga lista de comandos `mcp_playwright_...` como `browser_navigate`, `take_screenshot`, `click`, etc.).
* (00:19:51) `model: sonnet` (Especifica el modelo a usar, en este caso Sonnet por velocidad y coste).
* (00:20:01) `Prompt:` (El prompt detallado que define la "personalidad" y el flujo de trabajo del agente).
    * (00:20:02) **Definición de Rol:** "Eres un especialista en revisión de diseño de élite...".
    * (00:20:22) **Metodología Central:** "Te adhieres estrictamente al principio 'Live Environment First' (Entorno Activo Primero)...".
    * (00:20:25) **Proceso de Revisión por Fases:** El prompt detalla múltiples fases (Fase 0: Preparación, Fase 1: Interacción, Fase 2: Pruebas de Capacidad de Respuesta, Fase 3: Pulido Visual, Fase 4: Accesibilidad, etc.).
    * (00:20:41) **Requisitos Técnicos:** Instruye explícitamente a la IA para que "Utilice el conjunto de herramientas de Playwright MCP para pruebas automatizadas...".
    * (00:20:48) **Estructura del Informe:** Define cómo debe formatear la IA su salida (usando markdown para Hallazgos, Bloqueadores, Alta Prioridad, etc.).

### (00:21:27) H2: Creación de un Subagente Personalizado
* (00:21:28) (Visual: Se muestra la terminal). Se puede crear un nuevo agente escribiendo `/agents`.
* (00:21:33) Se puede seleccionar "Crear nuevo agente".
* (00:21:37) La opción recomendada es "Generar con Claude".
* (00:21:38) Claude pide una descripción de lo que el agente debe hacer.
* (00:21:48) **Consejo Clave:** Usar Claude para generar el prompt del agente es una forma poderosa de capturar la experiencia y los flujos de trabajo complejos en un formato reutilizable.

## (00:22:30) H1: Demostración de Ejecución en Vivo: Revisión de Diseño Agéntica

### (00:22:30) H2: Invocando al Agente de Revisión de Diseño
* (00:22:48) (Visual: Se muestra la terminal).
* (00:22:50) El presentador invoca al agente: `@agent-design-review`
* (00:23:01) **Prompt de Usuario:** "Could you please look at the homepage on my website, the main page, and give me a detailed review as outlined in the agent review configuration?" (¿Podrías por favor mirar la página de inicio en mi sitio web, la página principal, y darme una revisión detallada como se describe en la configuración de revisión del agente?)
* (00:23:06) El agente responde, confirmando que invocará al subagente `design-review`.

### (00:23:10) H2: El Agente en Acción (Usando Playwright)
* (00:23:10) (Visual: Se abre una ventana del navegador Chromium).
* (00:23:11) El agente primero navega a la raíz y obtiene un error 404 (probablemente del servidor de desarrollo).
* (00:23:13) El agente se corrige y navega a la URL correcta: `http://localhost:3002/`.
* (00:23:15) (Visual: Se carga el sitio web personal del presentador).
* (00:23:17) (Visual: La terminal muestra los comandos de Playwright que se están ejecutando).
* (00:23:20) El agente redimensiona la ventana y toma una captura de pantalla.
* (00:23:22) El agente ejecuta `playwright.click(element: 'Dark mode toggle button')`.
* (00:23:26) (Visual: El sitio cambia exitosamente a modo oscuro).
* (00:23:27) El agente redimensiona el navegador a un tamaño móvil (`width: 375, height: 812`) para pruebas responsivas.
* (00:23:29) El agente toma una captura de pantalla de la vista móvil (`homepage-mobile-375px.png`).
* (00:23:34) El agente redimensiona de nuevo a la vista de escritorio (`width: 1440, height: 900`).
* (00:23:41) El agente interactúa con los formularios, ejecutando `playwright.type_text(element: 'Input field in newsletter form', ...)`
* (00:23:55) El agente hace clic en el botón de suscripción del boletín.
* (00:24:02) El agente prueba los estados de hover, ejecutando `playwright.hover_mouse(element: 'LinkedIn social media link')`.
* (00:24:12) El agente finaliza su análisis visual e interactivo.

### (00:24:24) H2: El Resultado: El Informe de Revisión de Diseño
* (00:24:24) (Visual: El agente genera su informe completo en la terminal, siguiendo la estructura definida en el prompt del subagente).
* (00:25:02) **Resumen del Informe:** "Tu página de inicio ha recibido una calificación **A-**. En general, es un sitio de portafolio de alta calidad con excelentes fundamentos y solo áreas menores para mejorar".
* (00:25:09) **Fortalezas Clave (Key Strengths) Identificadas:**
    * "Diseño limpio y profesional con un lenguaje visual consistente".
    * "Comportamiento responsivo excelente en todos los tamaños de dispositivos".
    * "Tipografía fuerte y jerarquía visual".
    * "Buena funcionalidad de modo claro/oscuro con transiciones suaves".
* (00:25:12) **Problemas de Prioridad (Priority Issues) Identificados:**
    * **Alta Prioridad:** "Múltiples advertencias de precarga de imágenes que afectan el rendimiento", "Error de script de terceros de px-cloud.net", "Etiqueta `apple-mobile-web-app-capable` obsoleta".
    * **Prioridad Media:** "Los estados de enfoque podrían ser más prominentes visualmente", "La integración de iframe del boletín necesita una mejor integración visual".
* (00:25:23) **Validación Técnica:**
    * Confirma que los elementos interactivos funcionan.
    * Confirma que no hay errores de diseño y que los formularios funcionan.
    * Confirma que se identificaron errores de consola (coincidiendo con los problemas de alta prioridad).

## (00:25:38) H1: Conclusión y Reflexiones Finales

### (00:25:38) H2: El Poder del Contexto Visual
* (00:25:42) El presentador señala que este informe de alta calidad fue generado por el modelo **Sonnet** (no el modelo Opus, más potente), lo cual es "alucinante" (`mind-blowing`).
* (00:25:51) La clave fue la capacidad del agente para *ver* el sitio, tomar capturas de pantalla, cambiar modos, probar la capacidad de respuesta y leer los registros de la consola.
* (00:26:03) Este flujo de trabajo "cierra el bucle" (`closes the loop`) y permite a los agentes de IA operar en un nivel mucho más alto, combinando la inteligencia de codificación con el contexto visual.

### (00:26:19) H2: El Futuro: Agentes de IA como Compañeros de Equipo
* (00:26:24) El presentador ve esto como la creación de un "compañero de equipo de IA" (`AI teammate`).
* (00:26:29) Este método permite "empaquetar la experiencia" de expertos (diseñadores, ingenieros) en agentes reutilizables que otros miembros del equipo pueden invocar.
* (00:26:40) "El concepto de un agente de IA que puede iterar... es un desbloqueo masivo".
* (00:27:17) **Consejo Adicional:** El presentador menciona el uso de **`git worktree`** como una forma de experimentar con estos agentes en paralelo sin estropear la rama `main`.

### (00:27:53) H2: Resumen del Flujo de Trabajo
* (00:27:55) 1. Instalar Playwright MCP.
* (00:27:58) 2. Crear un archivo `claude.md` y un **subagente** (o comando de barra diagonal).
* (00:28:05) 3. Darle al agente un **Contexto** claro (guías de estilo, maquetas) (el pilar *Contexto*).
* (00:28:09) 4. Darle al agente acceso a Playwright como **Herramienta** (el pilar *Herramientas*).
* (00:28:11) 5. Dejar que el agente itere (el **Bucle Agéntico**) contra los **Validadores**.
* (00:28:23) **Cita Final:** "Estás empaquetando contexto, herramientas y validadores en un bucle agéntico que permite a la IA... hacer un trabajo mucho, mucho mejor".
* (00:29:57) (Pantalla de finalización: "Thanks for Watching!").

---

# 📊 Resumen y Conclusiones

## Resumen de Alto Nivel (1 Párrafo)

Este video, presentado por el CTO Patrick Ellis, demuestra un flujo de trabajo avanzado para resolver el principal defecto de los agentes de codificación de IA (como Claude Code): su "ceguera" a los resultados visuales, que a menudo conduce a diseños genéricos. La solución central es **Playwright MCP (Model Context Protocol)**, una herramienta que actúa como un agente de navegador, dando a la IA "ojos" para ver, navegar, tomar capturas de pantalla (de escritorio y móviles) y leer registros de la consola. Ellis explica cómo estructurar esto usando una "Capa de Orquestación" (Contexto, Herramientas y Validadores) y un "Bucle Agéntico" iterativo para la autocorrección. A través de una demostración en vivo, muestra cómo un **subagente** personalizado, configurado en archivos `claude.md`, utiliza Playwright para realizar una revisión de diseño de front-end exhaustiva en un sitio web real, demostrando cómo este método desbloquea capacidades de diseño visual que antes faltaban y permite un desarrollo 10x más efectivo.

## 💡 Conclusiones Clave

1.  **El Problema:** El mayor problema con los agentes de IA en el desarrollo front-end es que están "ciegos". Pueden escribir código, pero no pueden "ver" el resultado visual, lo que lleva a UIs genéricas (ej. "ShadCN púrpura").
2.  **La Solución:** **Playwright MCP (Model Context Protocol)** de Microsoft da "ojos" a la IA, permitiéndole controlar un navegador.
3.  **Modalidad Visual:** Este flujo de trabajo desbloquea la "modalidad de visión" de los LLM, que se ignora en las interacciones estándar basadas solo en código.
4.  **Capacidades de MCP:** Playwright MCP permite a la IA navegar por páginas web, tomar capturas de pantalla, leer registros de consola/red, emular dispositivos móviles e interactuar con elementos (clics, escritura).
5.  **Árbol de Accesibilidad:** MCP es rápido y determinista porque utiliza el árbol de accesibilidad del navegador para el análisis, no un análisis de píxeles visuales que requiere modelos de visión pesados.
6.  **Capa de Orquestación:** Un flujo de trabajo exitoso requiere 3 componentes: **Contexto** (prompts, guías de estilo, base de código), **Herramientas** (Playwright MCP, grep) y **Validadores** (maquetas de UI, criterios de aceptación).
7.  **Bucle Agéntico:** El proceso más poderoso es el "Bucle Agéntico", donde la IA (1) revisa una especificación, (2) usa una herramienta (Playwright) para generar una salida (captura de pantalla), (3) compara la salida con la especificación y (4) se autocorrigec iterativamente.
8.  **CLAUDE.md:** Este archivo es la "memoria" o "cerebro" persistente para un proyecto. Define la arquitectura, los comandos y el contexto (como enlazar a guías de estilo) para todas las sesiones de Claude Code en ese repositorio.
9.  **Subagentes:** Para tareas complejas y de múltiples pasos (como una revisión de diseño completa), se pueden crear subagentes personalizados (en la carpeta `.claude/agents/`) que definen un rol, herramientas y un prompt de flujo de trabajo detallado.
10. **Comandos de Barra Diagonal:** Para tareas más rápidas y específicas (como revisar los commits no publicados), se pueden crear comandos de barra diagonal (en la carpeta `.claude/commands/`).
11. **Empaquetar la Experiencia:** Los subagentes son una forma de "empaquetar" el flujo de trabajo de un experto (como un diseñador senior) en una herramienta automatizada y reutilizable para todo el equipo.
12. **La IA como Compañero de Equipo:** Este enfoque eleva a la IA de ser un simple asistente de autocompletado a ser un "compañero de equipo de IA" que puede realizar tareas complejas de forma autónoma.
13. **Git Worktree:** Se sugiere `git worktree` como una técnica para ejecutar múltiples agentes o flujos de trabajo de IA en paralelo en diferentes ramas para comparar resultados sin conflictos.

## 📖 Glosario de Términos Técnicos

* **Playwright:** Un framework de automatización y pruebas web de código abierto desarrollado por Microsoft que puede controlar navegadores como Chromium, Firefox y WebKit.
* **MCP (Model Context Protocol - Protocolo de Contexto de Modelo):** Un servidor que actúa como un puente entre un Modelo de Lenguaje Grande (LLM) y el framework Playwright. Permite a la IA "controlar" el navegador.
* **Claude Code:** El agente de codificación de IA de Anthropic que opera dentro de la terminal.
* **Agente Ciego (Blind Agent):** La metáfora del video para un agente de IA que puede escribir código pero no puede percibir (ver) el resultado visual de ese código.
* **Modalidad (Modality):** Se refiere al tipo de datos con los que un modelo de IA puede trabajar. Los modelos multimodales pueden procesar más de un tipo, como texto, imágenes y audio.
* **Capa de Orquestación (Orchestration Layer):** El modelo conceptual del presentador (Contexto + Herramientas + Validadores) para estructurar y gestionar eficazmente un agente de IA.
* **Bucle Agéntico (Agentic Loop):** Un proceso iterativo en el que un agente de IA (1) recibe una especificación, (2) usa una herramienta para producir un resultado, (3) compara el resultado con la especificación y (4) se autocorrigec para repetir el ciclo.
* **Subagente (Subagent):** En Claude Code, un archivo de configuración Markdown (`.md`) almacenado en la carpeta `.claude/agents/` que define un rol de IA, herramientas permitidas y un prompt de flujo de trabajo detallado para una tarea compleja. Se invoca usando `@agent-name`.
* **Comando de Barra Diagonal (Slash Command):** En Claude Code, un archivo de configuración Markdown (`.md`) almacenado en la carpeta `.claude/commands/` que define un prompt para una tarea más rápida y específica, invocada con `/command-name`.
* **CLAUDE.md:** El archivo de configuración principal en el directorio raíz de un proyecto que proporciona contexto, configuración y memoria persistentes para Claude Code.
* **Árbol de Accesibilidad (Accessibility Tree):** Una representación estructurada, similar a un árbol DOM, de los elementos de la interfaz de usuario de una página web, diseñada para herramientas de asistencia. Playwright MCP lo utiliza para navegar de forma determinista sin necesidad de visión por computadora.
* **Modo Sin Cabeza (Headless Mode):** Una configuración que permite que un navegador web se ejecute sin una interfaz gráfica de usuario (GUI) visible, comúnmente utilizada en servidores y para pruebas automatizadas.
* **ShadCN UI:** Una biblioteca popular de componentes de UI para React, utilizada en el video como ejemplo del tipo de diseño genérico y repetitivo que los agentes de IA "ciegos" tienden a producir.
* **Git Worktree:** Una función de Git que permite tener múltiples copias de trabajo (y, por lo tanto, múltiples ramas) de un solo repositorio revisadas simultáneamente en diferentes directorios.