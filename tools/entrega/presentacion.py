"""Genera docs/entrega/MATNICHAN-presentacion.pptx (editable). Uso, desde la raíz: python tools/entrega/presentacion.py"""
import io
import subprocess
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR as T
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt
from lxml import etree

RAIZ = Path(__file__).resolve().parents[2]
CAPTURAS = RAIZ / "docs/entrega/evidencias"
SALIDA = RAIZ / "docs/entrega/MATNICHAN-presentacion.pptx"
VERSION = "INT-04"
# Capturas reales del recorrido INT-04; las que no existen se toman de la evidencia de v0.2.
CAPTURAS_INT04 = RAIZ / "docs/int-04/capturas"
EQUIVALENCIAS = {"01-menu": "menu", "05-exterior": "exterior", "06-almacen": "almacen",
                 "11-transmision": "sintonia-r01", "14-contencion": "contencion", "18-refugio-07": "epilogo"}

FONDO, TEXTO, PANEL, TENUE = T.BACKGROUND_1, T.TEXT_1, T.BACKGROUND_2, T.TEXT_2
AMBAR, VERDE, OXIDO = T.ACCENT_1, T.ACCENT_2, T.ACCENT_3
TEMA = {"dk1": "1C211E", "lt1": "ECE4CF", "dk2": "2B342D", "lt2": "BBA982",
        "accent1": "E0AE5B", "accent2": "A1BF82", "accent3": "956449",
        "accent4": "697A73", "accent5": "984638", "accent6": "526B42",
        "hlink": "A1BF82", "folHlink": "BBA982"}

prs = Presentation()
ancho_viejo = prs.slide_width
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)


def preparar_tema():
    """Colores y fuentes en el tema: cambiarlos en PowerPoint actualiza toda la presentación."""
    maestro = prs.slide_master
    parte = maestro.part.part_related_by(RT.THEME)
    xml = etree.fromstring(parte.blob)
    esquema = xml.find(".//" + qn("a:clrScheme"))
    for nombre, valor in TEMA.items():
        nodo = esquema.find(qn("a:" + nombre))
        for hijo in list(nodo):
            nodo.remove(hijo)
        etree.SubElement(nodo, qn("a:srgbClr"), val=valor)
    for etiqueta, fuente in (("a:majorFont", "Bahnschrift"), ("a:minorFont", "Calibri")):
        xml.find(".//" + qn(etiqueta)).find(qn("a:latin")).set("typeface", fuente)
    parte._blob = etree.tostring(xml)
    mapa = maestro.element.find(qn("p:clrMap"))
    for clave, valor in (("bg1", "dk1"), ("tx1", "lt1"), ("bg2", "dk2"), ("tx2", "lt2")):
        mapa.set(clave, valor)
    maestro.background.fill.solid()
    maestro.background.fill.fore_color.theme_color = FONDO
    factor = prs.slide_width / ancho_viejo
    for dueno in [maestro, *maestro.slide_layouts]:
        for forma in dueno.placeholders:
            x, y, w, h = forma.left, forma.top, forma.width, forma.height
            forma.left, forma.top, forma.width, forma.height = int(x * factor), y, int(w * factor), h
    solo_titulo = maestro.slide_layouts[5]
    titulo = solo_titulo.placeholders[0]
    titulo.left, titulo.top, titulo.width, titulo.height = Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.95)
    estilo = maestro.element.find(qn("p:txStyles")).find(qn("p:titleStyle")).find(qn("a:lvl1pPr"))
    estilo.set("algn", "l")
    rpr = estilo.find(qn("a:defRPr"))
    rpr.set("sz", "3600")
    rpr.set("b", "1")
    for relleno in rpr.findall(qn("a:solidFill")):
        for hijo in list(relleno):
            relleno.remove(hijo)
        etree.SubElement(relleno, qn("a:schemeClr"), val="accent1")


def texto(d, x, y, w, h, parrafos, tam=18, color=TEXTO, negrita=False, centro=False, medio=False, vinetas=False):
    caja = d.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    marco = caja.text_frame
    marco.word_wrap = True
    marco.margin_left = marco.margin_right = marco.margin_top = marco.margin_bottom = 0
    if medio:
        marco.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, linea in enumerate([parrafos] if isinstance(parrafos, str) else parrafos):
        p = marco.paragraphs[0] if i == 0 else marco.add_paragraph()
        p.alignment = PP_ALIGN.CENTER if centro else PP_ALIGN.LEFT
        p.space_after = Pt(8)
        if vinetas:
            ppr = p._p.get_or_add_pPr()
            ppr.set("marL", str(Pt(18)))
            ppr.set("indent", str(-Pt(18)))
            etree.SubElement(ppr, qn("a:buChar"), char="•")
        r = p.add_run()
        r.text = linea
        r.font.size, r.font.bold = Pt(tam), negrita
        r.font.color.theme_color = color
    return caja


