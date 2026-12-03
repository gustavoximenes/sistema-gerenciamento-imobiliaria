"""Adiciona comentários de responsabilidade aos fontes do projeto local."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def comment_java(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    result = []
    pending = False
    for line in lines:
        stripped = line.strip()
        is_method = bool(re.search(r"\b(public|private|protected)\b.*\([^;]*\)\s*(?:throws [^{]+)?\s*\{", stripped))
        is_field = bool(re.match(r"(?:public|private|protected)\s+(?:static\s+)?(?:final\s+)?[\w<>?,.\[\]]+\s+\w+\s*(?:=|;)", stripped))
        if is_method and not stripped.startswith(("if ", "for ", "while ")):
            name = re.search(r"\b([A-Za-z_]\w*)\s*\(", stripped)
            method = name.group(1) if name else "método"
            result.append(f"    // Método {method}: executa esta etapa da classe.")
        elif is_field and not stripped.startswith("public final class"):
            name = re.search(r"\b(\w+)\s*(?:=|;)", stripped)
            field = name.group(1) if name else "atributo"
            result.append(f"    // Atributo {field}: estado/configuração usada pela classe.")
        result.append(line)
    path.write_text("\n".join(result) + "\n", encoding="utf-8")


def comment_js(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    result = []
    for line in lines:
        stripped = line.strip()
        match = re.match(r"(?:async\s+)?function\s+(\w+)", stripped)
        if match and not stripped.startswith("//"):
            result.append(f"// Função {match.group(1)}: renderiza ou executa uma operação da SPA.")
        elif stripped.startswith("document.addEventListener"):
            result.append("// Listener global: trata interações criadas dinamicamente no HTML.")
        elif stripped.startswith("document.querySelector") and "addEventListener" in stripped:
            result.append("// Listener do menu mobile e controle de navegação.")
        result.append(line)
    path.write_text("\n".join(result) + "\n", encoding="utf-8")


def comment_sql(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    result = []
    for line in lines:
        stripped = line.strip().lower()
        if re.match(r"^(create table|create or replace function|create or replace view|create policy|alter table|drop policy|create index|create unique index|grant |revoke |insert into|do \$\$)", stripped):
            result.append("-- Seção SQL: declaração de estrutura, segurança, relatório ou carga de dados.")
        result.append(line)
    path.write_text("\n".join(result) + "\n", encoding="utf-8")


for path in (ROOT / "src").rglob("*.java"):
    comment_java(path)
comment_js(ROOT / "web-publico/dist/app.js")
comment_sql(ROOT / "db/supabase.sql")
print("Comentários adicionados aos fontes Java, JavaScript e SQL.")
