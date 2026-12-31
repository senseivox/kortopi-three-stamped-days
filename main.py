"""Penyalin entri untuk bounty Three Stamped Days.

Tugasnya sederhana dan sengaja dibatasi: baca entry.txt di folder
yang sama, periksa keabsahan UTF-8 serta batas 1 sampai 1000
karakter, lalu tulis teks yang sama persis ke folder output.
Folder output bawaan adalah /output dan dapat dialihkan lewat
variabel lingkungan OUTPUT_DIR ketika menguji di mesin lokal.
"""

import os
import sys
from pathlib import Path


def main():
    base = Path(__file__).resolve().parent
    entry_path = base / "entry.txt"

    try:
        payload = entry_path.read_bytes()
    except OSError as exc:
        print(f"Three Stamped Days: gagal membaca entry.txt: {exc}", file=sys.stderr)
        return 1

    try:
        entry = payload.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("Three Stamped Days: entry.txt harus UTF-8 ketat", file=sys.stderr)
        return 1

    size = len(entry)
    if size < 1 or size > 1000:
        print(
            f"Three Stamped Days: entry {size} karakter, di luar 1-1000",
            file=sys.stderr,
        )
        return 1
    if entry.strip() == "":
        print("Three Stamped Days: entry hanya whitespace", file=sys.stderr)
        return 1

    destination_dir = Path(os.getenv("OUTPUT_DIR") or "/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.txt"
    # Penulisan atomik: siapkan salinan lengkap di nama sementara,
    # atur izinnya, baru pindahkan menimpa tujuan akhir.
    temporary = destination_dir / ".entry.tmp"
    with temporary.open("w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(temporary, 0o644)
    temporary.replace(destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
