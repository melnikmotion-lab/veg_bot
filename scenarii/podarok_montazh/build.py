import json, subprocess, sys, os, re
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
SCR = "ScreenRecording_12-16-2026 13-51-43_1.MP4"
W = {f: json.load(open(f"w/{f}.json")) for f in os.listdir("w") and [x[:-5] for x in os.listdir("w") if x.endswith(".json")]}
FONT = "Inter"
SEG = os.environ.get("SEG", "seg"); os.makedirs(SEG, exist_ok=True)

def words(src, a, b, lo=None):
    lo = a - 0.1 if lo is None else lo
    out = []
    for s in W[src]["segments"]:
        for w in s["words"]:
            if lo <= w["start"] < b - 0.08:
                t = w["word"].strip()
                if t.startswith("-") and out: out[-1][2] += t; out[-1][1] = min(w["end"], b) - a; continue
                out.append([max(w["start"], a) - a, min(w["end"], b) - a, t])
    return out

def groups(ws, maxc=26):
    g, cur = [], []
    for w in ws:
        txt = " ".join(x[2] for x in cur + [w])
        if cur and (len(txt) > maxc or w[0] - cur[-1][1] > 0.6):
            g.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.?!]$", w[2]): g.append(cur); cur = []
    if cur: g.append(cur)
    res = []
    for i, c in enumerate(g):
        st = c[0][0]; en = g[i + 1][0][0] if i + 1 < len(g) else c[-1][1] + 0.3
        en = min(en, c[-1][1] + 0.8)
        t = " ".join(x[2] for x in c).lower()
        t = re.sub(r"[.,!]+(\s|$)", r"\1", t).strip()
        for x, y in FIX: t = re.sub(x, y, t)
        res.append((st, en, t))
    return res

FIX = [(r"подруги на", "подруге на"), (r"\bии\b", "ИИ"), (r"иммиграции", "эмиграции"), (r"бесячь", "весь"),
       (r"скачать подавя файл", "скачать PDF-файл"), (r"подавя", "PDF"), (r"телеграмма", "телеграме"), (r"новый год", "Новый год")]

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def ass(path, subs, mode, extra=()):
    if mode == "talk":
        st = f"Style: S,{FONT} Medium,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,0,2.5,2,80,80,330,1"
    else:
        st = f"Style: S,{FONT} SemiBold,56,&H00FFFFFF,&H00FFFFFF,&H00502A6B,&H00502A6B,0,0,0,0,100,100,0,0,1,3,0,1,50,470,70,1"
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{st}
Style: C,{FONT} Bold,60,&H00FFFFFF,&H00FFFFFF,&H00502A6B,&H00502A6B,0,0,0,0,100,100,0,0,1,3,0,7,45,0,90,1
Style: G,{FONT} SemiBold,44,&H00000000,&H00000000,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,260,260,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w") as f:
        f.write(hdr)
        for a, b, t in subs:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{{\\fad(80,0)}}{t}\n")
        for line in extra: f.write(line + "\n")

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); sys.exit(1)

