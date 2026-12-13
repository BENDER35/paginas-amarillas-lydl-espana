#!/usr/bin/env python3
"""
Genera datos/datos.json de «Páginas Amarillas de los Lidl de España»
desde las fuentes públicas oficiales de Lidl España:

  * Buscador de tiendas:  https://www.lidl.es/s/es-ES/tiendas/
    (de su _payload.json salen comunidad, localidad, nº de tiendas y URL;
     de la página de cada localidad/tienda salen el nombre interno de la
     tienda, la dirección postal y el horario regular).
  * Aviso legal:          https://www.lidl.es/c/aviso-legal/s10075786
    (de ahí salen el teléfono central 900 958 311, el correo
     atencion.cliente@lidl.es y el domicilio de Lidl Supermercados, S.A.U.
     en Montcada i Reixac).

Lidl NO publica teléfono directo de cada tienda ni datos personales de
encargados/as de tienda, por lo que NO se inventa ninguno: esos campos
van vacíos y las fichas remiten al teléfono central verificado.

Uso:  python3 tools/generar_datos_lidl.py [--cache DIR]
Sin conexión (con caché previa en DIR) reutiliza las respuestas guardadas.
Salida: datos/datos.json
"""
import argparse
import concurrent.futures
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "datos.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) paginas-amarillas-lydl/1.0"}
BASE = "https://www.lidl.es"
TIENDAS_URL = BASE + "/s/es-ES/tiendas/"
AVISO_URL = BASE + "/c/aviso-legal/s10075786"
TELEFONO_CENTRAL = "900 958 311"
EMAIL_CENTRAL = "atencion.cliente@lidl.es"

SEMANA = [("monday", "Lunes"), ("tuesday", "Martes"), ("wednesday", "Miércoles"),
          ("thursday", "Jueves"), ("friday", "Viernes"), ("saturday", "Sábado"),
          ("sunday", "Domingo")]


def descargar(url: str, cache: Path | None, intentos: int = 4) -> bytes:
    if cache is not None:
        clave = re.sub(r"[^A-Za-z0-9]+", "_", url).strip("_")[:180] + ".bin"
        ruta = cache / clave
        if ruta.exists() and ruta.stat().st_size > 0:
            return ruta.read_bytes()
    último = None
    for intento in range(intentos):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                datos = r.read()
            if cache is not None:
                cache.mkdir(parents=True, exist_ok=True)
                (cache / clave).write_bytes(datos)
            return datos
        except Exception as e:  # reintentamos con pausa (posible 403 puntual)
            último = e
            time.sleep(1.5 * (intento + 1))
    raise RuntimeError(f"No se pudo descargar {url}: {último}")


def resolver(arr, ref):
    return arr[int(ref)] if isinstance(ref, int) else ref


def parsear_payload_tiendas(raw: str) -> list[dict]:
    """Extrae las tiendas de un _payload.json (formato Nuxt/devalue plano)."""
    arr = json.loads(raw)
    tiendas = []
    patron = re.compile(
        r'\{"objectNumber":(\d+),"objectType":(\d+),"storeName":(\d+),'
        r'"distance":[^,]+,"address":(\d+),"status":(\d+),'
        r'"openingHours":(\d+),"generalOpeningHours":(\d+)')
    for m in patron.finditer(raw):
        on, _ot, sn, ad, _st, _oh, goh = m.groups()
        addr = resolver(arr, int(ad))
        if not isinstance(addr, dict):
            continue
        horario = {}
        go = resolver(arr, int(goh))
        if isinstance(go, dict):
            reg = resolver(arr, go.get("regular"))
            if isinstance(reg, dict):
                for clave, etiqueta in SEMANA:
                    lst = resolver(arr, reg.get(clave))
                    rangos = []
                    if isinstance(lst, list):
                        for rref in lst:
                            r = resolver(arr, rref)
                            if isinstance(r, dict):
                                rangos.append((str(resolver(arr, r.get("from"))),
                                               str(resolver(arr, r.get("to")))))
                    horario[etiqueta] = rangos
        tiendas.append({
            "objeto": str(resolver(arr, int(on))),
            "nombre_interno": str(resolver(arr, int(sn))),
            "calle": str(resolver(arr, addr.get("streetName")) or "").rstrip(" ,"),
            "numero": str(resolver(arr, addr.get("streetNumber")) or ""),
            "ciudad": str(resolver(arr, addr.get("city")) or ""),
            "cp": str(resolver(arr, addr.get("zip")) or ""),
            "estado": str(resolver(arr, addr.get("state")) or ""),
            "horario_semana": horario,
        })
    return tiendas


