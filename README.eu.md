# 📒 Espainiako Lidl denden Orri Horikak

> 🇪🇸 [Español](README.md) · 🇬🇧 [English](README.en.md) · 🇪🇺 **Euskara** · 🌍 [Bable / Asturianu](README.ast.md)
>
> Urratsez urratseko gida didaktikoa: [docs/GUIA_DIDACTICA_EU.md](docs/GUIA_DIDACTICA_EU.md)
> (baita [gaztelaniaz](docs/GUIA_DIDACTICA_ES.md), [ingelesez](docs/GUIA_DIDACTICA_EN.md) eta [bablez](docs/GUIA_DIDACTICA_AST.md) ere).

**Espainiako Lidl denden kontaktu-datuak eta erreferentziazko
pertsonak bilatzeko** programa (745 denda helbide eta ordutegi
ofizialekin, gehi zerbitzu zentralak), internet beharrik gabe.

> Eskaturiko izena: «paginas amarillas de los lydl de españa»
> (marka **Lidl** da; biltegiak *lydl* grafia gordetzen du).

![MIT lizentzia](https://img.shields.io/badge/licencia-MIT-green)
![Java](https://img.shields.io/badge/Java-17%2B-orange)
![.NET](https://img.shields.io/badge/.NET-8%2B-blueviolet)

## ✨ Zer daukan

- **Linux bertsioa Javan** (`java/`) — kanpoko menpekotasunik gabe, JDK soila.
- **Windows bertsioa .NET 8an** (`dotnet/`) — plataforma anitzeko .NET
  kodea; release bakoitzak Windows x64 `.exe` konpilatu bat dakar.
- **750 kontaktu** `datos/datos.json` fitxategian, webgune ofizialetik
  [lidl.es/s/es-ES/tiendas](https://www.lidl.es/s/es-ES/tiendas/) eta
  [abisua legal ofizialetik](https://www.lidl.es/c/aviso-legal/s10075786)
  sortuak 13-12-2026an: **745 denda** (posta-helbide eta asteroko
  ordutegi ofizialekin) eta 5 zerbitzu zentral (bezeroen arreta,
  Montcada i Reixac-eko egoitza nagusia, bilatzaile ofiziala,
  prentsa-gela eta enplegua).
- Bezeroen arretarako telefono zentrala: **900 958 311** (doakoa,
  abisu legal ofizialaren arabera) eta `atencion.cliente@lidl.es` posta.
- **Maiuskulak eta azentuak baztertzen dituen** bilaketa (`gijon`-ek
  Gijón aurkitzen du) eta iragazkiak autonomia erkidegoaren arabera
  (`--area`), herriaren arabera (`--provincia`/`--grupo`) eta
  karguaren arabera (`--cargo`).
- Testu edo **JSON** irteera (`--json`), elkarreragin modua eta
  auto-proba (`--probar`).
- Gida didaktikoa 🇪🇸 gaztelaniaz, 🇬🇧 ingelesez, 🇪🇺 euskaraz eta
  🌍 bable/asturianoz (`docs/` karpetan).

> ℹ️ **Datuen zintzotasun oharra:** Lidl-ek bezeroen arreta
> **900 958 311** telefonora zentralizatzen du eta **ez du
> argitaratzen** denda bakoitzaren telefono zuzenik ezta denda
> arduradunen datu pertsonalik ere. Horregatik ez da ezer asmatzen:
> denda-fitxek helbide ofiziala, ordutegia eta webgunea dakartzate,
> eta «erreferentziazko pertsonak» kontaktu ofizial egiaztagarri
> horiek dira (dendak eta zerbitzu zentralak). Denda jakin bateko
> erreferentziazko pertsona bat ezagutzen baduzu, zeuk gehitu
> dezakezu `datos/datos.json`-en (ikus gida didaktikoa). Zalantzarik
> badago, [webgune ofizialak](https://www.lidl.es/s/es-ES/tiendas/)
> du beti lehentasuna.

## 🚀 Azkar hasi

### 🐧 Linux (Java)

Baldintzak: JDK 17 edo gorago.

```bash
cd java
bash build-linux.sh
./paginas-amarillas-lydl-espana --listar
./paginas-amarillas-lydl-espana --buscar asturias
./paginas-amarillas-lydl-espana --buscar gijon        # azenturik gabe ere bai
./paginas-amarillas-lydl-espana --area madrid
./paginas-amarillas-lydl-espana --provincia oviedo    # herriaren arabera
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --probar              # auto-proba
./paginas-amarillas-lydl-espana                       # elkarreragin modua
```

Eskuz, scriptik gabe:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar gijon
```

### 🪟 Windows (.NET 8)

Baldintzak: [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
konpilatzeko (*exekutatzeko* .NET 8+ runtime-a besterik ez duzu
behar; proiektuak `RollForward` dakar runtime berriagoekin ere
funtzionatzeko). Deskargagarria den release-ak konpilatutako `.exe`
dakar jada.

Bi klik `dotnet\build-windows.bat` fitxategian, edo terminalean:

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar asturias
publish\PaginasAmarillasLydlEspana.exe --area madrid
publish\PaginasAmarillasLydlEspana.exe --probar
```

Bi bertsioek hauek ere onartzen dituzte: `--id <identifikadorea>`,
`--help`, testu libreko bilaketa (`programa asturias`) eta `--json`
(`--buscar asturias --json`-ek JSON baliozkoa itzultzen du).

Elkarreragin moduan honela idazten da: `buscar <testua>`, `listar`,
`area <testua>`, `provincia <testua>`, `grupo <testua>`,
`cargo <testua>`, `ayuda`, `salir`.

## 📝 Datuak editatu

Dena [`datos/datos.json`](datos/datos.json)-en dago: kontaktu
bakoitza `id`, `nombre`, `tipo`, `cargo`, `area` (autonomia
erkidegoa edo zerbitzua), `grupo` (herria), `telefono`, `email`,
`direccion`, `web`, `horario`, `notas` eta `palabrasClave`
(bilatzeko gako-hitz gehigarriak) eremuak dituen objektu bat da.
Fitxategia editatzen baduzu, programek zuzenean erabiltzen dute;
txertatutako larrialdi-kopia ere eguneratzeko:

```bash
python3 tools/generar_datos_emergencia.py
```

**Direktorio osoa webgune ofizialetik birsortzeko** (internete behar
du; 745 denden fitxak deskargatzen ditu):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

Beste datu-bide bat ere erabil dezakezu
`PAGINAS_LYDL_ESPANA_JSON` ingurune-aldagaiarekin. Datu-fitxategirik
gabe, bi programek txertatutako kopiarekin funtzionatzen dute
(750 kontaktuak).

## ✅ Probak

```bash
bash scripts/probar.sh
```

Bi bertsioak konpilatu eta probatzen ditu: Asturiaseko dendak,
azenturik gabeko bilaketa («gijon», «alcorcon»), Montcada i
Reixac-eko egoitza nagusia, eremu/herri iragazkiak, 745 dendak
(«tienda»), JSON irteera baliozkoa, emaitzarik gabeko bilaketa eta
900 958 311 telefono zentrala. v1.0.0-en emaitza: **dena gainditua
Javan eta .NETen** (ikus `RESULTADO_PRUEBAS.md`).

## 🔀 Biltegia eta ispilu (GitHub ⇄ GitLab)

- GitHub (nagusia): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (ispilua): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

Ispilu bidirekzional automatikoak hiru pieza ditu: GitHub Actions
workflow bat (GitHub → GitLab push bakoitzean), 15 minuturo
programatutako lan bat (GitLab → GitHub, *fast-forward* soilik) eta
`.gitlab-ci.yml`-ko `mirror-a-github` lana (`GITHUB_TOKEN`
aldagaia behar du). Sekreturen bat falta bada, hanka hori isilik
saltatzen da. Eskuzko plan B gisa `scripts/mirror_sync.sh` dago.
Xehetasunak eta egiaztapen-frogak `VERIFICACION_MIRROR.md`-en.

## 📦 Release-a

```bash
bash scripts/crear-release-zip.sh v1.0.0
```

`dist/paginas-amarillas-lydl-espana-v1.0.0.zip` sortzen du iturriekin,
datuekin, dokumentazioarekin, erabiltzeko prest dagoen Java
`.jar`-arekin eta Windows exekutagarriarekin
(`dotnet/publish/PaginasAmarillasLydlEspana.exe`, Windows x64,
.NET 8+ runtime-a behar du).

## 📄 Lizentzia

MIT — ikus [LICENSE](LICENSE). Proiektu independente eta didaktikoa,
Lidl-ekin loturarik gabea; aipatutako markak haien jabeenak dira eta
kontaktu-datuak iturri publiko ofizialetatik datoz.

---

## Lege-oharra

- **Izaki ez-ofiziala:** Proiektu hau herritarren ekimen informatiboa da, eta ez du loturarik datuak biltzen diren administrazio, erakunde edo enpresarekin. Ez da arreta edo tramiteetarako bide ofizial bat.
- **Egiazintasuna eta eguneratzea:** Datuak iturri publiko eta ofizialetatik datoz, hala adierazita dagoenean, baina akatsak izan ditzakete edo eguneratu gabe gelditu daitezke aurretiko abisurik gabe. Egiaztatu informazioa beti iturri ofizialean, erabilera ofizial edo garrantzitsuren aurretik.
- **Datu pertsonalak:** Harremanetarako datu publikoak bakarrik sartzen dira (kargu publikoak, zentralitako eta zerbitzuetako telefonoak, eta erakunde-webguneak). Kaltetutako pertsona bazara eta zure datuen zuzenketa, eguneratzea edo ezabatzea eskatu nahi baduzu, ireki *issue* bat biltegi honetan edo jarri harremanetan proiektuaren titularrarekin. Tratamendua (EB) 2016/679 Erregelamenduaren (DBEO/GDPR) eta 3/2018 Lege Organikoaren (LOPDGDD) arabera egiten da.
- **Jabetza intelektuala eta berrerabilpena:** Kodea `LICENSE` fitxategian adierazitako lizentziaren babesean banatzen da, halakorik badago. Hirugarrenen datuak eta edukiak dagozkien titularrenak dira, eta iturri bakoitzak argitaratutako baldintzak errespetatuz berrerabili behar dira (adibidez, open data baldintzak edo ODbL lizentzia, hala dagokionean).
- **Erantzukizuna:** Egilea ez da informazioaren erabileraz, horretan oinarritutako erabakietatik sortutako kalteez, ezta estekatutako guneetako edukiez ere erantzule egiten. Proiektu hau erabiltzeak lege-oharra onartzea dakar.
- **Larrialdiak eta curriculumak bidaltzea:** Ez erabili direktorio honetako telefonoak, helbide elektronikoak ezta helbideak ere larrialdietarako edo erakunderen edo enpresaren giza baliabideen sailera zure curriculuma bidaltzeko. Larrialdi-kasu batean deitu 112 zenbakira edo jarri harremanetan zuzenean dagokion zerbitzu ofizialarekin, eta zure curriculuma bidaltzeko erabili erakunde edo enpresa bakoitzaren lan-kanal ofizialak bakarrik. Proiektu hau informazio-direktorio bat baino ez da, eta ez da arreta, izapide edo langileen hautaketarako bide ofizial bat.

<!-- email-linkedin-v1.1.0 -->
## Posta elektronikoaren eta LinkedInen bidezko bilaketa (v1.1.0, 2026-12-13)

Serie honetako datu-base guztiek posta elektronikoaren eta LinkedIn kontuaren bidezko bilaketa onartzen dute. Mendekotasunik gabeko tresna komun:

```bash
python3 buscar_contactos.py --email testua
python3 buscar_contactos.py --linkedin enpresa
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```

`email_verificacion` zutabeak posta bakoitzaren egoera erakusten du (`ok_mx`, `sintaxis_ok_sin_mx`, `sintaxis_invalida`, `sin_correo_publicado`) eta `linkedin` zutabeak egiaztatutako enpresa orria dauka existitzen bada. Xehetasunak: `VERIFICACION_EMAIL_LINKEDIN_2026-12-13.md`.
