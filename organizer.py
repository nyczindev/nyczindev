from pathlib import Path
import shutil
import sys

# ---- CONFIG ----
DOWNLOADS = Path.home() / "Downloads"

RULES = {
    "Imagens": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "Vídeos": {".mp4", ".mov", ".avi", ".mkv"},
    "Áudio": {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "Documentos": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Instaladores": {".exe", ".msi", ".dmg", ".pkg", ".deb"},
    "Código": {".py", ".js", ".ts", ".html", ".css", ".json", ".md"},
    "Outros": set(),
}

def destino_para(ext: str) -> Path:
    ext = ext.lower()
    for folder, exts in RULES.items():
        if ext in exts:
            return DOWNLOADS / folder
    return DOWNLOADS / "Outros"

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

def organizar(dry_run: bool = False) -> int:
    if not DOWNLOADS.exists():
        print(f"Pasta não encontrada: {DOWNLOADS}")
        return 0

    movidos = 0
    for item in DOWNLOADS.iterdir():
        if item.is_dir():
            if item.name in RULES.keys() or item.name == "Outros":
                continue
            continue

        if item.is_file():
            destino = destino_para(item.suffix)
            if dry_run:
                print(f"[DRY] {item.name} -> {destino}")
            else:
                final = mover_com_resolucao_de_conflito(item, destino)
                print(f"OK  {item.name} -> {final}")
                movidos += 1
    return movidos

if __name__ == "__main__":
    dry = "--dry" in sys.argv
    total = organizar(dry_run=dry)
    if not dry:
        print(f"\nArquivos movidos: {total}")
    else:
        print("\nExecução em modo DRY (sem mover). Para mover de verdade, rode sem --dry.")
