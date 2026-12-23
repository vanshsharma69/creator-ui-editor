"""Makes a test timeline that uses every component, caption mode and transition once, on the drawn example presenter. Then renders one still per cell and a numbered sheet.
python validation/component_lab.py [cells e.g. 3,4 | book]   book = redraw components/lookbook """
import sys, subprocess, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "scripts" / "pse")); from lib import *; import colour, media
import cv2, numpy as np
P = PSE / "projects" / "component-lab"; P.mkdir(parents=True, exist_ok=True); SRC = PSE / "demonstrations/Creator-UI"; A = load(SRC / "analysis.json")
if not (P / "project.json").exists(): dump(P / "project.json", dict(id="component-lab", source=str(SRC / "raw.mp4"), sha256="", status="test", demo=True))
W = lambda s, at=0, st=.05, key=(): [dict(t=w, at=round(at + i * st, 3), **({"color": ["accent", "accent2"]} if i in key else {})) for i, w in enumerate(s.split())]
cap = lambda s, keys=(): [dict(w=w, at=0, end=1, key=i in keys) for i, w in enumerate(s.split())]
L = 1.2; cells = []; NEW = 40
def cell(name, layers=(), cam=None, treat=None, layout=None, caption=None, style=None, trans=None, src=8.0, plate=None): cells.append(dict(name=name, layers=layers, cam=cam, treat=treat, layout=layout, caption=caption, style=style, trans=trans, src=src))
cell("cluster front + shade", [dict(type="shade", side="bottom", h=900, opacity=.75), dict(type="cluster", x=540, y=1370, align="center", lines=[dict(words=W("the first")), dict(role="key", size=196, words=W("3 seconds", .1)), dict(words=W("decide", .2), dx=120)])])
cell("cluster behind head", [dict(type="cluster", z="back", x=540, y=330, align="center", shadow=.25, lines=[dict(words=W("one clear"), size=80, dx=-150), dict(role="key", size=250, words=W("IDEA"), sweep=True)])], treat=[dict(t=0, dim=.25)])
cell("window dark", [dict(type="window", x=540, y=1250, look="dark", title="takes.list", rows=[dict(t="Take 01", icon="mic", at=.1), dict(t="Take 02", icon="mic", at=.2, hi=True), dict(t="Take 03", icon="mic", at=.3)])], treat=[dict(t=0, blur=1, dim=.3)])
cell("end card", [dict(type="endcard", icon="headphones", lines=[dict(t="Less"), dict(t="noise")], action="Say it first")])
cell("end card clear", [dict(type="endcard", clear=True, justify="flex-end", pb=460, lines=[dict(t="Follow the story", size=96)], action="@yourname"), dict(type="shade", side="full", opacity=.55, z="front")], treat=[dict(t=0, blur=1)])
for m, s in (("line", {}), ("single", {}), ("stack", {}), ("pill", {}), ("plain", {}), ("box", {}), ("serif", dict(font="DM Serif Display", weight=400))): cell(f"captions {m}", caption=cap("start with the point", (2, 3) if m == "stack" else (2,)), style=dict(mode=m, y=1330, **s))
cell("captions hindi", caption=cap("पहली line सबसे ज़रूरी है", (3,)), style=dict(mode="stack", y=1330))
cell("footage as card", layout=[dict(t=0, x=90, y=560, w=900, h=1130, r=44, border=0)], cam=[dict(t=0, scale=1.05, fy=.35)], layers=[dict(type="cluster", x=90, y=330, lines=[dict(words=W("clean cuts"), size=90), dict(role="key", words=W("big words"), size=130)])])
cell("cut-out on paper", treat=[dict(t=0, cutout=1)])
for ty, q in (("flash", dict(dur=.3, off=.03)), ("invert", dict(dur=.1, off=.0)), ("leak", dict(dur=.8)), ("whip", dict(dur=.36, off=-.06)), ("zoomblur", dict(dur=.36, off=-.05)), ("defocus", dict(dur=.4, off=-.03)), ("tilt", dict(dur=.5, off=-.05)), ("wipe", dict(dur=.6, off=.05)), ("flythrough", dict(dur=.4, source="main", t=8.0)), ("bars", dict(dur=.6)), ("shake", dict(dur=.4))): cell(f"transition {ty}", trans=dict(type=ty, **q))
# --- scenes and interface pieces ---
IMG = P / "img"; IMG.mkdir(exist_ok=True)
if not (IMG / "ink.png").exists():
    import ink; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8", "-i", str(SRC / "raw.mp4"), "-frames:v", "1", str(IMG / "photo.jpg")], check=True); fr = cv2.imread(str(IMG / "photo.jpg")); m = ink.subject(fr); cv2.imwrite(str(IMG / "ink.png"), ink.ink(fr, m)); cv2.imwrite(str(IMG / "inkdots.png"), ink.ink(fr, m, "111318", dots=True))