def panel(d, x, y, w, h, color=PANEL):
    forma = d.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    forma.fill.solid()
    forma.fill.fore_color.theme_color = color
    forma.line.fill.background()
    forma.shadow.inherit = False
    return forma


def tarjeta(d, x, y, w, h, titulo, cuerpo, tam=18, vinetas=False):
    panel(d, x, y, w, h)
    texto(d, x + 0.25, y + 0.22, w - 0.5, 0.45, titulo, 22, VERDE, True)
    texto(d, x + 0.25, y + 0.85, w - 0.5, h - 1.0, cuerpo, tam, vinetas=vinetas)


def numero(d, x, y, n, lado=0.5):
    circulo = d.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(lado), Inches(lado))
    circulo.fill.solid()
    circulo.fill.fore_color.theme_color = AMBAR
    circulo.line.fill.background()
    circulo.shadow.inherit = False
    marco = circulo.text_frame
    marco.margin_left = marco.margin_right = marco.margin_top = marco.margin_bottom = 0
    marco.paragraphs[0].alignment = PP_ALIGN.CENTER
    r = marco.paragraphs[0].add_run()
    r.text = str(n)
    r.font.size, r.font.bold = Pt(18), True
    r.font.color.theme_color = FONDO


def imagen(d, fuente, x, y, descripcion, w=None, h=None):
    if isinstance(fuente, Image.Image):
        memoria = io.BytesIO()
        fuente.save(memoria, "PNG")
        memoria.seek(0)
        fuente = memoria
    else:
        fuente = str(fuente)
    foto = d.shapes.add_picture(fuente, Inches(x), Inches(y),
                                Inches(w) if w else None, Inches(h) if h else None)
    foto._element.nvPicPr.cNvPr.set("descr", descripcion)
    return foto


def captura(nombre, caja=None):
    nueva = CAPTURAS_INT04 / f"{EQUIVALENCIAS.get(nombre, nombre)}.png"
    foto = Image.open(nueva if nueva.exists() else CAPTURAS / f"{nombre}.png")
    return foto.crop(caja) if caja else foto


def del_juego(ruta):
    datos = subprocess.run(["git", "show", f"HEAD:{ruta}"], cwd=RAIZ, capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(datos)).convert("RGBA")


def sprite(ruta, ancho, alto, escala):
    cuadro = del_juego(ruta).crop((0, 0, ancho, alto))
    return cuadro.resize((ancho * escala, alto * escala), Image.NEAREST)


def tabla(d, x, y, anchos, filas, tam=16, alto=0.5):
    t = d.shapes.add_table(len(filas), len(anchos), Inches(x), Inches(y),
                           Inches(sum(anchos)), Inches(alto * len(filas))).table
    for i, a in enumerate(anchos):
        t.columns[i].width = Inches(a)
    for f, fila in enumerate(filas):
        for c, valor in enumerate(fila):
            celda = t.cell(f, c)
            celda.fill.solid()
            celda.fill.fore_color.theme_color = AMBAR if f == 0 else PANEL
            celda.vertical_anchor = MSO_ANCHOR.MIDDLE
            celda.text = valor
            fuente = celda.text_frame.paragraphs[0].runs[0].font
            fuente.size, fuente.bold = Pt(tam), f == 0
            fuente.color.theme_color = FONDO if f == 0 else TEXTO


def diapositiva(titulo, notas):
    d = prs.slides.add_slide(prs.slide_layouts[5])
    d.shapes.title.text = titulo
    d.notes_slide.notes_text_frame.text = notas
    return d


preparar_tema()

# 1 · Portada
d = prs.slides.add_slide(prs.slide_layouts[6])
imagen(d, captura("14-contencion", (140, 45, 1140, 500)), 6.55, 1.7, "El Ingeniero frente al Confinado", w=6.3)
texto(d, 0.6, 1.2, 5.8, 1.0, "MATNICHAN", 66, AMBAR, True)
texto(d, 0.6, 2.3, 5.8, 0.6, "Última Señal", 34, VERDE)
texto(d, 0.6, 3.25, 5.4, 1.0, "Un videojuego serio sobre decidir cuando los recursos no alcanzan", 22)
texto(d, 0.6, 5.2, 5.8, 1.4, ["Mateo · Nicolain · Chanty",
                              "Diseño y Desarrollo de Videojuegos · Universidad de Caldas",
                              "11 de diciembre de 2026"], 16, TENUE)
