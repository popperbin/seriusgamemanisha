# MATNICHAN · Contención

**Revisión de dirección creativa · ART-ENM-01 · Fase 1.** Mateo eligió **B, El confinado** como lectura narrativa en DEC-19. Astra presenta para aprobación su silueta, cabestrillo, manómetro y escala de 56×66 px. La aguja acusa el movimiento del hombro y la abrazadera sigue oscilando cuando el cuerpo ya se ha detenido. Así, dos objetos cuentan algo de la sala incluso con el sonido apagado.

![Maqueta B sobre el fondo de Contención](combate-confinado.png)

## Tres lecturas de una misma puerta

| Propuesta | Anatomía, material y color | Aparición en tres tiempos | Deterioro visible tras los impactos |
|---|---|---|---|
| [A · El espécimen](especimen.png) | Cuadrúpedo bajo. La cara cabe debajo de la escápula. El gran nudillo de queratina marfil (#CEB089) adelanta el peso sobre piel ciruela (#963E50). Ojos ámbar desiguales. | Dos ojos a ras del suelo, nudillo claro contra el umbral, cuerpo entero que sale apoyándose en él. | El hombro empieza alto, baja al primer impacto y al siguiente el cuerpo descansa sobre el nudillo. |
| [B · El confinado](confinado.png) | Bípedo inclinado. Un brazo fino equilibra el antebrazo pesado en cabestrillo. Piel oliva (#77735B), lona ocre (#BE8B43), cobre (#C4844E) y esfera marfil (#DDC79A). | Primero se oye un roce, la esfera cruza la luz antes de que se vea la cara y la abrazadera abierta toca el suelo cuando el cuerpo para. | En reposo la correa queda tensa. Tras el primer impacto se vence el aro. Tras el segundo, la lona cae sobre el codo y la aguja oscila antes de asentarse. |
| [C · El guardián](guardian.png) | Organismo horizontal, blando y pálido (#D5C5AA), sujeto a dos montantes de acero (#636258). El hueco entre el vientre y la viga permite leer las dos masas. | Sube el contrapeso, aparece una extremidad de apoyo, el ojo se abre bajo la viga. | El cable pierde tensión, después cuelga un contrapeso. La estructura conserva la misma huella durante toda la escena. |

Las láminas reúnen frente, perfil, tres cuartos, silueta, expresión, variantes para exploración y combate y tres viñetas de entrada. La mirada baja de A oculta el ojo pequeño. En B, el gesto pasa de barbilla recogida a boca abierta y vuelve al peso del cabestrillo. C expresa el esfuerzo cerrando los pliegues alrededor del ojo. Para C se propone conservar en la entrada la iluminación interior de Contención. La compuerta permanece cerrada durante toda la aparición.

### Prueba de escala

Las láminas generadas son estudios de forma. La comparación métrica se encuentra en estas maquetas. Cada una utiliza el mismo fondo de 320×180, el mismo fotograma aprobado y una ampliación entera ×4 a 1280×720. Las cajas se miden en píxeles lógicos. El ancla está en la línea de suelo, medida desde la esquina superior izquierda de la caja.

| Actor | Caja | Ancla | Altura relativa a una celda del Cartógrafo | Revisión a tamaño de juego |
|---|---|---|---|---|
| Cartógrafo A | 24×40 | 12,40 | 1 | Sprite de exploración del MVP orientado al este |
| A | 76×58 | 38,58 | 1,45 | [Encuentro](combate-especimen.png) · [estudio en rejilla](estudio-especimen.png) |
| B | 56×66 | 28,66 | 1,65 | [Encuentro](combate-confinado.png) · [estudio en rejilla](estudio-confinado.png) |
| C | 96×82 | 48,82 | 2,05 | [Encuentro](combate-guardian.png) · [estudio en rejilla](estudio-guardian.png) |

El volumen más difícil de montar es C. Los pies del pórtico deben caer sobre el suelo visible para que la viga parezca pertenecer a la sala. B ocupa menos ancho y deja espacio para que oscile el aro. En producción, el sprite de exploración conservaría las masas principales y el sprite de combate añadiría poses propias, con el mismo paso de píxel.

## Bestiario ampliado · propuestas P1

![Guía de campo. Cuatro filas de tres diseños en el orden de la tabla](bestiario.png)

La altura se expresa en celdas de 40 px. En la lámina, cada fila corresponde a una familia y se lee de izquierda a derecha. Las acciones describen lo que el jugador podría observar.

| Familia y figura | Silueta y altura | Material y entorno | Conducta que sugiere su animación |
|---|---|---|---|
| Máquina · Farol de ronda | Trípode con copa ancha, 0,65 | Jaula de latón y vidrio ahumado en el muelle de carga | Barre la cola de acceso. Se planta sobre dos patas y adelanta la tercera al girar el haz. |
| Máquina · Portillo de aforo | Marco hueco vertical, 1,5 | Acero pavonado y contrapeso de fundición, paso de servicio | La rejilla baja por tramos. El peso sigue subiendo un instante después del cierre. |
| Máquina · Carro devanador | Tambor horizontal, 0,7 | Cable embreado, carrete de cobre y ruedas de goma en una galería | Recoge cable hasta tensarlo. Un cuarto de vuelta inversa libera la holgura. |
| Fauna · Polilla de hollín | Ala extendida como una teja, 0,35 | Escamas mates sobre rejillas de ventilación | Reposa pegada a la pared. Al pasar una sombra, pliega primero un ala. |
| Fauna · Cangrejo de sifón | Domo bajo y tubo alto, 0,45 | Caparazón calcáreo, cerámica usada como cubierta, desagüe | Tantea el borde con dos patas. El sifón continúa oscilando cuando el cuerpo se inmoviliza. |
| Fauna · Garza de tubería | Cuello en S y patas finas, 0,95 | Pluma gris y garganta cobriza en canales de condensación | El cuello se estira hacia una gota. El apoyo cambia de pata en silencio. |
| Instalación · Pliegue | Abanico de costillas, 0,55 | Membrana tensa de color pergamino junto a filtros viejos | Se repliega al pasar la sombra por el cristal. Dibujar la onda desde el borde hacia el centro. |
| Instalación · Campana | Cúpula con patas cortas, 0,6 | Tejido translúcido y puntas oscuras en una cubeta vacía | La cúpula se contrae antes del paso. Un brillo quieto permite apreciar el desplazamiento del cuerpo. |
| Instalación · Doble huso | Dos apoyos bajo un manto, 0,7 | Fibra pálida, patas oscuras y manguitos usados en un pasillo técnico | Ambos extremos giran a destiempo. El tejido cuelga cuando los apoyos se acercan. |
| Humano · Encargado del paso | Espalda curva sobre una barrera, 0,95 | Abrigo de paño y tijera extensible en un acceso | Ante dos personas que quieren cruzar al tiempo, despliega la barrera y levanta la mano. |
| Humano · Porteador | Cajas por encima de la cabeza, 1,2 | Lona, estuches de madera y correas frente a un depósito | Interpone la carga cuando alguien se acerca a un bulto. Después reajusta una correa. |
| Humano · Vigía del andén | Capucha triangular y farol lateral, 1,05 | Capa encerada y vidrio ámbar en un andén sin luz | Al oír pasos cubre la llama y retrocede medio paso. La luz reaparece al bajar la mano. |

Los tres encuentros humanos parten de disputas locales por paso, carga o visibilidad. La afiliación individual queda abierta. Para las figuras de la tercera fila basta la proximidad visual a filtros, cubetas e instrumental. El origen de los organismos y su percepción del jugador siguen abiertos para Claude y Mateo.

## Muestra coordinada con Claude

![Figuras y pistas ambientales](nar-02.png)

Arriba se leen el Ordenanza con su sello, un perro de la jauría que levanta la oreja, el musgo filtro en su cartucho y un hombre del peaje junto a su pantalla. Abajo aparecen el horario, los guantes largos, las dos lámparas y la ficha de incidente. El horario y los guantes preparan la entrada. La ficha se examina después del resultado. Para B se propone fundir los bordes del paño con los pliegues de la piel y simplificar cinturón y pantalón para mantener abierto su pasado. [Expediente de Claude](https://github.com/popperbin/seriusgamemanisha/pull/20) · [Encargo de muestra](https://github.com/popperbin/seriusgamemanisha/issues/21)

![Cartógrafo y tres propuestas en gris y en silueta](lectura.png)

La prueba conserva la escala lógica. De izquierda a derecha se distinguen la antena del Cartógrafo, los hombros bajos de A, el hombro circular de B y los dos apoyos del pórtico de C.

## Actuación y lectura del turno

| Estudio | Cartógrafo | Criatura (B como ejemplo de producción) | Ritmo propuesto |
|---|---|---|---|
| Reposo | Mano junto al medidor, talones en el suelo | El hombro levanta la lona y la esfera tarda en volver | 4 cuadros × 180 ms, bucle |
| Preparación | Apoya el pie posterior y recoge el codo | Descarga el peso sobre la pierna opuesta al aro | 2 × 90 ms |
| Ataque | Paso corto y brazo adelante | El brazo pesado barre por debajo del pecho | 3 × 65 ms |
| Daño recibido | El tronco retrocede sobre el talón | La cabeza se recoge, el aro prolonga la inercia | 2 × 85 ms |
| Empate | Levanta la manga ante el rostro | Sostiene el cabestrillo, ambos recuperan su postura | 3 × 95 ms |
| Impulso | Alza el medidor, reflejo ámbar en la muñeca | Mantiene la guardia hasta la reacción al turno | 3 × 75 ms |
| Derrota del actor | Se arrodilla y apoya una mano | El antebrazo y el aro reposan por fin en el suelo | 4 × 120 ms, pausa final |
| Victoria del actor | Baja el medidor y mira a la compuerta | Si vence, endereza el hombro y recupera el sitio | 3 × 120 ms |
| Retirada | Paso atrás y giro hacia el acceso | Lo sigue con la mirada desde el umbral | 4 × 100 ms |

Para A, sustituir el arco del aro por el avance del nudillo y su rebote. Para C, mantener quietos los montantes y trasladar el balanceo al cable. El deterioro acompaña el daño ya recibido. Estos gestos comparten el turno ordinario y sus resultados.

**Composición para ART-UI-01.** En las maquetas la franja inferior empieza en y=543. Los dos actores pisan la misma línea en y=512. El centro queda libre para seguir la dirección del movimiento. Probar una vibración local de un píxel lógico durante 70 ms en el actor alcanzado. Reservar el vapor de aparición para el umbral y dos chispas cortas para el aro o el contrapeso. La luz roja de emergencia puede subir y bajar una vez sobre el muro. Dados, PV, energía y controles quedan en una capa inmóvil. La señal audible de la tirada y los impactos corresponden al audio existente.

**Contrato con Nicolain.** En `44a2330` y en la base del MVP, `turno_resuelto(dado_jugador, dado_enemigo, impulso, dano_jugador, dano_enemigo)` entrega el resultado calculado. Si hay impulso, mostrar primero el gesto del medidor. Un daño positivo identifica al actor que retrocede. Con ambos daños a cero, ambos adoptan defensa. La interfaz existente ya actualiza los números y reproduce los sonidos. El emisor puede lanzar `terminado(resultado: String)` inmediatamente después de la reacción al último turno. En el escaparate, la pose terminal debe tener prioridad sobre el retorno a reposo. `abandono` puede llegar por sí solo. El estado central sigue siendo dueño del gasto, recompensa y penalización. Los tiempos de la tabla son de presentación.

## Recuperación y procedencia

- **Antecedentes.** El GDD inicial de `e88bb8d` plantea el minijuego de mesa en el búnker. El GDD y la narrativa versionados describen el encuentro de dados y la ruta hacia la estación. En EV-09 la criatura se presenta mediante el juego y sin texto. [GDD original](https://github.com/popperbin/seriusgamemanisha/blob/e88bb8d/docs/diseno.md) · [Guion versionado](https://github.com/popperbin/seriusgamemanisha/blob/8522b19/docs/narrativa.md) · [Biblia y ruta](https://github.com/popperbin/seriusgamemanisha/pull/16)
- **Mutante anterior.** El primer respaldo de arzaaa (CC0, 159×118) documenta la escala de combate temprana. COR-02 explora placas y luces en racimo a 52×48. COR-03 concentra la lectura en cara pequeña, ojos desiguales y puño adelantado. A recoge esa anatomía, B conserva el reparto asimétrico del peso y C transfiere la asimetría al apoyo de la criatura dentro del pórtico. [Respaldo](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/assets/sprites/combate/mutante.png) · [COR-02](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/referencias-visuales/art-cor-02/sprites/mutante.png) · [Poses COR-03](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/referencias-visuales/art-cor-03/mutante.png)
- **Entradas reales de ImageGen.** Las cinco láminas conceptuales PNG se generaron con las mismas tres imágenes publicadas. El Cartógrafo fija la indumentaria y el trazo, COR-03 aporta la anatomía anterior y la aplicación de Contención fija perspectiva y materiales. [Cartógrafo A · #12](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/referencias-visuales/art-char-01/a_cartografo.png) · [Mutante COR-03](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/referencias-visuales/art-cor-03/mutante.png) · [Contención · #19](https://github.com/popperbin/seriusgamemanisha/blob/9eabe16/docs/referencias-visuales/art-nar-01/aplicacion-contencion.jpg)
- **Fuentes de producción.** Las tres maquetas utilizan las texturas publicadas en el MVP y Barlow Condensed del proyecto. Los tres PNG transparentes son estudios dibujados en rejilla con un original editable común. Con Python y Pillow, ejecutar `python maquetas.py` desde este directorio para reproducirlos junto a las maquetas. [Original editable](maquetas.py) · [MVP y capturas anteriores](https://github.com/popperbin/seriusgamemanisha/pull/15) · [Combate original](https://github.com/popperbin/seriusgamemanisha/blob/44a2330/scripts/dados/capa_dados.gd)
- **Dirección compartida.** El acta de Mateo fija los retratos, emblemas y cultura material de referencia. El Medidor de campo es el dispositivo de Sintonía. Quedan por cotejar una eventual versión externa del guion original y la pantalla específica de ART-UI-01 con su responsable. [Acta de Mateo](https://github.com/popperbin/seriusgamemanisha/pull/19#issuecomment-7599923678)

**Referencias de diseño.** De Chrono Trigger tomamos como ejercicio la lectura del ataque por cambio de silueta. De Fallout, la función reconocible de un objeto industrial gastado. De Octopath Traveler, la separación de las masas por luz y profundidad. De Metal Gear Solid, la entrada en tres planos que permite descubrir un lugar por lo que el personaje ve. El material de estudio externo permanece en sus publicaciones. [Chrono Trigger](https://store.steampowered.com/app/613830/) · [Fallout](https://store.steampowered.com/app/38400/) · [Octopath Traveler](https://www.jp.square-enix.com/company/ja/news/pdf/14c6e517b9be83c48130329d5796df91_2.pdf) · [Metal Gear Solid](https://www.konami.com/mg/mc/eu/en/titleLineup/mgs1.html)

**Decisión para producción.** Mateo revisa la interpretación visual de B y su altura de 66 px en la maqueta. A y C se conservan como alternativas de referencia. El jefe elegido pasa a sprites definitivos, fotogramas, efectos y escena independiente. La comprobación de Windows, Web y Compatibility corresponde a esa escena conectada al combate real. Las imágenes de esta revisión muestran composición y escala.
