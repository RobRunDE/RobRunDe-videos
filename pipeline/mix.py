"""Mischt Stimme + Musik (geduckt) + Soundeffekte, normalisiert auf -14 LUFS.
Nutzung: python3 mix.py <videoordner> <ausgabe.mp4>

Musik (in dieser Reihenfolge):
  1. <videoordner>/music.mp3, falls vorhanden
  2. script.json -> "musik": id aus assets/music/index.json (z. B. "m03_geheimnisvoll")
  3. automatisch nach script.json -> "mood" (siehe MOOD_MUSIK)
Soundeffekte: scenes.sfx_events() liefert (zeit, name). Gibt es assets/sfx/<name>.mp3, wird die Datei
genommen (Liste: assets/sfx/index.json), sonst ein synthetischer Ersatz (pop, whoosh, thump/stempel)."""
import sys, os, json, subprocess, wave, importlib.util, numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOOD_MUSIK = {"energisch": ["m01_energisch", "m08_wissenschaft"], "verspielt": ["m02_verspielt", "m07_lofi"],
              "geheimnisvoll": ["m03_geheimnisvoll", "m06_spannung"], "ernst": ["m04_ernst", "m08_wissenschaft"],
              "gemuetlich": ["m05_gemuetlich", "m10_morgen"], "morgen": ["m10_morgen", "m01_energisch"]}
SR = 44100

def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def pick_music(folder, script):
    own = os.path.join(folder, "music.mp3")
    if os.path.exists(own): return own
    lib = os.path.join(ROOT, "assets", "music")
    if script.get("musik") and os.path.exists(os.path.join(lib, script["musik"] + ".mp3")):
        return os.path.join(lib, script["musik"] + ".mp3")
    opts = [o for o in MOOD_MUSIK.get(script.get("mood", "energisch"), MOOD_MUSIK["energisch"]) if os.path.exists(os.path.join(lib, o + ".mp3"))]
    if not opts: return None
    k = sum(map(ord, os.path.basename(os.path.normpath(folder)))) % len(opts)  # pro Video abwechseln
    return os.path.join(lib, opts[k] + ".mp3")

def main(folder, out):
    spec = importlib.util.spec_from_file_location("scenes", os.path.join(folder, "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    script = json.load(open(os.path.join(folder, "script.json")))
    D = S.END; bus = np.zeros(int(SR * (D + 3))); rng = np.random.default_rng(1)
    def add(sig, t, g):
        i = int(max(0, t) * SR); j = min(len(bus), i + len(sig)); bus[i:j] += sig[:j - i] * g
    tt = lambda d: np.arange(int(SR * d)) / SR
    synth = {
        "pop": lambda: np.sin(2 * np.pi * np.cumsum(np.linspace(900, 350, int(SR * .09))) / SR) * np.exp(-tt(.09) * 45),
        "whoosh": lambda: np.convolve(rng.standard_normal(int(SR * .45)), np.ones(30) / 30, "same") * np.sin(np.linspace(0, np.pi, int(SR * .45))) ** 2 * .9,
        "thump": lambda: np.sin(2 * np.pi * np.cumsum(np.linspace(140, 45, int(SR * .4))) / SR) * np.exp(-tt(.4) * 9)}
    alias = {"pop": "pop_1", "whoosh": "whoosh_1", "thump": "stempel", "stamp": "stempel"}
    gain = {"pop": .35, "whoosh": .3, "thump": .8}
    cache = {}
    for t, name in S.sfx_events():
        f = os.path.join(ROOT, "assets", "sfx", alias.get(name, name) + ".mp3")
        if os.path.exists(f):
            if f not in cache:
                x = decode(f); pk = np.max(np.abs(x)) or 1; cache[f] = x / pk
            add(cache[f], t, gain.get(name, .45))
        elif name in synth:
            add(synth[name](), t, gain[name])
    sfx = os.path.join(folder, "sfx.wav"); w = wave.open(sfx, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(bus, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    music = pick_music(folder, script)
    ins = ["-i", os.path.join(folder, "video_noaudio.mp4"), "-i", os.path.join(folder, "vo.mp3"), "-i", sfx] + (["-stream_loop", "-1", "-i", music] if music else [])
    st = "aresample=44100,aformat=channel_layouts=stereo"
    fc = f"[1:a]{st},apad,asplit[vo][vk];[2:a]{st}[sf];"
    if music:
        fc += (f"[3:a]{st},volume=0.18,afade=t=in:d=0.4,afade=t=out:st={D-1.5:.2f}:d=1.5[mu];"
               "[mu][vk]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[duck];[vo][duck][sf]amix=inputs=3")
    else:
        fc += "[vk]anullsink;[vo][sf]amix=inputs=2"
    fc += f":duration=longest:normalize=0,atrim=0:{D:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{D:.3f}", out], check=True)
    print("ok", out, "| Musik:", os.path.basename(music) if music else "keine")

if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
