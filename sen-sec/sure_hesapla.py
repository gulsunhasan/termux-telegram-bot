"""Sesli AMA'SI VAR: seslendirme metnini parçalara böl, toplam ses süresine göre her sahnenin süresini hesapla.
Kullanım: python3 sure_hesapla.py config.json SES_SURESI  (config'te "metin":{"hk":..,"in":[..],"am":[..],"gr":..} olmalı) → config'e "sure" yazar.
Süre = karakter oranı + her parça için 0.35 sn duraklama payı; video sesten 0.6 sn uzun biter."""
import json, sys
p, dur = sys.argv[1], float(sys.argv[2]); c = json.load(open(p)); m = c["metin"]
parts = [m["hk"]] + [x for pair in zip(m["in"], m["am"]) for x in pair] + [m["gr"]]
PAUSE = 0.35; chars = sum(len(x) for x in parts); speech = dur - PAUSE*len(parts)
d = [len(x)/chars*speech + PAUSE for x in parts]; d[-1] += 0.6
d = [max(1.2, round(x, 2)) for x in d]; n = len(m["in"])
c["sure"] = {"hk": d[0], "in": d[1:1+2*n:2], "am": d[2:2+2*n:2], "gr": d[-1]}
json.dump(c, open(p, "w"), ensure_ascii=False, indent=1); print(c["sure"], sum(d))
