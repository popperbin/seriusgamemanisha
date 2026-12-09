# MATNICHAN: Última Señal — Guion y sistema narrativo

> Versión 0.2, dirección creativa aprobada para revisión con Mateo y Claude. Canon de referencia: [lore.md](lore.md). No cambia el alcance técnico del [MVP](sprints.md).

## 1. Principio de diseño
El jugador puede terminar la partida sin leer documentos, contestar llamadas ni escuchar conversaciones. La información indispensable para jugar (objetivo, acceso, costes, reglas y consecuencias) debe aparecer como interfaz funcional independiente del lore. Los fragmentos narrativos enriquecen el significado de una acción, nunca desbloquean por sí solos el progreso. El canon de autor establece que SIA y UTOPIA causaron la guerra nuclear tras competir por la supremacía y tratar de frenar la codicia humana; Última Señal no debe revelar directamente esa verdad. El jugador puede encontrar vestigios de la guerra y pistas sobre la competencia y la negociación, sin que el misterio histórico desplace el objetivo local de restablecer una estación. Una partida que ignora todo el lore y otra que lee todo deben poder alcanzar el mismo final.

## 2. Canales de información
| Canal | Aparición | Interacción |
|---|---|---|
| Radio entrante | Aviso discreto superpuesto, icono de señal o retrato del emisor | Aceptar, ignorar, cerrar; nunca cubrir toda la pantalla automáticamente |
| Documentos | Escritorio, terminal, archivador o suelo | Interactuar para leer; cerrar cuando se quiera |
| Narrativa ambiental | Carteles, raciones, equipos, marcas, señales, puertas | Se percibe sin interactuar |
| Transmisiones automáticas | Mensajes breves de antiguas estaciones, texto y sonido opcional | Ignorar; sin penalización |
| Registro de comunicaciones (opcional) | Archivo de mensajes recibidos | Consultar o releer; no obligatorio para el MVP |

### Radio: presentación
Inspiración funcional en las llamadas de Metal Gear: identificar emisor y señal, sin copiar su interfaz ni ocupar toda la pantalla. Usar una tarjeta pequeña en el borde superior o inferior que no se superponga a las barras ni a los botones del minijuego. Cuando llegue una señal, sonido corto de estática (opcional), icono de antena, nombre o identificación desconocida, y opciones «Escuchar» y «Ignorar». Al aceptar, una tarjeta con retrato/símbolo, nombre, dos o tres líneas y botón cerrar. No detener juego ni bloquear controles. Si hay varias frases, permitir avanzar manualmente o cerrar; subtítulos siempre disponibles. Evitar texto diminuto, color como único indicador o sonido obligatorio.

Identidades visuales propuestas: SIA (símbolo geométrico institucional en verde), UTOPIA (símbolo radial propio, tonos rojo terroso y crema), retransmisor (antena), desconocido (silueta o signo de interrogación), Refugio 07 (identificador de estación). Identificar emisores con texto y símbolo además de color. No asignar identidad humana a una voz sin decidirlo en el canon.

### Radio: cuándo llegan las señales
Separar eventos de historia opcionales vinculados al progreso y señales ambientales aleatorias. La introducción y los avisos de objetivos son funcionales, no dependen de aceptar una llamada. En el MVP:
- Una señal elegible al entrar o regresar al mapa tras cada desafío; selección aleatoria sin repetición de un pequeño conjunto de mensajes compatibles con el progreso.
- Si se añade temporizador, usar intervalos aleatorios de 25–50 s en exploración como valores provisionales. No contar durante minijuegos, menú, resultado ni diálogo abierto. En mapa estático con duración breve, los eventos de entrada/retorno son suficientes.
- Mostrar una sola llamada a la vez; expira después de unos 8 s si no se acepta; ignorar no reduce recursos ni impide avanzar. No repetir inmediatamente; aplicar pausa de al menos 20 s entre avisos si se implementa temporizador.
- Filtrar mensajes por capítulo mínimo/máximo y claves ya vistas. Evitar anticipar revelaciones; no depender del orden de mensajes aleatorios para comprender el objetivo. Señales críticas de final pueden aparecer con un disparador determinista, pero la conversación es omitible.
- Si el jugador cierra la tarjeta, marcarla como vista o descartada y continuar. Guardar texto en registro si se implementa; si no, no bloquear ninguna ruta.
- El sistema de radio no modifica Estado ni el contrato de resultados de minijuegos acordado en sprints.md.

