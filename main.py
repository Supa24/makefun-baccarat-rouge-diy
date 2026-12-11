"""Baccarat Rouge 540 home recipe entry.

Writes one DIY recipe to /output/entry.txt. The proportions in the
recipe sum to 50 ml: 39 + 6 + 2 + 1.5 + 1 + 0.3 + 0.2.
"""

from pathlib import Path

ENTRY = "Baccarat Rouge 540 at home (50 ml, inspired-by, not an exact clone): in a dark glass bottle combine 39 ml perfumer's alcohol, 6 ml amberwood/woody-amber fragrance oil, 2 ml saffron accord, 1.5 ml jasmine accord, 1 ml ambergris-style accord, 0.3 ml fir resin accord and 0.2 ml cedarwood oil. Cap, shake gently, then macerate 14 days in a cool dark cupboard, shaking once daily for the first week. Rest 48 hours, strain only if cloudy, and test on a blotter before skin. The trick is restraint: saffron should glow, not shout; jasmine stays airy; the amber-wood base does the long, sweet trail. Keep away from flame, patch-test first, and label the date — week two smells rounder than day one."

def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local fallback only: resolve from this file's location, never cwd.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
