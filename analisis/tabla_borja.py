"""Tabla de la cifra de don Francisco de Borja, 1673-1679: la de la «Representación» de Bergeyck, sin cambios (tabla_bergeyck.py), más dos palabras.
28 = V.E. lo dio Andrew Beling (7-12-2026); 117 = porque sale de la carta del 16-12-1676 con su descifrado. 125, 129, B y M: sin leer."""
import sys; sys.dont_write_bytecode = True
from tabla_bergeyck import T as BASE
T = dict(BASE); T.update({"28": "<VE>", "117": "<porque>"})
SIN_LEER = {"125", "129", "B", "M"}
