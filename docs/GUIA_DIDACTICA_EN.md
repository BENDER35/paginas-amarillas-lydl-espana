# 📒 Teaching guide — Yellow Pages of Lidl Stores in Spain

> 🇪🇸 [Español](GUIA_DIDACTICA_ES.md) · 🇬🇧 **English** · 🇪🇺 [Euskara](GUIA_DIDACTICA_EU.md) · 🌍 [Bable / Asturianu](GUIA_DIDACTICA_AST.md)

This guide teaches you, step by step and at your own pace, what this
program is, how to build it on Linux (Java) and on Windows (.NET), how
to use it to search for contact details and reference people of Lidl
stores in Spain, how to edit the data and how to run the tests.
You do not need to know how to program to use it: you only need to
know how to open a terminal.

---

## 1. What is this program?

Think of a **paper phone book** (the old yellow pages) with every
Lidl store in Spain: 745 stores with their address, postcode, town,
opening hours and a link to their official page, plus 5 central
services (customer service, head office, official store finder,
press room and jobs). In total: **750 contacts**.

The program lives in two folders:

| Folder | System | Language | Purpose |
|---|---|---|---|
| `java/` | 🐧 Linux | Java 17+ | Build and run with `javac`/`java`, no dependencies |
| `dotnet/` | 🪟 Windows | .NET 8 | Build with the .NET SDK; includes a double-click `.bat` |
| `datos/` | Both | JSON | The `datos.json` file with the 750 contacts |

Both versions do **exactly the same thing** (same commands, same
output): you pick the one for your system.

### An important note about the data

Lidl centralises customer service on the freephone number
**900 958 311** and does **not publish** a direct phone number for
each store or the names of store managers. The program therefore
does **not invent** those details: store records contain the official
address, opening hours and website, and personal phone/email fields
are empty. The reference contacts shown are the verifiable official
ones (stores and central services). If you know a reference person
for a store, you can add them yourself by editing `datos.json`
(section 6).

---

## 2. Requirements

- **Linux (Java):** JDK 17 or higher. Check with:

  ```bash
  javac -version   # should say javac 17 or higher
  java -version
  ```