d.notes_slide.notes_text_frame.text = ("MATEO · 20 s. «Somos Mateo, Nicolain y Chanty. Esto es MATNICHAN: Última Señal, "
                                       "un videojuego serio sobre decidir cuando los recursos no alcanzan.»")

# 2 · Problema
d = diapositiva("Problema y justificación",
                "MATEO · 40 s. «En una emergencia se decide con poco y con información dudosa, y casi nunca se ha "
                "practicado. Un juego deja equivocarse sin consecuencias.»")
tarjeta(d, 0.6, 1.6, 5.9, 3.7, "El problema", [
    "En una emergencia se decide con recursos limitados e información incompleta",
    "Los avisos automáticos no siempre dicen la verdad",
    "Las medidas básicas de preparación se conocen poco y casi nunca se practican"], 20, True)
tarjeta(d, 6.83, 1.6, 5.9, 3.7, "Por qué un videojuego", [
    "Permite equivocarse sin consecuencias reales y repetir",
    "El contenido aparece dentro de la acción, no en un texto aparte",
    "Deja una pregunta para conversar en el aula"], 20, True)
texto(d, 0.6, 5.85, 12.1, 0.9, "Si delegamos todas las decisiones en una máquina, ¿qué queda cuando falla?",
      26, AMBAR, centro=True, medio=True)

# 3 · Objetivos
d = diapositiva("Objetivos", "MATEO · 30 s. Leer el general. «Cada objetivo específico corresponde a una parte del juego.»")
panel(d, 0.6, 1.5, 12.1, 1.45)
texto(d, 0.9, 1.6, 11.5, 1.25, "Desarrollar un videojuego serio que permita practicar la toma de decisiones con "
      "recursos limitados y reconocer medidas básicas de preparación ante una emergencia", 23, medio=True)
for i, linea in enumerate(["Planificar el uso de agua, comida, salud y energía",
                           "Reconocer suministros de emergencia y para qué sirven",
                           "Resolver un problema espacial paso a paso",
                           "Valorar un riesgo y decidir cuándo gastar para mejorar la probabilidad",
                           "Distinguir un mensaje automático de una respuesta humana"]):
    numero(d, 0.65, 3.35 + i * 0.75, i + 1)
    texto(d, 1.4, 3.35 + i * 0.75, 11.2, 0.5, linea, 21, medio=True)

# 4 · Propuesta educativa
d = diapositiva("Propuesta educativa",
                "MATEO · 40 s. Recorrer la tabla. «El público que proponemos son jóvenes y adultos desde 14 años, en un aula.»")
tabla(d, 0.6, 1.55, [4.5, 5.0, 2.6], [
    ["Lo que hace quien juega", "Qué practica", "Dónde"],
    ["Decide si gasta o reserva sus recursos", "Planificación y priorización", "Todo el juego"],
    ["Forma parejas de suministros", "Reconocer qué sirve en una emergencia", "Almacén"],
    ["Reconstruye una credencial", "Resolución de problemas por pasos", "Laboratorio"],
    ["Gasta energía para mejorar su dado", "Valorar riesgo y probabilidad", "Contención"],
    ["Escucha transmisiones", "Distinguir un aviso automático de una respuesta", "Radio y final"]], 17, 0.58)
tarjeta(d, 0.6, 5.35, 5.9, 1.6, "Público", "Desde 14 años, en aula o taller: jugar y conversar", 17)
tarjeta(d, 6.83, 5.35, 5.9, 1.6, "Fundamento", "Juegos serios (Michael y Chen, 2006) · marco MDA (Hunicke et al., 2004) · consejos basados en guías de los CDC", 16)

# 5 · Concepto
d = diapositiva("El videojuego",
                "CHANTY · 30 s. «Exploras, entras a tres instalaciones, resuelves un desafío en cada una y cuidas cuatro recursos.»")
for i, paso in enumerate(["Explora el mapa", "Paga el coste y entra", "Resuelve el desafío",
                          "Recupera recursos y pistas", "Restablece la señal"]):
    numero(d, 0.65, 1.75 + i * 0.85, i + 1)
    texto(d, 1.4, 1.75 + i * 0.85, 3.5, 0.5, paso, 21, medio=True)
