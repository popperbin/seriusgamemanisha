# INT-03 — Entrega de integración para Nicolain

Base funcional congelada: cf9ffb7954b79f7d210706a568ee09da5a3c292a (PR #40). Esta rama de revisión no es una nueva versión oficial.

## Fuentes incorporadas
- CLOUD-01 #43, 8f04a35ae7c750b30db217574838c91cb6989f3b: CI y exportaciones. [CI de origen](https://github.com/popperbin/seriusgamemanisha/actions/runs/48799851843).
- UI-REV-02 #41, 774ba5ae915d6a35634542408aa5d263fc3209df: biblioteca y cuatro escaparates, no sustituye interfaces oficiales. [Revisión](../ui-rev-02/README.md).
- DIR-02 #42, 48aa2ef8e6a3ff6bf612a6908feffa23735ff530: auditoría y contratos en borrador. [Índice](../dir-02/README.md).
- ART-REV-02 / AV-REV-01 #45, 165e947eec14d7657d3199e01e6ab7238ef9e6a3: originales, muestras, comparativas, auditoría audiovisual y [catálogo para Nicolain](../art-rev-02/CATALOGO-RECURSOS-NICOLAIN.md). Solo muestras pendientes de aprobación, no animaciones definitivas.

## Para Nicolain (@nikodecastro)
Descargar esta rama en un worktree separado, sin sobrescribir tu rama nicolain ni perder cambios locales:
```sh
git fetch origin
git worktree add --detach ../MATNICHAN-revision origin/integracion/v03-revision-nicolain
```
Abrir project.godot con Godot 4.7.2. Ejecutar godot revision/ui_rev_02/exterior.tscn y F1–F4. Confirmar foco, consulta por ranura, mochila llena/vacía, retorno con Esc, catálogo e IDs; revisar tus cambios de combate y dado frente a la base, sin portar reglas nuevas no aprobadas. Reportar resultados, SHA y diferencias. Probar P0 y recorrido INT-02 según documentación CLOUD-01. No modificar main, develop, despliegue académico ni ramas de otros colaboradores.

## Límites
La rama nicolain diverge de cf9ffb7; no se fusiona automáticamente. UI y arte siguen pendientes de aprobación de Mateo. CI del conjunto debe pasar antes de considerarlo candidato validado. Preview de Vercel sigue pendiente de credenciales en entorno desarrollo-preview; Claude puede configurarlo exclusivamente en matnichan-desarrollo, sin tocar producción ni compartir secretos en PR/chat. ART-REV-01 #37 permanece congelado.

## Recursos nuevos de Antigravity

Los 10 PNG de prueba (incluida una pose de ataque provisional), originales y comparativas están en `docs/art-rev-02/`. El directorio contiene `.gdignore`, por lo que Godot no los importa automáticamente. Copiar solo los PNG necesarios a un directorio de pruebas dentro de `res://`, con filtro Nearest, sin mipmaps; no sobrescribir arte oficial. Los ciclos completos del Cartógrafo y del Confinado, suministros restantes y VFX siguen pendientes. Consultar catálogo, pivotes y SHA-256 antes de integrar. La entrega no añade audio nuevo.