def resumir_horario(horario: dict) -> str:
    dias = [(et, horario.get(et, [])) for _c, et in SEMANA]
    def texto_rangos(rangos):
        return " y ".join(f"{a}–{b}" for a, b in rangos) if rangos else "cerrado"
    # Caso habitual: lunes a sábado mismo horario, domingo cerrado.
    ls = [texto_rangos(r) for _e, r in dias[:6]]
    dom = texto_rangos(dias[6][1])
    if len(set(ls)) == 1 and ls[0] != "cerrado":
        return f"Lunes a sábado {ls[0]}; domingo {dom}"
    return "; ".join(f"{et}: {texto_rangos(r)}" for et, r in dias)


def ciudades(cache):
    html_tiendas = descargar(TIENDAS_URL, cache).decode("utf-8", "ignore")
    m = re.search(r'href="([^"]*/tiendas/_payload\.json\?[^"]+)"', html_tiendas)
    if not m:
        raise RuntimeError("No se encontró el _payload.json del buscador de tiendas")
    url_payload = html.unescape(m.group(1))
    if url_payload.startswith("/"):
        url_payload = BASE + url_payload
    raw = descargar(url_payload, cache).decode("utf-8", "ignore")
    arr = json.loads(raw)
    out = []
    for mm in re.finditer(
            r'\{"name":(\d+),"numberOfStores":(\d+),"federalState":(\d+),"url":(\d+)\}', raw):
        nombre, n, fed, url = mm.groups()
        out.append({
            "comunidad": str(resolver(arr, int(fed))),
            "ciudad": str(resolver(arr, int(nombre))),
            "n_tiendas": resolver(arr, int(n)),
            "url": str(resolver(arr, int(url))),
        })
    return out, url_payload


def verificar_aviso_legal(cache):
    """Confirma en el aviso legal oficial los datos centrales que usamos."""
    try:
        txt = descargar(AVISO_URL, cache).decode("utf-8", "ignore")
        txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S)
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))
        # El aviso legal publica el correo con acento («atención.cliente@lidl.es»);
        # se acepta esa forma literal y aquí guardamos la forma sin acento.
        sin_acentos = txt.replace("atención", "atencion")
        ok_tel = TELEFONO_CENTRAL in txt
        ok_mail = EMAIL_CENTRAL in sin_acentos
        ok_sede = "Montcada i Reixac" in txt
        print(f"Aviso legal oficial: teléfono={ok_tel} correo={ok_mail} sede={ok_sede}",
              file=sys.stderr)
        return ok_tel and ok_mail and ok_sede
    except Exception as e:
        print(f"AVISO: no se pudo verificar el aviso legal ({e}); "
              "se usan los datos ya verificados el 13-12-2026.", file=sys.stderr)
        return False