- **Windows (.NET):** [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
  to build. To *run* the release `.exe` you only need the .NET 8 (or
  newer) runtime; the project uses `RollForward` so newer runtimes
  such as .NET 10 also work.
- **Optional:** Python 3, only if you want to regenerate the full
  directory from the official website (`tools/generar_datos_lidl.py`).

---

## 3. Building on Linux (Java)

```bash
cd java
bash build-linux.sh
```

This compiles both classes (`PaginasAmarillasLydlEspana.java` and
`DatosEmergencia.java`) and creates the launcher
`./paginas-amarillas-lydl-espana`. Check it works:

```bash
./paginas-amarillas-lydl-espana --buscar oviedo
```

You can also build by hand, without the script:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar oviedo
```

> 💡 **What is `DatosEmergencia.java`?** It is a copy of the 750
> contacts *embedded* in the code. If the program cannot find
> `datos/datos.json`, it uses that copy and keeps working. That is
> why the `.jar` works even if you copy only the executable elsewhere.

---

## 4. Building on Windows (.NET)

The easy way: double-click `dotnet\build-windows.bat`. By hand, in a
Windows terminal (PowerShell or CMD):

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar oviedo
```

The executable ends up at
`dotnet\publish\PaginasAmarillasLydlEspana.exe`. Every published
release already contains a compiled Windows x64 executable, so if
you only want to *use* it, you do not need to build anything.

---

## 5. Using the program (commands)

Both versions share the same commands. Linux examples (on Windows,
just change the executable name):

```bash
./paginas-amarillas-lydl-espana --listar                  # all 750 contacts
./paginas-amarillas-lydl-espana --buscar asturias         # search everywhere
./paginas-amarillas-lydl-espana --buscar gijon            # accents optional!
./paginas-amarillas-lydl-espana --area madrid             # only Madrid region
./paginas-amarillas-lydl-espana --provincia oviedo        # only the town of Oviedo
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --id lidl-es00215         # one record by its code
./paginas-amarillas-lydl-espana --buscar asturias --json  # JSON output (for scripts)
./paginas-amarillas-lydl-espana --help                    # full help
```

- `--area` filters by **autonomous community** (e.g. `asturias`, `madrid`).
- `--provincia` and `--grupo` filter by **town/city** (e.g. `oviedo`, `gijon`).
- `--cargo` filters by role or contact type (e.g. `tienda`,
  `sede central`, `atencion al cliente`).
- Search ignores **case and accents**: `gijon`, `Gijón` and `GIJÓN`
  all match the same records. You can also type free text:
  `programa oviedo` is the same as `--buscar oviedo`.

### Interactive mode

With no arguments, the program asks what you want to look for:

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

## 6. Editing and extending the data

Everything is in `datos/datos.json`. Each contact is an object like:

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

To **add a reference person** for a store you know, copy a contact,
fill in what you know (for example
`"nombre": "María Ejemplo (referencia, Lidl Fraga)"`,
`"cargo": "Persona de referencia — Tienda Lidl Fraga"`, their phone
or email if you have their permission) and give it a new, unique
`id`. The programs use your `datos.json` immediately.

If you also want to update the embedded copy:

```bash
python3 tools/generar_datos_emergencia.py
```

To **regenerate all 745 stores from scratch** from the official
website (needs internet; takes a few minutes):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

The generator downloads the official store finder and each town
page, and verifies the central phone (900 958 311), the email and
the Montcada i Reixac head office in the official legal notice.

You can also point to another data file without editing anything,
via the `PAGINAS_LYDL_ESPANA_JSON` environment variable:

```bash
PAGINAS_LYDL_ESPANA_JSON=/path/to/my-data.json ./paginas-amarillas-lydl-espana --listar
```

---

## 7. Running the tests

From the project root:

```bash
bash scripts/probar.sh
```

The script builds Java and .NET and runs each version's self-test:
searching Asturias, accent-free search ("gijon"), the Montcada i
Reixac head office, region/town filters, all 745 stores, valid JSON,
a no-results search and the central phone 900 958 311. When
everything passes it ends with
`RESULTADO GLOBAL: TODAS LAS PRUEBAS SUPERADAS`.
Each program also has its own self-test with `--probar`.
The recorded run is in `RESULTADO_PRUEBAS.md`.

---

## 8. Common problems

- **"javac: command not found"**: install a JDK 17+ (on
  Debian/Ubuntu: `sudo apt install openjdk-17-jdk`).
- **"dotnet: command not found"** (Windows): install the SDK from
  <https://dotnet.microsoft.com/download/dotnet/8.0> and reopen the terminal.
- **It finds no stores**: check that `datos/datos.json` is at the
  root of the unzipped project, or run `--probar` to see which data
  source it is using.
- **An address or opening time no longer matches**: stores change;
  the official page linked in the `web` field always wins. You can
  fix the record in `datos.json` in a minute.
- **The `.exe` does not open**: it needs the .NET 8+ *runtime*,
  not the full SDK.

---

## 9. Guided exercise (10 minutes)

1. Build the version for your system (sections 3 or 4).
2. Search for your town: `./paginas-amarillas-lydl-espana --buscar <your town>`.
3. Filter by region: `--area <your region>`.
4. Ask for JSON output and open it in an editor: `--buscar <your town> --json`.
5. Add a made-up example reference person in `datos/datos.json`,
   search for them and check they appear.
6. Run `bash scripts/probar.sh` and confirm everything is still
   green (the self-test uses the real data; if your edit breaks the
   JSON, it will fail on purpose).

Congratulations! You now know how to use, edit and verify the program. 🎉

---

## 10. Repository, mirror and release

- GitHub (main): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (mirror): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

The automatic bidirectional mirror combines GitHub Actions, a
scheduled job and GitLab CI (details in `VERIFICACION_MIRROR.md`).
The release is produced with
`bash scripts/crear-release-zip.sh v1.0.0` and contains the sources,
data, documentation, the Java `.jar` and the Windows `.exe`.
