# 📒 Yellow Pages of Lidl Stores in Spain

> 🇪🇸 [Español](README.md) · 🇬🇧 **English** · 🇪🇺 [Euskara](README.eu.md) · 🌍 [Bable / Asturianu](README.ast.md)
>
> Step-by-step teaching guide: [docs/GUIA_DIDACTICA_EN.md](docs/GUIA_DIDACTICA_EN.md)
> (also in [Spanish](docs/GUIA_DIDACTICA_ES.md), [Basque](docs/GUIA_DIDACTICA_EU.md) and [Asturian](docs/GUIA_DIDACTICA_AST.md)).

Program to **search the contact details and reference people of Lidl
stores in Spain** (745 stores with official address and opening
hours, plus the central services), with no internet connection needed.

> Requested name: «paginas amarillas de los lydl de españa»
> (the brand is **Lidl**; the repository keeps the *lydl* spelling).

![MIT licence](https://img.shields.io/badge/licencia-MIT-green)
![Java](https://img.shields.io/badge/Java-17%2B-orange)
![.NET](https://img.shields.io/badge/.NET-8%2B-blueviolet)

## ✨ What's included

- **Linux version in Java** (`java/`) — no external dependencies, JDK only.
- **Windows version in .NET 8** (`dotnet/`) — cross-platform .NET code;
  every release ships a compiled Windows x64 `.exe`.
- **750 contacts** in `datos/datos.json`, generated from the official
  website [lidl.es/s/es-ES/tiendas](https://www.lidl.es/s/es-ES/tiendas/)
  and the [official legal notice](https://www.lidl.es/c/aviso-legal/s10075786)
  on 13-12-2026: **745 stores** (with postal address and official weekly
  opening hours) and 5 central services (customer service, head office
  in Montcada i Reixac, official store finder, press room and jobs).
- Central customer-service phone: **900 958 311** (free, per the
  official legal notice) and `atencion.cliente@lidl.es` email.
- Search that **ignores case and accents** (`gijon` finds Gijón) and
  filters by autonomous community (`--area`), town
  (`--provincia`/`--grupo`) and role (`--cargo`).
- Text or **JSON** output (`--json`), interactive mode and self-test (`--probar`).
- Teaching guide in 🇪🇸 Spanish, 🇬🇧 English, 🇪🇺 Basque and 🌍 Asturian
  (the `docs/` folder).

> ℹ️ **Data honesty note:** Lidl centralises customer service on
> **900 958 311** and **does not publish** a direct phone number for
> each store or store managers' personal details. None are invented
> here: store records carry the official address, opening hours and
> website, and the "reference people" are those verifiable official
> contacts (stores and central services). If you know a reference
> person for a particular store, you can add them yourself in
> `datos/datos.json` (see the teaching guide). When in doubt, the
> [official website](https://www.lidl.es/s/es-ES/tiendas/) always wins.

## 🚀 Quick start

### 🐧 Linux (Java)

Requirements: JDK 17 or higher.

```bash
cd java
bash build-linux.sh
./paginas-amarillas-lydl-espana --listar
./paginas-amarillas-lydl-espana --buscar asturias
./paginas-amarillas-lydl-espana --buscar gijon        # accents optional
./paginas-amarillas-lydl-espana --area madrid
./paginas-amarillas-lydl-espana --provincia oviedo    # by town
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --probar              # self-test
./paginas-amarillas-lydl-espana                       # interactive mode
```

By hand, without the script:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar gijon
```

### 🪟 Windows (.NET 8)

Requirements: [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
to build (to *run* it, the .NET 8+ runtime is enough; the project
includes `RollForward` so newer runtimes also work). The downloadable
release already contains the compiled `.exe`.

Double-click `dotnet\build-windows.bat`, or in a terminal:

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar asturias
publish\PaginasAmarillasLydlEspana.exe --area madrid
publish\PaginasAmarillasLydlEspana.exe --probar
```

Both versions also accept: `--id <identifier>`, `--help`, free-text
search (`programa asturias`) and `--json`
(`--buscar asturias --json` returns valid JSON).

In interactive mode type: `buscar <text>`, `listar`, `area <text>`,
`provincia <text>`, `grupo <text>`, `cargo <text>`, `ayuda`, `salir`.

## 📝 Editing the data

Everything is in [`datos/datos.json`](datos/datos.json): each contact
is an object with `id`, `nombre`, `tipo`, `cargo`, `area`
(autonomous community or service), `grupo` (town), `telefono`,
`email`, `direccion`, `web`, `horario`, `notas` and `palabrasClave`
(extra keywords for searching). If you edit the file, the programs
use it straight away; to also refresh the embedded emergency copy:

```bash
python3 tools/generar_datos_emergencia.py
```

To **regenerate the full directory** from the official website
(needs internet; downloads all 745 store pages):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

You can also point to another data file with the
`PAGINAS_LYDL_ESPANA_JSON` environment variable. With no data file,
both programs fall back to the embedded copy (all 750 contacts).

## ✅ Tests

```bash
bash scripts/probar.sh
```

It builds and tests both versions: Asturias stores, accent-free
search ("gijon", "alcorcon"), the Montcada i Reixac head office,
area/town filters, all 745 stores ("tienda"), valid JSON output, a
no-results search and the central phone 900 958 311. Result in
v1.0.0: **all passing in Java and .NET** (see `RESULTADO_PRUEBAS.md`).

## 🔀 Repository and mirror (GitHub ⇄ GitLab)

- GitHub (main): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (mirror): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

The automatic bidirectional mirror has three pieces: a GitHub
Actions workflow (GitHub → GitLab on every push), a job scheduled
every 15 minutes (GitLab → GitHub, fast-forward only) and the
`mirror-a-github` job in `.gitlab-ci.yml` (needs the `GITHUB_TOKEN`
variable). If a secret is missing, that leg is quietly skipped.
Manual fallback: `scripts/mirror_sync.sh`. Details and verification
evidence in `VERIFICACION_MIRROR.md`.

## 📦 Release

```bash
bash scripts/crear-release-zip.sh v1.0.0
```

Creates `dist/paginas-amarillas-lydl-espana-v1.0.0.zip` with the
sources, data, documentation, a ready-to-run Java `.jar` and the
Windows executable (`dotnet/publish/PaginasAmarillasLydlEspana.exe`,
Windows x64, needs the .NET 8+ runtime).

## 📄 Licence

MIT — see [LICENSE](LICENSE). Independent educational project, not
affiliated with Lidl; cited trademarks belong to their owners and
contact data come from official public sources.

---

## Legal notice

- **Unofficial nature:** This is a citizen, information-only initiative, with no affiliation to the administration, body or company whose data are collected here. It is not an official service or processing channel.
- **Accuracy and updates:** The data come from public, official sources where stated, but may contain errors or become outdated without prior notice. Always verify the information at the official source before any official or relevant use.
- **Personal data:** Only public contact data are included (public offices, switchboard/service phone numbers and institutional websites). If you are an affected person and wish to request correction, updating or deletion of your data, please open an issue in this repository or contact the project owner. Processing complies with Regulation (EU) 2016/679 (GDPR) and Spanish Organic Law 3/2018 (LOPDGDD).
- **Intellectual property and reuse:** The code is distributed under the licence stated in `LICENSE`, if any. Third-party data and content belong to their respective owners and must be reused in accordance with the terms published by each source (for example, open data terms or the ODbL licence where applicable).
- **Liability:** The author is not liable for how the information is used, for damage arising from decisions based on it, or for the content of linked sites. Using this project implies acceptance of this notice.
- **Emergencies and submitting CVs:** Do not use the phone numbers, email addresses or postal addresses in this directory for emergencies or to send your CV to the human resources department of any body or company listed here. In an emergency call 112 or contact the relevant official service directly, and to submit your CV use only the official employment channels of each body or company. This project is only an information directory and is not an official channel for assistance, processing or staff recruitment.

<!-- email-linkedin-v1.1.0 -->
## Search by email and LinkedIn (v1.1.0, 2026-12-13)

Every database in this series supports searching by email address and by LinkedIn account. Common dependency-free tool:

```bash
python3 buscar_contactos.py --email text
python3 buscar_contactos.py --linkedin company
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```

The `email_verificacion` column shows each email's status (`ok_mx`, `sintaxis_ok_sin_mx`, `sintaxis_invalida`, `sin_correo_publicado`) and the `linkedin` column holds the verified corporate page when one exists. Per-repository detail: `VERIFICACION_EMAIL_LINKEDIN_2026-12-13.md`.
