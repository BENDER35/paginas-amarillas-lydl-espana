# Resultado de las pruebas — Páginas Amarillas de los Lidl de España (v1.0.0)

Fecha: 13 de diciembre de 2026 · Máquina: Linux (OpenJDK 25.0.5.1, .NET SDK 10.0.116)

## Resumen

| Prueba | Resultado |
|---|---|
| `scripts/probar.sh` (Java + .NET) | ✅ Todas superadas |
| Autoprueba Java (`--probar`, 750 contactos) | ✅ 10/10 |
| Autoprueba .NET (`--probar`, 750 contactos) | ✅ 10/10 |
| Modo interactivo Java (`buscar alcorcon`, `salir`) | ✅ |
| Salida `--json` válida, verificada con Python | ✅ Java: 750 contactos · .NET: 108 (búsqueda `madrid`) |
| Fallback sin `datos/datos.json` (datos incrustados) | ✅ probado en Java copiando solo `build/` a una carpeta vacía |
| Lanzador `java/build-linux.sh` | ✅ (`java/paginas-amarillas-lydl-espana --buscar oviedo`) |
| Publicación Windows `dotnet publish -r win-x64` | ✅ `.exe` PE32+ x86-64 generado (148 KB) |
| Búsqueda sin resultados (`zz-no-existe-999`) | ✅ mensaje correcto, sin fallos |

Autoprueba (`--probar`, idéntica en Java y en .NET): encuentra ≥10
tiendas buscando «asturias»; encuentra Gijón buscando sin acento
(«gijon») y Alcorcón («alcorcon»); encuentra la sede central buscando
«montcada»; encuentra tiendas con dirección buscando «zaragoza»;
filtra por área (≥50 en Madrid) y por localidad («oviedo»); encuentra
las ≥700 tiendas buscando «tienda»; cero resultados ante texto
inexistente; y teléfono central 900 958 311 presente.

## Incidencias encontradas y corregidas durante el desarrollo

1. **Constante String de Java demasiado larga:** la primera compilación
   falló con `constant string too long` porque el JSON incrustado de
   750 contactos (~556 KB) superaba el límite de ~64 KB por constante
   de Java. Se corrigió en `tools/generar_datos_emergencia.py`
   partiendo la copia incrustada en bloques dentro de un array y
   construyendo `JSON` en un bloque estático (sin plegado a constante).
2. **Tienda duplicada en el origen:** el buscador oficial de Lidl lista
   la tienda ES02140 (l'Hospitalet — Riera Blanca) dos veces (como
   localidad de 1 tienda y dentro de la localidad con varias),
   dando 746 fichas para 745 tiendas. El generador ahora deduplica por
   código de tienda y conserva la URL más específica: 745 tiendas.
3. **Correo del aviso legal con acento:** la web oficial publica el
   correo como «atención.cliente@lidl.es» (con ó). Se conserva la
   forma sin acento `atencion.cliente@lidl.es` en los datos y se
   explica en la propia ficha.
4. **Runtime .NET:** el proyecto va dirigido a `net8.0` con
   `<RollForward>LatestMajor</RollForward>` (patrón ya probado en
   proyectos anteriores), para funcionar también con runtimes
   superiores a .NET 8 sin reinstalar nada.

Tras las correcciones, `scripts/probar.sh` pasó completo (Java y
.NET), incluidos el fallback sin archivo y la publicación `win-x64`.

## Datos verificados en la fuente

- Buscador oficial de tiendas: https://www.lidl.es/s/es-ES/tiendas/
  (477 localidades que suman 745 tiendas, consultado el 13-12-2026;
  de cada ficha de localidad/tienda salen calle, número, código
  postal, ciudad, comunidad y horario regular semanal).
- Aviso legal oficial: https://www.lidl.es/c/aviso-legal/s10075786
  (LIDL SUPERMERCADOS, S.A.U., C/ Beat Oriol, s/n, Pol. Ind. La Granja,
  08110 Montcada i Reixac (Barcelona); Tel. 900 958 311).
- Portal de ayuda: https://atencion-al-cliente.lidl.es/SelfServiceES/s/
- Empresa / sala de prensa: https://empresa.lidl.es/ y
  https://empresa.lidl.es/sala-de-prensa
- Empleo: https://empleo.lidl.es/es/index.htm

No se incluyen teléfono directo de tienda ni datos personales de
encargados/as de tienda: Lidl los centraliza en el 900 958 311 y no
los publica, así que no se inventan. Las «personas de referencia» del
programa son los contactos oficiales verificables (tiendas y servicios
centrales); cualquiera puede añadir personas concretas editando
`datos/datos.json` (ver la guía didáctica).

Recuento por comunidad autónoma (tiendas): Andalucía 146, Cataluña
129, Comunidad de Madrid 97, Comunitat Valenciana 89, Galicia 43,
Canarias 40, País Vasco 33, Illes Balears 31, Castilla y León 28,
Castilla-La Mancha 25, Región de Murcia 21, Aragón 15, Asturias 13,
Extremadura 12, Cantabria 9, Navarra 9, La Rioja 4, Ceuta 1 y
Melilla 1. Total: 745. Más 5 servicios centrales = **750 contactos**.
