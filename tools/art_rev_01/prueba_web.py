"""Comparar el menú de la exportación Web con la captura P0 de escritorio."""
import argparse
import functools
import io
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

parser = argparse.ArgumentParser()
parser.add_argument("web", type=Path)
parser.add_argument("chrome", type=Path)
parser.add_argument("--muestras",action="store_true",help="Abrir el selector y contrastar la opción 56×66")
args = parser.parse_args()
destino = Path("docs/art-rev-01/muestras" if args.muestras else "docs/art-rev-01/capturas")
referencia = Image.open(destino/("contencion_56x66.png" if args.muestras else "menu.png")).convert("RGB")
listo = threading.Event()
pagina = """<body style="margin:0"><canvas id="canvas" width="1280" height="720"></canvas>
<script src="index.js"></script><script>
const canvas = document.getElementById('canvas'), getContext = canvas.getContext.bind(canvas);
canvas.getContext = (tipo,config) => getContext(tipo,{...config,preserveDrawingBuffer:true});
const engine = new Engine({executable:'index',canvas,canvasResizePolicy:0});
engine.startGame().then(()=>setInterval(()=>canvas.toBlob(blob=>fetch('/cuadro',{method:'POST',body:blob})),2000));
</script>"""
if args.muestras:
    pagina=pagina.replace("engine.startGame().then(", """function pulsar(x,y) {
        const rect=canvas.getBoundingClientRect();
        const evento={clientX:rect.left+x*rect.width/1280,clientY:rect.top+y*rect.height/720,button:0,bubbles:true};
        canvas.dispatchEvent(new MouseEvent('mousemove',evento));
        canvas.dispatchEvent(new MouseEvent('mousedown',{...evento,buttons:1}));
        setTimeout(()=>window.dispatchEvent(new MouseEvent('mouseup',evento)),90);
    }
    engine.startGame().then(()=>{
        setTimeout(()=>pulsar(530,490),1500);
        setTimeout(()=>pulsar(532,26),3000);
    }).then(""")
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_GET(self):
        if self.path != '/revision':
            return super().do_GET()
        self.send_response(200)
        self.send_header('Content-Type','text/html')
        self.end_headers()
        self.wfile.write(pagina.encode())
    def do_POST(self):
        if self.path!='/cuadro':
            return self.send_error(404)
        datos=self.rfile.read(min(8000000,int(self.headers['Content-Length'])))
        cuadro=Image.open(io.BytesIO(datos)).convert("RGB")
        if cuadro.size==referencia.size:
            delta=ImageChops.difference(cuadro,referencia)
            if args.muestras: delta=delta.crop((750,235,1000,516))
            diferencia=ImageStat.Stat(delta).mean
            print("Diferencia media RGB",diferencia,flush=True)
            if max(diferencia)<(1 if args.muestras else 8):
                cuadro.save(destino/("contencion-web.png" if args.muestras else "menu-web.png"))
                listo.set()
        self.send_response(204)
        self.end_headers()

server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(args.web)))
threading.Thread(target=server.serve_forever,daemon=True).start()
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
    browser=subprocess.Popen([str(args.chrome),'--headless=new','--mute-audio','--disable-background-timer-throttling','--disable-renderer-backgrounding','--window-size=1280,820','--user-data-dir='+perfil,f'http://127.0.0.1:{server.server_port}/revision'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        listo.wait(65)
    finally:
        browser.terminate()
        browser.wait(timeout=15)
        server.shutdown()
if not listo.is_set():
    raise SystemExit("El navegador no produjo la captura esperada.")
