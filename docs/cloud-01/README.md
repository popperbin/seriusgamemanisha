# CLOUD-01 · MATNICHAN

Desde GitHub web, abrir **Actions → MATNICHAN · CLOUD-01**, elegir la ejecución de la rama y comparar su SHA con el de la candidata. En un PR se prueba el commit de la rama de origen. Los ZIP Web y Windows x64 y su SHA256SUMS están en el artefacto `paquetes-<SHA>`. `pruebas-<SHA>` contiene los logs por fase, la consola del navegador y capturas de menú, introducción y exterior a 1280×720. El trabajo Windows ejecuta el binario exportado en modo headless y conserva su log. La inspección gráfica de Windows sigue siendo manual.

## Auditoría y reproducción

La base es `cf9ffb7954b79f7d210706a568ee09da5a3c292a`. Se recuperaron del [PR #18](https://github.com/popperbin/seriusgamemanisha/pull/18) la receta Web, los nombres de plantillas y las dos huellas oficiales de 4.7.2. El instalador común verifica el editor Linux x86_64 y el TPZ, y extrae Web sin hilos (release y debug) y Windows x64. El SHA visible se genera en el HTML exportado. Los presets de la base incluyen el JSON narrativo y excluyen las pruebas de los paquetes entregables.

En Linux x86_64 hacen falta bash, Git, curl, tar, coreutils, zip/unzip, Python, las bibliotecas dinámicas de Godot y Chromium con WebGL 2. En un checkout limpio:

```bash
export GODOT_CI_BIN="$(mktemp -d)"
bash tools/cloud/install.sh
export PATH="$GODOT_CI_BIN:$PATH"
bash tools/cloud/build.sh
python3 -m venv /tmp/matnichan-browser
source /tmp/matnichan-browser/bin/activate
pip install playwright==1.58.0 Pillow==12.1.1
playwright install --with-deps chromium
bash tools/cloud/web-recorrido.sh
python tools/cloud/browser.py
```

Las pruebas exigen marcadores de fin y detectan errores de GDScript incluso cuando el motor sale con cero. Los avisos de recursos retenidos durante el cierre quedan en los logs. El recorrido INT-02 usa el mismo script de partida en Linux y en una exportación Web de diagnóstico con aserciones. El navegador también carga la exportación de entrega, pulsa Intro dos veces y contrasta las tres pantallas con las referencias de INT-02. El error medio RGB se calcula a 96×54, con límite de 22 sobre 255 y clasificación por la referencia más cercana. Esta comparación comprueba transiciones y composición general. Las capturas completas permiten revisar diferencias de detalle.

## Preview aislada

Usar un proyecto Vercel dedicado llamado **matnichan-desarrollo**, creado dentro de una cuenta y un plan ya autorizados. La entrada es el paquete Web validado de Actions, mediante el formato de salida estático de Vercel. Dejar desactivada la integración Git automática en este segundo proyecto para evitar despliegues duplicados. La publicación académica tiene su propio proyecto.

En GitHub, **Settings → Environments → desarrollo-preview**, definir el secreto `VERCEL_TOKEN` con acceso al proyecto y las variables `VERCEL_PROJECT_ID` y `VERCEL_ORG_ID`. En **Settings → Secrets and variables → Actions → Variables**, definir `MATNICHAN_PREVIEW=enabled`. Cada rama de desarrollo u homologación que contenga el workflow puede producir una Preview al recibir un push. La primera incorporación del workflow queda a criterio del equipo. El flujo comprueba nombre, ID y propietario antes de desplegar y valida el SHA servido en `/commit.txt`. La URL aparece en el resumen y en el entorno de la ejecución. Los PR externos ejecutan pruebas sin acceder a las credenciales de despliegue.

Para reproducir la prueba Web fuera de Actions, servir `build/web/` por HTTP. Las capturas y el paquete de diagnóstico quedan fuera del directorio que recibe Vercel.
