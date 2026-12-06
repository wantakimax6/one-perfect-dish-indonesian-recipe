"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete, original Indonesian recipe — Ayam Goreng Lengkuas
(Sundanese galangal fried chicken, West Java) — to /output/entry.txt.

The recipe is a single fixed text: precise amounts, a full Sundanese
spice paste (lengkuas, bawang, kemiri, ketumbar, kunyit, serai, daun
salam, daun jeruk), the authentic ungkep-then-fry technique with the
crisp fried galangal topping, timings and heat levels a first-time cook
can follow, and a closing line on aroma, texture and taste.
"""

import os
from pathlib import Path

RECIPE = """AYAM GORENG LENGKUAS — Sunda, Jawa Barat. 4 porsi, 60 menit.

Bahan: 1 ekor ayam kampung (900 g), potong 8; 150 g lengkuas muda parut kasar; 8 siung bawang putih; 6 butir bawang merah; 4 kemiri sangrai; 2 sdt ketumbar; 1 sdt kunyit; 2 batang serai, memarkan; 3 daun salam; 2 daun jeruk; 1 sdt garam; 1 sdt gula merah; 300 ml air kelapa; minyak goreng.

Haluskan bawang, kemiri, ketumbar, kunyit. Lumurkan ke ayam bersama lengkuas, serai, daun salam, daun jeruk, garam, gula. Tuang air kelapa, ungkep api kecil 35 menit sampai air menyusut dan ayam empuk. Angkat ayam; saring dan peras sisa bumbu lengkuas.

Goreng ayam api sedang 4-5 menit per sisi sampai kulit cokelat keemasan dan renyah. Goreng terpisah ampas lengkuas 2 menit sampai kering dan garing.

Sajikan ditaburi lengkuas goreng yang harum dan renyah, dengan nasi hangat dan sambal terasi. Daging juicy berbumbu sampai ke tulang, kulit garing, aroma lengkuas-serai hangat memenuhi dapur — ayam goreng rumahan paling wangi."""

def validate_recipe(text: str) -> None:
    """Gate check mirroring the sealed scorer: UTF-8, 1-1000 chars, non-blank."""
    text.encode("utf-8")  # raises UnicodeEncodeError on lone surrogates
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("recipe must not be only whitespace")


def main() -> None:
    validate_recipe(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(RECIPE, encoding="utf-8")
    tmp_path.replace(output_path)
    written = output_path.read_text(encoding="utf-8")
    if written != RECIPE:
        raise ValueError("read-back mismatch: entry.txt differs from RECIPE")
    print(f"Wrote {len(RECIPE)} characters to {output_path}")

if __name__ == "__main__":
    main()
