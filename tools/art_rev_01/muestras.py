"""Maestros de trazado nativo. Pillow dibuja en la rejilla de salida, sin filtros."""
from pathlib import Path
from PIL import Image, ImageDraw

DEST = Path("assets/art_rev_01/muestras")
# Paleta DIR-01 y tonos de transición tomados de la lámina B.
PALETA = dict(t="#292323", s="#494039", o="#59554a", p="#77735b", l="#a69a78",
              h="#ddc79a", b="#856c57", c="#b69979", m="#724933", r="#a46440",
              k="#c4844e", z="#f0bd80", d="#896033", a="#be8b43", y="#e2ac51",
              e="#ffcf54", v="#53695a", g="#85987b", u="#475559", j="#798883")

def confinado(ancho, alto):
    im = Image.new("RGBA",(ancho,alto))
    lapiz = ImageDraw.Draw(im)
    def puntos(s):
        pares=[tuple(map(int,xy.split(','))) for xy in s.split()]
        return [(round(x*(ancho-1)/55),round(y*(alto-1)/65)) for x,y in pares]
    def masa(color, vertices, borde=None):
        lapiz.polygon(puntos(vertices),fill=PALETA[color],outline=PALETA[borde] if borde else None)
    def linea(color, vertices):
        lapiz.line(puntos(vertices), fill=PALETA[color])
    # Pierna lejana, talón y dedos partidos de apoyo.
    masa("o","31,37 41,36 45,42 43,49 44,54 42,58 45,59 48,62 47,64 35,64 34,62 36,59 35,53 32,50 29,48","t")
    masa("s","36,46 43,44 42,53 40,58 35,57")
    masa("p","39,60 42,59 45,61 45,63 37,63")
    linea("t","42,63 42,61 44,60")
    # Cintura, bolsillos de cuero y pernera remendada.
    masa("b","23,34 36,32 39,39 35,45 29,47 25,52 25,55 23,56 15,55 15,51 16,46 19,42","t")
    masa("s","29,39 35,37 33,42 29,44 25,50 24,47")
    masa("c","20,43 24,40 28,39 25,43 20,46 17,50 18,46")
    masa("o","18,46 22,45 22,49 20,52 17,51")
    linea("c","16,53 21,54 24,53")
    masa("p","17,55 23,55 23,60 24,62 23,64 10,64 10,62 12,60 16,59","t")
    masa("o","20,56 23,56 22,60 23,63 20,63")
    masa("h","11,62 14,60 15,61 14,63 11,63")
    masa("l","16,62 18,60 20,61 20,63 16,63")
    # Dos líneas de manguera dejan un vacío detrás del hombro.
    linea("t","43,13 48,15 51,19 52,24 51,28 48,30")
    linea("m","46,15 49,18 50,21 51,25 50,27")
    # Espalda, pectoral y vientre inclinados hacia el brazo libre.
    masa("o","17,17 21,11 27,8 32,8 35,10 39,10 46,19 45,30 39,37 34,40 27,40 22,37 20,33 17,31","t")
    masa("p","19,20 23,13 28,12 28,19 26,25 23,29 19,29")
    masa("s","24,28 29,23 32,19 30,30 27,34 24,33")
    linea("t","23,33 27,35 30,33")
    masa("m","24,36 38,33 38,36 28,40 23,39","t")
    masa("k","28,36 31,35 31,38 28,38")
    linea("s","29,37 30,36")
    # Brazo libre: deltoides encogido, codo saliente y dedos doblados.
    masa("p","17,25 22,25 21,31 18,35 16,39 12,43 9,45 8,49 9,51 8,53 7,52 6,54 6,56 8,57 8,58 4,58 2,56 2,53 4,49 5,45 5,42 7,39 11,36 13,32","t")
    masa("o","16,31 20,28 18,34 15,38 12,41 9,42 13,37")
    linea("l","6,44 7,41 10,39")
    linea("s","4,55 5,52 7,50")
    # Cabestrillo de ocre: banda diagonal tensa y bolsillo abombado.
    masa("a","25,9 31,9 34,13 37,18 43,23 47,24 49,25 49,32 47,38 42,37 37,36 32,39 30,38 30,30 29,22 28,15","t")
    masa("d","31,13 34,17 35,21 40,25 46,27 46,29 38,26 34,22")
    masa("y","29,12 31,13 32,18 31,29 31,34 30,27")
    masa("d","32,37 37,29 42,27 38,32 35,36")
    linea("y","38,34 43,32 47,32")
    # Masa del antebrazo preso y brazal de cobre remachado.
    masa("p","38,34 45,33 48,35 47,41 44,45 44,49 42,51 38,50 36,51 33,49 31,49 30,47 32,43 35,41","t")
    masa("o","41,41 45,40 43,44 42,48 39,49 40,45 37,48 34,49 36,45")
    masa("m","36,37 41,35 46,35 47,38 47,41 44,42 42,39 37,40 34,41","t")
    masa("k","37,37 40,36 39,38 36,39")
    linea("z","37,37 39,36")
    linea("k","43,37 45,38 46,40")
    linea("m","46,40 48,41 48,45")
    # Abrazadera abierta hacia la derecha.
    masa("k","47,44 50,44 52,46 52,48 50,48 49,47 47,47 46,49 46,52 48,53 50,52 51,51 52,53 50,55 46,55 44,53 43,50 44,47","t")
    linea("z","45,48 46,46 48,45")
    # Rostro de tres cuartos bajo tiras de lona, mirando a la izquierda.
    masa("p","8,18 13,13 18,13 22,17 22,23 20,28 17,30 11,30 9,28 7,28 6,26 7,24","t")
    masa("o","15,16 19,16 21,18 21,22 18,24 16,24")
    masa("s","7,25 9,25 10,27 14,27 16,28 16,30 11,29 9,28 7,28")
    linea("t","10,28 13,27 16,28")
    linea("h","12,27 12,27")
    masa("b","5,23 6,18 10,14 13,11 18,10 18,9 20,10 23,10 25,12 26,15 25,18 26,21 24,20 23,27 21,28 21,21 20,17 16,16 14,16 12,19 9,20 7,24 5,26","t")
    masa("c","6,21 8,17 12,13 17,12 19,12 21,14 17,13 14,14 10,18")
    linea("h","10,15 13,12 17,11")
    masa("c","20,13 22,13 24,16 23,22 22,24 22,18")
    # Esfera inclinada, con cerco de cobre y racor inferior.
    masa("m","30,6 32,3 35,1 40,1 44,3 47,6 48,10 48,14 45,17 41,18 37,16 33,13 31,10","t")
    masa("k","32,6 34,3 38,2 42,3 45,5 41,4 37,4 34,7 34,10 32,9")
    masa("h","34,6 36,4 40,4 43,5 46,8 46,12 44,14 41,15 37,13 35,11","t")
    linea("b","36,6 38,5 40,5")
    linea("m","45,12 44,14 42,15")
    # Marcas discretas y ojo ajustados en píxeles enteros para cada rejilla.
    centro=puntos("41,10")[0]
    lapiz.line([centro,(centro[0]-2,centro[1]-3)], fill=PALETA["s"])
    for pt in puntos("44,9 43,12"): lapiz.point(pt,fill=PALETA["b"])
    x,y=puntos("16,22")[0]
    ojo=3 if ancho==48 else 4
    lapiz.polygon([(x-2,y),(x-1,y-2),(x+ojo-2,y-2),(x+ojo-2,y+1),(x,y+2)],fill=PALETA["t"])
    lapiz.rectangle((x-1,y-1,x+ojo-3,y+1),fill=PALETA["e"])
    lapiz.point((x,y), fill=PALETA["t"])
    # Dos incisivos desiguales y un labio inferior romo anclan la expresión.
    boca=puntos("10,27")[0]
    bx,by=boca
    lapiz.line((bx,by,bx+5,by),fill=PALETA["t"])
    lapiz.point((bx+1,by),fill=PALETA["h"])
    lapiz.point((bx+4,by),fill=PALETA["l"])
    lapiz.line((bx+1,by+2,bx+4,by+2),fill=PALETA["p"])
    if alto==66:
        linea("l","12,25 15,25")
        linea("z","44,38 44,38")
    im.save(DEST/f"confinado_{ancho}x{alto}.png")

for dimensiones in [(48,56),(56,56),(56,66)]:
    confinado(*dimensiones)