def contactos_centrales() -> list[dict]:
    return [
        {
            "id": "atencion-cliente-lidl-espana",
            "nombre": "Atención al cliente de Lidl España (teléfono central)",
            "tipo": "Atención al cliente",
            "cargo": "Teléfono central gratuito de atención al cliente de Lidl España",
            "area": "Atención al cliente",
            "grupo": "España",
            "telefono": TELEFONO_CENTRAL,
            "email": EMAIL_CENTRAL,
            "direccion": "",
            "web": "https://atencion-al-cliente.lidl.es/SelfServiceES/s/",
            "horario": "Consultar el horario en el portal de ayuda oficial",
            "notas": "Lidl centraliza la atención telefónica en el 900 958 311 "
                     "(llamada gratuita dentro de España, según el aviso legal oficial). "
                     "El aviso legal publica el correo como «atención.cliente@lidl.es» "
                     "(con acento en la web oficial); aquí va escrito sin acento, la "
                     "forma habitual. No se publica teléfono directo de cada tienda.",
            "palabrasClave": "atencion cliente telefono central contacto ayuda "
                             "900958311 pedidos devoluciones lidl espana",
        },
        {
            "id": "sede-central-lidl-supermercados",
            "nombre": "Lidl Supermercados, S.A.U. (sede central en España)",
            "tipo": "Sede central",
            "cargo": "Domicilio social de Lidl Supermercados, S.A.U.",
            "area": "Cataluña",
            "grupo": "Montcada i Reixac",
            "telefono": TELEFONO_CENTRAL,
            "email": EMAIL_CENTRAL,
            "direccion": "C/ Beat Oriol, s/n, Pol. Ind. La Granja, 08110 Montcada i Reixac (Barcelona)",
            "web": "https://empresa.lidl.es/",
            "horario": "",
            "notas": "Datos identificativos publicados en el aviso legal oficial de lidl.es.",
            "palabrasClave": "sede central headquarters domicilio social montcada "
                             "reixac barcelona granja supermercados sau empresa",
        },
        {
            "id": "buscador-tiendas-lidl",
            "nombre": "Buscador oficial de tiendas Lidl en España",
            "tipo": "Directorio oficial",
            "cargo": "Localizador oficial completo de tiendas (todas las tiendas de España)",
            "area": "España",
            "grupo": "España",
            "telefono": TELEFONO_CENTRAL,
            "email": "",
            "direccion": "",
            "web": TIENDAS_URL,
            "horario": "Consultar el horario de cada tienda en su ficha oficial",
            "notas": "Este programa incluye una copia local de ese directorio "
                     "(consultada el 13-12-2026). Si tu tienda no aparece o ha "
                     "cambiado de horario, prevalece la web oficial.",
            "palabrasClave": "buscador tiendas localizador directorio oficial "
                             "todas tiendas españa mapa",
        },
        {
            "id": "sala-de-prensa-lidl",
            "nombre": "Sala de prensa de Lidl España",
            "tipo": "Prensa",
            "cargo": "Sala de prensa / comunicación corporativa de Lidl España",
            "area": "Comunicación",
            "grupo": "España",
            "telefono": "",
            "email": "",
            "direccion": "",
            "web": "https://empresa.lidl.es/sala-de-prensa",
            "horario": "",
            "notas": "Canal oficial de comunicación corporativa de Lidl España.",
            "palabrasClave": "prensa comunicacion corporativa sala prensa media empresa",
        },
        {
            "id": "empleo-lidl-espana",
            "nombre": "Empleo en Lidl España (portal oficial)",
            "tipo": "Empleo",
            "cargo": "Portal de empleo y ofertas de trabajo de Lidl España",
            "area": "Empleo",
            "grupo": "España",
            "telefono": "",
            "email": "",
            "direccion": "",
            "web": "https://empleo.lidl.es/es/index.htm",
            "horario": "",
            "notas": "Ofertas de empleo oficiales de Lidl en España.",
            "palabrasClave": "empleo trabajo ofertas curriculum trabaja rrhh contratacion",
        },
    ]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", default="/tmp/opencode/lidl-payloads",
                    help="carpeta de caché de respuestas (vacía = sin caché)")
    args = ap.parse_args()
    cache = Path(args.cache) if args.cache else None
    if cache is not None:
        cache.mkdir(parents=True, exist_ok=True)

    verificar_aviso_legal(cache)
    lista_ciudades, _url_payload = ciudades(cache)
    print(f"Localidades en el buscador oficial: {len(lista_ciudades)} "
          f"(suman {sum(c['n_tiendas'] for c in lista_ciudades if isinstance(c['n_tiendas'], int))} "
          "tiendas)", file=sys.stderr)

    def procesar(ciudad):
        segmento = ciudad["url"].rstrip("/")
        url_payload = f"{BASE}{segmento}/_payload.json?_b=bid_26_24_1"
        raw = descargar(url_payload, cache, intentos=3).decode("utf-8", "ignore")
        tiendas = parsear_payload_tiendas(raw)
        return ciudad, tiendas

    contactos = contactos_centrales()
    # El buscador oficial puede listar una misma tienda dos veces (como
    # localidad de 1 tienda y dentro de la localidad de varias): se
    # deduplica por código de tienda quedando la URL más específica.
    por_objeto = {}
    fallos = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futuros = {ex.submit(procesar, c): c for c in lista_ciudades}
        for i, fut in enumerate(concurrent.futures.as_completed(futuros), 1):
            ciudad = futuros[fut]
            try:
                _c, tiendas = fut.result()
            except Exception as e:
                fallos.append((ciudad["url"], str(e)))
                continue
            for t in tiendas:
                nombre_interno = t["nombre_interno"]
                ciudad_nombre = t["ciudad"] or ciudad["ciudad"]
                if nombre_interno.lower() == ciudad_nombre.lower():
                    nombre = f"Lidl {ciudad_nombre}"
                else:
                    nombre = f"Lidl {ciudad_nombre} — {nombre_interno}"
                direccion = f"{t['calle']} {t['numero']}".strip()
                if t["cp"]:
                    direccion = f"{direccion}, {t['cp']} {ciudad_nombre}".strip(", ")
                ficha = {
                    "id": f"lidl-{t['objeto'].lower()}",
                    "nombre": nombre,
                    "tipo": "Tienda",
                    "cargo": "Tienda Lidl",
                    "area": t["estado"] or ciudad["comunidad"],
                    "grupo": ciudad_nombre,
                    "telefono": "",
                    "email": "",
                    "direccion": direccion,
                    "web": BASE + ciudad["url"],
                    "horario": resumir_horario(t["horario_semana"]),
                    "notas": "Lidl no publica teléfono directo de tienda: para "
                             "consultas, el teléfono central de atención al cliente "
                             f"es {TELEFONO_CENTRAL}. Ficha oficial de la localidad "
                             "en la web indicada.",
                    "palabrasClave": f"lidl tienda supermercado {t['objeto']} "
                                     f"{nombre_interno} {ciudad_nombre} {t['cp']} "
                                     f"{t['estado'] or ciudad['comunidad']}",
                }
                prev = por_objeto.get(t["objeto"])
                if prev is None or len(ficha["web"]) > len(prev["web"]):
                    por_objeto[t["objeto"]] = ficha
            if i % 50 == 0:
                print(f"  procesadas {i}/{len(lista_ciudades)} localidades...",
                      file=sys.stderr)

    contactos.extend(por_objeto.values())
    contactos.sort(key=lambda c: re.sub(r"[^a-záéíóúñ0-9 ]", "", c["nombre"].lower()))
    datos = {
        "descripcion": "Páginas Amarillas de los Lidl de España. Directorio local "
                       "de tiendas Lidl en España con direcciones y horarios "
                       "publicados, generados desde el buscador oficial "
                       "https://www.lidl.es/s/es-ES/tiendas/ y el aviso legal "
                       "oficial el 13 de diciembre de 2026. Lidl no publica el "
                       "teléfono directo de cada tienda ni datos personales de "
                       "encargados/as de tienda, así que no se inventan: esos "
                       "campos van vacíos y se indica el teléfono central verificado "
                       "(900 958 311).",
        "fuente": TIENDAS_URL,
        "fechaConsulta": "2026-12-13",
        "contactos": contactos,
    }
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    n_tiendas = sum(1 for c in contactos if c["tipo"] == "Tienda")
    print(f"OK: {len(contactos)} contactos ({n_tiendas} tiendas) -> {SALIDA}",
          file=sys.stderr)
    if fallos:
        print(f"AVISO: {len(fallos)} localidades fallaron tras reintentos:",
              file=sys.stderr)
        for u, e in fallos:
            print(f"  {u}: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
