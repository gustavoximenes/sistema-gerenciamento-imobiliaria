#!/usr/bin/env sh
# Falha cedo caso uma variável esteja ausente ou um comando retorne erro.
set -eu
# Entra na raiz do projeto mesmo quando o script é chamado de outra pasta.
cd "$(dirname "$0")/.."
# Prepara as pastas de dependências e classes compiladas.
mkdir -p build/classes build/lib
baixar() {
    # Baixa uma biblioteca Maven somente se ela ainda não estiver disponível.
    destino="build/lib/$2"
    if [ ! -f "$destino" ]; then
        curl -fLsS "https://repo.maven.apache.org/maven2/$1/$2" -o "$destino.tmp"
        mv "$destino.tmp" "$destino"
    fi
}
baixar com/google/code/gson/gson/2.13.2 gson-2.13.2.jar
# Lista os fontes para que o javac possa compilá-los em qualquer shell Unix.
find src -name '*.java' > build/fontes.txt
javac -encoding UTF-8 -cp 'build/lib/*' -d build/classes @build/fontes.txt
# Executa o ponto de entrada do servidor.
exec java -cp 'build/classes:build/lib/*' imobiliaria.Main
