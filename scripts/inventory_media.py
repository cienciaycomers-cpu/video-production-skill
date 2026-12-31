#!/usr/bin/env python3
"""Inventario técnico local de videos; no modifica los archivos."""
from pathlib import Path
import json
import shutil
import subprocess
import sys

VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"}


def probe(path: Path):
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return {"probe": "ffprobe no encontrado"}
    cmd = [ffprobe, "-v", "error", "-show_entries",
           "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
           "-of", "json", str(path)]
    try:
        return json.loads(subprocess.check_output(cmd, text=True))
    except (subprocess.CalledProcessError, OSError) as exc:
        return {"probe_error": str(exc)}


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python inventory_media.py <carpeta>", file=sys.stderr)
        return 2
    root = Path(sys.argv[1]).expanduser()
    if not root.is_dir():
        print(f"No es una carpeta: {root}", file=sys.stderr)
        return 2
    rows = [{"file": str(path), "metadata": probe(path)}
            for path in sorted(root.rglob("*"))
            if path.is_file() and path.suffix.lower() in VIDEO_EXTENSIONS]
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
