---
name: verificar-server
description: Verifica las herramientas de server.py. Úsala después de cambiar server.py.
---

# Verificar server.py

1. Ejecuta las funciones con `.venv\Scripts\python.exe -B` y comprueba:
   - `listar_casas()` devuelve `casa-1` y `casa-2`.
   - `consultar_alertas("casa-1")` devuelve una alerta.
   - `consultar_alertas("casa-2")` devuelve una lista vacía de alertas.
   - `consultar_alertas("casa-9")` lanza `ToolError` y el mensaje nombra las casas válidas (`casa-1` y `casa-2`).
2. Revisa `git diff` y confirma que no se cambiaron los resultados esperados para que las pruebas pasen (ni en esta skill ni en los datos de `ALERTAS`).
3. Reporta **PASA** o **FALLA**, con la salida obtenida como evidencia.
