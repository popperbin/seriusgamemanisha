# MATNICHAN v0.2 · Estabilización académica

Base de producción `99e52de`. La corrección afecta a la cabecera y al dial de Sintonía cuando el emisor carece de frecuencia. En las dos primeras líneas del epílogo se ve el nombre del Ingeniero y el tipo de conversación. La tercera línea conserva la frecuencia 07.0 de Refugio 07. Los textos proceden del catálogo narrativo existente.

[Antes](antes.png) · [Ingeniero corregido](ingeniero.png) · [Respuesta de Refugio 07](refugio.png) · [Registro de pruebas en el proyecto](validacion.txt)

## Reproducción

Ejecutar desde la raíz de este commit con Godot 4.7.2 Compatibility. La prueba de audio mide muestras PCM en cada bus con el mezclador de la partida y el reloj real. En Windows se usó el controlador WASAPI.

```text
godot --headless --import
godot --fixed-fps 60 res://tests/p0_integracion.tscn
godot --headless --fixed-fps 60 --script res://tests/int02_recorrido.gd
godot --fixed-fps 60 --script res://tests/art_ui_revision.gd
godot --fixed-fps 60 --script res://tests/arte_confinado.gd
godot --audio-driver WASAPI --script res://tests/audio_partida.gd
godot --headless --export-release Windows <carpeta-Windows>/MATNICHAN.exe
godot --headless --export-release Web <carpeta-Web>/index.html
```

El manifiesto de la entrega acompaña a los dos ZIP y figura en la coordinación con Claude del [PR de cierre académico](https://github.com/popperbin/seriusgamemanisha/pull/38).
