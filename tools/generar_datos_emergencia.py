#!/usr/bin/env python3
"""
Genera DatosEmergencia.java y DatosEmergencia.cs a partir de datos/datos.json.

Ambos programas usan estos datos SOLO si no encuentran el archivo
datos/datos.json. Si editas datos.json, ejecuta este script para mantener
la copia incrustada sincronizada:

    python3 tools/generar_datos_emergencia.py
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos" / "datos.json"


def main() -> None:
    texto = DATOS.read_text(encoding="utf-8")
    json.loads(texto)  # valida que el JSON es correcto antes de incrustarlo
    assert '"""' not in texto, "el JSON contiene triple comilla: no se puede incrustar tal cual"

    # Java limita cada constante String a ~64 KB: se parte el JSON en
    # bloques de texto concatenados cortados en saltos de línea (la
    # concatenación reproduce el archivo exactamente).
    trozos, actual = [], ""
    for linea in texto.splitlines(keepends=True):
        if actual and len(actual) + len(linea) > 30000:
            trozos.append(actual)
            actual = ""
        actual += linea
    if actual:
        trozos.append(actual)
    # Cada trozo (<30 KB) va en un array y JSON se construye en un bloque
    # estático: así no es una constante gigante (Java limita cada String
    # constante a ~64 KB y plegaría la concatenación en una sola).
    partes = ",\n".join('"""\n' + t.rstrip("\n") + '\n"""' for t in trozos)
    java = (
        "// Generado automáticamente por tools/generar_datos_emergencia.py — NO EDITAR A MANO.\n"
        "// Copia incrustada de datos/datos.json. Los programas la usan solo si no\n"
        "// encuentran el archivo datos/datos.json.\n"
        "// El JSON va partido en bloques dentro de un array: Java limita el\n"
        "// tamaño de cada constante String a unos 64 KB.\n"
        "public final class DatosEmergencia {\n"
        "    private DatosEmergencia() {}\n"
        "    private static final String[] PARTES = {\n"
        + partes
        + "\n    };\n"
        "    public static final String JSON;\n"
        "    static { JSON = String.join(\"\", PARTES); }\n"
        "}\n"
    )
    cs = (
        "// Generado automáticamente por tools/generar_datos_emergencia.py — NO EDITAR A MANO.\n"
        "// Copia incrustada de datos/datos.json. El programa la usa solo si no\n"
        "// encuentra el archivo datos/datos.json.\n"
        "namespace PaginasAmarillasLydlEspana;\n\n"
        "internal static class DatosEmergencia\n"
        "{\n"
        "    public const string Json = \"\"\"\n"
        + texto.rstrip("\n")
        + "\n\"\"\";\n}\n"
    )
    (RAIZ / "java" / "DatosEmergencia.java").write_text(java, encoding="utf-8")
    (
        RAIZ / "dotnet" / "PaginasAmarillasLydlEspana" / "DatosEmergencia.cs"
    ).write_text(cs, encoding="utf-8")
    print("OK: DatosEmergencia.java y DatosEmergencia.cs regenerados desde datos/datos.json")


if __name__ == "__main__":
    main()
