"""Gemeinsames Gerüst für scenes.py: Wortzeiten laden, Szenen-Fenster, rel()/bump()."""
import json, os
from anim import ease_out, ease_in_out


class Timing:
    def __init__(self, here):
        T = json.load(open(os.path.join(here, "timing.json")))
        self.words, self.segs = T["words"], T["segments"]
        self.end = self.words[-1]["t1"] + 1.0
        starts = [0.0] + [s["t0"] - 0.1 for s in self.segs[1:]]
        ends = starts[1:] + [self.end]
        self.st = {s["scene"]: (a, b) for s, a, b in zip(self.segs, starts, ends)}

    def wt(self, word, after=0.0):
        for w in self.words:
            if w["t0"] >= after - 0.05 and w["w"].lower().strip(".,!?:;'’\"„“") == word.lower():
                return w["t0"]
        raise KeyError(word)

    def rel(self, word, scene):
        return self.wt(word, self.st[scene][0]) - self.st[scene][0]

    def at(self, word, scene):
        return self.wt(word, self.st[scene][0])

    def scene_list(self, fn):
        return [(self.st[s["scene"]][0], self.st[s["scene"]][1], fn[s["scene"]][0], fn[s["scene"]][1]) for s in self.segs]

    def whooshes(self):
        names = ["whoosh_1", "whoosh_2", "whoosh_3"]
        return [(self.st[s["scene"]][0], names[i % 3]) for i, s in enumerate(self.segs[1:])]


def bump(u, a, b, c_):
    if u < a or u > c_: return 0.0
    return ease_out((u - a) / max(1e-3, b - a)) if u < b else 1 - ease_in_out((u - b) / max(1e-3, c_ - b))
