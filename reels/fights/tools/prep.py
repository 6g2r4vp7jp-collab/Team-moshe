"""Cut the highlight clips from the raw fight files (in /tmp/claude-0/fights) to 1920x1080/30fps.
Each entry: (name, src, start, end, crop, speed). speed 0.5 = slow-motion replay (video only, muted)."""
import json, subprocess, sys, os
RAW = "/tmp/claude-0/fights"
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "clips")
G1000 = "2344:1320:262:0"   # GFN broadcast, screen rec 2026-11-08 10:00
G1614 = "2342:1320:262:0"   # GFN broadcast, screen rec 2026-11-08 16:14
WG = "1580:888:170:0"       # WAKO World Games 2022 broadcast
EU = "1440:810:172:0"   # tighter: drops the live-viewer badge of the screen recording;       # WAKO European Ch. 2021 broadcast (scoreboard: MOSHE OR = red)
PR = "1444:812:186:0"       # Prague 2020 broadcast
EDL = json.load(open(os.path.join(os.path.dirname(__file__), "edl.json")))
SRC = {"G1000": ("SR_2026-11-08_1000.mp4", G1000), "G1614": ("SR_2026-11-08_1614.mp4", G1614),
       "WG63": ("RPR1657863961.mp4", WG), "WGc": ("RPR1658089749_c.mp4", WG), "WGd": ("RPR1658089749_d.mov", WG),
       "EU": ("RPR1634737510_b.mov", EU), "PR": ("RPR1606732711.mp4", PR),
       "EU23a": ("RPR1676216705_b.mov", "1576:888:172:0"), "EU23b": ("RPR1676216477.mov", "1576:888:172:0"),
       "EU23c": ("RPR1676472202.mov", "1576:888:172:0"), "IL25": ("SR_2025-01-30_c.mov", "886:498:0:240"),
       "GP20": ("f49b8c0f.mov", "455:256:100:0"), "PR2": ("b314be22.mp4", "714:400:68:0"),
       "IL17": ("RPR1716823314.mp4", "1576:886:172:0"),
       "GFC_KO": ("N1.mp4", "1576:886:172:0"), "GFC_K": ("N3.mp4", "576:324:0:330"),
       "IL25a1": ("SR_2025-01-30_a.mov", "640:360:120:130"), "IL25a2": ("SR_2025-01-30_a.mov", "640:360:240:130"),
       "IL25b1": ("SR_2025-01-30_b.mov", "640:360:240:130"), "IL25d1": ("SR_2025-01-30_d.mov", "640:360:40:130"),
       "IL25d2": ("SR_2025-01-30_d.mov", "640:360:60:130")}
os.makedirs(OUT, exist_ok=True)
for i, c in enumerate(EDL):
    f, crop = SRC[c["src"]]
    sp = c.get("speed", 1.0)
    dur = c["end"] - c["start"]
    o = os.path.join(OUT, f"c{i:02d}.mp4")
    vf = f"crop={crop},scale=1920:1080:flags=lanczos,setsar=1"
    if sp != 1.0:
        vf += f",minterpolate=fps=60:mi_mode=blend,setpts=PTS/{sp}"
    vf += ",fps=30,format=yuv420p"
    if sp == 1.0:
        af = ["-af", "aresample=48000,aformat=channel_layouts=stereo"]
        amap = ["-map", "0:v:0", "-map", "0:a:0"]
    else:
        af = ["-f", "lavfi", "-t", str(dur / sp), "-i", "anullsrc=r=48000:cl=stereo"]
        amap = ["-map", "0:v:0", "-map", "1:a:0"]
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(c["start"]), "-t", str(dur), "-i", f"{RAW}/{f}"]
    if sp != 1.0:
        cmd += af[:-0] if False else ["-f", "lavfi", "-t", str(dur / sp), "-i", "anullsrc=r=48000:cl=stereo"]
        cmd += ["-vf", vf] + amap
    else:
        cmd += ["-vf", vf] + af + amap
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "15", "-c:a", "aac", "-b:a", "192k", "-shortest", o]
    subprocess.run(cmd, check=True)
    print(i, c["name"], f"{dur/sp:.2f}s")