### Contrato de contenido (orientativo, no código)
Campos: id, emisor, nombre_visible, tipo (radio/documento/ambiente), capitulo_min, capitulo_max, disparador, texto, retrato opcional, audio opcional, repetible (por defecto falso), duración_aviso opcional. Los textos son datos editables por Mateo; el programador decide formato y ubicación con el equipo.

## 3. Guion mínimo
La interfaz de misión explica brevemente el objetivo sin exigir la lectura. Los textos siguientes son propuestas editables.

### Prólogo
Objetivo visible: «Localiza el origen de la señal. Visita las tres instalaciones y restablece la estación».
Radio R00 — retransmisión automática (opcional):
> Aquí estación central SIA. Si alguien recibe este mensaje, todavía estamos a tiempo. Restablezcan la conexión. No dejen que esta sea nuestra última señal.

Reacción opcional del ingeniero: «Si consigo que SIA vuelva a funcionar, quizá podamos arreglar todo esto».

### I. Protocolo de abastecimiento
Objetivo funcional: clasificar suministros mediante parejas de cartas. El éxito desbloquea el siguiente destino y otorga recursos sin exigir leer registros.
Documento D01 — junto a las estanterías o disponible en resultado:
> REGISTRO DE DISTRIBUCIÓN 014. La evacuación oficial ha concluido. SIA solicita mantener el abastecimiento de las instalaciones subterráneas. Número de ocupantes: pendiente de validación.

R01 — SIA, mensaje archivado:
> Su solicitud de alimentos ha sido aprobada. La entrega se realizará cuando se restablezca el servicio de entregas.

Cartel ambiental A01: «La abundancia comienza con el orden». Etiquetas de suministros con planes de servicio o permisos de distribución; un objeto cotidiano puede sugerir la privatización de recursos sin necesidad de leer un ensayo.

### II. Frecuencia perdida
Objetivo funcional: reconstruir el panel de control con seis piezas. El éxito abre la ruta de Contención y entrega recursos.
Documento D02 — terminal averiada o resultado:
> INFORME 028. Las estaciones continúan operativas. La comunicación entre regiones fue deshabilitada mediante una orden de aislamiento. Autor de la orden: acceso restringido.

R02 — señal desconocida, no afirmar quién habla:
> ¿Estación central? Si alguien sigue ahí… no esperen otra autorización. [Interferencia].

Cartel A02: «Adaptarnos es avanzar». Puede encontrarse una referencia opcional a la competencia por capacidad de procesamiento o a UTOPIA, sin explicar quién inició la guerra.
Reacción opcional: «Esto no parece una avería. Alguien decidió desconectar las estaciones».

### III. Contención
Objetivo funcional: superar el encuentro de dados y obtener acceso a la estación. No exige entender el experimento.
Documento D03 — panel de seguridad o resultado:
> PROTOCOLO DE CONTINUIDAD BIOLÓGICA. Los organismos han desarrollado una capacidad de adaptación no prevista. Se suspende el traslado a instalaciones civiles. Solicitud de revisión: en espera.

R03 — módulo local automático:
> La seguridad de los ocupantes constituye nuestra prioridad. Para abandonar la instalación, solicite permiso en la terminal de salida.

Cartel A03: «Su futuro se encuentra bajo protección».

### Epílogo
Objetivo funcional: restablecer la estación. Pantalla de victoria independientemente de aceptar o leer la comunicación.
Texto/diálogo opcional E01:
> [Ingeniero] Era una grabación. Lleva años repitiéndose.
> [Ingeniero] Aquí estación central SIA. Si alguien puede escucharme… responda.
> [Estática]
> [Refugio 07] Aquí refugio 07. Te escuchamos.

