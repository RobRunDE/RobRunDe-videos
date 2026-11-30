"""Stimme nachträglich beschleunigen (Tonhöhe bleibt), Wortzeiten mitskalieren – spart eine Neu-Vertonung.
Nutzung: python3 pipeline/tempo.py videos/NNN-slug 1.12   (Original bleibt als vo_orig.mp3/timing_orig.json)"""
import json, os, shutil, subprocess, sys
d, f = sys.argv[1], float(sys.argv[2])
vo, tj = os.path.join(d, "vo.mp3"), os.path.join(d, "timing.json")
vo0, tj0 = os.path.join(d, "vo_orig.mp3"), os.path.join(d, "timing_orig.json")
if not os.path.exists(vo0): shutil.copy(vo, vo0); shutil.copy(tj, tj0)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vo0, "-filter:a", f"atempo={f}", "-b:a", "128k", vo], check=True)
T = json.load(open(tj0))
for w in T["words"] + T["segments"]: w["t0"] /= f; w["t1"] /= f
json.dump(T, open(tj, "w"), ensure_ascii=False, indent=0)
print(f"neu: {T['words'][-1]['t1']:.1f}s")
