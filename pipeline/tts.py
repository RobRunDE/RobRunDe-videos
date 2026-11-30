"""ElevenLabs-TTS mit Wort-Zeitstempeln. Nutzung: python3 tts.py <videoordner>
Liest script.json, schreibt vo.mp3 + timing.json. Audio-Tags wie [excited] werden aus den Untertiteln entfernt."""
import subprocess, json, os, sys, base64, re, urllib.request
CFG = json.load(open(os.path.join(os.path.dirname(__file__), "config.json")))
def main(folder):
    s = json.load(open(os.path.join(folder, "script.json")))
    el = CFG["elevenlabs"]; model = s.get("model", el.get("model_id", "eleven_v3"))
    text = " ".join(x["text"] for x in s["segments"])
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import quota
    if not quota.check(len(text)):
        raise SystemExit("ElevenLabs-Kontingent reicht nicht – Produktion gestoppt (siehe Telegram).")
    vs = dict(el.get("voice_settings", {"stability": 0.5, "similarity_boost": 0.8, "speed": 1.15}))
    MOODS = {  # Stimmlage passend zum Thema (in script.json: "mood")
        "energisch":     {"stability": 0.45, "speed": 1.15},
        "verspielt":     {"stability": 0.35, "speed": 1.15},
        "ernst":         {"stability": 0.65, "speed": 1.05},
        "geheimnisvoll": {"stability": 0.55, "speed": 1.02},
        "gemuetlich":    {"stability": 0.6,  "speed": 1.08},
    }
    vs.update(MOODS.get(s.get("mood", "energisch"), {}))
    vs.update(s.get("voice_settings", {}))
    body = json.dumps({"text": text, "model_id": model, "voice_settings": vs}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{el['voice_id']}/with-timestamps?output_format=mp3_44100_128",
                               data=body, headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json", "User-Agent": "curl/8.5.0"})
    d = json.load(urllib.request.urlopen(r, timeout=180))
    open(os.path.join(folder, "vo.mp3"), "wb").write(base64.b64decode(d["audio_base64"]))
    al = d.get("normalized_alignment") or d["alignment"]
    words, cur, cs, pe = [], "", None, None
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if cur: words.append({"w": cur, "t0": cs, "t1": pe}); cur = ""
            continue
        if not cur: cs = a
        cur += ch; pe = b
    if cur: words.append({"w": cur, "t0": cs, "t1": pe})
    words = [w for w in words if not re.fullmatch(r"\[[^\]]*\]", w["w"])]
    i, segs = 0, []
    for sg in s["segments"]:
        n = len(re.sub(r"\[[^\]]*\]", "", sg["text"]).split())
        segs.append({"scene": sg["scene"], "t0": words[i]["t0"], "t1": words[i + n - 1]["t1"]}); i += n
    json.dump({"words": words, "segments": segs}, open(os.path.join(folder, "timing.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(words)} Wörter, {words[-1]['t1']:.1f}s, {len(text)} Zeichen")
    # Betreiber 30.11.2026: Stimme etwas schneller (TikTok). Nachträglich per atempo, Tonhöhe bleibt.
    f = float(s.get("tempo", TEMPO))
    if abs(f - 1) > 0.005:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tempo.py"), folder, str(f)], check=True)
TEMPO = 1.12  # Standard-Beschleunigung für alle neuen Videos; pro Video überschreibbar mit "tempo" in script.json
if __name__ == "__main__": main(sys.argv[1])