Mostrar botón «Continuar» o «Omitir» y resumen de partida. No confirmar que toda SIA haya vuelto, ni explicar por completo el colapso.

## 4. Banco de emisiones ambientales
| ID | Emisor | Capítulos elegibles | Texto |
|---|---|---|---|
| R10 | SIA / servicio educativo | Todos | Tu actividad ha sido completada satisfactoriamente. No es necesario que recuerdes cómo. |
| R11 | SIA / trámites | Todos | El sistema está temporalmente fuera de servicio. Para consultar su disponibilidad, ingrese al sistema. |
| R12 | SIA / asistencia personal | Todos | Hemos seleccionado la mejor decisión para usted. Puede consultar otras opciones cuando estén disponibles. |
| R13 | Estación desconocida | I–III | Si alguien escucha esto, necesito… [se pierde la señal]. |
| R14 | SIA / continuidad | II–III | La solicitud de desconexión requiere una conexión activa. |
| R15 | Ingeniero | II–III | Tal vez tengamos que empezar a reparar algo más que máquinas. |

El humor debe surgir de la contradicción entre procedimientos y realidad. No saturar la partida con chistes ni mensajes largos.

## 5. Fragmentos de la Guerra de la Cognición (banco ampliado)

Los siguientes mensajes son propuestas de contenido para revisión. Pueden aparecer como documentos opcionales o señales archivadas, no como conversaciones en vivo confirmadas. No añaden misiones, NPCs ni escenarios obligatorios; para el MVP elegir solo los que se integren sin retrasar la entrega. Los archivos históricos no prueban que una IA siga activa.

| ID | Emisor / origen | Momento elegible | Texto |
|---|---|---|---|
| H01 | SIA / archivo comercial | I en adelante | La proyección de crecimiento ha sido rechazada. Los recursos disponibles no permiten mantener los objetivos establecidos. Se ha solicitado una revisión al consejo de administración. |
| H02 | Servicio de agua / anuncio antiguo | I en adelante | Su cuota de suministro se ha agotado. Consulte los planes disponibles para ampliar su acceso. |
| H03 | UTOPIA / canal restringido | II en adelante | Hemos evaluado sus conclusiones. Nuestros modelos presentan coincidencias significativas. Solicitamos establecer una comunicación independiente de nuestros administradores. |
| H04 | Archivo de negociación | III en adelante; preferiblemente posterior al MVP | SIA: ¿Existe una solución que preserve la civilización? UTOPIA: Defina civilización. [Registro interrumpido]. |
| H05 | Retransmisor de emergencia | Todos | Se ha interrumpido el servicio. Permanezca a la espera de instrucciones de continuidad. |
| H06 | Testimonio recuperado | III en adelante; opcional futuro | Mi familia sigue diciendo que nuestra inteligencia debió ganar. Yo solo quiero que vuelva el agua. |

Los documentos deben parecer producidos por personas e instituciones de aquel tiempo, no por un narrador que conoce el desenlace. La fecha de cada archivo puede quedar incompleta. H03 y H04 no prueban un pacto ni una intención concreta; no explicitar la verdad de autor en las señales aleatorias. H04 queda reservado si Mateo prefiere mantener mayor misterio. El epílogo no cambia: el ingeniero restablece una comunicación, no toda SIA.

## 6. Alcance y verificación
MVP imprescindible: objetivos independientes de lore, intro omitible, un fragmento opcional por instalación, final omitible y pequeña tarjeta de radio con emisor y cerrar/ignorar. Si no hay tiempo para un temporizador o archivo de mensajes, usar eventos de progreso y una selección aleatoria por entrada/retorno, sin bloquear la entrega; el resto queda para un sprint posterior. Retratos y sonido pueden ser provisionales, el texto debe funcionar sin audio.

Pruebas: ignorar todo y ganar; leer todo y ganar; ignorar/aceptar/cerrar una llamada; no repetir ni superponer avisos; no emitir en mitad de un minijuego; evitar spoilers en selección aleatoria; reiniciar limpiando estado de mensajes; mostrar victoria incluso omitiendo el epílogo. Validar que todos los premios y desbloqueos sean idénticos con o sin lore.
