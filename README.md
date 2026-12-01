Automation Testing Final Project
Descripción
Proyecto final de Automatización de Testing desarrollado en Python utilizando Selenium WebDriver, Pytest y Requests.

El proyecto implementa pruebas automatizadas de interfaz web (UI) sobre el sitio Saucedemo y pruebas de API sobre JSONPlaceholder, aplicando buenas prácticas de automatización, Page Object Model (POM), manejo de datos externos, generación de reportes, logging y ejecución continua mediante GitHub Actions.

Objetivos
Automatizar escenarios de prueba de interfaz web.
Automatizar pruebas de API REST.
Aplicar el patrón Page Object Model.
Implementar parametrización y manejo de datos externos.
Generar reportes HTML.
Capturar evidencias automáticas en caso de fallo.
Registrar logs de ejecución.
Ejecutar pruebas automáticamente mediante GitHub Actions.
Tecnologías Utilizadas
Python
Selenium WebDriver
Pytest
Pytest HTML
Requests
WebDriver Manager
Git
GitHub
GitHub Actions

Casos de Prueba UI
Login Exitoso
Acceso al sitio Saucedemo.
Ingreso de credenciales válidas.
Validación de redirección a inventory.html.
Login Inválido
Ingreso de credenciales incorrectas.
Validación del mensaje de error.
Catálogo de Productos
Verificación del título "Products".
Comprobación de productos visibles.
Validación de elementos de la interfaz.
Carrito de Compras
Agregado de producto al carrito.
Validación del contador del carrito.
Verificación del producto agregado.
Casos de Prueba API
GET
Obtención de un recurso mediante JSONPlaceholder.

POST
Creación de un recurso utilizando una petición POST.

DELETE
Eliminación de un recurso mediante una petición DELETE.

Manejo de Datos
Los datos de prueba se almacenan en archivos externos JSON.

Archivo utilizado:

data/users.json
Contiene:

Usuario válido
Usuario inválido
Instalación
Clonar el repositorio:

git clone https://github.com/Ivanna49/proyecto-final-automation-testing--Ivanna-LopezBarbona-
Ingresar al directorio:

cd automation-testing-final
Instalar dependencias:

pip install -r requirements.txt
Dependencias
selenium
pytest
pytest-html
webdriver-manager
requests
Ejecución de Pruebas
Ejecutar todas las pruebas:

pytest -v
Ejecutar solamente UI:

pytest tests/ui -v
Ejecutar solamente API:

pytest tests/api -v
Generación de Reporte HTML
Generar reporte:

pytest -v --html=reports/reporte.html --self-contained-html
Ubicación del reporte:

reports/reporte.html
Capturas de Pantalla
El proyecto implementa capturas automáticas cuando una prueba falla.

Ubicación:

reports/screenshots/
Las imágenes incluyen:

Nombre del test
Fecha
Hora
Logging
El proyecto registra eventos importantes durante la ejecución.

Ubicación:

reports/logs/test.log
El archivo incluye información sobre:

Inicio de pruebas
Acciones realizadas
Validaciones ejecutadas
Resultados de pruebas
Integración Continua
Se implementó GitHub Actions para ejecutar automáticamente las pruebas al realizar cambios en el repositorio.

Archivo de configuración:

.github/workflows/tests.yml
Autor
Ivanna López Barbona
