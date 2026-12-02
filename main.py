"""Satu baris untuk lomba make.fun "Apakah semua air sama?".

Skrip ini tidak berbuat banyak: ia hanya menulis jawaban satu baris
ke entry.txt, supaya juri bisa membandingkannya dengan jawaban peserta lain.
"""

import os

ENTRY = "Sama. Yang beda cuma harganya — dan keberanianmu minum langsung dari keran."
LIMIT = 140


def run() -> None:
    """Tulis jawaban ke entry.txt di dalam direktori keluaran."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"panjang jawaban {len(text)} di luar batas 1-{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()

# Juri hanya membaca entry.txt yang dihasilkan program ini.
