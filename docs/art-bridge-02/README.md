# ART-BRIDGE-02 · Puente de arte consolidado

Rama `infra/art-bridge-02`, creada desde `infra/art-bridge-01` (`0fc5d2a`). No toca escenas de Godot, el PR #47 ni la integración INT-04. Todo resultado queda en `pending_mateo`.

**Dictamen del piloto: ningún fotograma nuevo es apto.** El puente rechaza las tres fuentes disponibles por defectos medibles, sin encogerlas ni normalizarlas. Hacen falta originales nuevos del Confinado generados a la densidad del maestro, con el brazo de contacto dentro de la celda. [Comparativa](piloto/comparativa.png) · [vista previa animada](piloto/vista_previa.gif) · [informe A/B/C](piloto/informe.json) · [tolerancias](tolerancias.json)

## Fase 1 · Auditoría de lo que existe

| Componente | Estado verificado en el repositorio |
|---|---|
| PR #46 `0fc5d2a` (Astra) | Presente. Nueve herramientas MCP, SQLite, modo remoto con token. Revisado archivo a archivo. |
| PR #45 `b6c9a42` (maestros Sprint 1) | Presente. Maestro del Confinado 56×66, pivote (28,66), 12 tintes, sha256 `d3ea45c4…`. |
| DIR-02 `0d93324` | Presente. Sprite de combate `estudio-confinado.png` 56×66, copiado en [referencias](referencias) y verificado por hash en cada uso. |
| Validadores y contratos de AGY `ac68ffb` | **No existe en el remoto** (`git cat-file` falla; ninguna rama lo contiene). Bloqueo registrado. |
| Código `mcp_google_flow` de Antigravity | **No está en GitHub** (búsqueda de código: 0 resultados; sin ramas). Bloqueo registrado. |

Defectos de ART-BRIDGE-01 corregidos aquí:

1. **Validación circular.** `validate_sprite` comparaba la normalización consigo misma, así que todo resultado era «válido». Ahora C mide el resultado contra el maestro, DIR-02 y las tolerancias, sin volver a ejecutar B.
2. **Personaje encogido.** El piloto 01 redujo la hoja a 1/11 para que el brazo cupiera: el reposo quedó en 41 px frente a 55 del maestro. Ahora la escala es entera y común, se fija en el reposo de la misma hoja y no se reduce nunca para encajar.
3. **Sobrescritura.** `INSERT OR REPLACE` sobre `frames` perdía originales. Ahora cada importación crea una revisión; los binarios se guardan por hash, y unos disparadores de SQLite impiden cualquier UPDATE o DELETE.
4. **ART_BRIDGE_DB.** Antes, sin la variable fallaba con `KeyError`, aceptaba rutas relativas y creaba la base legible por todos. Ahora exige ruta absoluta fuera del repositorio y modo 600, con mensajes claros.
5. **Proveedor mezclado con el procesamiento.** Ahora los proveedores solo entregan originales; el procesamiento y la validación van en módulos aparte.

## Arquitectura

```
tools/art_bridge/
  server.py            MCP (Streamable HTTP, 127.0.0.1): 9 herramientas de 01 + 6 nuevas
  remote.py            HTTPS + token por miembro (hash sha256) + autor en la auditoría
  pilot.py             piloto reproducible con los originales reales
  artbridge/
    config.py          configuración segura (ART_BRIDGE_DB, ART_BRIDGE_PROVIDERS)
    store.py           SQLite v2: blobs por hash, revisiones inmutables, idempotencia,
                       versión optimista, cuotas, auditoría encadenada, migración desde v1
    providers.py       manuales (flow, imagegen, gemini), mock de pruebas, Google Flow deshabilitado
    imaging.py         medición en rejilla nativa (solo lectura)
    validate.py        etapa A (original) y etapa C (resultado)
    process.py         etapa B (fondo, rejilla, alfa binario, 12 tintes, pivote, escala entera)
    service.py         ciclo de vida y transacciones
    admin.py           operaciones solo humanas: verificar auditoría, rearmar un proveedor detenido
  tests/               33 pruebas con proveedores simulados, sin red ni consumo
```

Estados de un trabajo: `prepared → awaiting_upload ⇄ generating → assembled → pending_mateo`. Cada fotograma tiene revisiones con veredicto `rechazado_a | rechazado_b | rechazado_c | apto_revision_humana`. El atlas solo se construye con la última revisión apta de preparación y de ataque de contacto. El reposo es siempre el maestro aprobado y no se regenera.

## Validación en tres etapas

