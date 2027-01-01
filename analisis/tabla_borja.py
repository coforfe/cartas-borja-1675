"""Tabla de la cifra de don Francisco de Borja, 1673-1679: la de la «Representación» de Bergeyck, sin cambios (tabla_bergeyck.py), más dos palabras.
28 = V.E. lo dio Andrew Beling (7-12-2026); 117 = porque sale de la carta del 16-12-1676 con su descifrado.
18 = i sale de la carta del 3-7-1675 («Italia») y es lo que pide el orden de las letras sueltas (26 a, 25 b, 24 c ... 19 h, 18 i, 17 l). 129 = el marqués de Castel Rodrigo: la misma carta empieza en cifra
con «129» recaído de la gota y «oi es de purga», y acaba en claro con «le ha ydo muy bien de purga a nuestro marqués de Castel Rodrigo». 122, 123, 125, B y M: sin leer."""
import sys; sys.dont_write_bytecode = True
from tabla_bergeyck import T as BASE
T = dict(BASE); T.update({"28": "<VE>", "117": "<porque>", "18": "i", "129": "<Castel Rodrigo>"})
SIN_LEER = {"122", "123", "125", "B", "M"}
