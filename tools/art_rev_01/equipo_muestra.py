"""Matrices de píxeles editables. Un carácter representa un píxel del equipo."""
from pathlib import Path
from PIL import Image, ImageDraw

destino = Path("assets/art_rev_01/muestras")
paleta = {".":(0,0,0,0), "X":"#292323", "s":"#494039", "p":"#77735b", "o":"#896033",
          "a":"#be8b43", "y":"#ddc79a", "c":"#c4844e", "v":"#53695a",
          "g":"#85987b", "j":"#798883", "u":"#475559", "m":"#724933"}
dibujos = {
"mochila": """
.......XXXXXX
......XssyyssX
.....XXoXXXXoXX
...XXXaXXXXXXaaXX
..XyyyaayyyyaayaaX
..XoooaoooooaooaoX
...XXcXaaaaaXcXXsX
...XmaaaaaaaaasXoX
..XXaaaaaaoooasXaX
..XyXcaoooocaXsXaX
..XaXcXoooXcXXsXoX
..XoXyXoooXyXosXoX
..XoXXXoooXXXosXsX
..XoXaaaaaaaaXsXsX
..XsXoaaaaaaoXsXsX
...XXoooooooosXssX
....XsssoooossXXX
.....XXXXXXXXX
""",
"mochila_abierta": """
......XXXXXXXX
.....XyyyyaayaX
....XaaaaaoooaaX
....XaoooooooosX
....XoooossoossX
.....XssXXsssXX
...XXXyyXjXyyXXX
..XyyXysXjXyXoosX
..XoaXssXXssXaooX
..XaaaaooooaaasXX
..XoXcoaoooacXsXsX
..XoXyXoooXyXosXsX
..XoXXXoooXXXosXsX
..XoXaaaaaaaaXsXsX
..XsXoaaaaaaoXsXsX
...XXoooooooosXssX
....XsssoooossXXX
.....XXXXXXXXX
""",
"radio": """
..............X
.............XyX
.............XcX
.............XjX
.............XuX
.............XuX
.....XXX....XuX
....XcccXXXXXXsX
...XjjjjjjjjjXusX
...XjXXXXXXXuXusX
...XjXyyycyXuXusX
...XjXyycoyXuXusX
...XjXXXXXXXuXusX
...XjjuuuuuuXXusX
...XjXXXXuXcXXusX
...XjuuuuuXXXusX
...XjXXXXuuuuusX
...XjuuuuuXcXusX
...XjXXXXuXXXusX
...XuuuuuuuuusX
....XXXXXXXXXX
""",
"botiquin": """
.......XXXXX
......XycccsX
.....XcXXXXXsX
....XXsX...XsXX
...XgggXXXXXXggXX
..XgggvgvvgggggvvX
..XgvvvvXyyXvvvvvsX
..XgvvvvXyyXvvvvvsX
..XgvvXyyyyyyXvvvsX
..XgvsXyyyyyyXvvvsX
..XgvvvvXyyXvvvsvsX
..XgvvvvXyyXvvvsvsX
..XgsssssssssssvssX
..XvXcXvvvvvXcXsssX
..XvXyXvvvvvXyXssX
...XvvvvvvvvvvssX
....XXXXXXXXXXXX
"""}

def sprite(nombre, filas):
    im = Image.new("RGBA", (24,24))
    lineas = filas.strip().splitlines()
    dx = (24-max(len(s) for s in lineas))//2
    dy = (24-len(lineas))//2
    for y,s in enumerate(lineas):
        for x,indice in enumerate(s):
            ImageDraw.Draw(im).point((dx+x,dy+y),fill=paleta[indice])
    im.save(destino/(nombre+".png"))
    return im

equipo = {k:sprite(k,v) for k,v in dibujos.items()}
for nombre,base in [("inventario_normal","mochila"),("inventario_enfocado","mochila"),
                    ("inventario_activo","mochila_abierta"),("radio_pendiente","radio")]:
    im=equipo[base].copy()
    tinta=ImageDraw.Draw(im)
    if nombre=="inventario_enfocado":
        for x,dx in [(0,1),(23,-1)]:
            for y,dy in [(0,1),(23,-1)]:
                tinta.line([(x+3*dx,y),(x,y),(x,y+3*dy)],fill=paleta["y"])
    elif nombre=="radio_pendiente":
        tinta.rectangle((15,1,23,7),fill=paleta["s"],outline=paleta["c"])
        tinta.line([(16,2),(19,5),(22,2)],fill=paleta["y"])
    im.save(destino/(nombre+".png"))
