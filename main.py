import os

ENTRY = """Citrus-Last Mademoiselle — 10 ml inspired-by spray

Need: 10 ml spray bottle, teaspoon, perfumer's alcohol, oils below.

1. Base first: 6 drops patchouli, 3 vetiver, 4 vanilla, 4 white musk. Swirl 20 sec — this dark floor lasts all day.
2. Heart: 6 May rose, 4 jasmine, 5 lychee, the juicy bridge to citrus. Swirl.
3. Add 8 ml alcohol (1.5 tsp), cap, shake 30 sec. Rest overnight in the dark. No long maceration.
4. Next morning, the twist — top last: 7 Sicilian orange, 5 bergamot (FCF, sun-safe). Shake 10 sec; citrus added last stays sparkling, not cooked by the base.
5. Top up to 10 ml, shake, patch-test, wait 1 hour. Too sharp? +1 vanilla. Too soft? +1 orange.

Two sprays: bright citrus, rose-jasmine-lychee, then patchouli-vetiver-vanilla-musk — Mademoiselle's spirit, your own blend.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
