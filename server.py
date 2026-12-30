from typing import Annotated, Any

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import Field

mcp = MCPServer("domovida-practica")

# Datos inventados, solo para practicar
ALERTAS = {
    "casa-1": [{"hora": "08:15", "tipo": "puerta abierta"}],
    "casa-2": [],
}


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def consultar_alertas(
    casa: Annotated[str, Field(description="Codigo de la casa, por ejemplo casa-1.")],
) -> dict[str, Any]:
    """Consulta las alertas de hoy de una casa.

    Usala cuando pregunten que ha pasado hoy en una casa.
    No modifica ni borra alertas. Los datos son ficticios.
    """
    if casa not in ALERTAS:
        raise ToolError(
            f"No existe la casa {casa}. "
            "Las casas validas son casa-1 y casa-2. Intenta con una de ellas."
        )
    return {"casa": casa, "alertas": ALERTAS[casa]}
@mcp.resource("alertas://resumen", mime_type="text/markdown")
def resumen_alertas() -> str:
    """Resumen de las alertas de hoy en todas las casas (datos ficticios)."""
    lineas = ["# Alertas de hoy"]
    for casa, alertas in ALERTAS.items():
        lineas.append(f"- {casa}: {len(alertas)} alerta(s)")
    return "\n".join(lineas)
@mcp.prompt()
def revisar_casa(casa: str) -> str:
    """Revisa una casa. Escribe el codigo sin espacios, como casa-1."""
    return (
        f"Consulta las alertas de hoy de {casa}. "
        "Dime si hay algo que revisar, en dos frases como maximo."
    )
if __name__ == "__main__":
    mcp.run()