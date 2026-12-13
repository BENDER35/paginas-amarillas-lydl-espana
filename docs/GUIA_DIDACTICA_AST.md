# 📒 Guía didáctica — Páxines marielles de los Lidl d'España

> 🇪🇸 [Español](GUIA_DIDACTICA_ES.md) · 🇬🇧 [English](GUIA_DIDACTICA_EN.md) · 🇪🇺 [Euskara](GUIA_DIDACTICA_EU.md) · 🌍 **Bable / Asturianu**

Esta guía enséñate, pasu emburu y ensin priesa, qué ye esti programa,
cómo se compila en Linux (Java) y en Windows (.NET), cómo s'usa pa
buscar los datos de contautu y les persones de referencia de los Lidl
d'España, cómo s'editen los datos y cómo se faen les pruebes.
Nun necesites saber programar pa usalu: basta con saber abrir una
terminal.

---

## 1. ¿Qué ye esti programa?

Imaxina una **axenda telefónica de papel** (les antigües páxines
marielles) con toles tiendes Lidl d'España: 745 tiendes cola so
direición, códigu postal, llocalidá, horariu y enllace a la so ficha
oficial, más 5 servicios centrales (atención al veceru, sede central,
buscador oficial, sala de prensa y emplegu). En total: **750 contautes**.

El programa vive en dos carpetes:

| Carpeta | Sistema | Llinguaxe | Pa qué |
|---|---|---|---|
| `java/` | 🐧 Linux | Java 17+ | Compilar y executar con `javac`/`java`, ensin dependencies |
| `dotnet/` | 🪟 Windows | .NET 8 | Compilar col SDK de .NET; inclúi un `.bat` de doble clic |
| `datos/` | Dambos | JSON | El ficheru `datos.json` colos 750 contautes |

Les dos versiones faen **esautamente lo mesmo** (los mesmos mandatos,
les mesmes salíes): tú escoyes la to sistema.

### Una nota importante sobre los datos

Lidl centraliza l'atención al veceru nel telefóno gratuitu
**900 958 311** y **nun publica** el telefóno direutu de cada tienda
ni'l nome de les persones encargaes de cada tienda. Poro eso el
programa **nun inventa** esos datos: les fiches de tienda traen
direición, horariu y web oficiales, y los campos de telefóno/correo
personales van vacíos. Les persones de referencia que sí apaecen son
los contautes oficiales verificables (tiendes y servicios centrales).
Si conoces a una persona de referencia d'una tienda, pues añadila
tú mesmu editando `datos.json` (seición 6).

---

## 2. Requisitos

- **Linux (Java):** JDK 17 o superior. Compruébalo con:

  ```bash
  javac -version   # tien que decir javac 17 o superior
  java -version
  ```

