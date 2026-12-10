# MATNICHAN · Biblioteca visual narrativa

Primera muestra para Mateo. Los habitantes y los objetos se distinguen por lo que hacen con una tecnología heredada. Una ventanilla vende asistencia individual, otra asigna turnos colectivos. Una persona convierte una antena en viga y otra vuelve a levantarla. Esas diferencias guían los diseños.

| Revisión | Láminas y recursos | Decisión creativa |
|---|---|---|
| Cartógrafo A | [Retratos, equipo, sprite y reducciones](retratos.jpg) · [ocho gestos de exploración](gestos.jpg) | Aprobar la continuidad facial y la lectura a 64×64. El frente conserva gafas elevadas, mechón y casco. A 32×32 se funden los reflejos del visor; 96×96 separa mejor los ojos y la bobina. Recomiendo 64×64 para Sintonía. |
| SIA y UTOPIA | [Arquitectura, uniformes y cuatro emblemas](instituciones.jpg) · [sello del PR #10 y niveles](niveles-sia.jpg) · [credencial Premium](../../../assets/narrativa/instituciones/sia-premium.png) · [turno de distribución](../../../assets/narrativa/instituciones/utopia-turno-papel.png) | Elegir **Enlace** o **Servicio** para SIA y **Cuota** o **Turno** para UTOPIA. Recomiendo Enlace y Cuota para sellos pequeños. Las ruedas incidentales de la ilustración arquitectónica son apuntes de maquinaria. Los maestros SVG fijan las cuatro propuestas gráficas. |
| Sintonía | [Comparativa de los tres dispositivos](sintonia.jpg) · [Medidor](codec-medidor.png) · [Folio](codec-folio.png) · [Receptor](codec-receptor.png) | Elegir carcasa y disposición de lectura. Recomiendo el Medidor por su continuidad con el instrumento del cinturón. El Folio da más presencia al expediente y el Receptor reserva espacio al cambio de voz. |
| Supervivientes | [Cuatro figuras, cuatro refugios y marcas en gris](facciones.jpg) | Validar poncho triangular, delantal recto, carga asimétrica y antena vertical. Las cuatro personas son estudios anónimos de indumentaria. |
| Cultura material | [Objetos, documentos y carteles](cultura-material.jpg) · [aplicaciones en cuatro escenarios](aplicaciones.jpg) | Decidir si las placas y los envases se reconocen a distancia de juego. Las reducciones de cartel 48×64 sirven para identificar la composición; la lectura del lema se revisa en el maestro 288×384. |

## Revisión en Godot

Abrir [sintonia.tscn](../../../escaparate/art_nar_01/sintonia.tscn) con Godot 4.7.2 y pulsar **F6**. La fila superior cambia el dispositivo. **Registro** selecciona R01, H03, R02 o E01. **Siguiente** avanza los turnos. **Documentos** abre D01–D03. El emisor visible del Cartógrafo es **Ingeniero**. H03 figura como archivo de una futura historia y el Refugio 07 se representa con una señal de audio. [Señal desconocida](desconocida.png) · [Refugio 07](refugio-07.png) · [registro](registro.png) · [documentos](documentos.png).

El escaparate lee el banco de Claude cuando está presente y dispone de siete entradas extraídas para revisión autónoma. Las marcas de lectura duran una sesión del escaparate. El diseño para integración posterior, las frecuencias y las comprobaciones están en la [ficha técnica](sintonia.md).

## Emplazamientos de prueba

- [Exterior](aplicacion-exterior.jpg). P02 recupera la promesa de conectividad y una marca de cal introduce la autonomía de los Aislados. Base de Chanty en la captura de la candidata.
- [Almacén](aplicacion-almacen.jpg). P08 identifica abastecimiento, Ración 24 ocupa el área de cajas y la marca remachada señala una visita de Recuperadores. Base de calibración aprobada para revisar al protagonista.
- [Laboratorio](aplicacion-laboratorio.jpg). Una placa distingue la instalación y una carpeta relaciona la mesa con el informe. Base del interior provisional ART-PROD-01.
- [Contención](aplicacion-contencion.jpg). La señal de emergencia y el botiquín mantienen la voz del servicio de seguridad en una instalación deteriorada. Base del interior provisional ART-PROD-01.

## Biblioteca y procedencia

El [índice de archivos](archivos.json) asocia variantes, maestros, exportaciones, usos y estado de aprobación a los identificadores de Claude. `recurso` es la clave de su catálogo; `variante` distingue archivos de arte. Los prefijos PER, INS, COM, PRO, DOC y OBJ conservan el significado del [catálogo narrativo](https://github.com/popperbin/seriusgamemanisha/blob/f3644be/data/narrativa/catalogo.json). Los recursos para Godot están en [assets/narrativa](../../../assets/narrativa).

Se conservaron los [seis originales de ImageGen](originales) y los [prompts completos](prompts.md). Para los dos estudios del protagonista se suministró como referencia la [ilustración A aprobada](https://github.com/popperbin/seriusgamemanisha/blob/7a702bb/docs/referencias-visuales/art-char-01/a_cartografo.png). Los estudios de casco, cabello, medidor y mochila son recortes de esa ilustración. La pose de 24×40 que aparece en la lámina procede del mismo PR. Las expresiones son bocetos de dirección. La serie definitiva espera la revisión de Mateo.

Astra preparó recortes, reducción con paleta de 32 colores, láminas, grafismos editables, interfaces y composiciones para MATNICHAN. Los sellos incluyen SVG editables, PNG de pantalla y variantes clara y oscura. Las firmas SVG conservan el texto editable con familia sans-serif genérica. La tipografía de las láminas se rasterizó con fuentes del sistema; el paquete contiene imágenes y vectores, sin archivos de tipografía. La utilería conserva el alfa de la plancha generada. Los textos proceden de los bancos del proyecto. Las referencias comerciales se usaron para estudiar expresión, jerarquía de lectura y luz. La procedencia de los fondos reutilizados sigue la [autorización de Chanty](../../mapa-chanty.md) y los [créditos de interiores](../../../assets/art_prod_01/CREDITOS.md).

**Referencias de producción.** La muestra parte de la rama técnica en `9341d79`. La candidata `b7e44c7` y su informe `6f07599` aportan las evidencias de juego. Se consultaron [lore](../../lore.md), [guion](../../narrativa.md), [marcas](../../marcas.md), [diseño](../../diseno.md), [manual artístico de #14](https://github.com/popperbin/seriusgamemanisha/blob/893d1b0/docs/direccion-artistica.md), [manual de píxel de #10](https://github.com/popperbin/seriusgamemanisha/blob/192b9cb/docs/manual-pixel-3-4.md), [Cartógrafo y animaciones de #12](https://github.com/popperbin/seriusgamemanisha/tree/7a702bb/docs/referencias-visuales/art-char-01) y [fichas de facciones, revelaciones y encargos de Claude](https://github.com/popperbin/seriusgamemanisha/tree/f3644be/docs/nar-01).
