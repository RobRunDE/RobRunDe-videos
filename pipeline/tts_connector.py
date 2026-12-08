"""Vertonung über den ElevenLabs-Connector (MCP) statt über den API-Schlüssel.

Ablauf (seit 08.12.2026 Standard):
  1. python3 pipeline/tts_connector.py prompt videos/NNN-slug
       → gibt voice_id, model_id und den Text aus (prompt.txt im Ordner).
  2. ElevenLabs-Connector: creative_generate_speech(prompt=<Text>, model_id=<model>, voice_id=<voice>,
       generations_count=1) → creative_get_flow_run_status (alle 3 s) bis all_completed.
       NIE ein zweites Mal generate aufrufen (kostet doppelt).
  3. Aus dem Status: media[0].url (Audio) und media[0].words (Wortzeiten) nehmen,
       words als JSON-Liste nach videos/NNN-slug/el_words.json schreiben.
     Fehlt media[0].words: creative_transcribe_audio(model_id "eleven_scribe_v1", flow_id = derselbe Flow,
       connect_from = [node_id der Sprachausgabe]) (kostet 0 Credits), Status abfragen und
       transcripts[0].words_download_url als 4. Argument an import geben.
  4. python3 pipeline/tts_connector.py import videos/NNN-slug "<media-url>" ["<words_download_url>"]
       → lädt vo.mp3, baut timing.json (Untertitel in Skript-Schreibweise) und beschleunigt per tempo.py.
"""
import difflib, json, os, re, subprocess, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json")))
TEMPO = 1.12  # wie tts.py; pro Video überschreibbar mit "tempo" in script.json
TAG = re.compile(r"\[[^\]]*\]")

def script(folder):
    return json.load(open(os.path.join(folder, "script.json")))

def prompt(folder):
    s = script(folder); el = CFG["elevenlabs"]
    text = " ".join(x["text"] for x in s["segments"])
    open(os.path.join(folder, "prompt.txt"), "w").write(text)
    print(json.dumps({"voice_id": el["voice_id"], "model_id": s.get("model", el.get("model_id", "eleven_v3")),
                      "zeichen": len(text), "prompt": text}, ensure_ascii=False, indent=1))

def norm(w):
    return re.sub(r"[^\wäöüß]", "", w.lower())

def import_(folder, url, words_url=None):
    s = script(folder)
    if words_url:  # Wortzeiten aus words_download_url (Transkription) statt el_words.json von Hand
        d = json.load(urllib.request.urlopen(urllib.request.Request(words_url, headers={"User-Agent": "curl/8.5.0"}), timeout=60))
        d = d.get("words", d) if isinstance(d, dict) else d
        json.dump(d, open(os.path.join(folder, "el_words.json"), "w"), ensure_ascii=False)
    data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8.5.0"}), timeout=120).read()
    if len(data) < 10000: raise SystemExit("Audio zu klein – Download fehlgeschlagen?")
    open(os.path.join(folder, "vo.mp3"), "wb").write(data)
    raw = json.load(open(os.path.join(folder, "el_words.json")))
    raw = [w for w in raw if w.get("type", "word") == "word" and not TAG.fullmatch(w["text"].strip()) and norm(w["text"])]
    # Skript-Wörter (ohne Audio-Tags) je Segment
    segw = [TAG.sub("", sg["text"]).split() for sg in s["segments"]]
    toks = [w for ws in segw for w in ws]
    a, b = [norm(w) for w in toks], [norm(w["text"]) for w in raw]
    times = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            r = raw[blk.b + k]; times[blk.a + k] = (r["start"], r["end"])
    hit = sum(t is not None for t in times)
    if hit < 0.85 * len(toks):
        raise SystemExit(f"Nur {hit}/{len(toks)} Wörter zugeordnet – Audio passt nicht zum Skript, QC nicht bestanden.")
    # Lücken linear auffüllen
    end = raw[-1]["end"]
    i = 0
    while i < len(times):
        if times[i] is None:
            j = i
            while j < len(times) and times[j] is None: j += 1
            t0 = times[i - 1][1] if i else 0.0
            t1 = times[j][0] if j < len(times) else end
            n = j - i
            for k in range(n):
                times[i + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
            i = j
        else: i += 1
    words = [{"w": w, "t0": round(t[0], 3), "t1": round(t[1], 3)} for w, t in zip(toks, times)]
    segs, i = [], 0
    for sg, ws in zip(s["segments"], segw):
        segs.append({"scene": sg["scene"], "t0": words[i]["t0"], "t1": words[i + len(ws) - 1]["t1"]}); i += len(ws)
    json.dump({"words": words, "segments": segs}, open(os.path.join(folder, "timing.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(words)} Wörter ({hit} direkt zugeordnet), {words[-1]['t1']:.1f}s")
    f = float(s.get("tempo", TEMPO))
    for p in ("vo_orig.mp3", "timing_orig.json"):  # alte Tempo-Kopien entfernen, sonst nimmt tempo.py die alte Aufnahme
        if os.path.exists(os.path.join(folder, p)): os.remove(os.path.join(folder, p))
    if abs(f - 1) > 0.005:
        subprocess.run([sys.executable, os.path.join(HERE, "tempo.py"), folder, str(f)], check=True)

if __name__ == "__main__":
    cmd, folder = sys.argv[1], sys.argv[2]
    if cmd == "prompt": prompt(folder)
    elif cmd == "import": import_(folder, sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else: raise SystemExit(__doc__)
