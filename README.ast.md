# 📒 Páxines marielles de los Lidl d'España

> 🇪🇸 [Español](README.md) · 🇬🇧 [English](README.en.md) · 🇪🇺 [Euskara](README.eu.md) · 🌍 **Bable / Asturianu**
>
> Guía didáctica pasu emburu: [docs/GUIA_DIDACTICA_AST.md](docs/GUIA_DIDACTICA_AST.md)
> (tamién en [castellan](docs/GUIA_DIDACTICA_ES.md), [inglés](docs/GUIA_DIDACTICA_EN.md) y [euskera](docs/GUIA_DIDACTICA_EU.md)).

Programa pa **buscar los datos de contautu y les persones de
referencia de los Lidl d'España** (745 tiendes con direición y horariu
oficiales, más los servicios centrales), ensin necesidá de conexón a
internet.

> Nome solicitáu: «paginas amarillas de los lydl de españa»
> (la marca ye **Lidl**; el repositoriu caltién la grafía *lydl*).

![Llicencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Java](https://img.shields.io/badge/Java-17%2B-orange)
![.NET](https://img.shields.io/badge/.NET-8%2B-blueviolet)

## ✨ Qué inclúi

- **Versión Linux en Java** (`java/`) — ensin dependencies externes, sólo JDK.
- **Versión Windows en .NET 8** (`dotnet/`) — códigu .NET multiplataforma;
  cada release inclúi un `.exe` compiláu pa Windows x64.
- **750 contautes** en `datos/datos.json`, xeneraos dende la web oficial
  [lidl.es/s/es-ES/tiendas](https://www.lidl.es/s/es-ES/tiendas/) y
  [l'avisu llegal oficial](https://www.lidl.es/c/aviso-legal/s10075786)
  el 13-12-2026: **745 tiendes** (con direición postal y horariu selmanal
  oficial) y 5 servicios centrales (atención al veceru, sede central
  en Montcada i Reixac, buscador oficial, sala de prensa y emplegu).
- Telefóno central d'atención al veceru: **900 958 311** (gratuitu,
  según l'avisu llegal oficial) y correo `atencion.cliente@lidl.es`.
- Busca que **ignora mayúscules y acentos** (`gijon` alcuentra Gijón)
  y filtros por comunidá autónoma (`--area`), llocalidá
  (`--provincia`/`--grupo`) y cargu (`--cargo`).
- Salía en testu o en **JSON** (`--json`), mou interactivo y autoprueba (`--probar`).
- Guía didáctica en 🇪🇸 castellan, 🇬🇧 inglés, 🇪🇺 euskera y 🌍 bable/asturianu
  (carpeta `docs/`).

> ℹ️ **Nota d'honestidá de datos:** Lidl centraliza l'atención al
> veceru nel **900 958 311** y **nun publica** telefóno direutu de cada
> tienda nin datos personales de los encargaos de tienda. Poro eso
> nun s'inventa nengún: les fiches de tienda traen direición,
> horariu y web oficial, y les «persones de referencia» son esos
> contautes oficiales verificables (tiendes y servicios centrales).
> Si conoces a una persona de referencia d'una tienda concreta,
> pues añadila tú mesmu en `datos/datos.json` (ver la guía didáctica).
> Ante cualquier dulda, prevalece siempre la
> [web oficial](https://www.lidl.es/s/es-ES/tiendas/).

## 🚀 Usu rápidu

### 🐧 Linux (Java)

Requisitos: JDK 17 o superior.

```bash
cd java
bash build-linux.sh
./paginas-amarillas-lydl-espana --listar
./paginas-amarillas-lydl-espana --buscar asturias
./paginas-amarillas-lydl-espana --buscar gijon        # ¡ensin acentos tamién!
./paginas-amarillas-lydl-espana --area madrid
./paginas-amarillas-lydl-espana --provincia oviedo    # pola llocalidá
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --probar              # autoprueba
./paginas-amarillas-lydl-espana                       # mou interactivo
```

A mano, ensin el guión:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar gijon
```

### 🪟 Windows (.NET 8)

Requisitos: [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
pa compilar (pa *executar* basta la runtime de .NET 8 o superior; el
proyeutu inclúi `RollForward` pa funcionar tamién con runtimes
posteriores). Na release descargable ya vien el `.exe` compiláu.

Doble clic en `dotnet\build-windows.bat`, o nuna terminal:

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar asturias
publish\PaginasAmarillasLydlEspana.exe --area madrid
publish\PaginasAmarillasLydlEspana.exe --probar
```

Dambes versiones aceuten tamién: `--id <identificador>`, `--help`,
busca llibre (`programa asturias`) y `--json`
(`--buscar asturias --json` devuelve JSON válidu).

Nel mou interactivo escríbese: `buscar <testu>`, `listar`, `area <testu>`,
`provincia <testu>`, `grupo <testu>`, `cargo <testu>`, `ayuda`, `salir`.

## 📝 Editar los datos

Too ta en [`datos/datos.json`](datos/datos.json): cada contautu ye un
oxetu con `id`, `nombre`, `tipo`, `cargo`, `area` (comunidá autónoma o
serviciu), `grupo` (llocalidá), `telefono`, `email`, `direccion`, `web`,
`horario`, `notas` y `palabrasClave` (palabres extra pa alcontralu al
buscar). Si edites el ficheru, los programes úsenlu direutamente; pa
actualizar amás la copia incrustada d'emergencia:

```bash
python3 tools/generar_datos_emergencia.py
```

Pa **rexenerar el direutoriu completu** dende la web oficial
(necesita internet; descarga les fiches de les 745 tiendes):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

Tamién pues indicar otra ruta de datos cola variable d'entornu
`PAGINAS_LYDL_ESPANA_JSON`. Ensin ficheru de datos, dambos programes
funcionen cola copia incrustada (los 750 contautes).

## ✅ Pruebes

```bash
bash scripts/probar.sh
```

Compila y prueba dambes versiones: tiendes d'Asturies, busca ensin
acentos («gijon», «alcorcon»), sede central de Montcada i Reixac,
filtros por área y llocalidá, les 745 tiendes («tienda»), salía JSON
válida, busca ensin resultaos y telefóno central 900 958 311.
Resultáu na v1.0.0: **toles superaes en Java y en .NET**
(ver `RESULTADO_PRUEBAS.md`).

## 🔀 Repositoriu y espeyu (GitHub ⇄ GitLab)

- GitHub (principal): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (espeyu): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

L'espeyu automáticu bidireicional compónse de trés pieces:
un *workflow* de GitHub Actions (GitHub → GitLab en cada push), un
trabayu programáu cada 15 minutos (GitLab → GitHub, sólo
*fast-forward*) y el trabayu `mirror-a-github` de `.gitlab-ci.yml`
(precisa la variable `GITHUB_TOKEN`). Si falta algún secretu,
l'espeyu omítese ensin romper el restu.
Como plan B manual existe `scripts/mirror_sync.sh`. Detalle y
pruebes de verificación en `VERIFICACION_MIRROR.md`.

## 📦 Release

```bash
bash scripts/crear-release-zip.sh v1.0.0
```

Crea `dist/paginas-amarillas-lydl-espana-v1.0.0.zip` coles fontes,
los datos, la documentación, el `.jar` de Java llistu pa usar y
l'executable de Windows (`dotnet/publish/PaginasAmarillasLydlEspana.exe`,
Windows x64, precisa la runtime de .NET 8 o superior).

## 📄 Llicencia

MIT — ver [LICENSE](LICENSE). Proyeutu independiente y didácticu, ensin
afiliación con Lidl; les marques citaes pertenecen a los sos dueños
y los datos de contautu proceden de fontes públiques oficiales.

---

## Avisu llegal

- **Carácter non oficial:** Esti proyeutu ye una iniciativa ciudadana ya informativa, ensin vinculación cola alministración, organismu o empresa de la que se recueyen los datos. Nun ye un canal oficial d'atención nin de tramitación.
- **Veracidá y actualización:** Los datos vienen de fontes públiques y oficiales cuando asina s'indica, pero pueden contener fallos o quedar desactualizaos ensin preavisu. Verifica siempre la información na fonte oficial enantes de cualquier usu oficial o relevante.
- **Datos personales:** Solo s'inclúin datos de contautu públicos (cargos, teléfonos de centralina/servicios y webs institucionales). Si yes una persona afeutada y quies solicitar la correición, actualización o eliminación de los tos datos, abre un *issue* nesti repositoriu o contauta cola persona titular del proyeutu. El tratamientu realízase conforme al Reglamentu (UE) 2016/679 (RGPD) y la Llei Orgánica 3/2018 (LOPDGDD).
- **Propiedá intelectual y reutilización:** El códigu distribúise baxo la llicencia indicada en `LICENSE`, si esiste. Los datos y conteníos de terceros pertenecen a los sos correspondientes titulares y tienen que reutilizase respetando les condiciones publicaes por cada fonte (por exemplu, términos d'*open data* o llicencia ODbL cuando proceda).
- **Responsabilidá:** La persona autora nun responde del usu que se faiga de la información nin de los daños derivaos de decisiones tomaes basándose nella, nin de los conteníos de los sitios enllazaos. L'usu d'esti proyeutu implica aceptar esti avisu.
- **Emerxencies y unviu de currículums:** Nun uses los teléfonos, correos electrónicos nin direiciones d'esti direutoriu pa casos d'emerxencia nin pa unviar el tos currículum al departamentu de recursos humanos de nengún organismu nin empresa. Nuna emerxencia llama al 112 o contauta direutamente col serviciu oficial correspondiente, y pa unviar el tos currículum usa namái los canales oficiales d'emplegu de cada organismu o empresa. Esti proyeutu ye namái un direutoriu informativu y nun ye un canal oficial d'atención, tramitación nin selección de personal.

<!-- email-linkedin-v1.1.0 -->
## Busca por corréu electrónicu y LinkedIn (v1.1.0, 2026-12-13)

Toles les bases de datos d'esta serie acepten busca por corréu electrónicu y por cuenta de LinkedIn. Ferramienta común ensin dependencies:

```bash
python3 buscar_contactos.py --email testu
python3 buscar_contactos.py --linkedin empresa
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```

La columna `email_verificacion` amuesa l'estáu de cada corréu (`ok_mx`, `sintaxis_ok_sin_mx`, `sintaxis_invalida`, `sin_correo_publicado`) y la columna `linkedin` contién la páxina corporativa verificada cuando esiste. Detalle por repositoriu: `VERIFICACION_EMAIL_LINKEDIN_2026-12-13.md`.