texto(d, 0.65, 6.2, 4.3, 0.8, ["Aventura 2D · un jugador", "Windows y navegador · Godot 4.7.2"], 16, TENUE)
imagen(d, captura("05-exterior"), 5.1, 1.6, "Exterior con supervivencia, mochila, radio y minimapa", w=7.65)

# 6 · Narrativa
d = diapositiva("Narrativa y ambientación",
                "MATEO · 40 s. «Una máquina sigue pidiendo ayuda años después. Descubrir que era una grabación es el final; "
                "que alguien conteste, la esperanza.» No contar quién contesta.")
texto(d, 0.6, 1.5, 6.6, 1.5, "«Restablezcan la conexión. No dejen que esta sea nuestra última señal.»", 27, VERDE)
for i, (titulo, cuerpo) in enumerate([
        ("SIA", "Una inteligencia artificial amable y comercial a la que la sociedad le delegó la vida diaria"),
        ("El Silencio", "La rivalidad con otra red, UTOPIA, terminó en catástrofe y todo se desconectó"),
        ("El ingeniero", "Años después repara una radio, oye la llamada y sale a buscar quién la envía")]):
    y = 3.25 + i * 1.25
    texto(d, 0.6, y, 2.0, 0.5, titulo, 22, AMBAR, True)
    texto(d, 2.65, y + 0.03, 4.5, 1.1, cuerpo, 17)
imagen(d, captura("11-transmision", (330, 110, 950, 590)), 7.55, 1.7, "Transmisión de SIA en la radio del juego", w=5.2)
texto(d, 7.55, 6.0, 5.2, 0.7, "Una región montañosa latinoamericana ficticia: humor de trámite, misterio y una esperanza pequeña", 15, TENUE)

# 7 · Personajes y arte
d = diapositiva("Personajes y dirección artística",
                "CHANTY · 30 s. Mostrar al Ingeniero, el Confinado y el mapa. «Pixel art en vista tres cuartos.» "
                "Los interiores son provisionales.")
panel(d, 0.6, 1.55, 3.4, 4.3)
imagen(d, sprite("assets/art_char_01/cartografo/acciones.png", 24, 40, 12), 1.35, 1.8, "Sprite del Ingeniero", h=3.2)
texto(d, 0.6, 5.15, 3.4, 0.6, "El Ingeniero · protagonista", 18, centro=True)
panel(d, 4.2, 1.55, 3.4, 4.3)
imagen(d, sprite("assets/art_enm_02/confinado.png", 56, 66, 8), 4.54, 1.9, "Sprite del Confinado", h=3.1)
texto(d, 4.2, 5.15, 3.4, 0.6, "El Confinado · quien cierra el paso", 18, centro=True)
imagen(d, captura("05-exterior", (300, 0, 1280, 720)), 7.8, 1.55, "Mapa exterior", w=4.95)
texto(d, 7.8, 5.3, 4.95, 0.6, "Exterior de Chanty, con fondos generados con IA", 16, centro=True)
for i, (nombre, valor) in enumerate([("Carbón", "252A25"), ("Oliva", "646E48"), ("Arena", "BBA982"),
                                     ("Óxido", "956449"), ("Verde SIA", "A1BF82")]):
    muestra = panel(d, 0.6 + i * 1.4, 6.25, 0.45, 0.45)
    muestra.fill.fore_color.rgb = RGBColor.from_string(valor)
    muestra.line.color.theme_color = TENUE
    texto(d, 1.12 + i * 1.4, 6.25, 0.9, 0.45, nombre, 14, TENUE, medio=True)
texto(d, 7.8, 6.25, 4.95, 0.6, "Retrofuturismo industrial · pixel art en vista 3/4", 16, TENUE, medio=True)

# 8 · Mecánicas
d = diapositiva("Mecánicas y experiencia",
                "NICOLAIN · 60 s. Parejas, rompecabezas, dados. «Gastar energía sube la probabilidad de ganar de 50 a 81 %. Esa es la decisión.»")
