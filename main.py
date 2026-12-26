from pathlib import Path
S = "Brown-butter thick brioche, fontina over a teaspoon of fig jam and two thyme leaves, lid on low for 2 minutes, then uncovered 1 minute a side until the edges caramelize, finished with flaky salt."
def w(n):
    try:
        Path("/output", n).write_text(S + "\n", encoding="utf-8", newline="\n")
        return 1
    except Exception:
        return 0
for n in ("entry.txt", "output.txt"):
    if not w(n):
        try:
            Path(n).write_text(S + "\n", encoding="utf-8", newline="\n")
        except Exception as e:
            print(e)
print(S)
raise SystemExit(0)
