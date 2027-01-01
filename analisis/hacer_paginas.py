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
    o += ["", t("**Letras sueltas:** ", "**Single letters:** ") + "; ".join(f"**{l}** = " + ", ".join(s if s in us else f"*{s}*" for s in ss) for l, ss in LETRAS.items()) + ".", "",
          t("**Otras sílabas:** ", "**Other syllables:** ") + ", ".join(c(s, v) for s, v in SILABAS.items() if s[0] != "d") + ".", "",
          t("**Palabras:** ", "**Words:** ") + ", ".join(c(s, v.replace("?", " (?)")) for s, v in {"28": "V.E.", **PALABRAS, "117": "porque"}.items()) + t(". **Inferido:** 129 = el marqués de Castel Rodrigo. **Sin leer:** 125, B, M.", ". **Inferred:** 129 = the marquis of Castel Rodrigo. **Not read:** 125, B, M."), "",
          t("**Signos que no cuentan:** 179 y 180 al final; *f* y *E*, que separan «no nos» (inferido).", "**Signs without value (nulls):** 179 and 180 at the end; *f* and *E*, which split «no nos» (inferred)."), "",
          t("En negrita, los valores que salen en esta carta; en cursiva, los que se conocen por otras piezas o por el orden de la tabla.", "Bold: values that occur in this letter. Italic: values known from other papers or from the order of the table.")]
    return "\n".join(o)
lc = (R / "resultados/lectura_1675-08-14.md").read_text(encoding="utf8"); par = lambda m: re.search(f"<!-- {m} -->\n(.*?)\n<!-- /{m} -->", lc, re.S).group(1)
cita = lambda s: "\n".join("> " + l if l else ">" for l in s.split("\n"))
for f, es in (("README.es.md", True), ("README.md", False)):
    p = R / f; s = p.read_text(encoding="utf8")
    for m, b in (("clave", bloque(es)), ("texto", cita(par("texto"))), ("english", cita(par("english")))):
        assert f"<!-- {m} -->" in s, (f, m); s = re.sub(f"<!-- {m} -->.*?<!-- /{m} -->", lambda _: f"<!-- {m} -->\n{b}\n<!-- /{m} -->", s, flags=re.S)
    p.write_text(s, encoding="utf8")
