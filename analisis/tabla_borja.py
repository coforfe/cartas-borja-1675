"""Tabla de la cifra de don Francisco de Borja, 1673-1679: la de la «Representación» de Bergeyck, sin cambios (tabla_bergeyck.py), más dos palabras.
28 = V.E. lo dio Andrew Beling (7-12-2026); 117 = porque sale de la carta del 16-12-1676 con su descifrado.
18 = i sale de la carta del 3-7-1675 («Italia») y es lo que pide el orden de las letras sueltas (26 a, 25 b, 24 c ... 19 h, 18 i, 17 l). 129 = el marqués de Castel Rodrigo: la misma carta empieza en cifra
con «129» recaído de la gota y «oi es de purga», y acaba en claro con «le ha ydo muy bien de purga a nuestro marqués de Castel Rodrigo». B, D y 175 salen de la carta del 28-2-1675: «la innocencia de el B» y «el servicio de el B» = el Rey (Carlos II, de trece años);
«todas las mercedes i gracias que D ha hecho desde que le llegó el nombramiento de VE» = el gobernador saliente, el conde de Monterrey; «Don Juan ... vicario general de 175» = Italia. 123, 125, 132, 158 y M: sin leer.
122 = Su Majestad (o Sus Majestades): encaja en los seis sitios donde sale («las Descalzas, donde estuvieron 122», «122 nombra visitador y junta», «los ministros de 122 y aliados»), tras leer la carta del 15-6-1678. N: sin contar como leída; probablemente don Juan José de Austria.
En 1678 los números redondos desde 280 (280, 350, 520, 550, 920, 960, 1000, 1100 ... 20000) no valen nada: son relleno."""
import sys; sys.dont_write_bytecode = True
from tabla_bergeyck import T as BASE
T = dict(BASE); T.update({"28": "<VE>", "117": "<porque>", "18": "i", "129": "<Castel Rodrigo>", "B": "<Rey>", "D": "<Monterrey>", "175": "<Italia>", "122": "<Su Majestad>"})
SIN_LEER = {"123", "125", "132", "158", "M", "N"}
