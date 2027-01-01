"""python3 -I analisis/leer_carta.py . FECHA : pasa la tabla por la copia partida en palabras, escribe la lectura por renglones y cuenta palabras.
Una palabra es «entera» solo si ningún signo está tapado (~), corregido (!), suplido (+) o es dudoso (?). Las palabras en claro no se cuentan."""
import sys, json, re; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(sys.argv[1]).resolve(); F = sys.argv[2]; sys.path.insert(0, str(R / "analisis")); from tabla_borja import T, SIN_LEER
def signo(s):
    if s[0] == "{": return "", ""
    if s == "…": return "…", "tapado sin suplir"
    c = "tapado" if s[-1] == "~" else "dudoso" if s[-1] == "?" else ""
    s = s.rstrip("~?")
    if s[0] == "+": return "[" + T[s[1:]].strip("<>") + "]", "descuido"
    if "!" in s: a, b = s.split("!"); return T[b].strip("<>"), "descuido"
    if ":" in s: return s.split(":")[1], c
    if s in SIN_LEER: return "<" + s + ">", "nombre sin leer"
    v = T[s].strip("<>"); return (f"[{v}]" if c == "tapado" else v), c
out, pal, abierta, n, base = [], [], None, 0, 0
for l in (R / f"transcripcion/{F}_v2.txt").read_text(encoding="utf8").splitlines():
    if not l or l[0] == "#": continue
    ref, *ws = l.split(); linea = []; ws = [w for w in ws if not (w[0] == "{" and w[-1] == "}" and "." not in w)] or ws[:1]  # relleno suelto
    sigue = ws[-1].endswith("-"); ws[-1] = ws[-1][:-1] if sigue else ws[-1]
    for i, w in enumerate(ws):
        if w == "=": linea.append("="); continue
        if w[0] == "[": linea.append(w[1:-1].replace("_", " ").upper()); continue
        if w[0] == "{": continue
        t, cs = "", set()
        for s in w.split("."):
            x, c = signo(s); t += x; cs.add(c); n += 1
        cs.discard("")
        if i == 0 and abierta: abierta["t"] += t; abierta["c"] |= cs; p = abierta; abierta = None
        else: p = {"ref": ref, "t": t, "c": cs}; pal.append(p)
        ult = i == len(ws) - 1
        if ult and sigue: abierta = p
        linea.append(t + ("-" if ult and sigue else ""))
    out.append(f"{ref:9} " + " ".join(linea))
cl = lambda p: next((k for k in ("nombre sin leer", "tapado sin suplir", "dudoso", "descuido", "tapado") if k in p["c"]), "entera")
r = {"signos": n, "palabras": len(pal)}
for k in ("entera", "tapado", "descuido", "dudoso", "nombre sin leer", "tapado sin suplir"): r[k] = sum(cl(p) == k for p in pal)
r["enteras_%"] = round(100 * r["entera"] / len(pal), 1); r["enteras_y_tapadas_%"] = round(100 * (r["entera"] + r["tapado"]) / len(pal), 1)
r["lista"] = {k: [p["ref"] + " " + p["t"] for p in pal if cl(p) == k] for k in ("tapado", "descuido", "dudoso", "nombre sin leer", "tapado sin suplir")}
(R / f"resultados/{F}_renglones.txt").write_text("\n".join(out) + "\n", encoding="utf8")
(R / f"resultados/{F}_recuento.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print("\n".join(out)); print({k: v for k, v in r.items() if k != "lista"}); print(r["lista"])
