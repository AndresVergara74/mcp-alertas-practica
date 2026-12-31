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
        *primeras, ultima = ALERTAS
        validas = f"{', '.join(primeras)} y {ultima}" if primeras else ultima
        raise ToolError(
            f"No existe la casa {casa}. "
            f"Las casas validas son {validas}. Intenta con una de ellas."
        )
    return {"casa": casa, "alertas": ALERTAS[casa]}


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def listar_casas() -> list[str]:
    """Lista los codigos de las casas que existen.

    Usala cuando pregunten que casas hay o no sepan el codigo de una.
    No modifica ni borra alertas. Los datos son ficticios.
    """
    return list(ALERTAS)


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