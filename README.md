# Servidor MCP de práctica

Proyecto de aprendizaje del curso "Build an MCP server" (Claude Academy).
Consulta alertas de casas. **Todos los datos son ficticios.**

## Qué incluye
- Herramientas: consultar_alertas, listar_casas
- Recurso: alertas://resumen
- Prompt: revisar_casa

## Instalación (Windows PowerShell)

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

## Uso
Por stdio, en Claude Code:

    claude mcp add domovida -- "$PWD\.venv\Scripts\python.exe" "$PWD\server.py"

Por HTTP, solo en tu computador (sin inicio de sesión):

    .\.venv\Scripts\python.exe server_http.py
