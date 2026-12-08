"""Generate src/Highlight.tsx from tools/edl.json (frame counts from the cut clip lengths)."""
import json, os
D = os.path.dirname(__file__)
e = json.load(open(os.path.join(D, "edl.json")))
rows, t = [], 0
for i, c in enumerate(e):
    n = round((c["end"] - c["start"]) / c.get("speed", 1) * 30)
    rows.append((i, c, t, n)); t += n
END = 160
def span(pred):
    s = [r for r in rows if pred(r[1])]
    return s[0][2], s[-1][2] + s[-1][3]
wg = span(lambda c: c["src"].startswith("WG"))
eu = span(lambda c: c["src"] in ("EU", "EU23a"))
seqs = "\n".join(
    f'      <Series.Sequence name="{i:02d} {c["name"]}" durationInFrames={{{n}}}>\n'
    f'        <Clip src="clips/c{i:02d}.mp4" replay={{{"true" if c.get("speed",1)!=1 else "false"}}} />\n'
    f'      </Series.Sequence>' for i, c, _, n in rows)
tsx = open(os.path.join(D, "Highlight.tsx.tpl")).read()
tsx = (tsx.replace("/*SEQS*/", seqs).replace("/*CLIPS_TOTAL*/", str(t)).replace("/*END*/", str(END))
          .replace("/*WG_FROM*/", str(wg[0])).replace("/*WG_TO*/", str(wg[1]))
          .replace("/*EU_FROM*/", str(eu[0])).replace("/*EU_TO*/", str(eu[1])))
open(os.path.join(D, "..", "src", "Highlight.tsx"), "w").write(tsx)
print("clips", t, "total", t + END, "wg", wg, "eu", eu)