for i, (nombre, titulo, cuerpo) in enumerate([
        ("06-almacen", "Almacén · parejas", "Seis parejas. Cada una entrega un suministro y un consejo de emergencia."),
        ("12-laboratorio", "Laboratorio · rompecabezas", "Piezas deslizantes. Siempre tiene solución. Entrega la tarjeta del último búnker."),
        ("14-contencion", "Contención · dados", "El dado mayor quita 1 de 3 puntos de vida. Se puede gastar energía para sumar 1.")]):
    x = 0.6 + i * 4.1
    imagen(d, captura(nombre), x, 1.55, titulo, w=3.9)
    texto(d, x, 3.9, 3.9, 0.4, titulo, 20, VERDE, True)
    texto(d, x, 4.4, 3.9, 1.0, cuerpo, 16)
panel(d, 0.6, 5.65, 12.1, 1.3)
texto(d, 0.9, 5.75, 3.6, 1.1, "50 % → 81 %", 40, AMBAR, True, medio=True)
texto(d, 4.7, 5.75, 7.7, 1.1, "Probabilidad de ganar el combate sin impulso y con impulso en todos los turnos. "
      "Cuesta 5 de energía por turno: ahí está la decisión.", 18, medio=True)


def caja(d, x, y, w, h, titulo, detalle):
    panel(d, x, y, w, h)
    texto(d, x + 0.1, y + 0.12, w - 0.2, 0.4, titulo, 19, VERDE, True, centro=True)
    texto(d, x + 0.1, y + 0.55, w - 0.2, h - 0.6, detalle, 14, centro=True)


def linea(d, x1, y1, x2, y2):
    c = d.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.theme_color = TENUE
    c.line.width = Pt(2)


# 9 · Arquitectura
d = diapositiva("Arquitectura tecnológica",
                "NICOLAIN · 30 s. «Cada desafío es una escena que avisa su resultado con una señal. La partida coordina supervivencia, mochila y radio.»")
linea(d, 6.66, 2.65, 6.66, 3.2)
linea(d, 3.9, 3.75, 4.75, 3.75)
linea(d, 8.55, 3.75, 9.4, 3.75)
for x in (2.45, 6.66, 10.87):
    linea(d, 6.66, 4.35, x, 5.0)
caja(d, 4.75, 1.5, 3.8, 1.15, "Expedicion (autoload)", "Progreso, transmisiones y reinicio limpio")
caja(d, 4.75, 3.2, 3.8, 1.15, "jugabilidad.gd", "Exterior, supervivencia, mochila, radio y final")
caja(d, 0.6, 3.2, 3.3, 1.15, "Mapa exterior", "Emite acceso(id) en cada puerta")
caja(d, 9.4, 3.2, 3.3, 1.15, "mensajes.json", "Textos de la radio, separados del código")
caja(d, 0.6, 5.0, 3.7, 1.15, "Almacén", "Emite su resultado")
caja(d, 4.82, 5.0, 3.7, 1.15, "Laboratorio", "Emite su resultado")
caja(d, 9.02, 5.0, 3.7, 1.15, "Contención", "Emite su resultado")
texto(d, 0.6, 6.5, 12.1, 0.5, "Godot 4.7.2 · GDScript · renderizador Compatibility · exporta a Windows y Web", 16, TENUE, centro=True)

# 10 · Proceso
d = diapositiva("Proceso de desarrollo",
                "CHANTY · 30 s. «Prototipo, producto mínimo y una segunda versión con audio y arte. Cada tarea en su rama.»")
linea(d, 1.8, 2.15, 11.0, 2.15)
for i, (fecha, titulo, cuerpo) in enumerate([
        ("9 dic", "Concepto", "Identidad, mundo, diseño inicial y plan de trabajo"),
        ("10 dic · mañana", "Prototipos", "Pruebas de arte; parejas y rompecabezas"),
        ("10 dic · tarde", "MVP v0.1", "Mapa, tres desafíos y final integrados"),
        ("10 dic · noche", "Versión 0.2", "Arte, interfaz, radio, audio y créditos")]):
    x = 0.6 + i * 3.07
    numero(d, x + 1.2, 1.9, i + 1)
    texto(d, x, 2.65, 2.9, 0.4, fecha, 16, TENUE, centro=True)
    tarjeta(d, x, 3.15, 2.9, 2.2, titulo, cuerpo, 16)
texto(d, 0.6, 5.9, 12.1, 0.9, "Cada tarea en su rama, con revisión antes de integrar. Los minijuegos avisan su resultado por señales, "
      "así se construyeron en paralelo.", 19, centro=True, medio=True)

# 11 · Demostración
d = diapositiva("Demostración jugable",
                "NICOLAIN · 5 min. Pasar al juego (guion en 08-exposicion.md). Si el juego no abre, narrar con estas seis capturas.")
