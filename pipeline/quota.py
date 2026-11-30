"""ElevenLabs-Kontingent prüfen. Nutzung: python3 quota.py [benötigte_zeichen]
Gibt Stand aus, warnt per Telegram unter 15 % Rest (einmal pro Tag) und endet mit Code 2,
wenn das Kontingent für die benötigten Zeichen nicht reicht."""
import json, os, sys, datetime, urllib.request, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def status():
    r = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]})
    d = json.load(urllib.request.urlopen(r, timeout=30))
    used, limit = d.get("character_count", 0), d.get("character_limit", 0)
    reset = datetime.datetime.fromtimestamp(d.get("next_character_count_reset_unix") or 0).strftime("%d.%m.%Y")
    return used, limit, reset, d.get("tier", "?")
def check(need=0):
    try: used, limit, reset, tier = status()
    except Exception as e:
        print("Kontingent nicht abrufbar:", e); return True
    rest = limit - used; pct = rest / limit * 100 if limit else 0
    print(f"ElevenLabs {tier}: {used:,} von {limit:,} verbraucht, Rest {rest:,} ({pct:.0f} %), Reset {reset}".replace(",", "."))
    flag = os.path.join(ROOT, "plan", ".quota_warned")
    today = datetime.date.today().isoformat()
    if pct < 15 and (not os.path.exists(flag) or open(flag).read() != today) and os.environ.get("TELEGRAM_BOT_TOKEN"):
        subprocess.run([sys.executable, os.path.join(ROOT, "pipeline", "telegram.py"), "send",
                        f"⚠️ ElevenLabs fast leer: nur noch {rest:,} Credits ({pct:.0f} %) bis {reset}. „Was wenn?“ und stimmtdas teilen sich das Kontingent.".replace(",", ".")])
        open(flag, "w").write(today)
    return rest >= need + 2000
if __name__ == "__main__":
    sys.exit(0 if check(int(sys.argv[1]) if len(sys.argv) > 1 else 0) else 2)
