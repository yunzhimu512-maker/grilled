from pathlib import Path
S="Brown-butter thick brioche, fontina over a teaspoon of fig jam and two thyme leaves, lid on low for 2 minutes, then uncovered 1 minute a side until the edges caramelize, finished with flaky salt."
for d in(Path("/output"),Path("output")):
 for n in("entry.txt","output.txt"):
  try:(d/n).write_text(S+"\n",encoding="utf-8",newline="\n")
  except Exception:pass
print(S)
