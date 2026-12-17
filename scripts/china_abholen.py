#!/usr/bin/env python3
"""Holt die China-Meldungen in der Sprache dieser Seite von d-pai.de. Faellt der Abruf aus, bleibt der alte Stand."""
import json, os, re, urllib.request
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM = open(os.path.join(B, "CNAME")).read().strip()
SPR = {"at-pai.at": "", "dk-pai.dk": ".da", "it-pai.com": ".it", "no-pai.com": ".nb", "se-pai.com": ".sv"}.get(DOM, ".en")
GB = [(r"\bcenter", "centre"), (r"\bCenter", "Centre"), (r"\bpercent\b", "per cent"), (r"(?<=[a-z])olor(s|ed|ful)?\b", r"olour\1"), (r"\blabor\b", "labour"), (r"\b([Oo]rgan|[Rr]ecogn|[Ss]ummar|[Ss]tandard)iz(e|es|ed|ing|ation)\b", r"\1is\2"), (r"\bmeters\b", "metres"), (r"\bcentimeter", "centimetre"), (r"\bmillimeter", "millimetre"), (r"\bkilometer", "kilometre"), (r"\bbehavior", "behaviour"), (r"\bmodeling\b", "modelling")]
try:
    with urllib.request.urlopen(urllib.request.Request(f"https://raw.githubusercontent.com/friesh-stack/d-pai/main/china{SPR}.json", headers={"User-Agent": "pai-bot/1.0"}), timeout=30) as r:
        d = json.load(r)
    assert d["meldungen"]
    for m in d["meldungen"]:
        m.pop("de", None)
        if DOM == "at-pai.at":
            m["titel"], m["text"] = (m[k].replace("Januar", "Jänner") for k in ("titel", "text"))
    if DOM == "uk-pai.com":
        for m in d["meldungen"]:
            for k in ("titel", "text"):
                for a, b in GB:
                    m[k] = re.sub(a, b, m[k])
    json.dump(d, open(os.path.join(B, "china.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("geholt", len(d["meldungen"]))
except Exception as ex:
    print("Abruf fehlgeschlagen:", ex)
