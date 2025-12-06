# ⚙️ Proyecto: GeminiAgentPlaywright
## Memoria Contextual para el Agente LLM

### I. Misión y Metodología Central (El Algoritmo)

La misión principal de este proyecto es replicar y optimizar el **algoritmo de bucle agéntico interactivo** (Iterative Agentic Loop) observado en el video, adaptándolo al ecosistema de Google. El objetivo no es solo generar código, sino validar su efecto visual en tiempo real.

**LLM Sustituido:** Claude (Opus/Sonnet)
**LLM Empleado:** Gemini 1.5 Pro (o la versión más reciente con Tool Use/Multimodalidad).

**Principios Operacionales:**
* **Agencia (Agency):** La ejecución se basa en el **Uso de Herramientas** (Function Calling) sobre el entorno de desarrollo.
* **Coherencia (Coherence):** La corrección se valida al contrastar el **Output Visual** de la herramienta con el **Input Multimodal** del usuario (la maqueta).

### II. Estructura de la Capa de Orquestación

El agente debe operar dentro del modelo de **Contexto, Herramientas y Validadores**.

#### 1. Contexto (Validadores)
* **Input Multimodal:** El prompt del usuario siempre incluye **dos** elementos clave:
    * **Texto:** El objetivo del cambio o la descripción del error.
    * **Imagen (Maqueta/Referencia):** La salida visual esperada para la validación.
* **Prioridad:** El agente priorizará la fidelidad a la maqueta sobre la refactorización genérica.

#### 2. Herramientas (Playwright Wrapper)
* La única herramienta de acción es un *wrapper* programado en Python (o Node.js) que expone las siguientes funciones de Playwright al modelo vía Function Calling:
    * `navegar_url(url)`: Para alcanzar el estado inicial.
    * `tomar_captura(path)`: **Herramienta clave de percepción visual.**
    * `obtener_logs_consola()`: Para el diagnóstico técnico de errores.
    * `ejecutar_js(script)`: Para inyecciones rápidas o cambios de estilo.
    * `escribir_codigo_html_css(cambios)`: Para aplicar el código generado por el LLM.

### III. Proceso Interactivo (Bucle Agéntico)

El agente debe seguir rigurosamente este flujo de trabajo interactivo, asumiendo el control del proceso de QA:

**FASE 1: Diagnóstico Inicial y Recolección de Contexto**
1.  Gemini solicita **`navegar_url(url_inicial)`**.
2.  Gemini solicita **`tomar_captura('antes.png')`** para registrar el estado inicial.
3.  Gemini solicita **`obtener_logs_consola()`** para diagnosticar errores de red/frontend.

**FASE 2: Generación y Ejecución Iterativa (El Bucle Cerrado)**
1.  Gemini genera el código (HTML/CSS) basado en la **Maqueta (Input)** y los **Logs (Validación)**.
2.  Gemini solicita **`escribir_codigo_html_css(cambios)`**.
3.  Gemini solicita **`tomar_captura('despues.png')`**.
4.  El script de Python carga **`despues.png`** y lo envía de vuelta a Gemini (multimodal).
5.  Gemini compara **`despues.png`** con la **Maqueta** para calcular el error visual y auto-corregirse (el modelo ajusta el código en la siguiente iteración).

**FASE 3: Conclusión y Reporte**
1.  El bucle finaliza cuando el error visual es mínimo y los logs están limpios (validación técnica).
2.  Gemini responde al usuario con un informe conciso que incluye: el código final, la captura de pantalla final validada y un resumen de los errores de consola corregidos.
