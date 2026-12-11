# MATNICHAN · candidata audiovisual v0.2

**Versión exportada:** `99e52de`. Abrir el ejecutable Windows o servir por HTTP la carpeta Web y abrir `index.html`. F5 en Godot 4.7.2 carga la misma partida desde `scenes/core/flujo.tscn`. Las exportaciones locales están en `MATNICHAN-entregas/INT-02-v0.2-99e52de`, junto a su [manifiesto SHA-256](SHA256SUMS.txt). Se verificaron la lectura y el CRC de cada archivo de los dos ZIP.

![Exterior jugable con la carta de Chanty](capturas/web-exterior.png)

## Recorrido

En el menú, **Jugar** abre la llamada. En el exterior, las flechas o la cruceta mueven al Ingeniero. El punto verde es su posición. Los números de la carta siguen los búnkeres de PRINCIPAL. Acercarse a la fachada y pulsar **E** o **Intro**. Al volver de cada instalación, Radio permite escuchar su transmisión y Mochila conserva los suministros recuperados. Tras Contención, **Restablecer estación** abre el diálogo final de Sintonía.

| Puerta de Chanty | Destino conectado | Centro mundial de la puerta |
|---|---|---|
| 1, este-sureste | Almacén · parejas | (1408, 210) |
| 2, suroeste | Laboratorio · deslizante | (−1454, 759) |
| 3, noroeste | Contención · dados | (−1168, −548) |

## Procedencia y conflictos

| Fuente | Archivos y decisión de integración |
|---|---|
| Candidata académica `8522b19` | Primer padre de esta rama. Permanecen el estado central, la mochila, las reglas y los controladores de los tres minijuegos de Nicolain. |
| PRINCIPAL `87b99af` · portado en `12968d1` | Los cuatro PNG coinciden por objeto Git. Se conservaron posiciones locales de los cuadrantes, escala 1,5, sólidos y tres zonas de acceso con formas, rotaciones y sesgo. Cámara limitada y suavizada, velocidad 150. La carta de 258×144 dibuja las mismas texturas y proyecta la posición del mismo cuerpo. Las llamadas de transición llegan al flujo central. El vídeo, los sprites externos, la fuente y el menú del prototipo quedaron fuera del portado. |
| #19 `9eabe16` y #29 `da8e2d9` · `60c53e4` | Biblioteca visual, retratos, tema, dial y flujo de partida. El registro de Sintonía consume el mismo `data/narrativa/mensajes.json` en ambos formatos exportados. |
| #28 `0ec694d` y #29 · `60c53e4` | Ocho archivos idénticos tienen una sola copia: tres de `assets/art_enm_02` y cinco de `scenes/arte/contencion`. El noveno compartido, `export_presets.cfg`, adopta los dos presets del juego completo de #29. Se conserva el maestro editable del jefe. |
| #27 `2b5650c` · `f739cf0` | Catálogo, procedencia, generadores, 14 WAV y 14 OGG. Los maestros permanecen fuera de la importación. |
| #30 `3b543d5` · `60c53e4` | La [especificación v1.0](../matnichan/04-arte.md) es el estándar oficial de esta candidata. Cartógrafo 24×40, Confinado 56×66 y exterior de Chanty. |
| INT-02 `e070d80` | Mezclador, buses y eventos. El menú y la mochila identifican los iconos de Game-icons.net, sus autores, la adaptación a PNG y CC BY 3.0. Desde el menú se puede abrir la licencia. [Fuentes individuales](../../assets/parejas/CREDITOS.md) |

El acta audiovisual de DIR-01 en `71d331e` aporta las decisiones, el catálogo y los pendientes de esta entrega.

## Contrato con Antigravity · AUD-02

