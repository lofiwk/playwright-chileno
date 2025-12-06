import asyncio
from playwright.async_api import async_playwright, Page, Browser
from typing import Optional, Union, List

class PlaywrightTool:
    def __init__(self):
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        self.playwright_instance = None
        self._console_logs = []  # Almacén interno para logs

    async def initialize(self, headless: bool = True):
        """Inicializa la instancia de Playwright y el navegador."""
        self.playwright_instance = await async_playwright().start()
        self.browser = await self.playwright_instance.chromium.launch(headless=headless)
        self.page = await self.browser.new_page()
        
        # Configura el listener de logs de consola
        self.page.on("console", lambda msg: self._console_logs.append(f"[{msg.type}] {msg.text}"))

    async def close(self):
        """Cierra el navegador y detiene la instancia de Playwright."""
        if self.browser:
            await self.browser.close()
        if self.playwright_instance:
            await self.playwright_instance.stop()

    async def navigate_url(self, url: str) -> str:
        """Navega el navegador a la URL especificada."""
        if not self.page:
            return "Error: Página del navegador no inicializada."
        try:
            # Limpia los logs antes de una nueva navegación
            self._console_logs.clear()
            await self.page.goto(url, wait_until="domcontentloaded")
            return f"Navegación exitosa a {url}"
        except Exception as e:
            return f"Fallo al navegar a {url}: {e}"

    async def take_screenshot(self, path: str = "screenshot.png") -> str:
        """Toma una captura de pantalla de la página actual y la guarda en la ruta especificada."""
        if not self.page:
            return "Error: Página del navegador no inicializada."
        try:
            await self.page.screenshot(path=path, full_page=True)
            return f"Captura de pantalla guardada en {path}"
        except Exception as e:
            return f"Fallo al tomar la captura de pantalla: {e}"

    async def get_console_logs(self) -> Union[List[str], str]:
        """Recupera los logs de consola capturados desde la última navegación."""
        if not self.page:
            return "Error: Página del navegador no inicializada."
        if not self._console_logs:
            return "No se capturaron logs de consola."
        
        # Devuelve una copia y limpia el buffer
        logs_copy = list(self._console_logs)
        self._console_logs.clear()
        return logs_copy

    async def execute_js(self, code: str) -> str:
        """Ejecuta código JavaScript en la página actual y devuelve el resultado."""
        if not self.page:
            return "Error: Página del navegador no inicializada."
        try:
            result = await self.page.evaluate(code)
            return f"JavaScript ejecutado. Resultado: {result}"
        except Exception as e:
            return f"Fallo al ejecutar JavaScript: {e}"

    async def write_html_css(self, file_path: str, content: str) -> str:
        """
        Escribe contenido HTML/CSS en un archivo especificado.
        Este método ya no modifica la página actual, sino que escribe directamente a un archivo.
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"Contenido HTML/CSS escrito exitosamente en {file_path}"
        except Exception as e:
            return f"Fallo al escribir el archivo: {e}"

    async def get_dom(self) -> str:
        """Devuelve el contenido HTML completo (DOM) de la página actual."""
        if not self.page:
            return "Error: Página del navegador no inicializada."
        try:
            html_content = await self.page.content()
            return html_content
        except Exception as e:
            return f"Fallo al obtener el contenido DOM: {e}"

    async def click_element(self, selector: str) -> str:
        """
        Hace clic en un elemento identificado por un selector CSS.
        Ejemplos de selectores: 'button', '#myButton', '.myClass'
        """
        if not self.page:
            return "Error: Página del navegador no inicializada."
        try:
            await self.page.click(selector, timeout=5000) # Timeout de 5 seg
            return f"Clic exitoso en el elemento con selector: '{selector}'"
        except Exception as e:
            return f"Fallo al hacer clic en el elemento '{selector}': {e}"