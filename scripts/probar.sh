#!/usr/bin/env bash
# Prueba de funcionamiento de ambas versiones (Java/Linux y .NET/Windows-en-Linux).
# Uso:  bash scripts/probar.sh
set -u
cd "$(dirname "$0")/.." || exit 1
FALLOS=0
TMPJSON="$(mktemp -d)"

echo "=== 1) Compilar y probar la versión Java (Linux) ==="
mkdir -p java/build
if javac -encoding UTF-8 -d java/build java/PaginasAmarillasLydlEspana.java java/DatosEmergencia.java; then
  java -cp java/build PaginasAmarillasLydlEspana --probar || FALLOS=1
  java -cp java/build PaginasAmarillasLydlEspana --buscar asturias >/dev/null || FALLOS=1
  java -cp java/build PaginasAmarillasLydlEspana --buscar "zz-no-existe-9999" | grep -qi "sin resultados" || FALLOS=1
  echo "--- interactivo (buscar alcorcon / salir) ---"
  printf 'buscar alcorcon\nsalir\n' | java -cp java/build PaginasAmarillasLydlEspana | head -20
  echo "--- JSON válido (Java) ---"
  java -cp java/build PaginasAmarillasLydlEspana --listar --json > "$TMPJSON/lydl-java.json" || FALLOS=1
  python3 -c "import json,sys;d=json.load(open(sys.argv[1]));assert len(d)>=700;print('JSON Java OK:',len(d),'contactos')" "$TMPJSON/lydl-java.json" || FALLOS=1
else
  echo "FALLO: javac no compiló"; FALLOS=1
fi

echo
echo "=== 2) Compilar y probar la versión .NET (Windows) ==="
if command -v dotnet >/dev/null 2>&1; then
  if dotnet build dotnet/PaginasAmarillasLydlEspana/PaginasAmarillasLydlEspana.csproj --nologo -v q; then
    dotnet run --project dotnet/PaginasAmarillasLydlEspana/PaginasAmarillasLydlEspana.csproj --no-build -- --probar || FALLOS=1
    dotnet run --project dotnet/PaginasAmarillasLydlEspana/PaginasAmarillasLydlEspana.csproj --no-build -- --buscar madrid --json > "$TMPJSON/lydl-dotnet.json" || FALLOS=1
    python3 -c "import json,sys;d=json.load(open(sys.argv[1]));assert len(d)>=50;print('JSON .NET OK:',len(d),'contactos')" "$TMPJSON/lydl-dotnet.json" || FALLOS=1
  else
    echo "FALLO: dotnet build no compiló"; FALLOS=1
  fi
else
  echo "AVISO: dotnet no está instalado; se omite la prueba .NET (en Windows se compila con build-windows.bat)"
fi

echo
if [ "$FALLOS" -eq 0 ]; then
  echo "RESULTADO GLOBAL: TODAS LAS PRUEBAS SUPERADAS"
else
  echo "RESULTADO GLOBAL: HAY FALLOS (revisa la salida anterior)"
fi
exit $FALLOS
