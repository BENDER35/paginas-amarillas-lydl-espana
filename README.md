# 📒 Páginas Amarillas de los Lidl de España

> 🇪🇸 **Español** · 🇬🇧 [English](README.en.md) · 🇪🇺 [Euskara](README.eu.md) · 🌍 [Bable / Asturianu](README.ast.md)
>
> Guía didáctica paso a paso: [docs/GUIA_DIDACTICA_ES.md](docs/GUIA_DIDACTICA_ES.md)
> (también en [inglés](docs/GUIA_DIDACTICA_EN.md), [euskera](docs/GUIA_DIDACTICA_EU.md) y [bable](docs/GUIA_DIDACTICA_AST.md)).

Programa para **buscar los datos de contacto y las personas de
referencia de los Lidl de España** (745 tiendas con dirección y horario
oficiales, más los servicios centrales), sin conexión a internet.

> Nombre solicitado: «paginas amarillas de los lydl de españa»
> (la marca es **Lidl**; el repositorio conserva la grafía *lydl*).

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Java](https://img.shields.io/badge/Java-17%2B-orange)
![.NET](https://img.shields.io/badge/.NET-8%2B-blueviolet)

## ✨ Qué incluye

- **Versión Linux en Java** (`java/`) — sin dependencias externas, solo JDK.
- **Versión Windows en .NET 8** (`dotnet/`) — código .NET multiplataforma;
  se publica un `.exe` para Windows x64 en cada release.
- **750 contactos** en `datos/datos.json`, generados desde la web oficial
  [lidl.es/s/es-ES/tiendas](https://www.lidl.es/s/es-ES/tiendas/) y el
  [aviso legal oficial](https://www.lidl.es/c/aviso-legal/s10075786) el
  13-12-2026: **745 tiendas** (con dirección postal y horario semanal
  oficial) y 5 servicios centrales (atención al cliente, sede central
  en Montcada i Reixac, buscador oficial, sala de prensa y empleo).
- Teléfono central de atención al cliente: **900 958 311** (gratuito,
  según el aviso legal oficial) y correo
  `atencion.cliente@lidl.es`.
- Búsqueda que **ignora mayúsculas y acentos** (`gijon` encuentra Gijón)
  y filtros por comunidad autónoma (`--area`), localidad
  (`--provincia`/`--grupo`) y cargo (`--cargo`).
- Salida en texto o en **JSON** (`--json`), modo interactivo y autoprueba (`--probar`).
- Guía didáctica en 🇪🇸 español, 🇬🇧 inglés, 🇪🇺 euskera y 🌍 bable/asturianu
  (carpeta `docs/`).

> ℹ️ **Nota de honestidad de datos:** Lidl centraliza la atención al
> cliente en el **900 958 311** y **no publica teléfono directo de cada
> tienda ni datos personales de encargados/as de tienda**. Por eso no
> se inventa ninguno: las fichas de tienda llevan dirección, horario y
> web oficial, y las «personas de referencia» son esos contactos
> oficiales verificables (tiendas y servicios centrales). Si conoces a
> una persona de referencia de una tienda concreta, puedes añadirla tú
> mismo en `datos/datos.json` (ver la guía didáctica). Ante cualquier
> duda, prevalece siempre la [web oficial](https://www.lidl.es/s/es-ES/tiendas/).

## 🚀 Uso rápido

### 🐧 Linux (Java)

Requisitos: JDK 17 o superior.

```bash
cd java
bash build-linux.sh
./paginas-amarillas-lydl-espana --listar
./paginas-amarillas-lydl-espana --buscar asturias
./paginas-amarillas-lydl-espana --buscar gijon        # sin acentos vale
./paginas-amarillas-lydl-espana --area madrid
./paginas-amarillas-lydl-espana --provincia oviedo    # por localidad
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --probar              # autoprueba
./paginas-amarillas-lydl-espana                       # modo interactivo
```

Manual, sin el script:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar gijon
```

### 🪟 Windows (.NET 8)

Requisitos: [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
para compilar (para ejecutar basta el runtime de .NET 8 o superior;
el proyecto incluye `RollForward` para funcionar también con runtimes
posteriores). En la release descargable ya viene el `.exe` compilado.

Doble clic en `dotnet\build-windows.bat`, o en una terminal:

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar asturias
publish\PaginasAmarillasLydlEspana.exe --area madrid
publish\PaginasAmarillasLydlEspana.exe --probar
```

Ambas versiones aceptan también: `--id <identificador>`, `--help`,
búsqueda libre (`programa asturias`) y `--json`
(`--buscar asturias --json` devuelve JSON válido).

En modo interactivo se escribe: `buscar <texto>`, `listar`, `area <texto>`,
`provincia <texto>`, `grupo <texto>`, `cargo <texto>`, `ayuda`, `salir`.

## 📝 Editar los datos

Todo está en [`datos/datos.json`](datos/datos.json): cada contacto es un
objeto con `id`, `nombre`, `tipo`, `cargo`, `area` (comunidad autónoma o
servicio), `grupo` (localidad), `telefono`, `email`, `direccion`, `web`,
`horario`, `notas` y `palabrasClave` (palabras extra para encontrarlo al
buscar). Si editas el archivo, los programas lo usan directamente; para
actualizar además la copia incrustada de emergencia:

```bash
python3 tools/generar_datos_emergencia.py
```

Para **regenerar el directorio completo** desde la web oficial
(necesita internet; descarga las fichas de las 745 tiendas):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

También puedes indicar otra ruta de datos con la variable de entorno
`PAGINAS_LYDL_ESPANA_JSON`. Sin archivo de datos, ambos programas
funcionan con la copia incrustada (los 750 contactos).

## ✅ Pruebas

```bash
bash scripts/probar.sh
```

Compila y prueba ambas versiones: tiendas de Asturias, búsqueda sin
acentos («gijon», «alcorcon»), sede central de Montcada i Reixac,
filtros por área y localidad, las 745 tiendas («tienda»), salida JSON
válida, búsqueda sin resultados y teléfono central 900 958 311.
Resultado en la v1.0.0: **todas superadas en Java y en .NET**
(ver `RESULTADO_PRUEBAS.md`).

## 🔀 Repositorio y espejo (GitHub ⇄ GitLab)

- GitHub (principal): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (espejo): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

El espejo bidireccional automático se compone de tres piezas:
un *workflow* de GitHub Actions (GitHub → GitLab en cada push), un job
programado cada 15 minutos (GitLab → GitHub, solo *fast-forward*) y el
job `mirror-a-github` de `.gitlab-ci.yml` (con la variable `GITHUB_TOKEN`).
Si falta algún secreto, el espejo se omite sin romper el resto.
Como plan B manual existe `scripts/mirror_sync.sh`. Detalle y pruebas
de verificación en `VERIFICACION_MIRROR.md`.

## 📦 Release

```bash
bash scripts/crear-release-zip.sh v1.0.0
```

Crea `dist/paginas-amarillas-lydl-espana-v1.0.0.zip` con las fuentes,
los datos, la documentación, el `.jar` de Java listo para usar y el
ejecutable de Windows (`dotnet/publish/PaginasAmarillasLydlEspana.exe`,
Windows x64, requiere el runtime de .NET 8 o superior).

## 📄 Licencia

MIT — ver [LICENSE](LICENSE). Proyecto independiente y didáctico, sin
afiliación con Lidl; las marcas citadas pertenecen a sus propietarios
y los datos de contacto proceden de fuentes públicas oficiales.

---

## Aviso legal

- **Carácter no oficial:** Este proyecto es una iniciativa ciudadana e informativa, sin vinculación con la administración, organismo o empresa cuyos datos se recopilan. No es un canal oficial de atención ni de tramitación.
- **Veracidad y actualización:** Los datos proceden de fuentes públicas y oficiales cuando así se indica, pero pueden contener errores o quedar desactualizados sin previo aviso. Verifica siempre la información en la fuente oficial antes de cualquier uso oficial o relevante.
- **Datos personales:** Solo se incluyen datos de contacto públicos (cargos, teléfonos de centralita/servicios y webs institucionales). Si eres una persona afectada y quieres solicitar la corrección, actualización o eliminación de tus datos, abre un *issue* en este repositorio o contacta con la persona titular del proyecto. El tratamiento se realiza conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).
- **Propiedad intelectual y reutilización:** El código se distribuye bajo la licencia indicada en `LICENSE`, si existe. Los datos y contenidos de terceros pertenecen a sus respectivos titulares y deben reutilizarse respetando las condiciones publicadas por cada fuente (por ejemplo, términos de *open data* o licencia ODbL cuando proceda).
- **Responsabilidad:** La persona autora no responde del uso que se haga de la información ni de los daños derivados de decisiones tomadas basándose en ella, ni de los contenidos de los sitios enlazados. El uso de este proyecto implica aceptar este aviso.
- **Emergencias y envío de currículums:** No utilices los teléfonos, correos electrónicos ni direcciones de este directorio para casos de emergencia ni para enviar tu currículum al departamento de recursos humanos de ningún organismo o empresa. En caso de emergencia llama al 112 o contacta directamente con el servicio oficial correspondiente, y para enviar tu currículum utiliza únicamente los canales oficiales de empleo de cada organismo o empresa. Este proyecto es solo un directorio informativo y no es un canal oficial de atención, tramitación ni selección de personal.

<!-- email-linkedin-v1.1.0 -->
## Búsqueda por correo y LinkedIn (v1.1.0, 2026-12-13)

Todas las bases de datos de esta serie aceptan búsqueda por correo electrónico y por cuenta de LinkedIn. Herramienta común sin dependencias:

```bash
python3 buscar_contactos.py --email texto
python3 buscar_contactos.py --linkedin empresa
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```

La columna `email_verificacion` indica el estado de cada correo (`ok_mx`, `sintaxis_ok_sin_mx`, `sintaxis_invalida`, `sin_correo_publicado`) y la columna `linkedin` contiene la página corporativa verificada cuando existe. Detalle por repositorio: `VERIFICACION_EMAIL_LINKEDIN_2026-12-13.md`.

---

## Versión para Linux de bajos recursos / equipos antiguos (release aparte)

Se publica una release separada **`v2026.12.20-lowres`** pensada para equipos con pocos recursos o hardware antiguo.

### Qué incluye (cuando aplica)
- `*-lowres-linux-x86_64.zip` / `.tar.gz`: paquete portable para Linux (incluye scripts `.py`/`.sh`, `.jar` Java si existe, y datos). Funciona en PCs antiguos con Linux 32/64-bit y pocos recursos.
- `*_lowres_amd64.deb`: paquete Debian/Ubuntu (amd64) que instala el contenido en `/opt/<app>/` y un lanzador en `/usr/local/bin/`.
- Para repos con Java: se incluye JAR ejecutable (`java -jar ...`) compatible con JRE 8+ (apto para equipos antiguos).
- Para repos con Python: script ejecutable con Python 3 (sin dependencias pesadas).
- Para repos con .NET: se incluye código fuente y se recomienda la build framework-dependent para bajo consumo; binarios self-contained solo en arquitecturas soportadas.

### Recomendaciones para equipos antiguos / bajos recursos
- Linux: usar el `.deb` o el `.tar.gz` portable. Preferir el JAR/script (mínimo consumo de RAM).
- Windows antiguo: usar el `.jar` con JRE 8+ o el `.exe` si se incluye.
- Evitar ejecutar varias búsquedas en paralelo; usar `--help` para opciones de límite.
- No requiere GPU ni servicios en segundo plano.
