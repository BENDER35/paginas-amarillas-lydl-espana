#!/usr/bin/env bash
# Compila la versión Java (Linux) y deja un ejecutable listo para usar.
# Requisitos: JDK 17 o superior (javac/java). Sin dependencias externas.
set -eu
cd "$(dirname "$0")"
mkdir -p build
javac -encoding UTF-8 -d build PaginasAmarillasLydlEspana.java DatosEmergencia.java
# El lanzador busca datos/datos.json en el proyecto y, si no lo encuentra,
# el programa usa los datos incrustados de emergencia.
cat > paginas-amarillas-lydl-espana <<'EOF'
#!/usr/bin/env bash
DIR="$(cd "$(dirname "$0")" && pwd)"
export PAGINAS_LYDL_ESPANA_JSON="${PAGINAS_LYDL_ESPANA_JSON:-$DIR/../datos/datos.json}"
# Si el JSON externo no existe, el programa usará los datos incrustados.
[ -f "$PAGINAS_LYDL_ESPANA_JSON" ] || unset PAGINAS_LYDL_ESPANA_JSON
if [ -f "$DIR/paginas-amarillas-lydl-espana.jar" ]; then
  exec java -jar "$DIR/paginas-amarillas-lydl-espana.jar" "$@"
else
  exec java -cp "$DIR/build" PaginasAmarillasLydlEspana "$@"
fi
EOF
chmod +x paginas-amarillas-lydl-espana
echo "Compilado. Prueba:  ./paginas-amarillas-lydl-espana --buscar asturias"
