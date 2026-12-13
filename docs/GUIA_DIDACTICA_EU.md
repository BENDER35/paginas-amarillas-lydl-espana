# 📒 Gida didaktikoa — Espainiako Lidl dendak

> 🇪🇸 [Español](GUIA_DIDACTICA_ES.md) · 🇬🇧 [English](GUIA_DIDACTICA_EN.md) · 🇪🇺 **Euskara** · 🌍 [Bable / Asturianu](GUIA_DIDACTICA_AST.md)

Gida honek, urratsez urrats eta presarik gabe, programa hau zer den,
Linuxen (Java) eta Windowsen (.NET) nola konpilatzen den, Espainiako
Lidl denden kontaktu-datuak eta erreferentziazko pertsonak bilatzeko
nola erabiltzen den, datuak nola editatzen diren eta probak nola
egiten diren erakusten dizu. Ez duzu programatzen jakin beharrik
erabiltzeko: terminala irekitzen jakitea besterik ez duzu behar.

---

## 1. Zer da programa hau?

Pentsa **paperze telefono-agenda** batean (antzina eta horik orrialde
horietan), Espainiako Lidl denda guztiekin: 745 denda helbidearekin,
posta-kodearekin, herriarekin, ordutegiarekin eta haien orri
ofizialerako estekarekin, gehi 5 zerbitzu zentral (bezeroen arreta,
egoitza nagusia, bilatzaile ofiziala, prentsa-gela eta enplegua).
Guztira: **750 kontaktu**.

Programa bi karpetatan bizi da:

| Karpeta | Sistema | Hizkuntza | Zertarako |
|---|---|---|---|
| `java/` | 🐧 Linux | Java 17+ | `javac`/`java`-rekin konpilatu eta exekutatu, menpekotasunik gabe |
| `dotnet/` | 🪟 Windows | .NET 8 | .NET SDK-arekin konpilatu; bi klikeko `.bat` bat dakar |
| `datos/` | Biak | JSON | 750 kontaktuak dituen `datos.json` fitxategia |

Bi bertsioek **zehazki gauza bera** egiten dute (komando berak,
irteera berak): zuk aukeratzen duzu zure sistemakoa.

### Datuen inguruko ohar garrantzitsu bat

Lidl-ek bezeroen arreta telefono zentral doakoan zentralizatzen du
(**900 958 311**) eta **ez du argitaratzen** denda bakoitzaren
telefono zuzena ezta arduradunen izenik ere. Horregatik programak
**ez ditu datu horiek asmatzen**: denda-fitxek helbide ofiziala,
ordutegia eta webgunea dakartzate, eta telefono/posta pertsonalen
eremuak hutsik daude. Agertzen diren erreferentziazko kontaktuak
egiaztagarriak diren ofizialak dira (dendak eta zerbitzu zentralak).
Denda bateko erreferentziazko pertsona bat ezagutzen baduzu, zeuk
gehitu dezakezu `datos.json` editatuta (6. atala).

---

## 2. Baldintzak

- **Linux (Java):** JDK 17 edo gorago. Egiaztatu honela:

  ```bash
  javac -version   # javac 17 edo gorago esan behar du
  java -version
  ```

