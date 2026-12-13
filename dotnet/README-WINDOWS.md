# Windows (.NET) — Páginas Amarillas de los Lidl de España

> 🇪🇸 Español · 🇬🇧 [English](../README.en.md) · 🇪🇺 [Euskara](../README.eu.md) · 🌍 [Bable / Asturianu](../README.ast.md)

## Qué es

Versión para **Windows** del programa «Páginas Amarillas de los Lidl de
España»: permite buscar los datos de contacto (745 tiendas con
dirección y horario oficiales, teléfono central, web) y las personas
de referencia (los contactos oficiales verificables) de los Lidl de
España, sin conexión a internet, desde la terminal.

## Requisitos

- **.NET SDK 8 o superior** para compilar (https://dotnet.microsoft.com/download/dotnet/8.0),
  o solo el **runtime** de .NET 8 si ya te dan el ejecutable compilado.
  El proyecto incluye `<RollForward>LatestMajor</RollForward>`, así que
  también funciona con runtimes superiores (p. ej. .NET 10).
- Windows 10/11 (funciona igual en Linux/macOS si tienes .NET, porque es
  código .NET multiplataforma; se compila igual con `dotnet build`).

## Compilar

Doble clic en **`build-windows.bat`**, o en una terminal:

```bat
dotnet publish PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
```

## Ejecutar

```bat
publish\PaginasAmarillasLydlEspana.exe --listar
publish\PaginasAmarillasLydlEspana.exe --buscar asturias
publish\PaginasAmarillasLydlEspana.exe --area madrid
publish\PaginasAmarillasLydlEspana.exe --provincia oviedo
publish\PaginasAmarillasLydlEspana.exe --cargo "atencion al cliente"
publish\PaginasAmarillasLydlEspana.exe --probar
publish\PaginasAmarillasLydlEspana.exe            :: modo interactivo
```

- La búsqueda ignora mayúsculas y acentos: `gijon` encuentra Gijón.
- Añade `--json` para obtener la salida en JSON (`--buscar asturias --json`).
- Los datos viven en `..\datos\datos.json`; si no se encuentra el archivo,
  se usan los datos incrustados de emergencia (`DatosEmergencia.cs`).
  Puedes forzar otra ruta con la variable `PAGINAS_LYDL_ESPANA_JSON`.

## Editar los datos

Edita `datos/datos.json` (Bloc de notas o cualquier editor). Si quieres
actualizar también la copia incrustada, ejecuta con Python 3:

```bat
python tools\generar_datos_emergencia.py
```

> Nota de datos: Lidl centraliza la atención al cliente en el teléfono
> **900 958 311** y no publica teléfonos directos de tienda ni datos
> personales de encargados/as. Las fichas no inventan datos personales:
> traen dirección, horario y web oficiales de cada tienda.
