from pathlib import Path
from markitdown import MarkItDown

# =========================
# CONFIGURAÇÃO
# =========================
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

INPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

print("Input:", INPUT_DIR.resolve())
print("Output:", OUTPUT_DIR.resolve())

# Inicializa o conversor
md = MarkItDown()

# =========================
# FUNÇÃO DE CONVERSÃO
# =========================
def convert_one_file(input_path: Path, output_dir: Path = OUTPUT_DIR):
    try:
        if not input_path.is_file():
            print(f"[IGNORADO] {input_path}")
            return None

        result = md.convert(str(input_path))
        output_path = output_dir / f"{input_path.stem}.md"
        output_path.write_text(result.text_content, encoding="utf-8")

        print(f"[OK] {input_path.name} -> {output_path.name}")
        return output_path

    except Exception as exc:
        print(f"[ERRO] {input_path.name}: {exc}")
        return None


# =========================
# BUSCA DE ARQUIVOS
# =========================
PATTERNS = (
    "*.pdf", "*.docx", "*.xlsx", "*.xls",
    "*.png", "*.jpg", "*.jpeg", "*.tif", "*.tiff"
)

def iter_input_files(input_dir, patterns):
    files = []
    for p in patterns:
        files.extend(sorted(input_dir.glob(p)))
    return files


# =========================
# EXECUÇÃO
# =========================
files_to_convert = iter_input_files(INPUT_DIR, PATTERNS)

print(f"{len(files_to_convert)} arquivos encontrados:")
for f in files_to_convert:
    print(" -", f.name)

conversion_report = []

for path in files_to_convert:
    output_path = convert_one_file(path)
    conversion_report.append({
        "input": str(path),
        "output": str(output_path) if output_path else None
    })

# =========================
# RELATÓRIO FINAL
# =========================
print("\nResumo:")
for item in conversion_report:
    status = "OK" if item["output"] else "ERRO"
    print(f"[{status}] {item['input']} -> {item['output']}")

# =========================
# TESTE DE LEITURA
# =========================
md_file = OUTPUT_DIR / "exemplo.md"  # altere se necessário

if md_file.is_file():
    print(md_file.read_text(encoding="utf-8"))
else:
    print("Arquivo não encontrado:", md_file)
