# MATNICHAN: Última Señal — Guion y sistema narrativo

> Versión 0.2, dirección creativa aprobada para revisión con Mateo y Claude. Canon de referencia: [lore.md](lore.md). No cambia el alcance técnico del [MVP](sprints.md).

## 1. Principio de diseño
El jugador puede terminar la partida sin leer documentos, contestar llamadas ni escuchar conversaciones. La información indispensable para jugar (objetivo, acceso, costes, reglas y consecuencias) debe aparecer como interfaz funcional independiente del lore. Los fragmentos narrativos enriquecen el significado de una acción, nunca desbloquean por sí solos el progreso. El canon de autor establece que SIA y UTOPIA causaron la guerra nuclear tras competir por la supremacía y tratar de frenar la codicia humana; Última Señal no debe revelar directamente esa verdad. El jugador puede encontrar vestigios de la guerra y pistas sobre la competencia y la negociación, sin que el misterio histórico desplace el objetivo local de restablecer una estación. Una partida que ignora todo el lore y otra que lee todo deben poder alcanzar el mismo final.

## 2. Canales de información

**Regla de oro: el jugador va a buscar la historia; la historia no lo persigue a él.** Nada aparece solo en medio del juego, salvo la intro y el final (los dos con «Omitir»).

| Canal | Dónde aparece | Cómo se consulta |
|---|---|---|
| Narrativa ambiental | Carteles, cajas, señales y equipos en el mapa y los búnkeres | Se ve sin interactuar |
| Documentos (D01–D03) | Pantalla de resultado del búnker: «Documento encontrado — [Leer] [Guardar]» | Leer ahora o guardarlo en el registro |
| Radio | Icono en el HUD que parpadea con un contador de mensajes nuevos | Clic en el icono para abrir y leer; nunca abre ventanas sola |
| Intro y final | Pantallas propias | Se muestran solas, con botón «Omitir» |

### Radio: presentación
El icono de radio vive en el HUD. Cuando llega un mensaje, parpadea y muestra un contador (sonido corto de estática opcional). No aparece ninguna ventana ni hay que aceptar o ignorar nada. Al hacer clic se abre el **registro**: lista de mensajes con símbolo y nombre del emisor; al elegir uno, se ve una tarjeta con dos o tres líneas y un botón para cerrar. Los mensajes no caducan: quedan guardados hasta que el jugador quiera leerlos. Texto siempre visible, sin depender del sonido ni del color.

Identidades visuales propuestas: SIA (símbolo geométrico institucional en verde), UTOPIA (símbolo radial propio, tonos rojo terroso y crema), retransmisor (antena), desconocido (silueta o signo de interrogación), Refugio 07 (identificador de estación). Identificar emisores con texto y símbolo además de color. No asignar identidad humana a una voz sin decidirlo en el canon.

### Radio: cuándo llegan los mensajes
- Solo en las **pausas naturales** del juego: al volver al mapa después de un búnker. Como máximo **un mensaje por regreso**.
- **Nunca** durante un minijuego, el menú o una pantalla de lectura. Sin temporizadores.
- Orden fijo por capítulo (R01 tras el almacén, R02 tras el laboratorio, R03 tras contención). Los ambientales (R10–R15, H01–H06) quedan para después del MVP.
- Ignorar la radio no cuesta recursos ni bloquea el avance. La radio no modifica `Estado` ni el contrato de resultados de los minijuegos.

### Contrato de contenido (orientativo, no código)
Campos: id, emisor, nombre_visible, tipo (radio/documento/ambiente), capitulo, texto, retrato opcional, audio opcional, leido (por defecto falso). Los textos son datos editables por Mateo; el programador decide formato y ubicación con el equipo.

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
MVP imprescindible: objetivos independientes del lore, intro y final omitibles, un documento opcional por búnker en la pantalla de resultado, icono de radio en el HUD con contador y registro. Sin temporizadores ni mensajes aleatorios. Retratos y sonido pueden ser provisionales; el texto debe funcionar sin audio.

Pruebas: ignorar todo y ganar; leer todo y ganar; confirmar que ningún mensaje aparece durante un minijuego; que el contador baja al leer; que reiniciar limpia el registro; que la victoria se muestra aunque se omita el final. Premios y desbloqueos idénticos con o sin lore.
