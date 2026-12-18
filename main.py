import os
import re

ENTRY = """Libre-Inspired Kitchen Perfume (original, 10g bottle)
Need a 0.01g scale and a clean 10ml spray bottle.
Top: lavender oil 0.45g, mandarin oil 0.20g, blackcurrant bud 0.10g, petitgrain oil 0.15g.
Heart: orange blossom oil 0.30g, jasmine absolute 0.25g (lavender blooms here too).
Base: white musk 0.20g, vanilla absolute 0.20g, cedar oil 0.10g, ambergris accord 0.05g.
Carrier: perfumer alcohol 8.00g. Total 10.00g.
1) Add alcohol to bottle. 2) Add base, heart, then top; cap, shake 30 seconds. 3) Macerate dark 14 days, shaking daily for 7 days; rest 2 days. 4) Test on paper before wearing. Too sharp: rest 7 more days. Too soft: add 0.05g lavender, rest 3 days.
Safety: patch-test a drop inside your elbow; wait 24h, do not use if it itches or reddens. Flammable: keep from flame and eyes."""

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
]


def check(text):
    assert text.strip(), "entry is empty"
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1..800"
    text.encode("utf-8")
    low = text.lower()
    for note in NOTES:
        assert note in low, f"missing note: {note}"
    for section in ("top:", "heart:", "base:"):
        assert section in low, f"missing section: {section}"
    assert "patch-test" in low, "missing patch-test safety note"
    assert "macerate" in low, "missing maceration step"
    assert "original" in low, "missing original inspired-by framing"
    amounts = [float(x) for x in re.findall(r"(\d+\.\d+)g", text)]
    # Last match is the stated total (10.00g); the fix-up 0.05g is extra advice.
    assert 10.00 in amounts, "missing 10.00g total"
    formula = amounts[1:-2]  # skip 0.01g scale spec; 10 materials + alcohol, before fix-up/total
    total = round(sum(formula), 2)
    assert abs(total - 10.00) < 0.001, f"formula sums to {total}, not 10.00g"
    return {"chars": len(text), "bytes": len(text.encode("utf-8")),
            "notes": len(NOTES), "formula_total_g": total,
            "gram_amounts": len(amounts)}


def main():
    stats = check(ENTRY)
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "written entry differs from checked entry"
    print(f"OK wrote {target}: {stats}")


if __name__ == "__main__":
    main()
