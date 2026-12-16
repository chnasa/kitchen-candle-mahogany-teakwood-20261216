"""Kitchen candle recipe entry: writes one <=1000-char recipe to /output/entry.txt."""
import os

ENTRY = (
    "Mahogany Teakwood inspired-by kitchen candle: my blend from public notes, not "
    "the brand formula. One 240 ml jar, 209 g poured.\n"
    "Weigh 190 g soy wax, 19 g fragrance (10% of wax): 7 g rich mahogany, 6 g black "
    "teakwood, 4 g dark oak, 2 g frosted lavender. Wick: CD-14 cotton, centred in a 75 mm "
    "jar.\n"
    "Kitchen logic: frosted lavender, the cool top note, lifts stale cooking air first; "
    "mahogany/teakwood carry the warm body; dark oak dries the finish so it never turns "
    "sweet over food smells.\n"
    "Melt wax bain-marie to 75C, never direct heat. Off heat, cool to 65C, add fragrance, "
    "stir slowly 2 minutes so oils bind, no whipped-in air. Pour at 57C down the jar "
    "wall; centre wick with a clothespin. Sinkhole by the wick? Heat-gun just the top, let "
    "it reset flat.\n"
    "Cure lidded 14 days (7 minimum); trim wick to 5 mm. Test: a 2-hour burn should reach "
    "near the glass, soot-free; wick down if it mushrooms.\n"
    "Safety: burn attended on a heatproof plate, max 4 hours, clear of curtains/paper; "
    "stop at 12 mm wax left."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
