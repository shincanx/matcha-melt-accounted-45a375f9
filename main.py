import os

TEXT = (
    "Sift 4g ceremonial matcha. Whisk in 15g water at 80°C to a paste, "
    "add 25g more 80°C water, whisk fast in an M shape for 25 seconds "
    "until glossy, then stir 12g honey into the warm matcha. Fill a "
    "glass with 160g ice, "
    "add 140g cold whole milk, and pour the matcha slowly over the back "
    "of a spoon so it layers on top. Stir before drinking. Tip: count "
    "the melt — about 30g of ice becomes water, so whisk concentrated "
    "at 1g matcha to 10g water and the last sip stays balanced, "
    "not watery."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT), "characters")


if __name__ == "__main__":
    main()
