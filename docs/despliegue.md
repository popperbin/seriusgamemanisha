# Despliegue web (DEPLOY-01)

**URL del juego: https://matnichan.vercel.app** — publica la última versión fusionada en `main`. No hay que instalar nada.

| Rama | Qué pasa al subir cambios |
|---|---|
| `main` | Vercel prueba, exporta y publica en producción. |
| `develop` | Integración. No se publica. |
| Las demás | No se publican. |

Publicar = fusionar un PR en `main`. Lo hace una persona del equipo.

El bloqueo de las otras ramas está en `vercel.json` y, además, en Vercel (las vistas previas del proyecto están desactivadas).

## Qué hace cada compilación

`vercel.json` ejecuta [`tools/web/build.sh`](../tools/web/build.sh):

1. Descarga Godot 4.7.2 y sus plantillas oficiales, y comprueba su huella SHA-256.
2. Escribe el commit en `config/version`; se ve abajo en el menú del juego ("Versión abc1234"). En el editor dice "Versión dev".
3. Importa el proyecto y ejecuta `tests/p0_integracion.tscn`.
4. Exporta a `build/web/` (`index.html`, `.js`, `.wasm`, `.pck`).

Si una prueba o la exportación falla, la compilación queda en error y **la web sigue mostrando la última versión que funcionó**. El motivo aparece en el registro del despliegue en Vercel.

## Repetir la compilación en tu equipo

Con Docker, desde la raíz del repositorio (PowerShell). Descarga cerca de 1,4 GB y trabaja sobre una copia:

```powershell
docker run --rm -v "${PWD}:/src:ro" public.ecr.aws/amazonlinux/amazonlinux:2023 bash -c "dnf install -y -q tar && mkdir /work && cp -r /src/. /work && rm -rf /work/.godot && cd /work && bash tools/web/build.sh"
```

## Volver a una versión anterior

**Rápido (segundos, sin tocar Git):** en [vercel.com](https://vercel.com/mavella/matnichan) → *Deployments* → en el despliegue de producción anterior, menú `⋯` → *Instant Rollback*. Comprueba el número de versión en el menú del juego. En el plan gratuito solo se puede volver al inmediatamente anterior.

Después de un rollback, Vercel **deja de publicar solo** los nuevos cambios de `main` hasta que se pulse *Undo Rollback* o se promueva un despliegue (`⋯` → *Promote*).

**Definitivo (cualquier versión):** revertir en Git el cambio defectuoso con un PR a `main`:

```bash
git checkout -b revertir main
git revert -m 1 <commit-de-la-fusión>
git push origin revertir
```

## Por qué compila Vercel y no GitHub Actions

Compilar en Vercel no necesita ningún token ni secreto: el proyecto está conectado al repositorio y listo. Con GitHub Actions habría que crear un token de Vercel y guardarlo en GitHub, y mantener dos sistemas. El precio es que cada compilación vuelve a descargar las plantillas de Godot (aun así tarda menos de un minuto). Si eso estorba, o si se quieren pruebas en cada PR, el mismo `build.sh` sirve en Actions.

## Costos

Proyecto `matnichan`, equipo `mavella`, plan Hobby (gratuito, uso no comercial). No hay variables de entorno ni credenciales en el repositorio.
