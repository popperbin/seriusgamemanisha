# Diseño de audio · contexto para Antigravity

Responsable: **Antigravity** (autoridad operativa). Aprueba: Mateo.

**Estado:** AUD-01 entregada ([#27](https://github.com/popperbin/seriusgamemanisha/pull/27)). Mateo aprobó el contraste SIA/UTOPIA y los sonidos de Sintonía y Contención ([acta](08-decisiones.md#acta-de-revisión-audiovisual-10-dic-2026)). El tema principal sigue sin elegir y se conservan todas las variantes. Sigue [AUD-02](https://github.com/popperbin/seriusgamemanisha/issues/32). Abajo, el contexto narrativo.

## El mundo en un minuto

La gente delegó su vida en **SIA**, una IA amable y comercial. Su rival, **UTOPIA**, planificaba por todos. Hubo guerra y llegó **El Silencio**. Doce años después, un ingeniero repara una radio y oye a SIA pidiendo que restablezcan la conexión. Al final descubre que era una grabación; entonces habla él, y alguien contesta.

**El sonido es parte de la trama:** una llamada que se repite, y una voz humana que la rompe.

Tono: misterio, melancolía, humor negro burocrático, una esperanza pequeña. Región montañosa latinoamericana ficticia: laderas húmedas, túneles, hidroeléctricas, hormigón y maquinaria analógica.

## Las voces

| Emisor | Frecuencia | Personalidad | Idea sonora |
|---|---|---|---|
| SIA | 88.0 | Amable, de trámite. Nunca amenaza | Firma de tres notas cálidas, de anuncio, que acaba inquietando (SON-02) |
| Módulo local | 88.4 | Cumple protocolos sin nadie a quien servir | Versión degradada de SIA |
| UTOPIA | 24.0 | Plural, serena, calculada | Simétrica y regular; distinta de SIA sin depender del color ni del volumen |
| Emergencia | 55.5 | Retransmisor | Tono funcional |
| Señal desconocida | — | Quizá alguien | Estática fuerte |
| Supervivientes | — | Personas | Voz sucia, grabación casera |
| Refugio 07 | 07.0 | Alguien responde | Parece humana; nada lo confirma |
| Ingeniero | — | Habla poco, como quien diagnostica una avería | — |
| Recuerdos | — | Sin emisor | **Silencio** |

## Momentos que importan

| Momento | Emoción | Nota |
|---|---|---|
| Intro: la llamada | Urgencia y esperanza | Debe poder reconocerse cuando vuelva en el epílogo |
| Primer regreso: SIA aprueba un pedido imposible | Humor negro | Firma de SIA |
| Señal desconocida | ¿Hay alguien? | |
| Contención: entrada | Amenaza | Altavoz que anuncia la cena (pista propuesta) |
| El confinado | Miedo primero; después, otra cosa | **No debe sonar claramente humano** |
| Epílogo: «Era una grabación» | Vacío, y luego decisión | Silencio antes de la voz |
| Refugio 07 contesta | Esperanza sin certezas | Lo contrario de un final triunfal |
| Capítulo 2: la central enciende | Alegría que se corta | Al reconectar suena la melodía de SIA y atrae a la jauría: la firma tiene que servir también como timbre de comida |

Detalle por evento: [ruta de revelaciones](https://github.com/popperbin/seriusgamemanisha/blob/36d4fd7/docs/nar-01/02-ruta.md). Textos: [mensajes.json](https://github.com/popperbin/seriusgamemanisha/blob/36d4fd7/data/narrativa/mensajes.json).

## Lugares

| Lugar | Carácter |
|---|---|
| Exterior | Viento, ladera húmeda, metal lejano, naturaleza que recupera terreno |
| Almacén | Ámbar: encierro, estanterías, abastecimiento |
| Laboratorio | Verde y azul: equipos que aún funcionan |
| Contención | Rojo: alarma, compuertas, algo que respira |
| Estación central | Radio, cableado; el final |

## Reglas

Firmes: el texto siempre es visible y **nada depende solo del sonido**; la radio nunca interrumpe un minijuego; material original o con licencia que permita redistribuir (preferir CC0), registrado en [11](11-derechos.md); no imitar los tonos del Codec de Metal Gear; el audio no revela ningún [misterio reservado](08-decisiones.md#misterios-reservados-no-resolver-sin-mateo).

Técnicas: OGG Vorbis, 44,1 kHz, efectos cortos en mono, Godot 4.7.2, debe funcionar en la exportación Web. Efectos de aviso de menos de 1,5 s.

## Lo que ya hay

Todo CC0. [Créditos](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/assets/CREDITOS.md#sonido-assetsaudio).

| Dónde | Archivos |
|---|---|
| En la candidata | `interfaz/cambio`, `juego/acierto`, `dado`, `error`, `impacto_golpe`, `impacto_metal`, `derrota`, `victoria_cartas` |
| Solo en la rama de arte (#12) | `interfaz/clic`, `pasar`, `juego/carta_voltear`, `cartas_barajar`, `ambiente/estatica_radio`, `fabrica_bucle`, `tension`, `musica/victoria` |

La candidata no tiene música ni ambiente.

## Qué falta

| ID | Recurso | Prioridad |
|---|---|---|
| SON-01 | Estática de mensaje nuevo (ya existe el archivo; falta integrarlo) | P1 |
| SON-02 | Firma de SIA, menos de 1,5 s, mono | P2 |
| SON-03 | Barrido de dial, menos de 1 s, mono | P2 |
| — | Identidad musical: motivo de MATNICHAN, contraste SIA/UTOPIA, tema del epílogo | Sin ID |
| — | Ambiente por lugar y sonido del confinado | Sin ID |

## Primera entrega pedida

Entregada en [#27](https://github.com/popperbin/seriusgamemanisha/pull/27). La siguiente es [AUD-02](https://github.com/popperbin/seriusgamemanisha/issues/32): uso de cada variante según el momento y sincronía con las animaciones.

## Capítulo 2

No hay que esperarlo para probar el capítulo. Sonidos que pedirá: la firma de SIA como timbre de la jauría, un timbre lejano, la turbina, el quinto cable y un motivo por personaje ([lista](https://github.com/popperbin/seriusgamemanisha/blob/36d4fd7/docs/nar-03/06-recursos.md#sonido--antigravity)).
