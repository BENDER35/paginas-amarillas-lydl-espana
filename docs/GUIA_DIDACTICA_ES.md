# 📒 Guía didáctica — Páginas Amarillas de los Lidl de España

> 🇪🇸 **Español** · 🇬🇧 [English](GUIA_DIDACTICA_EN.md) · 🇪🇺 [Euskara](GUIA_DIDACTICA_EU.md) · 🌍 [Bable / Asturianu](GUIA_DIDACTICA_AST.md)

Esta guía te enseña, paso a paso y sin prisa, qué es este programa,
cómo se compila en Linux (Java) y en Windows (.NET), cómo se usa para
buscar los datos de contacto y las personas de referencia de los Lidl
de España, cómo se editan los datos y cómo se hacen las pruebas.
No necesitas saber programar para usarlo: basta saber abrir una terminal.

---

## 1. ¿Qué es este programa?

Imagina una **agenda telefónica de papel** (las antiguas páginas
amarillas) con todas las tiendas Lidl de España: 745 tiendas con su
dirección, código postal, localidad, horario y enlace a su ficha
oficial, más 5 servicios centrales (atención al cliente, sede central,
buscador oficial, sala de prensa y empleo). Total: **750 contactos**.

El programa vive en dos carpetas:

| Carpeta | Sistema | Lenguaje | Para qué |
|---|---|---|---|
| `java/` | 🐧 Linux | Java 17+ | Compilar y ejecutar con `javac`/`java`, sin dependencias |
| `dotnet/` | 🪟 Windows | .NET 8 | Compilar con el SDK de .NET; incluye un `.bat` de doble clic |
| `datos/` | Ambos | JSON | El archivo `datos.json` con los 750 contactos |

Las dos versiones hacen **exactamente lo mismo** (los mismos comandos,
las mismas salidas): tú eliges la de tu sistema.

### Una nota importante sobre los datos

Lidl centraliza la atención al cliente en el teléfono gratuito
**900 958 311** y **no publica** el teléfono directo de cada tienda ni
el nombre de las personas encargadas de cada tienda. Por eso el
programa **no inventa** esos datos: las fichas de tienda traen
dirección, horario y web oficiales, y los campos de teléfono/correo
personales van vacíos. Las personas de referencia que sí aparecen son
los contactos oficiales verificables (tiendas y servicios centrales).
Si tú conoces a una persona de referencia de una tienda, puedes
añadirla editando `datos.json` (sección 6).

---

## 2. Requisitos

- **Linux (Java):** JDK 17 o superior. Compruébalo con:

  ```bash
  javac -version   # debe decir javac 17 o superior
  java -version
  ```

