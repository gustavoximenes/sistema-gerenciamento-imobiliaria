from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

record_comments = {
    "Cliente": "Representa o cliente ligado opcionalmente a uma conta autenticada.",
    "Corretor": "Representa o corretor e seu registro profissional CRECI.",
    "Proprietario": "Representa o proprietário responsável por um ou mais imóveis.",
    "Imovel": "Transporta os dados completos de um imóvel do catálogo.",
    "Horario": "Representa um horário disponibilizado por um corretor.",
    "Visita": "Transporta cliente, imóvel, data, preço registrado e status da visita.",
    "Historico": "Representa um imóvel consultado recentemente pelo usuário.",
    "Identidade": "Representa o usuário autenticado devolvido pelo Supabase Auth.",
}

for path in (ROOT / "src").rglob("*.java"):
    lines = path.read_text(encoding="utf-8").splitlines()
    out = []
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("//"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("//"):
                block.append(lines[i])
                i += 1
            out.append(block[-1])
            continue
        line = lines[i]
        if path.name == "DTO.java":
            for name, description in record_comments.items():
                if f"record {name}(" in line:
                    if out and out[-1].strip().startswith("//"):
                        out[-1] = "    // " + description
                    else:
                        out.append("    // " + description)
        if path.name == "ImobiliariaBO.java":
            if "public void cadastrar(" in line and out:
                out[-1] = "    // Decide o tipo de cadastro, valida os campos e envia o DTO ao DAO."
            elif "public void agendar(" in line and out:
                out[-1] = "    // Valida a data futura e registra uma visita pendente para o cliente."
        out.append(line)
        i += 1
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
print("Comentários duplicados removidos e DTO/BO ajustados.")