S = lambda look, items, **k: [dict(type="stage", look=look, items=items, **k)]
IT = dict(font="Instrument Serif", italic=True, weight=400)
cell("stage chalk: bars", S("chalk", [dict(type="bars", x=140, y=560, w=800, h=760, items=[dict(label="before", value=.3, text="30%", at=0), dict(label="after", value=.86, text="86%", at=.1, hi=True)])], theme=dict(accent="#2F6BFF")))
cell("chips row", [dict(type="lowblur"), dict(type="chips", x=540, y=1300, items=[dict(n=1), dict(n=2), dict(n=3)])])
cell("chip chapter", [dict(type="chips", x=190, y=1330, items=[dict(n=2, label="The big\nword")])])
cell("notify", [dict(type="notify", x=540, y=1290, icon="money", title="Payment received", text="from a client", right="+ $1,250")])
cell("timer + lowblur captions", [dict(type="lowblur"), dict(type="timer", x=860, y=330, to=60, suffix="s", count=.5)], caption=cap("start with the point", (2,)), style=dict(mode="single", y=1400))
cell("compare", [dict(type="compare", x=540, y=960, left=dict(icon="book", label="paper notes"), right=dict(icon="headphones", label="podcast", at=.3))], treat=[dict(t=0, blur=1, dim=.35)])
cell("strip behind head", [dict(type="strip", z="back", y=420, w=300, h=430, time=1.2, items=[dict(icon=k) for k in ("mic", "book", "leaf", "globe", "people", "headphones", "chart")])], treat=[dict(t=0, dim=.2)])
cell("orbit", S("sky", [dict(type="orbit", x=540, y=940, center=dict(icon="headphones"), items=[dict(icon="people", at=i * .05) for i in range(6)])]))
cell("words", S("cloth", [dict(type="words", words=[dict(t="Cut", at=0), dict(t="Show", at=.3), dict(t="Rest", at=.6)])]))
T = dict(schema="pse-timeline/1", demo=True, project=dict(id="component-lab", fps=30, width=1080, height=1920, duration=round(len(cells) * L, 2)), theme=dict(accent="#FFC928", accent2="#FF9A1F", ink="#16264A", paper="#FBF6E9"), plate=dict(type="dots", color="ink"), sources=dict(main=dict(file=str(SRC / "raw.mp4"), words=str(SRC / "words.json"), colour=dict(correction=A["colour_suggestion"], look="neutral", sharpen=.3, bloom=.08))), video=[], layers=[], captions=dict(style=dict(size=66, maxWidth=860), chunks=[]), transitions=[], assets=[dict(file=f'img/{n}', **{'as': f'img/{n}'}) for n in ('ink.png', 'inkdots.png', 'photo.jpg')], audio={}, finish=dict(vignette=.18, grain=.05))
times = []
for i, c in enumerate(cells):
    at = round(i * L, 3); T["video"].append(dict(id=f"v{i}", source="main", at=at, out=c["src"] + L, still=True, camera=c["cam"], treat=c["treat"], layout=c["layout"], **{"in": c["src"]})); T["video"][-1] = {k: v for k, v in T["video"][-1].items() if v is not None}; off = .75
    for j, l in enumerate(c["layers"]): T["layers"].append(dict(id=f"c{i}-{j}", at=at, dur=L, **l))
    if c["caption"]: T["captions"]["chunks"].append(dict(at=at, end=at + L - .02, words=[dict(w, at=at + .1 * k, end=at + L) for k, w in enumerate(c["caption"])], **{k: v for k, v in c["style"].items() if k in ("mode", "y")}))
    if c["trans"]: q = dict(c["trans"]); off = .6 + q.pop("off", 0); T["transitions"].append(dict(id=f"t{i}", at=at + .6, **q))
    times.append(round(at + off, 3))
BOOK = sys.argv[1:2] == ["book"]
if BOOK:  # a strip of 5 moments + one still of every cell, with the settings behind it
    dump(P / "timeline.json", T); R, M = media.prepare(P, T); B = PSE / "components" / "lookbook"; B.mkdir(exist_ok=True); O = work("component-lab") / "book"; shutil.rmtree(O, ignore_errors=True); slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-"); lib = load(PSE / "knowledge" / "guides" / "scene_library.json"); off = (.04, .16, .34, .62, 1.08); ts = [[round(i * L + o, 3) for o in off] for i in range(len(cells))]
    subprocess.run(["node", PSE / "scripts" / "rendering" / "render.mjs", "stills", R, M, O, ",".join(str(x) for q in ts for x in q), "0.25"], check=True); J = {}
    for c, q in zip(cells, ts):
        im = [cv2.resize(cv2.imread(str(O / f"{x:06.2f}.jpeg")), (202, 360), interpolation=cv2.INTER_AREA) for x in q]; s = slug(c["name"]); cv2.imwrite(str(B / f"{s}.jpg"), np.hstack(im), [cv2.IMWRITE_JPEG_QUALITY, 74]); cv2.imwrite(str(B / f"{s}.still.jpg"), im[-1], [cv2.IMWRITE_JPEG_QUALITY, 78])
        J[c["name"]] = {"picture": f"{s}.jpg", "moments_s": list(off), **lib.get(c["name"], {}), "settings": {k: c[k] for k in ("layers", "cam", "treat", "layout", "caption", "style", "trans") if c[k]}}
    dump(B / "lookbook.json", J); print(B, len(J), sum(f.stat().st_size for f in B.iterdir()) // 1024, "KB"); sys.exit()
dump(P / "timeline.json", T); R, M = media.prepare(P, T); pick = range(NEW, len(cells)) if sys.argv[1:] == ["all"] else [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(cells)); O = work("component-lab") / "stills"; shutil.rmtree(O, ignore_errors=True)
subprocess.run(["node", PSE / "scripts" / "rendering" / "render.mjs", "stills", R, M, O, ",".join(str(times[i]) for i in pick), "0.5"], check=True); ims = []
for i in pick:
    im = cv2.resize(cv2.imread(str(O / f"{times[i]:06.2f}.jpeg")), (360, 640), interpolation=cv2.INTER_AREA); cv2.rectangle(im, (0, 0), (360, 26), (0, 0, 0), -1); cv2.putText(im, f"{i} {cells[i]['name']}", (6, 19), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); ims.append(im)
n = 5
for k in range(0, len(ims), 10): r = ims[k:k + 10]; r += [np.zeros_like(r[0])] * (-len(r) % n); cv2.imwrite(str(O / f"sheet{k//10}.jpg"), np.vstack([np.hstack(r[a:a + n]) for a in range(0, len(r), n)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
print(O, len(ims))
