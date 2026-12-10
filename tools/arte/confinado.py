"""Maestro articulado en píxeles lógicos. Ejecutar con Python 3 y Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/art_enm_02"
FRAMES = ROOT / "docs/art-enm-02/fotogramas"
# Movimiento del torso (x,y), alcance de la mano, apertura del párpado y paso.
POSES = {
    "reposo": (180, [(0,0,0,2,0),(0,-1,1,2,0),(0,-2,0,1,0),(0,-1,-1,2,0)]),
    "preparacion": (90, [(1,0,0,2,0),(3,2,3,1,0),(4,3,4,1,1)]),
    "ataque": (65, [(2,2,2,2,1),(-3,0,-10,3,3),(-4,2,-13,2,3),(0,1,-3,1,1)]),
    "dano": (85, [(3,1,3,0,0),(5,3,4,1,-1),(2,2,2,1,0)]),
    "defensa": (95, [(0,1,-2,1,0),(-1,5,-6,0,1),(0,3,-4,1,0)]),
    "impulso": (75, [(0,0,0,2,0),(1,-1,2,3,0),(2,1,1,2,0)]),
    "derrota": (120, [(1,3,2,1,0),(-1,7,-2,1,1),(-2,11,-4,0,2),(-3,14,-5,0,2)]),
    "victoria": (120, [(1,2,1,2,0),(0,-1,0,3,0),(-1,-2,-1,2,0)]),
    "retirada": (100, [(0,0,0,2,0),(1,-1,2,2,-1),(3,1,3,1,-3),(4,2,4,1,-2)]),
}
INK="#29292d"
MOSS="#676951"
SAGE="#92937a"
BONE="#c5b999"
BRASS="#b37a49"


def draw_pose(pose):
    x,y,reach,lid,step = pose
    im=Image.new("RGBA",(56,66))
    d=ImageDraw.Draw(im)
    def polygon(points,c):
        d.polygon(points,fill=c,outline=INK)
    def body(points,c):
        polygon([(a+x,b+y) for a,b in points],c)
    def line(points,c,w=1):
        d.line([(a+x,b+y) for a,b in points],fill=c,width=w)
    def oval(box,c,edge=INK):
        a,b,h,k=box
        d.ellipse((a+x,b+y,h+x,k+y),fill=c,outline=edge)
    # Dos talones anchos. El torso se hunde entre ellos en la caída.
    for hip,foot in [(35,40-step),(23,18+step)]:
        polygon([(hip-6+x,35+y),(hip+5+x,36+y),(foot+3,56),(foot+5,61),
                 (foot+4,64),(foot-8,64),(foot-10,62),(foot-4,58)],MOSS)
        d.line([(foot-7,62),(foot-4,60),(foot-2,60)],fill=BONE,width=2)
        d.point((foot+1,62),fill=SAGE)
    body([(22,12),(31,8),(38,9),(43,16),(41,26),(38,34),(36,41),
          (29,46),(23,43),(16,34),(12,23)],MOSS)
    for i in range(3):
        line([(19+i,27+4*i),(25+i,30+4*i),(30+i,29+4*i)],"#454940")
    # Extremidad posterior con tres pliegues distales.
    body([(15,21),(19,25),(15,33),(12,36),(10,44),(6,48),(4,46),(6,37),(9,31)],SAGE)
    line([(7,38),(8,42),(6,45)],"#515748")
    # Capucha continua con la cresta escapular. Ojo único en un surco bajo.
    body([(8,15),(13,10),(22,9),(28,13),(26,22),(21,27),(14,25),
          (10,23),(5,24),(5,20)],SAGE)
    line([(7,19),(13,14),(20,13),(23,15)],BONE)
    line([(9,21),(14,19),(20,18)],INK,2)
    if lid:
        line([(10,21),(13,20),(14,20)],"#ecbd60",lid)
        d.point((12+x,20+y),fill=INK)
    line([(15,24),(20,23),(22,20)],"#505445")
    # Volumen distal, lona con el mismo borde irregular que los pliegues.
    wrist=(32+x+reach,min(58,45+y-reach//4))
    wx,wy=wrist
    polygon([(31+x,19+y),(40+x,20+y),(44+x,28+y),(wx+7,wy-3),
             (wx+3,wy+2),(wx-5,wy),(wx-8,wy-7),(29+x,29+y)],SAGE)
    polygon([(24+x,13+y),(28+x,14+y),(33+x,28+y),(42+x,24+y),
             (wx+6,wy-8),(wx-3,wy-3),(wx-8,wy-7),(26+x,25+y)],"#ab834f")
    d.line([(27+x,17+y),(31+x,31+y),(wx+1,wy-8)],fill="#dfb06b",width=2)
    d.line([(30+x,32+y),(wx-4,wy-7)],fill="#6f5740")
    d.arc((wx-4,wy-1,wx+8,wy+11),35,320,fill=INK,width=4)
    d.arc((wx-3,wy,wx+7,wy+10),40,315,fill=BRASS,width=2)
    d.point((wx-2,wy+3),fill="#eed197")
    # Bisel, patillas, aguja y conexión de cobre.
    line([(39,11),(45,13),(47,20),(44,23)],INK,3)
    line([(40,12),(44,14),(46,19)],BRASS)
    oval((26,2,42,17),BRASS)
    oval((28,4,40,15),BONE)
    line([(30,7),(31,7)],"#72594b")
    line([(38,8),(39,8)],"#72594b")
    line([(34,11),(31+max(-2,min(4,reach//2)),6)],INK)
    return im


def export():
    OUT.mkdir(parents=True,exist_ok=True)
    FRAMES.mkdir(parents=True,exist_ok=True)
    (FRAMES.parent/".gdignore").touch()
    sheet=Image.new("RGBA",(56*4,66*len(POSES)))
    resources=['[gd_resource type="SpriteFrames" format=3]', '',
               '[ext_resource type="Texture2D" path="res://assets/art_enm_02/confinado.png" id="sheet"]']
    animations=[]
    for row,(name,(ms,poses)) in enumerate(POSES.items()):
        frames=[]
        for col,pose in enumerate(poses):
            frame=draw_pose(pose)
            frame.save(FRAMES/f"{name}-{col}.png")
            sheet.paste(frame,(col*56,row*66))
            key=f"{name}_{col}"
            resources.extend(['',f'[sub_resource type="AtlasTexture" id="{key}"]',
                              'atlas = ExtResource("sheet")',f'region = Rect2({col*56},{row*66},56,66)'])
            frames.append('{"duration":1.0,"texture":SubResource("'+key+'")}')
        loop="true" if name=="reposo" else "false"
        animations.append('{"name":&"'+name+'","speed":'+str(1000/ms)+',"loop":'+loop+',"frames":['+','.join(frames)+']}')
    sheet.save(OUT/"confinado.png")
    resources.extend(['','[resource]','animations = ['+',\n'.join(animations)+']'])
    (OUT/"confinado.tres").write_text('\n'.join(resources)+'\n',encoding="utf-8")


if __name__ == "__main__":
    export()