- **A · Original sin modificar.** Fondo separable, silueta no cortada, densidad de píxel, deriva cromática, halo de croma. A escala común mide alto frente al maestro, ajuste en la celda y masa. Comprueba también las anclas (manómetro, lona ocre, cobre del aro, ojo), la escala corporal por el manómetro, la orientación y los pies. Los defectos quedan registrados antes de tocar la imagen.
- **B · Procesamiento controlado.** Solo hace extracción de fondo, moda por bloque alineada a la rejilla y al apoyo, alfa {0,255}, cuantización a los 12 tintes, registro del pie trasero sobre el del maestro y escala entera. Si la figura no cabe, rechaza.
- **C · Resultado.** Comprueba dimensiones 56×66, alfa, tintes autorizados y fila de apoyo 65 (pivote 28,66). Compara alto con el maestro y con DIR-02, y revisa masa, anclas, manómetro, orientación y pies (trasero ≤2 px, delantero ≤3 px u ≤8 px con paso declarado). Al ensamblar, verifica además la coherencia entre fotogramas.

B y C se ejecutan aunque A rechace por anatomía, para que la revisión vea el resultado. El veredicto es siempre el de la primera etapa que falla. La aprobación artística es humana.

## Piloto del Confinado

| Candidato | Fuente | Escala | Veredicto | Motivo bloqueante |
|---|---|---|---|---|
| `confinado_preparacion_01` | Hoja ImageGen de ART-BRIDGE-01, celda central | 8 (reposo de la hoja a 8,11×) | rechazado_a | Manómetro 1,20× el del maestro (máx. 1,15). La figura entra en la celda con alto 0,95×, pies registrados y 12 tintes. |
| `confinado_ataque_contacto_01` | Misma hoja, celda derecha | 8 | rechazado_a | A escala común mide 76×54: el brazo sale 20 px de la celda. |
| `confinado_ataque_contacto_01` | ART-REV-02 test 1b (JPEG) | 16 (por manómetro) | rechazado_a | 62×55 a escala común; además 29 % de halo magenta. |

Avisos registrados: la hoja de ART-BRIDGE-01 dibuja 1,35× el detalle del maestro (píxel de 6 frente a la reducción ×8), por lo que la reducción engrosa rasgos.

**Qué falta para cerrar el piloto.** Hacen falta originales nuevos de las dos poses. Deben dibujarse con la referencia `docs/art-rev-02/sprint3/referencias_flow/confinado_maestro_8x_magenta.png` a ×8 exacto (celda de 448×528), con el manómetro del mismo tamaño y el puño de contacto dentro de la celda. Se puede acortar el alcance o adelantar el pie delantero, declarando el paso. La alternativa es que Mateo autorice una celda más ancha para el ataque, lo que cambiaría la tolerancia registrada. Con esos PNG, el procedimiento de abajo los valida en minutos.

## Instalación

Python 3.11 o posterior.

```sh
python -m venv ~/art-bridge-venv && . ~/art-bridge-venv/bin/activate
pip install -r tools/art_bridge/requirements-dev.txt
cd tools/art_bridge && pytest -q          # 33 pruebas, sin red
umask 077
export ART_BRIDGE_DB="$HOME/art-bridge/bridge.sqlite"   # absoluta, fuera del checkout
mkdir -p "$(dirname "$ART_BRIDGE_DB")"
python server.py                          # http://127.0.0.1:8765/mcp
python pilot.py                           # regenera docs/art-bridge-02/piloto
```

Una base de ART-BRIDGE-01 se migra sola al abrirla: sus trabajos quedan como `legacy_*` y sus fotogramas como `legacy_sin_validar`.

## Acceso remoto desde un host autorizado (sin el portátil de Mateo)

Requiere un host ya existente y autorizado por Mateo, con DNS y certificado TLS. No se contrata ni aprovisiona nada desde aquí.

1. Clonar la rama, instalar como arriba y crear `ART_BRIDGE_DB` en un volumen persistente.
2. Por cada miembro, generar un token en su máquina con `python -c "import secrets;print(secrets.token_urlsafe(32))"`. Cada miembro entrega solo `sha256` del token: `python -c "import hashlib,sys;print(hashlib.sha256(sys.argv[1].encode()).hexdigest())" TOKEN`. Con esos hashes se escribe `tokens.json` (`[{"name":"astra","sha256":"…"}]`, `chmod 600`) fuera del repositorio.
3. Exportar `ART_BRIDGE_AUTHORITY` (host:puerto que ve el cliente), `ART_BRIDGE_PORT`, `ART_BRIDGE_CERT`, `ART_BRIDGE_KEY`, `ART_BRIDGE_TOKENS_FILE` y `ART_BRIDGE_DB`, y ejecutar `python remote.py`. Sin certificado no arranca.
4. Comprobar desde fuera que una petición sin token recibe 401, y que con token se listan 15 herramientas. Cada operación queda auditada con el nombre del miembro (`get_audit_log`).

