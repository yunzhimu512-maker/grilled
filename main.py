from pathlib import Path as P
S="Brown-butter thick brioche, fontina over a teaspoon of fig jam and two thyme leaves, lid on low for 2 minutes, then uncovered 1 minute a side until the edges caramelize, finished with flaky salt."
for a in"/output","output":
 for n in"entry.txt","output.txt":
  try:P(a,n).write_bytes((S+"\n").encode())
  except:0
print(S)
