# ART-001 — Búnker de abastecimiento (escenario patrón)

Estado: referencia artística v02 renderizada en Blender ([art-001/](art-001/README.md), [decisiones](art-001/decisiones.md)); v01 queda como bloqueo técnico. Sin aprobación visual. Mateo dirige y selecciona el concepto; Nicolain integra el nivel; Chanty confirma dimensiones y restricciones del HUD común. No bloquear la entrega por falta de render.

## Función y composición

Primer búnker de MATNICHAN: Última Señal. Un almacén SIA abandonado después de El Silencio que transmite una sociedad de abundancia prometida, privatización y burocracia incluso en las ruinas. La mecánica de parejas sigue siendo una escena de juego separada. El fondo es un escenario estático, no una pantalla de minijuego ni un mapa navegable obligatorio.

Composición isométrica prerenderizada 2:1, ortográfica y fija. Habitación con muros traseros y laterales cortados, suelo visible y entrada clara. Hormigón brutalista húmedo, vigas y puertas industriales, estantes de hierro, cajas numeradas de raciones/agua, tuberías de cobre/latón y una válvula funcional, medidores de presión, lámpara ámbar y terminal SIA con brillo verde discreto. Vegetación y óxido localizados, polvo y desgaste coherentes con el abandono. Reservar zona visualmente tranquila para superponer interfaz y mantener una silueta clara de los objetos. Sin personaje definitivo, texto ilegible ni HUD dibujado. Placa y carteles se añaden en composición con texto exacto después, por ejemplo P08 «La abundancia comienza con el orden»; SIA se identifica provisionalmente con tipografía sencilla hasta aprobar emblema.

## Primera exploración: tres variantes (una sola cámara)

A. Almacén húmedo monumental: énfasis en hormigón, escala, vegetación y silencio; steampunk contenido.
B. Estación de distribución mecánica: énfasis en tuberías, válvulas, estantes y maquinaria útil; luz ámbar.
C. Almacén corporativo en decadencia: señalización, cajas normalizadas, etiquetas de servicios y terminal verde; contraste entre promesa de orden y ruina.

Mantener misma composición básica, proporción 2:1, escala y posición de entrada; las diferencias permiten seleccionar lenguaje artístico, no redefinir mecánicas.

## Prompt de exploración (ChatGPT/Flow u otro generador)

Concept art para videojuego 2D de perspectiva dimétrica isométrica 2:1 prerenderizada, estética clásica de RPG isométrico, cámara ortográfica fija elevada con ejes de suelo simétricos a ±26,565 grados, sala de búnker subterráneo abandonado de abastecimiento en una región montañosa latinoamericana ficticia, techos retirados y paredes cortadas para ver el suelo, steampunk industrial funcional con tuberías de cobre envejecido, válvulas de latón, instrumentos de presión, hierro ennegrecido, terminal de asistencia con tenue emisión verde, arquitectura brutalista de hormigón húmedo, cajas y estantes industriales, luz cálida ámbar focal y sombras suaves coherentes, decadencia postapocalíptica con óxido y vegetación discreta; materiales táctiles estilizados, formas legibles, una entrada reconocible, paleta carbón oliva arena óxido latón, área tranquila para UI superpuesta; composición limpia sin HUD ni texto inventado ni marcas existentes, sin personajes, sin cámara de perspectiva ni gran angular, sin estética cyberpunk de neón, sin engranajes decorativos gratuitos. Salida horizontal 16:9. Variante A/B/C según énfasis descrito arriba.

Las imágenes conceptuales pueden aproximar la perspectiva, pero no constituyen una cuadrícula utilizable. Si el generador no respeta ejes o escala, recrear el bloqueo en Blender. Para carteles con texto, usar composición controlada en Krita/Figma; no aprobar letras deformadas.

## Encargo técnico reproducible para Claude

Revisar direccion-artistica.md, catalogo-assets.md y este brief, confirmar con Chanty dimensiones de pantalla y área libre de HUD, y con Nicolain la ubicación del minijuego. Preparar únicamente un ensayo reproducible del escenario patrón:
1. Si se dispone de Blender, crear escena de bloqueo con primitivas, escala en metros consistente, cámara ortográfica a azimut 45° y elevación 30°, verificar proyección de rombo 2:1 con cuadrícula; fijar cámara, iluminación, resolución y origen. Si no se dispone, documentar bloqueo y componer un ensayo 2D sin afirmar que se renderizó.
2. Renderizar un fondo provisional 1920×1080 o tamaño acordado, más una referencia de cuadrícula/escala y, si se requiere, objetos separados en PNG RGBA. Usar geometría y materiales sencillos; no instalar servicios, comprar activos ni requerir credenciales sin autorización. No generar todos los búnkeres.
3. Guardar pruebas en docs/referencias-visuales/ con nombres y metadatos, no copiar como arte final. Devolver captura, instrucciones para reproducir, configuración de cámara/luz/escala y rutas. Coordinar con integrador una prueba visual sin cambiar lógica ni escena ajena; si se necesita escena temporal, acordarla.
4. Mateo selecciona variante y aprueba antes de producir fondo definitivo. Integrar solo tras validar escala y separación de HUD.

## Criterios de aprobación
- Silueta de almacén, puerta y terminal reconocibles incluso al tamaño de juego.
- Ejes del suelo 2:1 comprobados y repetibles; no perspectiva convergente.
- Materiales y luz coherentes; tres pilares materiales más decadencia visibles; identidad SIA plausible sin copiar marcas.
- Controles, carta y HUD no se confunden con elementos horneados del fondo; textos ambientales legibles o separados.
- PNG y transparencia comprobados donde corresponda; procedencia/licencia registrada; prueba in-game sin interferir con jugabilidad.

Después de aprobación: fijar referencia patrón y producir ART-002/003/004 con la misma cámara, escala y biblioteca de materiales. Ningún activo está aprobado por el mero hecho de cumplir este brief.
