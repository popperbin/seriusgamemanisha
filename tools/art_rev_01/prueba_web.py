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
args = parser.parse_args()
destino = Path("docs/art-rev-01/capturas")
referencia = Image.open(destino/"menu.png").convert("RGB")
listo = threading.Event()
pagina = """<body style="margin:0"><canvas id="canvas" width="1280" height="720"></canvas>
<script src="index.js"></script><script>
const canvas = document.getElementById('canvas'), getContext = canvas.getContext.bind(canvas);
canvas.getContext = (tipo,config) => getContext(tipo,{...config,preserveDrawingBuffer:true});
const engine = new Engine({executable:'index',canvas,canvasResizePolicy:0});
engine.startGame().then(()=>setInterval(()=>canvas.toBlob(blob=>fetch('/cuadro',{method:'POST',body:blob})),2000));
</script>"""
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
            diferencia=ImageStat.Stat(ImageChops.difference(cuadro,referencia)).mean
            print("Diferencia media RGB del menú",diferencia,flush=True)
            if max(diferencia)<8:
                cuadro.save(destino/"menu-web.png")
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
    raise SystemExit("El navegador no produjo el menú esperado.")
