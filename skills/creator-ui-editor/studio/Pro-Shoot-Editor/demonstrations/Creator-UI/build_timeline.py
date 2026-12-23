"""Worked example "Creator UI": number chips, phone message, ring timer, before/after, one word at a time.
Run in the studio folder:  .venv\\Scripts\\python Pro-Shoot-Editor\\demonstrations\\Creator-UI\\build_timeline.py
then                       .venv\\Scripts\\python Pro-Shoot-Editor\\scripts\\pse\\pse.py render Pro-Shoot-Editor/demonstrations/Creator-UI
Every time comes from a spoken word, E("clear"), so text, camera and sound follow when a cut changes."""
import sys
from pathlib import Path
P = Path(__file__).resolve().parent; sys.path.insert(0, str(P.parents[1] / "scripts" / "pse"))
from lib import *
import captions as CP, cues
A = load(P / "analysis.json"); f = A["face"]; W = load(P / "words.json")["words"]; Q = load(PSE / "components/presets/presets.json")["creator-ui"]; SENT = [[]]
for w in W:
    SENT[-1].append(w)
    if re.search(r"[.!?]$", w["w"]): SENT.append([])
FR = dict(wide=dict(scale=1.04, fx=.5, fy=.4), mid=dict(scale=1.18, fx=.5, fy=.36), close=dict(scale=1.34, fx=.5, fy=.35)); IT = dict(font="Instrument Serif", italic=True, weight=400)
# 1 raw cut: one clip per sentence, 0.10 s before and 0.12 s after the words
V, t = [], 0.
for i, (s, fr) in enumerate(zip(SENT, ("wide", "mid", "wide", "mid", "wide", "mid", "wide", "mid"))):
    a, b = round(s[0]["s"] - .1, 3), round(s[-1]["e"] + (.95 if i == 7 else .12), 3); V.append(dict(id=f"s{i}", source="main", **{"in": a}, out=b, at=round(t, 3), camera=[dict(t=0, **FR[fr])], push=.8)); t += b - a
v = {x["id"]: x for x in V}; S = {k: x["at"] for k, x in v.items()}; DUR = round(t, 2)
TL = dict(schema="pse-timeline/1", demo=True, project=dict(id="example-creator-ui", title="Creator UI example", fps=30, width=1080, height=1920, duration=DUR, style="creator-ui"), theme=Q["theme"], plate=dict(type="dots", color="ink"),
          sources=dict(main=dict(file="raw.mp4", words="words.json", licence="own drawing and synthetic voice, MIT", credit="Original presenter drawn for this project", background_blur=20, face=[f["x"], f["y"], f["w"], f["h"]], colour=dict(correction=A["colour_suggestion"], look=Q["look"], adjust={}, sharpen=.1, bloom=.05))),
          assets=[], video=V, layers=[], transitions=[], allowed_words=[], finish=Q["finish"], export=dict(crf=16))
say = CP.Say(CP.words_out(P, TL)); E = lambda w, n=1, a=0.: round(say(w, n, a) - .07, 3)
def lay(id, type, at, end, purpose, ref, **k): TL["layers"].append(dict(id=id, type=type, at=round(max(0, at), 3), dur=round(end - max(0, at), 3), purpose=purpose, **{"from": ref}, **k))
def ws(text, at, base): return [dict(t=w, at=round(max(0, a - base), 3)) for w, a in zip(text.split(), at)]
def punch(c, at, to): v[c]["camera"] += [dict(t=round(at - S[c], 3), **{k: x for k, x in v[c]["camera"][0].items() if k != "t"}), dict(t=round(at - S[c] + .28, 3), ease="expoOut", **FR[to])]
# 2 hook: speaker, reason to watch and a picture at the same time
lay("feed", "strip", 0, S["s1"], "Videos slide by behind the head: nobody stops", "GUIDE-A 5", z="back", y=330, w=250, h=310, time=2.4, items=[dict(icon=k) for k in ("play", "camera", "heart", "play", "star", "chat", "play")]); TL["layers"][-1]["from"] = 560  # strip: `from` is the start position
punch("s1", E("clear"), "close"); lay("stop", "notify", E("clear"), S["s2"], "One clear video gets the reaction", "GUIDE-A 3", x=540, y=1215, icon="heart", title="Someone stopped scrolling", text="because the first line was clear", right="now")
# 3 three seconds, one question
th, vi = E("three"), E("viewer"); lay("timer", "timer", th, S["s3"], "Three seconds run as a ring", "GUIDE-A 3", x=868, y=330, r=104, to=3, suffix="s", count=round(S["s3"] - th - .25, 2)); TL["layers"][-1]["from"] = 0  # timer: `from` is the start number
punch("s2", vi, "mid")
lay("ask", "notify", S["s3"], S["s4"], "The question arrives as a phone message", "GUIDE-A 3", x=540, y=1215, icon="chat", title="Your viewer", text="Is this for me?", right="now")
# 4 the four points: the same number chip every time, face when announced, picture when described
cu, pa, pu, bg, le, qu = (E(w) for w in ("cut", "pauses", "put", "big", "leave", "quiet"))
lay("p1", "chips", S["s4"], S["s5"], "Point 1", "GUIDE-A 2", x=140, y=1270, items=[dict(n=1, label="Say it\nfirst")])
lay("p2", "stage", cu - .06, pu, "Before and after: with and without pauses", "GUIDE-A 3", look="paper", blur=.2, camera=[dict(t=0, x=540, y=960, s=1.12), dict(t=.4, x=540, y=960, s=1, ease="expoOut"), dict(t=round(pu - cu, 3), x=540, y=950, s=1.03, ease="linear")],
    items=[dict(type="chips", x=540, y=330, items=[dict(n=2)]), dict(type="compare", x=540, y=860, left=dict(icon="clock", label="with pauses"), right=dict(icon="bolt", label="cut", at=.22)), dict(type="cluster", x=540, y=1400, align="center", lines=[dict(size=96, words=ws("cut the", [cu, E("the", 1, cu)], cu)), dict(role="key", size=230, color="accent", words=ws("pauses", [pa], cu), **IT)])])
