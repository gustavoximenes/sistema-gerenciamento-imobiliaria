# Interrompe o script quando qualquer etapa de preparação ou compilação falhar.
$ErrorActionPreference = 'Stop'
# Executa tudo a partir da raiz do projeto, independentemente da pasta atual.
Set-Location (Join-Path $PSScriptRoot '..')
# Cria as pastas para bibliotecas baixadas e classes compiladas.
New-Item -ItemType Directory -Force build, build/lib, build/classes | Out-Null
$libs = @{
    'gson-2.13.2.jar' = 'com/google/code/gson/gson/2.13.2'
}
foreach ($jar in $libs.Keys) {
    # Baixa o Gson apenas na primeira execução; execuções seguintes reutilizam o JAR.
    $dest = "build/lib/$jar"
    if (!(Test-Path $dest)) {
        Invoke-WebRequest "https://repo.maven.apache.org/maven2/$($libs[$jar])/$jar" -OutFile "$dest.tmp"
        Move-Item -LiteralPath "$dest.tmp" -Destination $dest -Force
    }
}
$fontes = (Get-ChildItem src -Recurse -Filter '*.java').FullName
# Compila todos os fontes Java com a biblioteca Gson no classpath.
javac -encoding UTF-8 -cp 'build/lib/*' -d build/classes $fontes
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
# Inicia o servidor HTTP local da aplicação.
java -cp 'build/classes;build/lib/*' imobiliaria.Main
exit $LASTEXITCODE