## Configuración de clientes MCP

Antigravity ([antigravity-mcp.json](antigravity-mcp.json)) y Gemini CLI usan Streamable HTTP con cabecera `Authorization: Bearer`. El token se guarda en el almacén de secretos del cliente o en una variable de entorno local, nunca en el repositorio. La documentación de Antigravity devolvió 403 desde este entorno: el nombre exacto de las claves (`serverUrl`/`headers`) está tomado de su formato publicado para servidores remotos y debe confirmarse en la primera conexión. La forma de Gemini CLI (`httpUrl`, `headers`) sí está documentada.

## Proveedores y cuotas

- **Manuales (producción):** `flow-manual`, `imagegen-manual`, `gemini-manual`. El operador genera en el producto con su cuenta y sube el PNG original sin reescalar, indicando recorte y referencia de escala.
- **Automáticos:** deshabilitados por defecto. Solo se habilitan con `ART_BRIDGE_PROVIDERS` (JSON con `enabled`, `daily_limit > 0` y `authorized_by`). La cuota se reserva antes de cada llamada. Ante `RESOURCE_EXHAUSTED` el proveedor se detiene y no se reintenta; solo se rearma con `python -m artbridge.admin rearm <proveedor>`. Un trabajo interrumpido vuelve a entrega manual al vencer su plazo o al reiniciar el servidor.
- **Google Flow:** el adaptador existe pero rechaza toda llamada. No hay vía oficial documentada para generar y descargar desde Flow por API. El código `mcp_google_flow` de AGY no se ha entregado, así que no se reutiliza nada. No se usan endpoints privados, cookies, automatización del navegador ni evasión de cuotas. Gemini API de pago sigue sin activar.

## Catálogo de capacidades

| Capacidad | Verificada | Evidencia |
|---|---|---|
| 9 herramientas de 01 + 6 nuevas por Streamable HTTP | Sí | `tests/test_mcp.py`; prueba manual con cliente MCP en 127.0.0.1 |
| Rechazo de: personaje pequeño, silueta cambiada, orientación, pivote, pies, accesorios, colores, transparencia, dimensiones, exceso de celda | Sí | `tests/test_validacion.py` |
| C no circular | Sí | `test_c_no_es_circular` |
| Historial sin sobrescritura, blobs y auditoría inmutables | Sí | `test_sin_sobrescritura`, `test_auditoria_encadenada` |
| Idempotencia y concurrencia (9 importaciones en 3 hilos sin perder revisiones) | Sí | `test_idempotencia`, `test_importaciones_simultaneas_no_pierden_revisiones` |
| Cuota agotada y RESOURCE_EXHAUSTED con parada | Sí, con proveedor simulado | `test_cuota_agotada`, `test_resource_exhausted_detiene` |
| Recuperación tras reinicio | Sí | `test_recuperacion_de_trabajos_interrumpidos` |
| Autenticación por miembro (401 sin token o con token erróneo) | Sí, en ASGI | `tests/test_remoto.py` |
| Configuración segura y migración desde v1 | Sí | `test_configuracion_segura`, `test_migracion_desde_art_bridge_01` |
| Servicio remoto HTTPS real | **No** | Falta un host autorizado, DNS y certificado |
| Conexión desde Antigravity Web | **No** | Requiere sesión de Antigravity; documentación inaccesible desde aquí |
| Generación automática con Flow | **No** | Sin vía oficial ni autorización |

## Bloqueos pendientes de acceso real

1. `ac68ffb` (validadores y contratos de AGY) no está en el remoto. Si se sube, se compara con estas tolerancias en una segunda pasada.
2. `mcp_google_flow` no se ha entregado. Antes de reutilizarlo hay que revisar si usa solo vías oficiales.
3. Faltan originales nuevos de preparación y ataque de contacto (ver el piloto).
4. Hace falta un host autorizado para el modo remoto y una prueba de conexión desde Antigravity.

## Restricciones respetadas

No se producen los 31 fotogramas del Confinado ni los 62 del Cartógrafo: el catálogo solo admite las dos poses piloto, y el Cartógrafo queda sin tolerancias. No se modifican escenas de Godot ni archivos del PR #47 o de INT-04, y no se fusionan ramas. No se activan servicios ni facturación, y no se guardan secretos en GitHub.