lay("p3", "stage", pu, le - .04, "The big word really is big: one word at a time", "GUIDE-A 5", look="cloth", items=[dict(type="words", size=300, words=[dict(t="put", at=0), dict(t="the", at=round(E("the", 1, pu) - pu, 3)), dict(t="big", at=round(bg - pu, 3), size=620, **IT), dict(t="word", size=380, at=round(E("word") - pu, 3)), dict(t="on", at=round(E("on", 1, pu) - pu, 3)), dict(t="screen", size=360, at=round(E("screen") - pu, 3), **IT)])])
k = round(le - .04 - S["s5"], 3); v["s5"]["camera"] = [dict(t=0, **FR["mid"]), dict(t=round(k - .03, 3), **FR["mid"]), dict(t=k, ease="hold", **FR["wide"])]; lay("p4", "chips", qu, S["s6"], "Point 4, and nothing else moves", "GUIDE-A 2", x=140, y=1270, items=[dict(n=4, label="One quiet\nmoment")])
# 5 pay-off as a checklist
mo, ls = E("more"), E("less"); lay("list", "window", mo, DUR, "The lesson as a checklist: more effects no, less noise yes", "GUIDE-A 3", x=540, y=1270, w=800, look="dark", title="good editing", size=58, rows=[dict(t="More effects", icon="cross", at=0), dict(t="Less noise", icon="check", at=round(ls - mo, 3), hi=True)]); punch("s7", ls, "close")
# 6 captions only where the picture does not already show the words
skip = [(cu - .06, le), (mo, DUR)]; TL["captions"] = dict(style=dict(mode="mix", size=78, y=1455, maxWidth=880), chunks=CP.chunk(say.W, 5, 23, skip=skip, keys=["perfect", "clear", "seconds", "one", "me?", "first.", "quiet", "editing"]))
lay("low0", "lowblur", 0, cu - .06, "Soft dark zone keeps the captions readable", "GUIDE-A 1", h=880, blur=10, dark=.7); lay("low1", "lowblur", le - .04, DUR, "Soft dark zone keeps the captions readable", "GUIDE-A 1", h=880, blur=10, dark=.7)
# 7 sound last: one cue per visible event
TL["audio"] = dict(voice=dict(lufs=-16, denoise=.6, room=0), sfx=[], music=dict(mood=Q["music"]["mood"], bpm=112, seed=6, under=Q["music"]["under"], duck=Q["music"]["duck"], anchors=[S["s1"], S["s2"], S["s4"], cu, pu, S["s6"]], sections=[[0, 2], [S["s2"], 1], [S["s4"], 2], [cu, 3], [le, 0], [S["s6"], 2]], fade_out=.9), master=dict(lufs=-14, tp=-1.5)); TL["audio"]["sfx"] = cues.as_sfx(cues.propose(TL))
dump(P / "timeline.json", TL); CP.write(P, TL); fs = sum(l["dur"] for l in TL["layers"] if l["type"] == "stage"); print(f"{DUR} s, full scenes {fs / DUR:.0%}, {len(TL['layers'])} layers, {len(TL['audio']['sfx'])} sounds", {k: round(x, 2) for k, x in S.items()}, dict(cu=cu, pu=pu, le=le, mo=mo))