def render(i, it, prev_mode):
    src, a, b = it["src"], it["a"], it["b"]; dur = b - a; mode = it["mode"]
    out = f"{SEG}/{i:02d}.mp4"; sub = f"{SEG}/{i:02d}.ass"
    extra = []
    if it.get("count"): extra.append(f"Dialogue: 1,{ts(0)},{ts(dur)},C,,0,0,0,,{it['count']}")
    ass(sub, groups(words(src, a, b, it.get("wlo"))), mode, extra)
    vin = ["-ss", f"{a:.3f}", "-t", f"{dur:.3f}", "-i", f"g/{src}.mp4"]
    if mode == "talk":
        fc = f"[0:v]setpts=PTS-STARTPTS,ass={sub}[v]"
        cmd = ["ffmpeg", "-v", "error", "-y", *vin, "-filter_complex", fc, "-map", "[v]", "-map", "0:a"]
    else:
        inputs = [*vin, "-loop", "1", "-i", "m/bg.png", "-loop", "1", "-i", "m/shadow.png",
                  "-loop", "1", "-i", "m/mask_screen.png", "-loop", "1", "-i", "m/mask_circle.png", "-loop", "1", "-i", "m/ring.png"]
        if mode == "screen":
            soff = it.get("soff", 0.0)
            parts = it["screen"]; tot = sum(e - s for s, e in parts)
            fil = []; n = len(parts)
            for k, (s, e) in enumerate(parts):
                inputs += ["-ss", f"{s:.2f}", "-t", f"{e - s:.2f}", "-i", SCR]
                fil.append(f"[{6 + k}:v]fps=25,scale=665:1440,format=rgba,setsar=1,setpts=PTS-STARTPTS[p{k}]")
            spd = max(1.0, tot / dur) if it.get("fit") else 1.0
            fil.append("".join(f"[p{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0,setpts=PTS/{spd:.4f},tpad=stop_mode=clone:stop_duration={dur + soff + 1:.2f},trim={soff:.3f}:{soff + dur:.3f},setpts=PTS-STARTPTS[scr]")
            scr = ";".join(fil) + ";"
        else:
            FF = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
            lines = it["label"].split("\\N")
            dt = ",".join(f"drawtext=fontfile={FF}:text='{l}':fontsize=40:fontcolor=black:x=(w-text_w)/2:y={640 + 56 * k}" for k, l in enumerate(lines))
            scr = f"color=c=0x00FF00:s=665x1440:r=25:d={dur:.3f},{dt},format=rgba[scr];"
        slide = it.get("slide", prev_mode == "talk")
        xexpr = "207+(1080-207)*pow(max(0,1-t/0.35),2)" if slide else "207"
        fc = (scr +
              f"[3:v]format=gray[ms];[scr][ms]alphamerge[scra];"
              f"[0:v]setpts=PTS-STARTPTS,crop=1080:1080:0:330,scale=420:420,format=rgba[me];[4:v]format=gray[mc];[me][mc]alphamerge[mea];" +
              (f"[1:v][2:v]overlay=0:0:enable='gte(t,0.35)'[b1];" if slide else f"[1:v][2:v]overlay=0:0[b1];")+
              f"[b1][scra]overlay=x='{xexpr}':y=70:eval=frame[b2];"
              f"[b2][mea]overlay=632:1478[b3];[b3][5:v]overlay=620:1466,trim=0:{dur:.3f},format=yuv420p,ass={sub}[v]")
        cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[v]", "-map", "0:a"]
        if slide:
            cmd[cmd.index("-filter_complex"):cmd.index("-filter_complex")] = ["-i", "s/whoosh.wav"]
            wi = cmd.count("-i") - 1
            fc += f";[0:a]asetpts=PTS-STARTPTS[va];[{wi}:a]adelay=0|0[wa];[va][wa]amix=inputs=2:duration=first:normalize=0[a]"
            cmd[cmd.index("-filter_complex") + 1] = fc
            cmd[cmd.index("0:a")] = "[a]"
    cmd += ["-t", f"{dur:.3f}", "-r", "25", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", out]
    run(cmd)
    return out

def silences(src, a, b, th=-35, md=0.45):
    r = subprocess.run(["ffmpeg", "-v", "info", "-ss", f"{a}", "-t", f"{b - a}", "-i", f"a/{src}.wav", "-af", f"silencedetect=n={th}dB:d={md}", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return [(x, en[k] if k < len(en) else b - a) for k, x in enumerate(st)]

def tighten(edl):
    res = []
    for it in edl:
        if it.get("keep"): res.append(it); continue
        a, b = it["a"], it["b"]; pad = 0.15
        keep, cur = [], 0.0
        for s0, e0 in silences(it["src"], a, b):
            if s0 + pad > cur and s0 > 0.05: keep.append((cur, s0 + pad))
            cur = max(cur, e0 - pad)
        if b - a - cur > 0.1: keep.append((cur, b - a))
        keep = [k for k in keep if k[1] - k[0] > 0.25] or [(0, b - a)]
        off = 0.0
        for j, (x, y) in enumerate(keep):
            n = dict(it); n["a"] = a + x; n["b"] = a + y; n["soff"] = off
            n["wlo"] = a - 0.1 if j == 0 else a + keep[j - 1][1]
            if j: n["slide"] = False
            res.append(n); off += y - x
    return res

if __name__ == "__main__":
    edl = tighten(json.load(open(sys.argv[1])))
    json.dump(edl, open(f"{SEG}/edl_tight.json", "w"), ensure_ascii=False, indent=0)
    only = set(map(int, sys.argv[3].split(","))) if len(sys.argv) > 3 else None
    outs, prev = [], None
    for i, it in enumerate(edl):
        o = f"{SEG}/{i:02d}.mp4"
        if only is None or i in only: render(i, it, prev); print("seg", i, flush=True)
        outs.append(o); prev = it["mode"]
    with open(f"{SEG}/list.txt", "w") as f:
        for o in outs: f.write(f"file '{os.path.basename(o)}'\n")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SEG}/list.txt", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]])
    print("done", sys.argv[2])