El [controlador de partida](../../scripts/audio_partida.gd) utiliza el orquestador de Antigravity del [PR #36](https://github.com/popperbin/seriusgamemanisha/pull/36), revisión `bc44c12`. La biblioteca conserva 51 OGG y sus 51 maestros WAV. La partida comparte los buses Música, Ambiente, Radio y Efectos con los emisores de Nicolain.

| Contexto | Reproducción en la partida |
|---|---|
| Menú y créditos | Selector P1/P2/P3 y escucha de A/B/C. P1 inicia la sesión. Mateo conserva la decisión del tema oficial. |
| Exterior e instalaciones | Música y ambientes de exploración, Almacén y Laboratorio. La entrada a Contención da paso al combate del Confinado. |
| Cartógrafo e interfaces | Pasos, manipulación del medidor, gestos de interacción, foco de botones, confirmación, documentos y mochila. |
| Sintonía y final | Barrido, firmas de emisores, epílogo, respuesta del Refugio 07 y música de victoria o derrota. |

**Entrada para AUD-02.** El nodo `flujo.audio` emite `marca(evento, cuadro)`. Para pasos, observar `paso` en los cuadros 0 y 3 de la marcha, separados por 375 ms. Para el jefe, escuchar las marcas de la escena de actores: `contacto` en el cuadro 1 del ataque (+65 ms), `aro_suelo` en el cuadro 3 de caída (+360 ms). Reiniciar o retirar cancela la secuencia anterior. El nuevo turno mata el tween de la reacción pendiente. Al desmontar el encuentro se desmontan sus conexiones. El orquestador de Antigravity reproduce los acentos al recibir estas marcas. [Coordinación AUD-02](https://github.com/popperbin/seriusgamemanisha/issues/32)

## Evidencia y reproducción

| Comprobación | Resultado |
|---|---|
| Importación desde checkout independiente sin caché | Godot 4.7.2, salida 0. Presets de producción **Windows** y **Web**, GLES3 Compatibility. |
| Prueba P0 | Menú, inventario real de seis objetos, tarjeta, energía, radio, tres resultados del combate, llave y reinicio. |
| Regresión de arte y UI | Nueve estados, marcas de contacto y aro, impulso y retirada. Retratos, cierre visual y Refugio 07 sin rostro. |
| Recorrido de integración | Movimiento con acciones de entrada, tres puertas activadas con E, colisión frontal, 158 apoyos en el recorrido de prueba, Sintonía, epílogo y reinicio. El mismo ensayo llegó al final leyendo los recursos empaquetados de ambas exportaciones con el motor de escritorio. |
| Windows y navegador | El ejecutable x64 de `99e52de` dibujó el menú a 1280×720. El servidor local entregó la nueva versión Web por HTTP y se validó su PCK hasta el epílogo. La captura de Chrome corresponde al ensayo de menú, introducción y exterior de `9850f02`, anterior a AUD-02. |
| Prueba humana | Pendiente registrar duración, resultado y observaciones sobre los accesos y el balance sonoro. Chanty y Nicolain conservan la validación de sus frentes. |

[Menú del ejecutable](capturas/windows-menu.png) · [Mochila](capturas/mochila.png) · [Radio](capturas/radio.png) · [Combate](capturas/contencion.png) · [Final](capturas/victoria.png) · [Registro del recorrido](recorrido.txt)

Ejecutar desde la raíz del checkout:

```text
godot --headless --import
godot --fixed-fps 60 res://tests/p0_integracion.tscn
godot --fixed-fps 60 --script res://tests/arte_confinado.gd
godot --fixed-fps 60 --script res://tests/art_ui_revision.gd
godot --headless --fixed-fps 60 --script res://tests/int02_recorrido.gd
godot --headless --export-release Windows <directorio>/MATNICHAN-v0.2.exe
godot --headless --export-release Web <directorio>/index.html
```

Para repetir la prueba de recursos exportados, ejecutar el motor desde un directorio ajeno al proyecto con `--headless --fixed-fps 60 --main-pack <index.pck o ejecutable con PCK incrustado> --script <ruta absoluta al checkout>/tests/int02_recorrido.gd`. Para repetir las capturas P0, asignar `MATNICHAN_CAPTURAS_P0` a un directorio existente.

**Reversión.** Para volver a la entrega académica, utilizar los paquetes anteriores o abrir un checkout separado de `8522b19`. El PR de INT-02 es un borrador y la rama tiene historia lineal. Cambiar de paquete basta para regresar a la versión anterior.
