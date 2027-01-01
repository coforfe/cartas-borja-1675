"""Tabla final de la cifra de la «Representación» de Bergeyck (BNE, Mss/2413, ff. 91r-96v).
La tabla cerrada antes de la prueba es tabla_representacion.py (v2) y no se toca. Un signo con valor '' no cuenta."""
V = "aeiou"
FILAS = [(30,"b"),(35,"c"),(40,"d"),(45,"f"),(50,"g"),(55,"h"),(60,"j"),(65,"l"),(70,"m"),(75,"n"),(80,"p"),(90,"r"),(95,"s"),(100,"t"),(105,"ch"),(110,"ll")]
LETRAS = {"a":["4","26"],"b":["25"],"c":["24"],"d":["23"],"e":["2","22"],"f":["21"],"g":["20"],"h":["19"],"i":["6"],"l":["17"],"m":["16"],"n":["15"],"o":["3","14"],"p":["13"],
          "r":["11"],"s":["10","n","ø"],"t":["9"],"u":["1","8"],"x":["7"],"z":["5"]}
SILABAS = {"85":"qua","86":"que","87":"qui","88":"quo","xa":"que","da":"va","de":"ve","di":"vi","do":"vo","du":"vu","se":"xe","si":"xi","so":"xo","ta":"ña","to":"ño","fi":"is","fo":"os"}
PALABRAS = {"115":"aunque","116":"para","119":"haviendo","120":"como","147":"Duque","171":"Francia","172":"Inglaterra","173":"Olanda?","178":"Flandes"}
CLARO = {"muy":"muy","mas":"mas"}
NULOS = ["170","179","180","q","p","a","O"]
DUDOSO = {"a/":""}
T = {str(n+k): c+v for n, c in FILAS for k, v in enumerate(V)}
T.update({s: l for l, ss in LETRAS.items() for s in ss}); T.update(SILABAS); T.update({s: "<"+p+">" for s, p in PALABRAS.items()}); T.update(CLARO); T.update({s: "" for s in NULOS}); T.update(DUDOSO)