- **Windows (.NET):** [.NET SDK 8+](https://dotnet.microsoft.com/download/dotnet/8.0)
  para compilar. Para *ejecutar* el `.exe` de la release basta el
  runtime de .NET 8 o superior (el proyecto lleva `RollForward` para
  aceptar también runtimes posteriores, como .NET 10).
- **Opcional:** Python 3, solo si quieres regenerar el directorio
  completo desde la web oficial (`tools/generar_datos_lidl.py`).

---

## 3. Compilar en Linux (Java)

```bash
cd java
bash build-linux.sh
```

Esto compila las dos clases (`PaginasAmarillasLydlEspana.java` y
`DatosEmergencia.java`) y crea el lanzador
`./paginas-amarillas-lydl-espana`. Comprueba que funciona:

```bash
./paginas-amarillas-lydl-espana --buscar oviedo
```

También puedes compilar a mano, sin el guion:

```bash
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
java -cp build PaginasAmarillasLydlEspana --buscar oviedo
```

> 💡 **¿Qué es `DatosEmergencia.java`?** Es una copia de los 750
> contactos *incrustada* en el código. Si el programa no encuentra
> `datos/datos.json`, usa esa copia y sigue funcionando. Por eso el
> `.jar` funciona aunque copies solo el ejecutable a otra carpeta.

---

## 4. Compilar en Windows (.NET)

La forma fácil: doble clic en `dotnet\build-windows.bat`. La forma
manual, en una terminal de Windows (PowerShell o CMD):

```bat
dotnet publish dotnet\PaginasAmarillasLydlEspana\PaginasAmarillasLydlEspana.csproj -c Release -o publish
publish\PaginasAmarillasLydlEspana.exe --buscar oviedo
```

El ejecutable queda en `dotnet\publish\PaginasAmarillasLydlEspana.exe`.
En cada release publicada ya viene compilado para Windows x64, así
que si solo quieres *usarlo*, no necesitas compilar nada.

---

## 5. Usar el programa (comandos)

Ambas versiones comparten los mismos comandos. Ejemplos con la
versión de Linux (en Windows cambia el nombre del ejecutable):

```bash
./paginas-amarillas-lydl-espana --listar                  # los 750 contactos
./paginas-amarillas-lydl-espana --buscar asturias         # buscar en todo
./paginas-amarillas-lydl-espana --buscar gijon            # ¡sin acento también!
./paginas-amarillas-lydl-espana --area madrid             # solo Comunidad de Madrid
./paginas-amarillas-lydl-espana --provincia oviedo        # solo la localidad de Oviedo
./paginas-amarillas-lydl-espana --cargo "atencion al cliente"
./paginas-amarillas-lydl-espana --id lidl-es00215         # una ficha por su código
./paginas-amarillas-lydl-espana --buscar asturias --json  # salida JSON (para scripts)
./paginas-amarillas-lydl-espana --help                    # ayuda completa
```

- `--area` filtra por **comunidad autónoma** (ej.: `asturias`, `madrid`).
- `--provincia` y `--grupo` filtran por **localidad** (ej.: `oviedo`, `gijon`).
- `--cargo` filtra por el cargo o tipo de contacto (ej.: `tienda`,
  `sede central`, `atencion al cliente`).
- La búsqueda ignora **mayúsculas y acentos**: `gijon`, `Gijón` y
  `GIJÓN` encuentran lo mismo. También puedes escribir texto suelto:
  `programa oviedo` equivale a `--buscar oviedo`.

### Modo interactivo

Sin argumentos, el programa pregunta qué quieres buscar:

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

Todo está en `datos/datos.json`. Cada contacto es un objeto así:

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

Para **añadir una persona de referencia** de una tienda que conozcas,
copia un contacto, cambia los campos que conozcas (por ejemplo
`"nombre": "María Ejemplo (referencia, Lidl Fraga)"`,
`"cargo": "Persona de referencia — Tienda Lidl Fraga"`, su teléfono o
correo si tienes su permiso) y dale un `id` nuevo y único. Los
programas usan tu `datos.json` directamente al momento.

Si quieres que la copia incrustada también se actualice:

```bash
python3 tools/generar_datos_emergencia.py
```

Para **regenerar las 745 tiendas desde cero** desde la web oficial
(necesita conexión; tarda unos minutos):

```bash
python3 tools/generar_datos_lidl.py
python3 tools/generar_datos_emergencia.py
```

El generador descarga el buscador oficial de tiendas y la ficha de
cada localidad, y confirma en el aviso legal oficial el teléfono
central (900 958 311), el correo y la sede de Montcada i Reixac.

También puedes usar otra ruta de datos sin editar nada, con la
variable de entorno `PAGINAS_LYDL_ESPANA_JSON`:

```bash
PAGINAS_LYDL_ESPANA_JSON=/ruta/a/mi-datos.json ./paginas-amarillas-lydl-espana --listar
```

---

## 7. Hacer las pruebas

Desde la raíz del proyecto:

```bash
bash scripts/probar.sh
```

El guion compila Java y .NET y ejecuta la autoprueba de ambas
versiones: búsqueda en Asturias, sin acentos («gijon»), sede central
de Montcada, filtros por área/localidad, las 745 tiendas, JSON
válido, búsqueda sin resultados y el teléfono central 900 958 311.
Si todo va bien termina con `RESULTADO GLOBAL: TODAS LAS PRUEBAS SUPERADAS`.
Cada programa tiene además su propia autoprueba con `--probar`.
El resultado quedó registrado en `RESULTADO_PRUEBAS.md`.

---

## 8. Problemas frecuentes

- **«javac: command not found»**: instala un JDK 17+ (en Debian/Ubuntu:
  `sudo apt install openjdk-17-jdk`).
- **«dotnet: command not found»** (Windows): instala el SDK desde
  <https://dotnet.microsoft.com/download/dotnet/8.0> y vuelve a abrir
  la terminal.
- **No encuentra ninguna tienda**: comprueba que `datos/datos.json`
  está en la raíz del proyecto descomprimido, o ejecuta `--probar`
  para ver el origen de datos que está usando.
- **Una dirección u horario ya no coincide**: las tiendas cambian;
  prevalece la ficha oficial enlazada en el campo `web`. Puedes
  corregir el dato en `datos.json` en un minuto.
- **El `.exe` no abre**: necesita el *runtime* de .NET 8 o superior;
  no el SDK completo.

---

## 9. Ejercicio guiado (10 minutos)

1. Compila la versión de tu sistema (secciones 3 o 4).
2. Busca tu localidad: `./paginas-amarillas-lydl-espana --buscar <tu ciudad>`.
3. Filtra por comunidad: `--area <tu comunidad>`.
4. Pide la salida en JSON y ábrela con un editor: `--buscar <tu ciudad> --json`.
5. Añade una persona de referencia inventada de ejemplo en
   `datos/datos.json`, búscala y comprueba que aparece.
6. Ejecuta `bash scripts/probar.sh` y confirma que todo sigue en verde
   (la autoprueba usa los datos reales; si tu cambio rompe el JSON,
   díselo: fallará aposta).

¡Enhorabuena! Ya sabes usar, editar y verificar el programa. 🎉

---

## 10. Repositorio, espejo y release

- GitHub (principal): <https://github.com/BENDER35/paginas-amarillas-lydl-espana>
- GitLab (espejo): <https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana>

El espejo automático bidireccional combina GitHub Actions, un job
programado y GitLab CI (detalle en `VERIFICACION_MIRROR.md`).
La release se genera con `bash scripts/crear-release-zip.sh v1.0.0`
y contiene fuentes, datos, documentación, el `.jar` de Java y el
`.exe` de Windows.
