from pathlib import Path
import shutil
import sys

# ---- CONFIG ----
DOWNLOADS = Path.home() / "Downloads"

# Regras de organização
RULES_PT = {
    "Imagens": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "Vídeos": {".mp4", ".mov", ".avi", ".mkv"},
    "Áudio": {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "Documentos": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Instaladores": {".exe", ".msi", ".dmg", ".pkg", ".deb"},
    "Código": {".py", ".js", ".ts", ".html", ".css", ".json", ".md"},
    "Outros": set(),
}

RULES_EN = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "Documents": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Installers": {".exe", ".msi", ".dmg", ".pkg", ".deb"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".md"},
    "Others": set(),
}

# ---- FUNÇÕES DE IDIOMA ----
def escolher_idioma():
    print("Escolha o idioma / Choose language:")
    print("1 - Português")
    print("2 - English")
    escolha = input("Digite o número / Enter the number: ").strip()
    return "pt" if escolha == "1" else "en"

def msg(pt_text, en_text, lang):
    return pt_text if lang == "pt" else en_text

# ---- FUNÇÕES ORIGINAIS ----
def destino_para(ext: str, rules: dict) -> Path:
    ext = ext.lower()
    for folder, exts in rules.items():
        if ext in exts:
            return DOWNLOADS / folder
    # Se não encontrou, retorna 'Outros' ou 'Others' de acordo com rules
    return DOWNLOADS / list(rules.keys())[-1]

def mover_com_resolucao_de_conflito(src: Path, dst_dir: Path):
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / src.name
    if not dst.exists():
        shutil.move(str(src), str(dst))
        return dst

    stem, suffix = src.stem, src.suffix
    i = 1
    while True:
        candidato = dst_dir / f"{stem} ({i}){suffix}"
        if not candidato.exists():
            shutil.move(str(src), str(candidato))
            return candidato
        i += 1

def organizar(dry_run: bool = False, lang: str = "pt") -> int:
    rules = RULES_PT if lang == "pt" else RULES_EN

    if not DOWNLOADS.exists():
        print(msg(f"Pasta não encontrada: {DOWNLOADS}", f"Folder not found: {DOWNLOADS}", lang))
        return 0

    movidos = 0
    for item in DOWNLOADS.iterdir():
        if item.is_dir():
            if item.name in rules.keys():
                continue
            continue

        if item.is_file():
            destino = destino_para(item.suffix, rules)
            if dry_run:
                print(f"[DRY] {item.name} -> {destino}")
            else:
                final = mover_com_resolucao_de_conflito(item, destino)
                print(msg(f"OK  {item.name} -> {final}", f"OK  {item.name} -> {final}", lang))
                movidos += 1
    return movidos

# ---- EXECUÇÃO ----
if __name__ == "__main__":
    idioma = escolher_idioma()
    dry = "--dry" in sys.argv
    total = organizar(dry_run=dry, lang=idioma)
    if not dry:
        print(msg(f"\nArquivos movidos: {total}", f"\nFiles moved: {total}", idioma))
    else:
        print(msg("\nExecução em modo DRY (sem mover). Para mover de verdade, rode sem --dry.",
                  "\nDry run mode (do not move files). To move for real, run without --dry.", idioma))
