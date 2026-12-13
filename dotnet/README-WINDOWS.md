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

---

## Aviso legal

- **Carácter no oficial:** Este proyecto es una iniciativa ciudadana e informativa, sin vinculación con la administración, organismo o empresa cuyos datos se recopilan. No es un canal oficial de atención ni de tramitación.
- **Veracidad y actualización:** Los datos proceden de fuentes públicas y oficiales cuando así se indica, pero pueden contener errores o quedar desactualizados sin previo aviso. Verifica siempre la información en la fuente oficial antes de cualquier uso oficial o relevante.
- **Datos personales:** Solo se incluyen datos de contacto públicos (cargos, teléfonos de centralita/servicios y webs institucionales). Si eres una persona afectada y quieres solicitar la corrección, actualización o eliminación de tus datos, abre un *issue* en este repositorio o contacta con la persona titular del proyecto. El tratamiento se realiza conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).
- **Propiedad intelectual y reutilización:** El código se distribuye bajo la licencia indicada en `LICENSE`, si existe. Los datos y contenidos de terceros pertenecen a sus respectivos titulares y deben reutilizarse respetando las condiciones publicadas por cada fuente (por ejemplo, términos de *open data* o licencia ODbL cuando proceda).
- **Responsabilidad:** La persona autora no responde del uso que se haga de la información ni de los daños derivados de decisiones tomadas basándose en ella, ni de los contenidos de los sitios enlazados. El uso de este proyecto implica aceptar este aviso.
- **Emergencias y envío de currículums:** No utilices los teléfonos, correos electrónicos ni direcciones de este directorio para casos de emergencia ni para enviar tu currículum al departamento de recursos humanos de ningún organismo o empresa. En caso de emergencia llama al 112 o contacta directamente con el servicio oficial correspondiente, y para enviar tu currículum utiliza únicamente los canales oficiales de empleo de cada organismo o empresa. Este proyecto es solo un directorio informativo y no es un canal oficial de atención, tramitación ni selección de personal.
