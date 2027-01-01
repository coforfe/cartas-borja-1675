"""Escribe la clave, el texto y la traducción en los dos README, entre marcas. No se corrigen a mano. Uso: python3 -I analisis/hacer_paginas.py ."""
import re, sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); from tabla_bergeyck import FILAS, LETRAS, SILABAS, PALABRAS, V
us = set()
for f in sorted((R / "transcripcion").glob("*_v2.txt")):
    for l in f.read_text(encoding="utf8").splitlines():
        if l and l[0] != "#":
            for w in l.split()[1:]:
                if w[0] not in "[={": us |= {re.sub(r"[~?]|:.|!.*|^\+", "", s) for s in w.rstrip("-").split(".") if s[0] != "{"}
c = lambda s, v: f"{s} = **{v}**" if s in us else f"*{s} = {v}*"
def bloque(es):
    t = lambda a, b: a if es else b
    o = [t("| Números | a | e | i | o | u |", "| Numbers | a | e | i | o | u |"), "|" + ":---:|" * 6]
    for n, k in FILAS: o.append(f"| {n}-{n+4} | " + " | ".join(c(str(n + i), k + v) for i, v in enumerate(V)) + " |")
    o.append("| d + " + t("vocal", "vowel") + " | " + " | ".join(c("d" + v, "v" + v) for v in V) + " |")
    o += ["", t("**Letras sueltas:** ", "**Single letters:** ") + "; ".join(f"**{l}** = " + ", ".join(s if s in us else f"*{s}*" for s in ss) for l, ss in {**LETRAS, "i": ["6", "18"]}.items()) + ".", "",
          t("**Otras sílabas:** ", "**Other syllables:** ") + ", ".join(c(s, v) for s, v in SILABAS.items() if s[0] != "d") + ".", "",
          t("**Palabras:** ", "**Words:** ") + ", ".join(c(s, v.replace("?", "")) for s, v in {"28": "V.E.", **PALABRAS, "117": "porque", "122": t("Su Majestad o Sus Majestades", "His Majesty or Their Majesties"), "129": t("el marqués de Castel Rodrigo", "the marquis of Castel Rodrigo"), "175": t("Italia", "Italy"), "B": t("el Rey", "the King"), "D": t("el conde de Monterrey", "the count of Monterrey")}.items()) + t(". **Sin leer:** 123, 125, 132, 158, M, N.", ". **Not read:** 123, 125, 132, 158, M, N."), "",
          t("**Signos que no cuentan:** 179 y 180, al empezar o acabar un trozo en cifra; *f* y *E*, sueltas entre palabras (inferido). En la carta de 1678, todos los números redondos desde 280: 280, 350, 520, 550, 920, 960, 1000, 1100, 2000, 2500, 3000, 5000, 5500, 7100, 9000 y 20000.", "**Signs without value (nulls):** 179 and 180, where a passage in cipher begins or ends; *f* and *E*, alone between words (inferred). In the 1678 letter, all the round numbers from 280 up: 280, 350, 520, 550, 920, 960, 1000, 1100, 2000, 2500, 3000, 5000, 5500, 7100, 9000 and 20000."), "",
          t("En negrita, los valores que salen en estas cuatro cartas; en cursiva, los que se conocen por otras piezas o por el orden de la tabla.", "Bold: values that occur in these four letters. Italic: values known from other papers or from the order of the table.")]
    return "\n".join(o)
def par(fecha, m):
    lc = (R / f"resultados/lectura_{fecha}.md").read_text(encoding="utf8"); return re.search(f"<!-- {m} -->\n(.*?)\n<!-- /{m} -->", lc, re.S).group(1)
cita = lambda s: "\n".join("> " + l if l else ">" for l in s.split("\n"))
for f, es in (("README.es.md", True), ("README.md", False)):
    p = R / f; s = p.read_text(encoding="utf8")
    for m, b in [("clave", bloque(es))] + [(f"{k} {d}", cita(par(d, k))) for d in ("1675-02-28", "1675-07-03", "1675-08-14", "1678-06-15") for k in ("texto", "english")]:
        assert f"<!-- {m} -->" in s, (f, m); s = re.sub(f"<!-- {m} -->.*?<!-- /{m} -->", lambda _: f"<!-- {m} -->\n{b}\n<!-- /{m} -->", s, flags=re.S)
    p.write_text(s, encoding="utf8")