- **Windows (.NET):** [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
  pa compilar. Pa *executar* el `.exe` de la release basta cola
  runtime de .NET 8 o superior (el proyeutu lleva `RollForward` pa
  funcionar tamién con runtimes posteriores, como .NET 10).
- **Opcional:** Python 3, sólo si quies rexenerar el direutoriu
  completu dende la web oficial (`tools/generar_datos_lidl.py`).

---

## 3. Compilar en Linux (Java)

```bash
cd java
bash build-linux.sh
```

Esto compila les dos clases (`PaginasAmarillasLydlEspana.java` y
`DatosEmergencia.java`) y crea'l llanzador
`./paginas-amarillas-lydl-espana`. Comprueba que funciona:

```bash
./paginas-amarillas-lydl-espana --buscar oviedo
```

Tamién pues compilar a mano, ensin el guión:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar oviedo
```

> 💡 **¿Qué ye `DatosEmergencia.java`?** Ye una copia de los 750
> contautes *incrustada* nel códigu. Si'l programa nun alcuentra
> `datos/datos.json`, usa esa copia y sigue funcionando. Poro eso el
> `.jar` funciona anque copies sólo l'executable a otra carpeta.

---

## 4. Compilar en Windows (.NET)

La forma fácil: doble clic en `dotnet\build-windows.bat`. La forma
manual, nuna terminal de Windows (PowerShell o CMD):

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar oviedo
```

L'executable queda en `dotnet\publish\PaginasAmarillasLydlEspana.exe`.
En cada release publicada ya vien compiláu pa Windows x64, asina que
si sólo quies *usalu*, nun necesites compilar nada.

---

## 5. Usar el programa (mandatos)

Dambes versiones comparten los mesmos mandatos. Exemplos cola
versión de Linux (en Windows cambia'l nome del executable):

```bash
./paginas-amarillas-lydl-espana --listar                  # los 750 contautes
./paginas-amarillas-lydl-espana --buscar asturias         # buscar en too
./paginas-amarillas-lydl-espana --buscar gijon            # ¡ensin acentos tamién!
./paginas-amarillas-lydl-espana --area madrid             # sólo Comunidá de Madrid
./paginas-amarillas-lydl-espana --provincia oviedo        # sólo la llocalidá d'Uviéu
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --id lidl-es00215         # una ficha pol so códigu
./paginas-amarillas-lydl-espana --buscar asturias --json  # salía JSON (pa scripts)
./paginas-amarillas-lydl-espana --help                    # ayuda completa
```

- `--area` filtra pola **comunidá autónoma** (ex.: `asturias`, `madrid`).
- `--provincia` y `--grupo` filtren pola **llocalidá** (ex.: `oviedo`, `gijon`).
- `--cargo` filtra pol cargu o tipu de contautu (ex.: `tienda`,
  `sede central`, `atencion al cliente`).
- La busca ignora **mayúscules y acentos**: `gijon`, `Gijón` y
  `GIJÓN` alcuentren lo mesmo. Tamién pues escribir testu sueltu:
  `programa oviedo` equival a `--buscar oviedo`.

### Mochu interactivo

Ensin argumentos, el programa entruga qué quies buscar:

```text
$ ./paginas-amarillas-lydl-espana
Páginas Amarillas de los Lidl de España  v1.0.0
Escriba «buscar <texto>», «listar», «area <texto>», «ayuda» o «salir».
buscar alcorcon
area asturias
listar
salir
```

---

## 6. Editar y ampliar los datos

Too ta en `datos/datos.json`. Cada contautu ye un oxetu asina:

```json
{
  "id": "lidl-es00215",
  "nombre": "Lidl Fraga",
  "tipo": "Tienda",
  "cargo": "Tienda Lidl",
  "area": "Aragón",
  "grupo": "Fraga",
  "telefono": "",
  "email": "",
  "direccion": "Avda. Madrid 34, 22520 Fraga",
  "web": "https://www.lidl.es/s/es-ES/tiendas/fraga/avda-madrid-34/",
  "horario": "Lunes a sábado 09:00–21:30; domingo cerrado",
  "notas": "Lidl no publica teléfono directo de tienda…",
  "palabrasClave": "lidl tienda supermercado ES00215 Fraga 22520 Aragón"
}
```

Pa **añadir una persona de referencia** d'una tienda que conozas,
copia un contautu, cambia los campos que conozas (por exemplu
`"nombre": "María Ejemplo (referencia, Lidl Fraga)"`,
`"cargo": "Persona de referencia — Tienda Lidl Fraga"`, el so
telefóno o correo si tienes el so permisu) y dale un `id` nuevu y
únicu. Los programes usen el to `datos.json` direutamente al momentu.

Si quies que la copia incrustada tamién se actualice:

```bash
python3 tools/generar_datos_emergencia.py
```

Pa **rexenerar les 745 tiendes dende cero** dende la web oficial
(necesita conexón; tarda unos minutos):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

El xenerador descarga'l buscador oficial de tiendes y la ficha de
cada llocalidá, y confirma nel avisu llegal oficial el telefóno
central (900 958 311), el correo y la sede de Montcada i Reixac.

Tamién pues usar otra ruta de datos ensin editar nada, cola variable
d'entornu `PAGINAS_LYDL_ESPANA_JSON`:

```bash
PAGINAS_LYDL_ESPANA_JSON=/ruta/a/mi-datos.json ./paginas-amarillas-lydl-espana --listar
```

---

## 7. Faer les pruebes

Dende la raíz del proyeutu:

```bash
bash scripts/probar.sh
```

El guión compila Java y .NET y executa l'autoprueba de dambes
versiones: busca n'Asturies, busca ensin acentos («gijon»), sede
central de Montcada i Reixac, filtros por área y llocalidá, les 745
tiendes, salía JSON válida, busca ensin resultaos y'l telefóno
central 900 958 311. Si too va bien termina con
`RESULTADO GLOBAL: TODAS LAS PRUEBAS SUPERADAS`.
Cada programa tien amás la so propia autoprueba con `--probar`.
El resultáu quedó rexistráu en `RESULTADO_PRUEBAS.md`.

---

## 8. Problemes frecuentes

- **«javac: command not found»**: instala un JDK 17+ (en Debian/Ubuntu:
  `sudo apt install openjdk-17-jdk`).
- **«dotnet: command not found»** (Windows): instala'l SDK dende
  <https://dotnet.microsoft.com/download/dotnet/8.0> y vuelve abrir
  la terminal.
- **Nun alcuentra nenguna tienda**: comprueba que `datos/datos.json`
  ta na raíz del proyeutu descomprimíu, o executa `--probar` pa ver
  l'orixe de datos que ta usando.
- **Una direición o horariu yá nun coincide**: les tiendes camuden;
  prevalece la ficha oficial enllazada nel campu `web`. Pues
  correxir el datu en `datos.json` nun minutu.
- **El `.exe` nun abre**: necesita la *runtime* de .NET 8 o superior;
  nun'l SDK completu.

---

## 9. Exerciciu guiáu (10 minutos)

1. Compila la versión del to sistema (seiciones 3 o 4).
2. Busca la to llocalidá: `./paginas-amarillas-lydl-espana --buscar <la to ciudá>`.
3. Filtra pola comunidá: `--area <la to comunidá>`.
4. Pide la salía en JSON y ábrela nun editor: `--buscar <la to ciudá> --json`.
5. Añade una persona de referencia inventada d'exemplu en
   `datos/datos.json`, búscala y comprueba qu'apaez.
6. Executa `bash scripts/probar.sh` y confirma que too sigue en verde
   (l'autoprueba usa los datos reales; si'l to cambiu rompe'l JSON,
   fallará aposta).

¡Enhorabuena! Ya sabes usar, editar y verificar el programa. 🎉

---

## 10. Repositoriu, espeyu y release

- GitHub (principal): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (espeyu): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

L'espeyu automáticu bidireicional combina GitHub Actions, un trabayu
programáu y GitLab CI (detalle en `VERIFICACION_MIRROR.md`).
La release xénrase con `bash scripts/crear-release-zip.sh v1.0.0`
y contién fontes, datos, documentación, el `.jar` de Java y
l'executable de Windows (`dotnet/publish/PaginasAmarillasLydlEspana.exe`,
Windows x64, precisa la runtime de .NET 8 o superior).