for i, (nombre, pie) in enumerate([("01-menu", "Menú"), ("05-exterior", "Exterior"), ("06-almacen", "Almacén"),
                                   ("12-laboratorio", "Laboratorio"), ("14-contencion", "Contención"),
                                   ("18-refugio-07", "La respuesta")]):
    x, y = 0.9 + (i % 3) * 3.95, 1.45 + (i // 3) * 2.9
    imagen(d, captura(nombre), x, y, pie, w=3.65)
    texto(d, x, y + 2.12, 3.65, 0.4, f"{i + 1} · {pie}", 16, TENUE, centro=True)

# 12 · Pruebas
d = diapositiva("Pruebas y resultados",
                "NICOLAIN · 30 s. «Pruebas automatizadas y recorridos sobre los ejecutables. Lo que falta: probarlo con usuarios.»")
tabla(d, 0.6, 1.6, [8.2, 3.9], [
    ["Prueba", "Resultado"],
    ["Cinco pruebas automatizadas del proyecto", "Superadas"],
    ["Recorrido completo sobre los datos de Windows y Web", "Llega al final en ambos"],
    ["Recorrido con ventana: victoria, derrota y reinicio", "Sin cierres inesperados"],
    ["Versión web en navegador (local), hasta el exterior", "Sin errores en consola"],
    ["Defecto visual detectado en el epílogo", "Corregido"],
    ["Prueba con jugadores", "Pendiente"]], 18, 0.6)
texto(d, 0.6, 6.2, 12.1, 0.7, "Sabemos que el juego funciona. Todavía no sabemos cuánto enseña.", 26, AMBAR, centro=True, medio=True)

# 13 · Equipo
d = diapositiva("Contribuciones del equipo",
                "MATEO · 40 s. Decir qué hizo cada uno y declarar el uso de IA sin esperar la pregunta.")
tarjeta(d, 0.6, 1.55, 3.9, 2.9, "Mateo", ["Dirección creativa", "Narrativa e identidad", "Aprobación y coordinación"], 19, True)
tarjeta(d, 4.7, 1.55, 3.9, 2.9, "Nicolain", ["Parejas y rompecabezas", "Combate con dados", "Mochila e inventario"], 19, True)
tarjeta(d, 8.8, 1.55, 3.9, 2.9, "Chanty", ["Mapa exterior", "Accesos a las instalaciones", "Cámara y movimiento"], 19, True)
texto(d, 0.6, 4.75, 12.1, 0.4, "Inteligencia artificial: la usamos de forma amplia y lo declaramos", 21, AMBAR, True)
tabla(d, 0.6, 5.25, [2.6, 9.5], [
    ["Herramienta", "Para qué"],
    ["Claude", "Documentación, narrativa, arte inicial y despliegue"],
    ["Astra", "Arte, interfaz, integración y pruebas"],
    ["Antigravity", "Música y efectos de sonido"],
    ["Otras", "ChatGPT como apoyo creativo · un generador de imágenes para los fondos"]], 14, 0.34)

# 14 · Conclusiones
d = diapositiva("Conclusiones y trabajo futuro", "MATEO · 30 s. «Tenemos un juego completo. El siguiente paso es saber si enseña.»")
tarjeta(d, 0.6, 1.55, 5.9, 3.5, "Lo que logramos", [
    "Un producto mínimo completo, con victoria y derrota",
    "Tres mecánicas distintas unidas por la gestión de recursos",
    "Un contrato de señales que permitió trabajar en paralelo"], 19, True)
tarjeta(d, 6.83, 1.55, 5.9, 3.5, "Lo que sigue", [
    "Probar con usuarios, antes y después de jugar",
    "Mostrar un resumen de aprendizaje al terminar",
    "Dar consecuencias al agua, la comida y la energía"], 19, True)
texto(d, 0.6, 5.45, 12.1, 0.7, "«Aquí refugio 07. Te escuchamos.»", 30, VERDE, centro=True, medio=True)
texto(d, 0.6, 6.35, 12.1, 0.4, "Jugar: matnichan.vercel.app   ·   Código: github.com/popperbin/seriusgamemanisha", 16, TENUE, centro=True)

assert len(prs.slides) == 14
datos = prs.core_properties
datos.title = "MATNICHAN: Última Señal"
datos.author = datos.last_modified_by = "Equipo MATNICHAN"
prs.save(SALIDA)
print(SALIDA)
