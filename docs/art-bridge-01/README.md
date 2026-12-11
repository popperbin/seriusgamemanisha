# ART-BRIDGE-01 · Banco de producción y revisión

[Comparativa del piloto a ×4](piloto/revision.png) · [atlas nativo](piloto/atlas.png) · [manifiesto con prompt y huellas](piloto/manifest.json) · [original ImageGen](piloto/original.png).

**Dictamen del piloto: devolver a revisión visual.** Las tres poses conservan el manómetro inclinado, la lona ocre y la orientación hacia la izquierda. El brazo extendido hace que la misma escala en las tres celdas deje el reposo más pequeño que el maestro. El contacto centra la silueta completa y desplaza los pies hacia la derecha. Mateo debe decidir si se acorta el alcance en producción para recuperar la escala en las tres poses. El pivote contractual es el centro inferior (28,66); el atlas conserva una celda de 56×66 por pose. La identidad final y el registro de los pies requieren aprobación. Son muestras estáticas, con un fotograma por animación.

## Acceso comprobado el 11 de diciembre de 2026

| Ruta | Evidencia y alcance |
|---|---|
| Gemini CLI | La documentación oficial admite servidores MCP remotos con Streamable HTTP mediante httpUrl y headers. Es un cliente que puede consumir este puente. [Configuración](https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md) |
| MCP de Google | El catálogo oficial consultado enumera, entre otros, Workspace, Firebase, Cloud Run y servidores para bases de datos. Ninguna entrada consultada documenta generación **y descarga** de imágenes de Flow. El catálogo se presenta como selección; esta revisión no demuestra la inexistencia de otro producto. [Catálogo](https://github.com/google/mcp) |
| Gemini API | El SDK oficial documenta generate_images. Acceder requiere un proyecto autorizado y un modelo disponible. La cuota gratuita aplicable y el consumo facturable se determinan por proyecto, modelo y nivel de API. Se dejó la generación API sin activar. [SDK](https://github.com/googleapis/python-genai) · [Facturación](https://ai.google.dev/gemini-api/docs/billing) |
| Flow y Google AI Pro | Los créditos y límites de Flow pertenecen a la experiencia web del suscriptor. Una suscripción AI Pro por sí sola no concede saldo para ejecutar llamadas de Gemini API. Hay que comprobar el saldo del usuario en Flow y las condiciones vigentes en su región. No se fijan cifras. [Ayuda del plan](https://support.google.com/googleone/answer/16286513) |
| Antigravity Remote Agents | Esta máquina es Codex Cloud. Carece de una instancia de Remote Agents y de una sesión autorizada de Flow dentro de ella. Los sitios de documentación de Antigravity y Flow devolvieron 403 en el proxy de red. La compatibilidad del cliente web, el inicio de sesión interactivo y la recuperación de una descarga siguen sin verificar. [Antigravity](https://antigravity.google/docs/mcp) · [Flow](https://labs.google/flow/about) |

**Prueba de aceptación desde Antigravity Web.** En una sesión autorizada, configurar el endpoint HTTPS y su cabecera mediante el almacén de secretos del cliente. Enumerar las nueve herramientas y obtener el maestro. Desde el navegador de ese mismo agente, abrir Flow, comprobar que el usuario puede acceder y que la descarga normal de una imagen autorizada queda disponible al cliente. Si requiere login interactivo o la política bloquea la descarga, entregar el PNG manualmente. Registrar fecha, cliente, resultado y hash. Esta comprobación requiere a alguien con acceso a ese entorno.

## Ejecutar en un ordenador de la nube

Desde la raíz, instalar con Python 3.11+ en un entorno virtual:

```sh
python -m venv /tmp/art-bridge-venv
. /tmp/art-bridge-venv/bin/activate
pip install -r tools/art_bridge/requirements.txt
umask 077
export ART_BRIDGE_DB=/tmp/art-bridge.sqlite
python tools/art_bridge/server.py
```

El servidor de prueba escucha en 127.0.0.1:8765/mcp. Desde otra terminal del mismo entorno virtual, ejecutar `python tools/art_bridge/pilot.py` para reproducir el piloto sobre Streamable HTTP. El programa crea un trabajo nuevo y regenera los archivos de revisión. Para trabajo de equipo usar una ruta SQLite en un volumen persistente fuera del checkout.

**Modo remoto.** En un host existente autorizado, definir ART_BRIDGE_AUTHORITY (host público y puerto tal como lo envía el cliente), ART_BRIDGE_PORT, ART_BRIDGE_CERT y ART_BRIDGE_KEY (rutas del certificado y clave TLS), ART_BRIDGE_DB y ART_BRIDGE_TOKEN (secreto aleatorio con 32 caracteres o más). Iniciar `python tools/art_bridge/remote.py`. Usar HTTPS y Authorization: Bearer con ese secreto en cada petición a /mcp. Los miembros autorizados comparten los trabajos del taller. Los POST requieren Content-Length. La disponibilidad externa depende de DNS, certificado, puerto accesible y soporte de cabeceras en el cliente. No se ha aprovisionado alojamiento.

## Contrato de herramientas

1. list_art_jobs y get_generation_status consultan SQLite.
2. get_character_master devuelve PNG nativo y ampliación NEAREST ×4 en base64. Verifica el hash frente a las métricas de Sprint 1 del commit b6c9a42. Los tres rumbos del Cartógrafo usan 24×40 y pivote (12,40).
3. prepare_generation registra maestro, proveedor y prompt. submit_generation abre la entrega manual y devuelve sus instrucciones. Los tres adaptadores manuales identifican Flow, ImageGen y Gemini. El operador genera en el producto autorizado y conserva el original.
4. import_generated_image acepta una pose PNG en base64, su procedencia y una celda prealineada nativa o múltiplo entero. Convierte con NEAREST, limpia chroma magenta también en huecos internos, umbraliza alfa y ajusta la paleta al maestro. Admite corregir una pose hasta ensamblar el atlas. El piloto conserva el original, hash, recortes y escala común; otras hojas precisan sus propios recortes.
5. validate_sprite comprueba la reproducibilidad, paleta y alfa por normalización, el apoyo inferior, dimensiones y huella. La comprobación humana de identidad y postura es independiente.
6. build_sprite_atlas ensambla reposo, preparación y contacto en ese orden. publish_art_candidate entrega un ZIP con atlas, SpriteFrames, poses y manifiesto para Mateo. La ficha queda pendiente de revisión. Los cambios de estado y los binarios se guardan en la misma transacción. Repetir la publicación devuelve el mismo ZIP.
