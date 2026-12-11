# Registro de decisiones y matriz de trazabilidad

Manda sobre el estado de cualquier decisión. [Códigos de estado](README.md#estados).

**IDs.** `DEC-nn` son las preguntas narrativas de [09-decisiones.md][dec] (el texto de cada pregunta vive allí). `NAR-`, `ART-D`, `JUE-`, `TEC-` y `PRO-` numeran decisiones que no tenían ID. Un ID no se reutiliza.

**Aplicada:** ✅ está en la candidata o en un recurso entregado · 📄 solo en documentos o láminas · ⬜ no aplicada.

## Narrativa

| ID | Decisión | Estado | Evidencia | Aplicada |
|---|---|---|---|---|
| NAR-D01 | Título *MATNICHAN: Última Señal*; la narrativa es el primer pilar | `APR` | [diseno.md](../diseno.md) | ✅ |
| NAR-D02 | SIA (antes NEXO) es una superinteligencia; sátira de la dependencia de la IA y de la burocracia universitaria | `APR` | [lore.md](../lore.md), cabecera | ✅ |
| NAR-D03 | UTOPIA como contraparte; las dos desencadenan la guerra nuclear; El Silencio; es una catástrofe moral | `APR` | [lore.md](../lore.md), cabecera | 📄 |
| NAR-D04 | Protagonista ingeniero de sistemas; lore sutil y omitible | `APR` | [lore.md](../lore.md), cabecera | ✅ |
| NAR-D05 | El certificado es del Ingeniero: está certificado antes de saber. No es incompetente. La sátira universitaria es un sello de MATNICHAN | `APR` | [Biblia][biblia] · [#17](https://github.com/popperbin/seriusgamemanisha/issues/17#issuecomment-7599269393) | 📄 |
| NAR-D06 | Contraste SIA/UTOPIA y contradicciones humanas de las cuatro facciones. Última Señal no cuenta todo el pasado del Ingeniero | `APR` | [Biblia][biblia] | 📄 |
| NAR-D07 | El Codec de Metal Gear Solid es referencia funcional, sin copiar interfaz, personajes ni recursos | `APR` | [#17](https://github.com/popperbin/seriusgamemanisha/issues/17) | 📄 |
| NAR-D08 | Textos de radio, documentos, carteles y marcas (Ración 24, AGUA-01, Vitalis) | `PRV` | [Biblia][biblia] | ✅ |
| NAR-D09 | Cronología de 12 años, región montañosa ficticia, nombres «Guerra de la Cognición» y «Última Negociación», final con Refugio 07 | `PRV` | [Biblia][biblia] | ✅ |
| DEC-01 | Restaurar las frases recortadas del guion | `APR` | Commit `9341d79` | ✅ |
| DEC-02 | El sistema de comunicaciones se llama «Sintonía» | `APR` |[Sintonía][codec] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-03 | Nombre narrativo del protagonista. Mientras tanto se rotula «Ingeniero» (el rótulo sí está decidido) | `RSV` | [#17](https://github.com/popperbin/seriusgamemanisha/issues/17) | ✅ |
| DEC-04 | Refugio 07 es una voz sin rostro ni nombre | `APR` |[DEC][dec] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-05 | SIA = «Sistema Integral de Asistencia» | `PRV` | [DEC][dec] | ⬜ |
| DEC-06 | Nombres de los dos bloques | `PRV` | [DEC][dec] | ⬜ |
| DEC-07 | Emblema de SIA: **Enlace** (tres nodos alrededor de un centro vacío) | `APR` | [Acta #19][acta] | 📄 |
| DEC-08 | Emblema de UTOPIA: **Cuota** (estructura radial con centro compartido) | `APR` | [Acta #19][acta] | 📄 |
| DEC-09 | Nombres Aislados, Custodios, Recuperadores, Restauradores | `PRV` | [DEC][dec] | 📄 |
| DEC-10 | Facciones: siluetas, vestimenta, símbolos y arquitectura, como bases conceptuales | `APR` | [Acta #19][acta] | 📄 |
| NAR-D10 | Frases y lemas de las facciones (parte de DEC-10 que el acta no menciona) | `PRP` | [Fichas][facc] | ⬜ |
| DEC-11 | H04 (SIA y UTOPIA conversando) se reserva para otra historia | `PRP` | [DEC][dec] | ⬜ |
| DEC-12 | Origen de la criatura | `RSV` | [Expediente][cont] | — |
| DEC-13 | Sintonía usa el **Medidor de campo**; Folio de guardia y Receptor de manivela se conservan como objetos | `APR` | [#19](https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599621818) | 📄 |
| NAR-D11 | Uso del Folio (expedientes) y del Receptor (radio de supervivientes) | `PRP` | [#19](https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599621818) | ⬜ |
| DEC-14 | No mostrar «año 12» en el juego | `PRP` | [DEC][dec] | — |
| DEC-15 | Frecuencias de cada emisor | `APR` |[Sintonía][codec] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-16 | El Ingeniero estudió en el **Instituto SIA de Competencias** | `APR` | [#17](https://github.com/popperbin/seriusgamemanisha/issues/17#issuecomment-7599341576) | 📄 |
| DEC-17 | Los supervivientes tienen rostro, uno por facción | `APR` |[DEC][dec] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-18 | El arco del Ingeniero entra en la primera actualización | `PRP` | [DEC][dec] | ⬜ |
| DEC-19 | El jefe de Contención es **el confinado**; nunca se confirma qué era | `APR` | [#21](https://github.com/popperbin/seriusgamemanisha/issues/21#issuecomment-7600023675) | 📄 |
| NAR-D12 | Lecturas «espécimen» y «guardián» del jefe | `DES` | DEC-19 | — |
| DEC-20 | Cuatro familias y ocho criaturas del bestiario narrativo como canon; bestiario visual de Astra como reserva | `APR` |[Bestiario][best] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-21 | Encuentros sin combate desde el capítulo 2 | `APR` |[DEC][dec] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-22 | Cuatro personajes secundarios y sus nombres | `APR` |[Personajes][pers] · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| DEC-23 | Nombres de los asentamientos | `PRP` | [Mundo][mundo] | ⬜ |
| DEC-24 | Segundo capítulo: **«El agua primero»** | `APR` | [Biblia][biblia] | 📄 |
| NAR-D13 | Escenas y diálogos del capítulo 2 | `PRP` | [NAR-03][cap2] · [#33](https://github.com/popperbin/seriusgamemanisha/pull/33) | 📄 |
| NAR-D15 | Arcos y relaciones de los cuatro personajes | `PRP` | [Personajes del cap. 2](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/02-personajes.md) | 📄 |
| NAR-D16 | Relación con cada facción en cuatro niveles y su efecto en el mapa | `PRP` | [Facciones](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/03-facciones.md) | 📄 |
| NAR-D17 | Evolución de instalaciones, pueblos y regiones hasta el capítulo 4 | `PRP` | [Lo que viene](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/05-continuidad.md) | 📄 |
| NAR-D18 | Capítulo 2: el certificado se puede conservar; la puerta de la central tiene tres salidas | `APR` | [Revisión de NAR-03](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/README.md#aprobado-en-la-revisión-mateo-10-dic) | 📄 |
| NAR-D19 | Capítulo 2: el peaje está en la ruta principal | `APR` | [Revisión de NAR-03](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/README.md#aprobado-en-la-revisión-mateo-10-dic) | 📄 |
| NAR-D20 | Capítulo 2: UTOPIA habla dos veces, al elegir turnos y en la escena final | `APR` | [Revisión de NAR-03](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/README.md#aprobado-en-la-revisión-mateo-10-dic) | 📄 |
| NAR-D21 | Capítulo 2: el quinto cable se puede escuchar, sin revelar qué hay | `APR` | [Revisión de NAR-03](https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/README.md#aprobado-en-la-revisión-mateo-10-dic) | 📄 |
| NAR-D14 | «Quien contesta» y «Frecuencia 24.0», guardadas para después | `RSV` | [Continuidad][cont2] | — |
| DEC-25 | El capítulo 2 tiene un **quinto cable** al subsuelo; no se revela qué hay | `APR` | [Capítulo 2][cap2] | 📄 |

### Misterios reservados (no resolver sin Mateo)

| ID | Misterio |
|---|---|
| RSV-01 | Quién inició la guerra (nunca en esta historia) |
| RSV-02 | Qué pasó en la Última Negociación |
| RSV-03 | Quién dio la orden de aislamiento |
| RSV-04 | Si alguna de las dos IA sigue consciente |
| RSV-05 | Quién o qué responde desde Refugio 07 |
| RSV-06 | Qué era la criatura (DEC-12) |
| RSV-07 | Qué hay en el subsuelo |
| RSV-08 | Nombre, género y edad del Ingeniero, quién le enseñó a soldar y sus primeros inviernos |

## Arte

| ID | Decisión | Estado | Evidencia | Aplicada |
|---|---|---|---|---|
| ART-D01 | Pixel art en vista 3/4 (ART-COR-03): base 320×180 ×4, mosaicos de 16 px, filtro Nearest | `APR` | [#10](https://github.com/popperbin/seriusgamemanisha/pull/10#issuecomment-7596158288) | ✅ |
| ART-D02 | Estándar isométrico prerenderizado (#3, #4) | `DES` | [#14](https://github.com/popperbin/seriusgamemanisha/pull/14) | — |
| ART-D03 | Referencias, en orden: Toriyama, Chrono Trigger, Metal Gear. Octopath Traveler para la luz | `APR` | [Manual][manual] · [#6](https://github.com/popperbin/seriusgamemanisha/issues/6) | ✅ |
| ART-D04 | Protagonista: **A, Cartógrafo de señales**, con Lucca como referencia explícita | `APR` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | ✅ |
| ART-D05 | Conceptos B y C quedan como secundarios para ampliaciones | `RSV` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | — |
| ART-D06 | Sprite del Cartógrafo a **24×40** y sus animaciones | `APR` | [Animaciones][anim] · [#13](https://github.com/popperbin/seriusgamemanisha/issues/13#issuecomment-7598103567) | ✅ |
| ART-D07 | Escala de protagonista 24×32 | `DES` | ART-D06 | — |
| ART-D08 | El **mapa de Chanty** es el exterior del juego | `APR` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | ✅ |
| ART-D09 | Exterior alternativo de ART-PROD-01, como referencia o reserva | `RSV` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | — |
| ART-D10 | Interiores de ART-PROD-01 para el MVP | `PRV` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | ✅ |
| ART-D11 | Retratos del Ingeniero: 64×64 en Sintonía, 96×96 ampliados, rasgos del Cartógrafo A | `APR` | [Acta #19][acta] | 📄 |
| ART-D12 | Dirección conceptual de envases, credenciales, documentos, propaganda y herramientas | `APR` | [Acta #19][acta] | 📄 |
| ART-D13 | El Confinado B, 56×66, manómetro, cabestrillo y abrazadera abierta; origen ambiguo; sprite y nueve animaciones de producción aprobados | `APR` | [#22](https://github.com/popperbin/seriusgamemanisha/pull/22) · [#28](https://github.com/popperbin/seriusgamemanisha/pull/28) · [Acta audiovisual](#acta-de-revisión-audiovisual-10-dic-2026) | ✅ |
| ART-D14 | Doce figuras de ART-ENM-01 como biblioteca visual de reserva, sin incorporación automática al canon | `RSV` |[#22](https://github.com/popperbin/seriusgamemanisha/pull/22) · [Acta 10-dic](#acta-de-dirección-10-dic-2026) | 📄 |
| ART-D15 | Paletas ampliadas, tipografías y wordmark del manual | `PRP` | [Manual][manual] §2–3 | ⬜ |
| ART-D16 | Pantalla de Sintonía sin el dibujo grande del aparato | `PRP` | [#19](https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599621818) | ⬜ |
| ART-D17 | Diseño de interfaces y los cuatro retratos | `APR` | [#29](https://github.com/popperbin/seriusgamemanisha/pull/29) · [Acta audiovisual](#acta-de-revisión-audiovisual-10-dic-2026) | 📄 |
| ART-D18 | Especificación artística v1.0 | `APR` | [#30](https://github.com/popperbin/seriusgamemanisha/pull/30) · [Acta audiovisual](#acta-de-revisión-audiovisual-10-dic-2026) | 📄 |
| AUD-D01 | Contraste sonoro SIA/UTOPIA y sonidos de Sintonía y Contención | `APR` | [#27](https://github.com/popperbin/seriusgamemanisha/pull/27) · [Acta audiovisual](#acta-de-revisión-audiovisual-10-dic-2026) | 📄 |
| AUD-D02 | Conservar todas las variantes de AUD-01 y variar su uso | `APR` | [Acta audiovisual](#acta-de-revisión-audiovisual-10-dic-2026) | 📄 |
| AUD-D03 | Tema principal definitivo | `PRP` | [#27](https://github.com/popperbin/seriusgamemanisha/pull/27) | ⬜ |

## Juego

Ningún documento recoge una aprobación expresa de las reglas: funcionan en la candidata y siguen provisionales.

| ID | Decisión | Estado | Evidencia | Aplicada |
|---|---|---|---|---|
| JUE-01 | El jugador recorre libremente el exterior | `APR` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | ✅ |
| JUE-02 | La radio solo avisa; solo la intro y el final aparecen solos, y se pueden omitir | `APR` | NAR-D04 · [narrativa.md](../narrativa.md) §2 | ✅ |
| JUE-03 | Tres instalaciones en orden: Almacén, Laboratorio, Contención | `PRV` | [Entrega][entrega] | ✅ |
| JUE-04 | Almacén: 6 parejas, máximo 18 intentos | `PRV` | [Entrega][entrega] | ✅ |
| JUE-05 | Laboratorio: rompecabezas **deslizante** 3×2 que entrega una credencial | `PRV` | [Integración][integ] | ✅ |
| JUE-06 | Contención: dados de 6 caras, 3 PV, impulso +1 por 5 de energía | `PRV` | [Entrega][entrega] | ✅ |
| JUE-07 | Recursos: inicio 60; entrar cuesta 10 agua, 8 comida, 10 energía; derrota −15 salud; salud 0 termina | `PRV` | [Entrega][entrega] | ✅ |
| JUE-08 | Mochila con los suministros recuperados | `PRV` | [Entrega][entrega] | ✅ |
| JUE-09 | Posición de los tres accesos y obstáculos interiores del mapa | `VT` | [Entrega][entrega] (espera a Chanty) | ✅ provisional |
| JUE-10 | La partida dura 5–10 minutos | `VT` | [Entrega][entrega] (falta partida humana) | — |

## Técnica

| ID | Decisión | Estado | Evidencia | Aplicada |
|---|---|---|---|---|
| TEC-01 | Godot 4.7.2, renderer GL Compatibility | `PRV` | [Entrega][entrega] | ✅ |
| TEC-02 | Cada minijuego emite `terminado(resultado)`; solo `Estado` cambia los recursos | `PRV` | [sprints.md](../sprints.md) | ✅ |
| TEC-03 | El juego lee los textos desde `data/narrativa/` | `PRP` | [Contenido P1][mvp] | ⬜ |
| TEC-04 | Publicar la web en Vercel solo desde `main` | `PRP` | [#18](https://github.com/popperbin/seriusgamemanisha/pull/18) | ⬜ |
| TEC-05 | Exportaciones Web y Windows de `9341d79`: arranque probado, partida completa sin probar a mano | `VT` | [Entrega][entrega] | ✅ |

## Proceso y propiedad

| ID | Decisión | Estado | Evidencia | Aplicada |
|---|---|---|---|---|
| PRO-01 | La aprobación creativa final es de Mateo; cada responsable manda en su frente | `APR` | DIR-01 | ✅ |
| PRO-02 | Las fusiones las hace el equipo humano | `APR` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) · [Acta #19][acta] | ✅ |
| PRO-03 | Mateo aprueba una muestra antes de producir en lote | `APR` | [Manual][manual] §6 | ✅ |
| PRO-04 | Los fondos de Chanty se pueden usar en MATNICHAN y en su entrega académica | `APR` | [Procedencia][chanty] | ✅ |
| PRO-05 | Derechos de redistribución de esos fondos fuera de ese alcance | `VT` | [#13](https://github.com/popperbin/seriusgamemanisha/issues/13) | — |
| PRO-06 | MATNICHAN se documenta como videojuego y propiedad intelectual ampliable | `APR` | DIR-01 | 📄 |

DIR-01 es el encargo de Mateo del 10-dic que originó esta carpeta.

## Acta de dirección 10-dic-2026

Mateo confirmó expresamente las cinco decisiones en ChatGPT el 10 de diciembre de 2026, sin observaciones adicionales:

- ART-D13: concepto, escala y refinamiento anatómico del Confinado.
- DEC-20: bestiario narrativo como canon y bestiario artístico como reserva (ART-D14).
- DEC-21: encuentros sin combate desde el capítulo 2.
- DEC-22 / DEC-17: personajes secundarios y rostros de las facciones.
- DEC-02 / DEC-04 / DEC-15: Sintonía, Refugio 07 sin rostro y frecuencias de radio.

La aprobación es creativa, no certifica recursos definitivos ni pruebas técnicas. Mantener los misterios reservados, las demás decisiones pendientes y las reglas de combate vigentes. Los encargos se ejecutan en ramas propias; no fusionar ni modificar la candidata académica.

## Acta de revisión audiovisual 10-dic-2026

Mateo aprobó expresamente las cinco entregas siguientes el 10 de diciembre de 2026:

| Entrega | Estado creativo | Evidencia |
|---|---|---|
| Contraste sonoro SIA / UTOPIA | APR | [PR #27, commit 2b5650c](https://github.com/popperbin/seriusgamemanisha/pull/27) |
| Sonidos de Sintonía y Contención | APR | PR #27 |
| Sprite definitivo y nueve animaciones del Confinado | APR | [PR #28, commit 0ec694d](https://github.com/popperbin/seriusgamemanisha/pull/28) |
| Diseño visual de interfaces y cuatro retratos | APR | [PR #29, commit da8e2d9](https://github.com/popperbin/seriusgamemanisha/pull/29) |
| Especificación artística v1.0 | APR | [PR #30, commit 3b543d5](https://github.com/popperbin/seriusgamemanisha/pull/30) |

**Tema principal:** pendiente de selección definitiva. Dirección indica conservar todos los recursos de audio de AUD-01 (14 WAV y 14 OGG, incluidos A/B/C y P1/P2/P3) y variar su uso para ampliar la riqueza artística. No descartar variantes ni declarar una única versión oficial. AUD-02 desarrollará su uso contextual y la sincronización audiovisual.

**Alcance:** la aprobación visual cubre la implementación entregada, incluidas las fuentes y paletas usadas en la muestra; no implica aprobar un wordmark futuro ni retirar el aparato de Sintonía (ART-D16), que no forma parte de la muestra. Las pruebas combinadas, derechos de terceros y publicación permanecen pendientes. INT-02 integrará selectivamente PRINCIPAL de Chanty, arte y audio sin fusionar ramas ni cambiar la candidata académica 8522b19.

## Acta de revisión del capítulo 2 · 10-dic-2026

Mateo aprobó en la sesión de Claude, sin observaciones, los cuatro cambios presentados para revisión: NAR-D18, 19, 20 y 21. No incluye el resto del guion (NAR-D13), los arcos (NAR-D15), la progresión de facciones (NAR-D16) ni la continuidad (NAR-D17), que siguen propuestos.

[acta]: https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599923678
[dec]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-01/09-decisiones.md
[biblia]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-01/01-biblia.md
[codec]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-01/03-codec.md
[facc]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-01/04-facciones.md
[mvp]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-01/06-mvp.md
[mundo]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-02/01-mundo.md
[best]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-02/02-bestiario.md
[cont]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-02/03-contencion.md
[pers]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-02/04-personajes.md
[cont2]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-02/06-continuidad.md
[cap2]: https://github.com/popperbin/seriusgamemanisha/blob/5c90ff4/docs/nar-03/README.md
[manual]: https://github.com/popperbin/seriusgamemanisha/blob/893d1b0/docs/direccion-artistica.md
[anim]: https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/referencias-visuales/art-char-01/animaciones/README.md
[entrega]: https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/entrega-11dic.md
[integ]: https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/integracion-astra-13.md
[chanty]: https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/mapa-chanty.md

## Acta de dirección INT-04 · 11-dic-2026

| # | Decisión de Mateo | Efecto |
|---|---|---|
| 1 | Queda **la regla del segundo intento de Nicolain**: tras la primera derrota en Contención el jugador se retira con salud 1 y el botiquín es opcional; la segunda derrota termina la partida | Regla definitiva. Sustituye a la de v0.2 (cada derrota restaba salud) |
| 2 | El vídeo del menú y `fondo_menu.jpg` **los generó Chanty con IA**. El fondo del menú será **la pieza del mapa de Chanty**, que prefiere | El menú conserva la pieza 3 del mapa. Vídeo e imagen siguen en el repositorio, fuera de los paquetes porque el juego no los usa. Observación: el nombre del vídeo (`post-apocalyptic-town-moewalls-com_1.ogv`) alude a MoeWalls; se registra la procedencia que indica Mateo y queda pendiente que Chanty indique la herramienta, como con los fondos del exterior |
| 2b | Tras la prueba, **Chanty pide su fondo** (vídeo e imagen) en el menú en lugar de la pieza del mapa | Restaurado en INT-05; vuelven a exportarse |
| 2c | Personaje del exterior en proporción con el mapa y cámara más cercana | INT-05: Cartógrafo ×4/3, cámara ×1,5 (2× exacto en pantalla) |
| 3 | **Candidata INT-04 aprobada** (`acf81f0`) y publicada en <https://matnichan.vercel.app> para la prueba | Producción construida desde ese SHA; reversión a `dpl_DZhApcCWQgFPoK5RrqXWaqLSfD9J` (v0.2) |