- **Windows (.NET):** [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
  konpilatzeko. Release-ko `.exe` *exekutatzeko* .NET 8 edo
  goragoko runtime-a besterik ez duzu behar; proiektuak
  `RollForward` darama, runtime berriagoekin ere (.NET 10, adibidez)
  funtzionatzeko.
- **Aukerakoa:** Python 3, direktorio osoa webgune ofizialetik
  birsortu nahi baduzu soilik (`tools/generar_datos_lidl.py`).

---

## 3. Linuxen konpilatu (Java)

```bash
cd java
bash build-linux.sh
```

Honek bi klaseak konpilatzen ditu (`PaginasAmarillasLydlEspana.java`
eta `DatosEmergencia.java`) eta
`./paginas-amarillas-lydl-espana` abiarazlea sortzen du. Egiaztatu
funtzionatzen duela:

```bash
./paginas-amarillas-lydl-espana --buscar oviedo
```

Eskuz ere konpila dezakezu, scriptik gabe:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar oviedo
```

> 💡 **Zer da `DatosEmergencia.java`?** 750 kontaktuen kopia bat da,
> kodean *txertatuta*. Programak `datos/datos.json` aurkitzen ez
> badu, kopia hori erabiltzen du eta lanean jarraitzen du. Horregatik
> `.jar`-ak funtzionatzen du exekutagarria bakarrik beste karpeta
> batera eramaten baduzu ere.

---

## 4. Windowsen konpilatu (.NET)

Modu erraza: bi klik `dotnet\build-windows.bat` fitxategian.
Eskuz, Windows terminal batean (PowerShell edo CMD):

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar oviedo
```

Exekutagarria `dotnet\publish\PaginasAmarillasLydlEspana.exe`-n
geratzen da. Argitaratutako release bakoitzak Windows x64-erako
konpilatutako `.exe` bat dakar, beraz *erabili* besterik egin nahi
baduzu, ez duzu ezer konpilatu beharrik.

---

## 5. Programa erabili (komandoak)

Bi bertsioek komando berak partekatzen dituzte. Linux adibideak
(Windowsen aldatu exekutagarriaren izena besterik ez):

```bash
./paginas-amarillas-lydl-espana --listar                  # 750 kontaktuak
./paginas-amarillas-lydl-espana --buscar asturias         # edonon bilatu
./paginas-amarillas-lydl-espana --buscar gijon            # azenturik gabe ere bai!
./paginas-amarillas-lydl-espana --area madrid             # Madrilgo Erkidegoa soilik
./paginas-amarillas-lydl-espana --provincia oviedo        # Oviedoko herria soilik
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --id lidl-es00215         # fitxa bat kodearen arabera
./paginas-amarillas-lydl-espana --buscar asturias --json  # JSON irteera (scriptetarako)
./paginas-amarillas-lydl-espana --help                    # laguntza osoa
```

- `--area`-k **autonomia erkidegoaren** arabera iragazten du
  (adib.: `asturias`, `madrid`).
- `--provincia`-k eta `--grupo`-k **herriaren** arabera iragazten
  dute (adib.: `oviedo`, `gijon`).
- `--cargo`-k karguaren edo kontaktu motaren arabera iragazten du
  (adib.: `tienda`, `sede central`, `atencion al cliente`).
- Bilaketak **maiuskulak eta azentuak** baztertzen ditu: `gijon`,
  `Gijón` eta `GIJÓN`-ek emaitza berak ematen dituzte. Testu askea
  ere idatz dezakezu: `programa oviedo` `--buscar oviedo`aren
  baliokidea da.

### Elkarreragin modu

Argumenturik gabe, programak zer bilatu nahi duzun galdetzen du:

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

## 6. Datuak editatu eta zabaldu

Dena `datos/datos.json`-en dago. Kontaktu bakoitza honelako objektu
bat da:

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

Ezagutzen duzun denda bateko **erreferentziazko pertsona bat
gehitzeko**, kopiatu kontaktu bat, aldatu ezagutzen dituzun eremuak
(adibidez `"nombre": "María Ejemplo (referencia, Lidl Fraga)"`,
`"cargo": "Persona de referencia — Tienda Lidl Fraga"`, haren
telefonoa edo posta baimenik baduzu) eta eman `id` berri eta
bakarra. Programek zure `datos.json` zuzenean erabiltzen dute.

TXERTATUTAKO kopia ere eguneratu nahi baduzu:

```bash
python3 tools/generar_datos_emergencia.py
```

**745 dendak webgune ofizialetik hutsetik birsortzeko** (internete
-behar du; minutu batzuk hartzen ditu):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

Sorgailuak denden bilatzaile ofiziala eta herri bakoitzaren fitxa
deskargatzen ditu, eta abisu legal ofizialean telefono zentrala
(900 958 311), posta eta Montcada i Reixac-eko egoitza egiaztatzen
ditu.

Datu-fitxategi beste bat ere erabil dezakezu ezer editatu gabe,
`PAGINAS_LYDL_ESPANA_JSON` ingurune-aldagaiarekin:

```bash
PAGINAS_LYDL_ESPANA_JSON=/bide/a/nire-datuak.json ./paginas-amarillas-lydl-espana --listar
```

---

## 7. Probak egin

Proiektuaren erroaetik:

```bash
bash scripts/probar.sh
```

Scriptak Java eta .NET konpilatzen ditu eta bi bertsioen
auto-proba exekutatzen du: Asturiaren bilaketa, azenturik gabeko
bilaketa («gijon»), Montcada i Reixac-eko egoitza, eremu/herri
iragazkiak, 745 dendak, JSON baliozkoa, emaitzarik gabeko bilaketa
eta 900 958 311 telefono zentrala. Dena ondo badago,
`RESULTADO GLOBAL: TODAS LAS PRUEBAS SUPERADAS` amaitzen du.
Programa bakoitzak `--probar`-ekin bere auto-proba ere badu.
Grabatutako emaitza `RESULTADO_PRUEBAS.md`-en dago.

---

## 8. Ohiko arazoak

- **«javac: command not found»**: instalatu JDK 17+ bat
  (Debian/Ubuntun: `sudo apt install openjdk-17-jdk`).
- **«dotnet: command not found»** (Windows): instalatu SDK-a
  <https://dotnet.microsoft.com/download/dotnet/8.0>-tik eta ireki
  terminala berriro.
- **Ez du dendariik aurkitzen**: egiaztatu `datos/datos.json`
  deskonprimatutako proiektuaren erroaen dagoela, edo exekutatu
  `--probar` erabiltzen ari den datu-iturri ikusteko.
- **Helbide edo ordutegi bat ez dator bat**: dendak aldatzen dira;
  `web` eremuan lotutako fitxa ofizialak du lehentasuna. Datu hori
  `datos.json`-en minutu batean zuzen dezakezu.
- **`.exe`-ak ez du irekitzen**: .NET 8+ *runtime*-a behar du,
  ez SDK osoa.

---

## 9. Gidatutako ariketa (10 minutu)

1. Konpilatu zure sistemako bertsioa (3. edo 4. atala).
2. Bilatu zure herria: `./paginas-amarillas-lydl-espana --buscar <zure herria>`.
3. Iragazi erkidegoaren arabera: `--area <zure erkidegoa>`.
4. Eskatu JSON irteera eta ireki editore batekin: `--buscar <zure herria> --json`.
5. Gehitu adibidezko erreferentziazko pertsona asmatu bat
   `datos/datos.json`-en, bilatu eta agertzen dela egiaztatu.
6. Exekutatu `bash scripts/probar.sh` eta berdea jarraitzen duela
   berretsi (auto-probak benetako datuak erabiltzen ditu; zure
   aldaketak JSON-a hausten badu, nahita huts egingo du).

Zorionak! Programaren erabiltzea, editatzea eta egiaztatzea dakizu. 🎉

---

## 10. Biltegia, ispilu eta release-a

- GitHub (nagusia): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (ispilua): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

Ispilu bidirekzional automatikoak GitHub Actions, programatutako
lan bat eta GitLab CI konbinatzen ditu (xehetasunak
`VERIFICACION_MIRROR.md`-en). Release-a
`bash scripts/crear-release-zip.sh v1.0.0`-ekin sortzen da eta
iturriak, datuak, dokumentazioa, Java `.jar`-a eta Windows `.exe`-a
dakar.
