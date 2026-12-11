# 09 · Revisión de muestras de Astra y Antigravity (Fase 4)

Estado: **primera revisión hecha sobre UI-REV-02 (#41)**; faltan las muestras de personajes y audio. Esta es la lista de comprobación que Claude aplicará cuando Astra y Antigravity entreguen sus muestras, y el registro donde se anotan los hallazgos. Claude propone; Mateo decide.

## 1. Cómo se revisa

La revisión de UI-REV-02 está en [10](10-revision-ui-rev-02.md); la de retratos, iconos y paletas, en [11](11-comparativa-retratos-iconos-paletas.md).

1. **Lado a lado con la referencia original** (prevalece sobre su descripción, 02 §0).
2. **A tamaño real**: ×4 sobre el fondo real a 1280×720; después en escala de grises.
3. **Contra el canon**: [02 canon](../matnichan/02-canon.md), RSV-01 a 08 (no resolver misterios) y decisiones `APR`.
4. **Contra la experiencia narrativa**: ¿dice algo que el jugador aún no debe saber?
5. **Contra el contrato**: 03–06.

## 2. Lista de comprobación

### Identidad
- [ ] La silueta se reconoce sin rótulo (negro sólido).
- [ ] Rasgos no negociables presentes (04 §2–3). **Confinado: comparado con el sprite de combate de `0d93324`.**
- [ ] No se produjo por reconstrucción procedimental con polígonos.
- [ ] Paleta dentro de la del actor o de su facción; sin invadir el acento de otro actor.
- [ ] No hay referencia a IP ajena (Fallout, Vault Boy, Lucca…).

### Técnica de píxel
- [ ] Rejilla, pivote y alfa binario correctos.
- [ ] ≤ tope de tintas; sin colores intermedios de suavizado.
- [ ] Escala entera; ningún cuadro redimensionado.
- [ ] Procedencia completa.

### Canon y narrativa
- [ ] El Confinado no revela qué era (DEC-19, RSV-06).
- [ ] Refugio 07 sin rostro (DEC-04, RSV-05).
- [ ] SIA y UTOPIA distinguibles por forma (Enlace / Cuota) y centro vacío / compartido (INC-17).
- [ ] Ninguna pista resuelve RSV-01 a RSV-08.

### Audiovisual
- [ ] Cada animación nueva trae ficha de sincronía (06 §5).
- [ ] Las marcas existentes siguen en su cuadro.
- [ ] El audio no duplica los eventos de Nicolain.

### Experiencia
- [ ] Legible con efectos apagados.
- [ ] Foco de teclado visible; texto largo probado.
- [ ] Web (HTTP) y Windows.

## 3. Registro de hallazgos

| # | Muestra | Autor | Contradicción detectada | Con qué (canon / lenguaje / experiencia) | Gravedad | Estado |
|---|---|---|---|---|---|---|
| UI-01…UI-18 | UI-REV-02 (#41, `774ba5a`) | Astra | 18 hallazgos de coherencia, jerarquía y UX | Lenguaje / experiencia | 9 Mayores, 9 Menores, 0 Bloqueantes | Abierto — ver [10](10-revision-ui-rev-02.md) |
| H-01 | Sprite del Confinado en la candidata | Astra | No cumple la referencia obligatoria (sprite de combate de `0d93324`): postura, cabeza, lona, brazo, pantalón | Canon visual | Bloqueante para el nivel D | Abierto — [01 §3.2](01-auditoria.md#32-el-confinado--assetsart_enm_02confinadopng) |
| H-02 | `tools/arte/confinado.py` | Astra | Reconstrucción procedimental con polígonos | Directriz de producción | Mayor | Abierto: método prohibido para producción artística |
| H-03 | Sprite del Ingeniero en Sintonía, victoria, derrota y epílogo | Astra | Densidad de píxel distinta; clips de victoria/derrota sin usar | Lenguaje / UX | Mayor | = UI-12 y UI-03 |

**Gravedad:** *Bloqueante* (contradice un `APR`), *Mayor* (rompe el lenguaje), *Menor* (pulido).

## 4. Salida de la Fase 4

Tras la aprobación de Mateo: **manual artístico consolidado v1.0** (este paquete + las respuestas de [08](08-preguntas-mateo.md) + hallazgos cerrados), versionado como `docs/dir-02/` con tag y entrada en [08-decisiones](../matnichan/08-decisiones.md). Hasta entonces, esta carpeta es **0.x · borrador**.
