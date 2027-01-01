"""¿Podría salir castellano por azar? Mide la lectura (secuencias de cuatro letras del Quijote) con la tabla y con 1.000 tablas que tienen los mismos valores barajados.
Solo entran los signos que se ven enteros, tal como están escritos. Medida hecha después de leer la carta.
Uso: python3 -I analisis/control_barajado.py . FECHA RUTA_QUIJOTE.txt"""
import collections, json, math, random, re, sys, unicodedata; sys.dont_write_bytecode = True
from pathlib import Path
SEED = 20280101; R = Path(sys.argv[1]).resolve(); F = sys.argv[2]; sys.path.insert(0, str(R / "analisis")); from tabla_bergeyck import T
norm = lambda s: re.sub("[^a-zñ]", "", "".join(c if c == "ñ" else unicodedata.normalize("NFD", c)[0] for c in s.lower()).replace("v", "u").replace("j", "i").replace("y", "i"))
q = norm(Path(sys.argv[3]).read_text(encoding="utf8")); C4 = collections.Counter(q[i:i+4] for i in range(len(q) - 3)); C3 = collections.Counter(q[i:i+3] for i in range(len(q) - 2))
sg = []
for l in (R / f"transcripcion/{F}_v2.txt").read_text(encoding="utf8").splitlines():
    if not l or l[0] == "#": continue
    for w in l.split()[1:]:
        if w[0] in "[={": sg.append("\n"); continue
        for s in w.rstrip("-").split("."):
            if s[0] in "+{": continue
            sg.append("\n" if s[-1] in "~?" else s.split("!")[0].split(":")[0])
def nota(t):
    s = n = 0
    for trozo in "".join("\n" if g not in t or t[g][:1] == "<" else norm(t[g]) for g in sg).split("\n"):
        for i in range(len(trozo) - 3): s += math.log((C4[trozo[i:i+4]] + .1) / (C3[trozo[i:i+3]] + 2.7)); n += 1
    return s / n
vis = [g for g in sg if g != "\n"]; usados = sorted(g for g in set(vis) if g in T and T[g][:1] != "<")
real = nota(T); rnd = random.Random(SEED); az = []
for _ in range(1000):
    v = [T[g] for g in usados]; rnd.shuffle(v); az.append(nota({**T, **dict(zip(usados, v))}))
r = dict(semilla=SEED, signos_enteros=len(vis), signos_distintos=len(set(vis)), sin_valor_en_la_tabla_de_Bergeyck=dict(sorted(collections.Counter(g for g in vis if g not in T).items())), con_valor=round(sum(g in T for g in vis) / len(vis), 4), nota_tabla=round(real, 3), nota_barajadas_media=round(sum(az) / 1000, 3), nota_barajadas_mejor=round(max(az), 3), barajadas_iguales_o_mejores=sum(a >= real for a in az))
(R / f"resultados/{F}_control_barajado.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print(json.dumps(r, ensure_ascii=False))
