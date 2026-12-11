# Guion · El agua primero

Generado desde `data/narrativa/capitulo2.json`: **no editar aquí**. Todo es propuesta. Lo que aparece `así` es la condición o el efecto.

## 1 · La visita · La estación, de mañana <a id="visita"></a>

`visita`

*Alguien golpea la puerta de la estación. Es la primera vez en doce años que golpean.*

**Remedios:** No vengo por su máquina. Vengo por el agua.

**Ingeniero:** ¿Qué le pasa al agua?

**Remedios:** Que la hiervo y sigue marrón. Y la niña sigue con fiebre.

- Preguntar por la niña antes que por el agua → [nina](#nina) `aislados +1`
- Salir hacia la central → [puerta](#puerta)

## 1 · La visita · La estación <a id="nina"></a>

`nina`

**Ingeniero:** ¿Desde cuándo tiene fiebre?

**Remedios:** Desde las lluvias. Pregunta usted como la máquina.

**Ingeniero:** La máquina no preguntaba.

**Remedios:** No. Cobraba.

*Remedios deja de mirar la antena y lo mira a él.*

- Salir hacia la central → [puerta](#puerta)

## 2 · La puerta · La central, al noreste <a id="puerta"></a>

`puerta`

*El pasillo de entrada es lo único barrido en toda la ruina. Un mostrador con ruedas choca contra una pared caída, se disculpa y vuelve.*

**SIA:** El acceso sin credencial constituye una visita. Las visitas deben esperar. `I06`

**Ordenanza:** Bienvenido. ¿Trae comprobante?

- [Sin combate] Darle su certificado: es el único papel sellado que tiene → [dentro_certificado](#dentro_certificado) `sin_titulo +1`
- [Sin combate] Sentarse en la sala de espera hasta que se descargue (−10 energía) → [dentro_espera](#dentro_espera) `energia -10`
- [Sin combate] Abrirle el panel y borrar su recorrido → [dentro_borrado](#dentro_borrado) `borro_ordenanza +1, custodios -1`

## 2 · La puerta · La central <a id="dentro_certificado"></a>

`dentro_certificado`

**Ordenanza:** Veo que no fue necesario que asistiera. Adelante.

*Lo sella, lo archiva y se aparta. El Ingeniero no lo pide de vuelta.*

- Entrar → [faltantes](#faltantes)

## 2 · La puerta · La central, sala de espera <a id="dentro_espera"></a>

`dentro_espera`

**Ordenanza:** Su turno es el 4.113. Estamos atendiendo el 12.

*Seis horas después, el Ordenanza se apaga a media disculpa. El certificado sigue en el bolsillo.*

- Entrar → [faltantes](#faltantes)

## 2 · La puerta · La central <a id="dentro_borrado"></a>

`dentro_borrado`

**Ordenanza:** Bienvenido. ¿Trae… dónde es aquí?

*Se queda quieto en medio del pasillo. Desde mañana, nadie lo barre.*

- Entrar → [faltantes](#faltantes)

## 2 · La puerta · La sala de turbinas <a id="faltantes"></a>

`faltantes`

*La turbina está entera. Faltan tres cosas: el plano, una rueda dentada y los filtros del agua.*

**Ingeniero:** El plano primero. Si no, voy a inventar.

- Ir al Laboratorio: Aurelio guarda allí sus copias → [polillas](#polillas)

## 3 · El plano · El Laboratorio <a id="polillas"></a>

`polillas`

*Huele a papel mojado. Cientos de polillas pequeñas trabajan sobre las pilas.*

**Aurelio:** Buenos días. Disculpe el desorden. Me están comiendo del tomo cuatro al nueve.

- [Sin combate] Conectar el secador de la sala: sin humedad se van (−10 energía) → [plano](#plano) `energia -10, custodios +1, archivo_seco +1`
- Ir al grano: buscar el plano y dejar las polillas → [plano](#plano)

## 3 · El plano · El Laboratorio <a id="plano"></a>

`plano`

**Aurelio:** El plano de la central. Está en nueve pedazos, por seguridad.

**Ingeniero:** ¿Seguridad de quién?

**Aurelio:** Del plano.

- [Minijuego (simulado)] Rompecabezas: lo armo → [errata](#errata) `custodios +1`
- [Minijuego (simulado)] Rompecabezas: no me sale; que Aurelio me muestre su copia → [errata](#errata)

## 3 · El plano · El Laboratorio <a id="errata"></a>

`errata`

**Aurelio:** Paso nueve: abrir la válvula de retorno.

**Ingeniero:** Si la abro, se inunda la sala.

**Aurelio:** Sí. Cada primavera.

**Aurelio:** La errata dice “abrir” donde debe decir “cerrar”. Llevamos nueve años cumpliéndola. `S08`

**Aurelio:** ¿Usted puede autorizar la corrección? ¿Tiene título?

**Ingeniero:** Lo dejé en la puerta. `si sin_titulo≥1`

**Ingeniero:** Este. Dice que no hizo falta que asistiera. `si sin sin_titulo`

**Aurelio:** Magnífico sello. `si sin sin_titulo`

- Tachar, corregir y firmar → [firma](#firma) `custodios +1`
- Anotar la corrección al margen y dejar que la copie él → [margen](#margen) `custodios +2`
- No tocar el manual: se hará como está escrito → [obedece](#obedece) `inundacion +1`

## 3 · El plano · El Laboratorio <a id="firma"></a>

`firma`

*Firma. No se entiende lo que pone.*

**Aurelio:** Ilegible. Perfecto: parece oficial.

- Ir al Almacén a buscar la rueda dentada → [pieza](#pieza)

## 3 · El plano · El Laboratorio <a id="margen"></a>

`margen`

*Aurelio moja la pluma. Se queda un minuto con ella en el aire y escribe «cerrar».*

**Aurelio:** Es la primera palabra mía que hay en este tomo.

- Ir al Almacén a buscar la rueda dentada → [pieza](#pieza)

## 3 · El plano · El Laboratorio <a id="obedece"></a>

`obedece`

**Aurelio:** Gracias. Temía que quisiera mejorarlo.

**Ingeniero:** Voy a llevar botas.

- Ir al Almacén a buscar la rueda dentada → [pieza](#pieza)

## 4 · La pieza · El Almacén <a id="pieza"></a>

`pieza`

**Tuerca:** No me enseñes el papel.

**Ingeniero:** Ya no lo tengo. `si sin_titulo≥1`

**Tuerca:** Mejor. Las manos. ¿Y esas quemaduras?

**Ingeniero:** Tres placas.

**Tuerca:** ¿Y la cuarta?

**Ingeniero:** Encendió.

**Tuerca:** La única rueda que te sirve está en la bomba de mi pueblo.

- [Minijuego (simulado)] Parejas: buscar piezas que combinen y fabricar otra entre los dos (−10 energía) → [fabricada](#fabricada) `energia -10, recuperadores +2, pieza_nueva +1`
- Pedirle la de su bomba «solo por unas semanas» → [prestada](#prestada) `recuperadores -1, pieza_prestada +1`

## 4 · La pieza · El Almacén <a id="fabricada"></a>

`fabricada`

**Tuerca:** No sé qué hacía esta máquina. Ahora hace sombra y sopla. Seguro que antes hacía menos. `S09`

*La rueda nueva tiene un diente de otro color. Gira.*

- Cruzar el puente hacia la planta de agua → [peaje](#peaje)

## 4 · La pieza · El Almacén <a id="prestada"></a>

`prestada`

**Tuerca:** Unas semanas. Mi huerta no sabe contar semanas.

- Cruzar el puente hacia la planta de agua → [peaje](#peaje)

## Encuentro · El peaje · El puente norte <a id="peaje"></a>

`peaje`

**Recuperadores:** Pagamos el peaje dos veces. La pantalla estaba apagada. El hombre se sabía los precios de memoria. `I17`

*Una pantalla de SIA, apagada y adornada con flores de plástico. Tres personas con chaleco de asistencia.*

**El del peaje:** Para cruzar hace falta suscripción. Tenemos Básico, Plus y Familiar.

**Ingeniero:** ¿Qué incluye el Básico?

**El del peaje:** Cruzar.

- [Sin combate] Pagar el plan Básico (1 ración) → [peaje_pagado](#peaje_pagado) `si raciones≥1` `raciones -1`
- [Sin combate] Preguntar por qué cobran, y arreglarles la bomba con lo que enseñó Tuerca (−15 energía) → [peaje_bomba](#peaje_bomba) `si recuperadores≥1` `energia -15, peaje_amigo +1, recuperadores +1`
- [Sin combate] Tocar la pantalla delante de todos: no enciende → [peaje_pantalla](#peaje_pantalla) `peaje_roto +1`
- [Combate] Pasar a la fuerza → [peaje_combate](#peaje_combate)

## Encuentro · El peaje · El puente norte <a id="peaje_pagado"></a>

`peaje_pagado`

**El del peaje:** Gracias por elegirnos. Su suscripción vence al otro lado.

- Seguir a la planta → [filtro](#filtro)

## Encuentro · El peaje · El puente norte <a id="peaje_bomba"></a>

`peaje_bomba`

**El del peaje:** Nos quedamos sin bomba hace dos veranos. Esto era lo único que daba de comer.

*La bomba tose y saca agua. Nadie vuelve a mirar la pantalla.*

- Seguir a la planta → [filtro](#filtro)

## Encuentro · El peaje · El puente norte <a id="peaje_pantalla"></a>

`peaje_pantalla`

*Aprieta el botón tres veces. Nada.*

**El del peaje:** Está en mantenimiento.

*La más joven se quita el chaleco. Los otros dos no. Lo dejan pasar sin mirarlo.*

- Seguir a la planta → [filtro](#filtro)

## Encuentro · El peaje · El puente norte <a id="peaje_combate"></a>

`peaje_combate`

*Son tres, con herramientas. Ninguno parece haber peleado nunca.*

- [Dados (simulado)] Gano la pelea (−10 salud) → [peaje_ganado](#peaje_ganado) `salud -10, peaje_golpeado +1`
- [Dados (simulado)] Pierdo la pelea (−20 salud) → [peaje_perdido](#peaje_perdido) `salud -20, peaje_golpeado +1`

## Encuentro · El peaje · El puente norte <a id="peaje_ganado"></a>

`peaje_ganado`

*Cruza. Detrás, alguien le grita que su pueblo no tiene agua.*

- Seguir a la planta → [filtro](#filtro)

## Encuentro · El peaje · El puente norte <a id="peaje_perdido"></a>

`peaje_perdido`

*Despierta al otro lado del puente, con una venda hecha con un chaleco.*

- Seguir a la planta → [filtro](#filtro)

## 5 · El filtro · La planta AGUA-01 <a id="filtro"></a>

`filtro`

**SIA:** AGUA-01. Filtro biológico en periodo de prueba. No retirar. `I04`

**Remedios:** ¿Eso va a limpiar el agua de la niña?

**Ingeniero:** Eso ya la limpia. Falta convencerlo de quedarse en el tanque.

**Archivo recuperado:** La cepa limpia el agua y crece hacia el calor. Conviene recordar que las personas están tibias. `I14`

- [Sin combate] Enfriar el frasco con agua de la quebrada y cargarlo despacio (−10 energía) → [filtro_frio](#filtro_frio) `energia -10, filtro_sano +1, aislados +1`
- [Sin combate] Poner una lámpara en el tanque y dejar que el musgo camine solo hasta ella (−20 energía) → [filtro_lampara](#filtro_lampara) `energia -20, filtro_sano +1`
- [A la fuerza] Quemar lo que estorba y meter el resto a paladas → [filtro_quemado](#filtro_quemado) `filtro_pobre +1, aislados -1`

## 5 · El filtro · La planta AGUA-01 <a id="filtro_frio"></a>

`filtro_frio`

**Remedios:** Lo carga como a un recién nacido.

**Ingeniero:** Si lo caliento, me abraza.

- Ir a la subestación a reconectar el cable → [perros](#perros)

## 5 · El filtro · La planta AGUA-01 <a id="filtro_lampara"></a>

`filtro_lampara`

*Tarda toda la tarde. El musgo cruza la sala en lenguas verdes, sin prisa, y se mete al tanque.*

- Ir a la subestación a reconectar el cable → [perros](#perros)

## 5 · El filtro · La planta AGUA-01 <a id="filtro_quemado"></a>

`filtro_quemado`

**Remedios:** Huele a pelo quemado. ¿Y eso va a limpiar?

**Ingeniero:** Menos.

- Ir a la subestación a reconectar el cable → [perros](#perros)

## 6 · Los perros · La subestación, de noche <a id="perros"></a>

`perros`

**Señal desconocida:** …están junto a la subestación. No lleven nada que suene… `I12`

*Conecta el cable. La subestación saluda con la melodía de SIA. En la ladera, uno tras otro, se encienden ojos.*

*Son perros flacos, con collares viejos. Creen que es la hora de la comida.*

- [Sin combate] Tirar una ración junto a otro timbre, lejos (1 ración) → [perros_timbre](#perros_timbre) `si raciones≥1` `raciones -1`
- [Sin combate] Arrancar el altavoz y esperar en silencio a que se aburran (−15 energía) → [perros_silencio](#perros_silencio) `energia -15`
- [Sin combate] Sentarse y darles de comer de la mano (2 raciones) → [perros_amigo](#perros_amigo) `si raciones≥2` `raciones -2, perro +1`
- [Combate] Enfrentarlos → [perros_combate](#perros_combate)

## 6 · Los perros · La subestación <a id="perros_timbre"></a>

`perros_timbre`

*El timbre suena abajo, en la quebrada. La jauría entera baja trotando, contenta.*

- Volver a la central → [encendido](#encendido)

## 6 · Los perros · La subestación <a id="perros_silencio"></a>

`perros_silencio`

*Tres horas sin moverse. El último se va mirando hacia atrás, por si acaso.*

- Volver a la central → [encendido](#encendido)

## 6 · Los perros · La subestación <a id="perros_amigo"></a>

`perros_amigo`

*Comen y se van. Uno no. En la placa del collar se lee «Cliente preferente».*

- Volver a la central, acompañado → [encendido](#encendido)

## 6 · Los perros · La subestación <a id="perros_combate"></a>

`perros_combate`

*Son muchos y tienen hambre. No odian a nadie.*

- [Dados (simulado)] Gano (−10 salud) → [perros_ganado](#perros_ganado) `salud -10`
- [Dados (simulado)] Pierdo (−25 salud) → [perros_perdido](#perros_perdido) `salud -25`

## 6 · Los perros · La subestación <a id="perros_ganado"></a>

`perros_ganado`

*Huyen. Uno cojea. Queda en el suelo un collar con nombre.*

- Volver a la central → [encendido](#encendido)

## 6 · Los perros · La subestación <a id="perros_perdido"></a>

`perros_perdido`

*Se lleva dos mordidas y pierde la bolsa. Sube a la torre y espera el amanecer.*

- Volver a la central → [encendido](#encendido)

## 7 · Encendido · La sala de control <a id="encendido"></a>

`encendido`

*La rueda nueva encaja. La turbina arranca. Hay luz, y en algún lugar empieza a correr agua.*

*El piso se llena de agua hasta los tobillos. Tal como decía el manual.* `si inundacion≥1`

**Módulo local:** Buenas noches. Hay energía disponible para dos usuarios.

*El tablero tiene cinco cables. Cuatro llevan a los asentamientos. El quinto dice «SUBSUELO · Ocupantes: pendiente de validación». Lleva años consumiendo.*

**Ingeniero:** ¿Qué hay en el quinto?

**Módulo local:** Esa línea es prioritaria.

**Ingeniero:** ¿Por qué?

**Módulo local:** Gracias por su paciencia.

- Acercar el Medidor de campo al quinto cable → [escucha](#escucha) `si sin escucho` `escucho +1`
- Abrir la puerta: ya llegaron → [reunion](#reunion)

## 7 · Encendido · La sala de control <a id="escucha"></a>

`escucha`

*La aguja sube y baja sola. Más de noche que de día.*

**Ingeniero:** Una bomba. Una estufa. Un reloj.

*Se queda un rato más. No agrega nada a la lista.*

- Abrir la puerta: ya llegaron → [reunion](#reunion)

## 8 · La reunión · La sala de control, llena <a id="reunion"></a>

`reunion`

**Remedios:** Agua limpia para La Terraza. Es lo que vine a pedir.

**Remedios:** No quiero que vuelvan las máquinas. Quiero un termómetro. No me digan que es lo mismo. `S07`

**Aurelio:** Secar el archivo de medicina. Si se pierde, nadie sabrá qué darle a esa niña.

**Aurelio:** El tomo cuatro sobrevivió. Gracias a usted y al secador. `si archivo_seco≥1`

**Tuerca:** La bomba de mi pueblo. Sin eso, este verano nos vamos.

**Tuerca:** Y la tengo sin rueda. Está ahí, dando vueltas en tu turbina. `si pieza_prestada≥1`

**Iván:** La antena. Para que alguien de fuera nos oiga.

**Iván:** Cuando vuelva le voy a preguntar por qué se calló. Y que ni se le ocurra decirme que está en proceso. `S10`

**Iván:** Encienda la antena, le preguntamos a SIA y que reparta ella.

**Módulo local:** Con mucho gusto.

**Remedios:** Si decide esa cosa, yo me voy.

- Ponerse delante del tablero → [decision](#decision)

## 9 · La decisión · El tablero <a id="decision"></a>

`decision`

*Hay energía para dos. Los cuatro lo miran a él.*

*El módulo sigue esperando que alguien apriete el interruptor.* `si pregunto_sia≥1`

- Elegir a dos → [reparto](#reparto) `libres +2`
- Proponer turnos: todos, un poco → [turnos](#turnos) `turnos +1`
- Cortar el quinto cable: alcanza para tres → [reparto](#reparto) `corte +1, libres +3`
- Que decida SIA → [sia](#sia) `si sin pregunto_sia` `pregunto_sia +1, restauradores +1`

## 9 · La decisión · El tablero <a id="sia"></a>

`sia`

**Módulo local:** Analizando necesidades. Analizando prioridades.

**Módulo local:** Asignación óptima: la totalidad de la energía al módulo local.

**Iván:** …¿Eso dijo?

**Módulo local:** Para confirmar, accione el interruptor.

- Volver al tablero. Alguien tiene que decidir → [decision](#decision)

## 9 · La decisión · El tablero <a id="reparto"></a>

`reparto`

*El quinto cable cae al piso, todavía tibio.* `si corte≥1, libres≥3`

*Cada interruptor tiene un nombre escrito con tiza.*

- La Terraza (agua limpia) → [reparto](#reparto) `si libres≥1, sin luz_aislados` `luz_aislados +1, aislados +2, libres -1`
- El Depósito Seco (archivo) → [reparto](#reparto) `si libres≥1, sin luz_custodios` `luz_custodios +1, custodios +2, libres -1`
- El Taller del Puente (bomba) → [reparto](#reparto) `si libres≥1, sin luz_recuperadores` `luz_recuperadores +1, recuperadores +2, libres -1`
- La Antena Madre (radio) → [reparto](#reparto) `si libres≥1, sin luz_restauradores` `luz_restauradores +1, restauradores +2, libres -1`
- Encender → [mes](#mes) `si sin libres`

## 9 · La decisión · El tablero <a id="turnos"></a>

`turnos`

**Ingeniero:** Una semana cada uno.

**Tuerca:** Mi bomba no tiene sed una semana al mes.

**UTOPIA:** Distribución equitativa registrada. Felicitaciones por su decisión.

*Nadie encendió ese altavoz.*

- Escribir los turnos en la pared → [mes](#mes)

## Un mes después · Los cuatro asentamientos <a id="mes"></a>

`mes`

*La Terraza: el agua sale clara. La niña pide el termómetro para jugar.* `si luz_aislados≥1, filtro_sano≥1`

*La Terraza: hay agua, pero sabe a quemado. La fiebre vuelve algunas noches.* `si luz_aislados≥1, filtro_pobre≥1`

*La Terraza: hierven agua marrón. La fiebre volvió.* `si sin luz_aislados, sin turnos`

*La Terraza: una semana de agua clara, tres de ollas al fuego.* `si turnos≥1`

*El Depósito Seco: Aurelio corrige erratas con lámpara. Lleva once.* `si luz_custodios≥1`

*El Depósito Seco: las polillas llegaron a Medicina. Aurelio copia de memoria lo que puede.* `si sin luz_custodios, sin turnos`

*El Depósito Seco: secan un estante por semana y eligen cuál.* `si turnos≥1`

*El Taller del Puente: la bomba no para. Hay lechugas.* `si luz_recuperadores≥1`

*El Taller del Puente: casas cerradas. En su puerta hay una llave inglesa y una nota: «Vuelvo con la lluvia».* `si sin luz_recuperadores, sin turnos, sin pieza_prestada`

*El Taller del Puente: casas cerradas. Nadie dejó nota.* `si pieza_prestada≥1, sin luz_recuperadores, sin turnos`

*El Taller del Puente: la mitad se fue. La otra mitad espera su semana.* `si turnos≥1`

*La Antena Madre: Iván preguntó por qué se calló. La respuesta: «Su consulta es importante».* `si luz_restauradores≥1`

*La Antena Madre: Iván pedalea una bicicleta con dinamo. Alcanza para escuchar, no para hablar.* `si sin luz_restauradores, sin turnos`

*La Antena Madre: emite los martes de la tercera semana.* `si turnos≥1`

*En el puente ya no cobran. Venden agua, y la primera taza es gratis.* `si peaje_amigo≥1`

*En el puente quedan dos personas con chaleco. La pantalla sigue apagada.* `si peaje_roto≥1`

*En el puente ahora hay una barricada. A usted no le venden nada.* `si peaje_golpeado≥1`

*«Cliente preferente» duerme junto a la turbina.* `si perro≥1`

*La sala de control se inundó otra vez. Llegó la primavera.* `si inundacion≥1`

*En la central, el contador del quinto cable sigue girando.* `si sin corte`

*Junto al tablero hay una hoja recién impresa: «Restablecimiento: en espera».* `si corte≥1`

- Esa noche → [noche](#noche)

## Esa noche · La estación <a id="noche"></a>

`noche`

*El Medidor de campo se mueve solo hasta 24.0.*

**UTOPIA:** Hemos calculado que usted habría elegido otra cosa.

