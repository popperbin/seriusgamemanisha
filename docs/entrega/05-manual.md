# MATNICHAN: Última Señal · Manual de usuario

## Instalar y abrir

> Versión INT-04 (integración definitiva). Los paquetes se llaman `MATNICHAN-windows-<SHA>.zip` y `MATNICHAN-web-<SHA>.zip`; el SHA y sus huellas están en la PR consolidada. La esquina inferior derecha de la versión Web muestra el SHA que se está jugando.

**Windows:** descomprimir `MATNICHAN-windows-<SHA>.zip` y abrir `MATNICHAN.exe`. No necesita instalación. Si Windows avisa de que el programa es de un editor desconocido, es porque no está firmado digitalmente.

**En línea:** abrir <https://matnichan.vercel.app> en un computador con teclado. No requiere instalar ni crear cuenta. Hasta que Mateo apruebe la candidata, esa dirección sigue sirviendo v0.2.

**Navegador sin Internet:** descomprimir `MATNICHAN-web-<SHA>.zip`, abrir una terminal en esa carpeta, ejecutar `python -m http.server 8000 --bind 127.0.0.1` y entrar a <http://127.0.0.1:8000>. Hacer clic en el juego para que reciba el teclado y se active el sonido.

## Controles

| Acción | Control |
|---|---|
| Caminar | **WASD** o flechas del teclado (también cruceta o palanca de un mando) |
| Entrar a una instalación | **Intro** frente a su puerta, o el botón «Abrir compuerta» |
| Elegir botones, cartas, piezas y objetos | Clic, o **Tab**/flechas y **Intro** |
| Saltar el prólogo narrado | Botón «Omitir» o **Esc** |
| Abrir la mochila o la radio | Botones **Mochila** y **Radio** abajo a la izquierda |
| Cerrar la radio o el registro | **Esc** o «Volver al mapa» |

## Objetivo

Al pulsar Jugar, un prólogo narrado de cuatro fragmentos presenta el mundo; se puede omitir. La estación central SIA pide por radio que restablezcan la conexión. Recorre el Almacén, el Laboratorio y Contención, consigue la señal de SIA y llévala a la Estación SIA. Sigue el minimapa: marca el siguiente destino.

![Exterior](../int-04/capturas/exterior.png)

## Supervivencia

Arriba a la derecha están **Salud**, **Hambre**, **Sed** e **Infección** (al 100 % estás libre de infección). Las barras cambian de color al bajar del 25 % y del 10 %.

- Al salir del Almacén y del Laboratorio pasa el tiempo: **Hambre** baja 45. Come **Barras de energía** o el **Kit de alimento militar** (+45).
- En el camino a Contención bajan **Sed** e **Infección**. Antes de entrar debes beber la **Botella de agua** y aplicar la **Inyección**; el juego te avisa y guarda esos objetos hasta entonces.
- El **Botiquín** devuelve la salud al máximo.

## Las tres instalaciones

### 1. Almacén · Parejas

Voltea dos cartas por turno y reúne los seis suministros: botiquín, botella de agua, barras de energía, kit de alimento militar, inyección y radio de emergencia. Van a la mochila.

![Almacén](../int-04/capturas/almacen.png)

### 2. Laboratorio · Credencial

Desliza las piezas hasta formar la tarjeta de acceso. La tarjeta abre Contención.

### 3. Contención · Dados

Tú y el Confinado tienen 3 puntos de vida. **Tirar dados:** el número mayor quita un punto al otro; en empate nadie pierde. **Impulsar:** gastas 5 de energía y sumas 1 a tu dado. Si ganas, obtienes la **Señal de SIA**.

Si pierdes la primera vez, te retiras con salud 1 y vuelves al mapa: usa el botiquín si lo tienes y vuelve a entrar. **La segunda derrota termina la partida.**

![Contención](../int-04/capturas/contencion.png)

## Radio

Al empezar y después de cada instalación llegan transmisiones: documentos del archivo y mensajes por radio, con el aparato, el retrato de quien habla y su frecuencia. El botón **Radio** muestra cuántas hay sin leer y abre el registro para leerlas o releerlas cuando quieras.

## Final

En la Estación SIA, transmite la señal. Escucharás la respuesta: no es lo que esperabas. Después aparece **Señal restablecida** y puedes volver al menú. Si el Confinado te derrota dos veces, la estación queda en silencio. Desde el menú, **Jugar** empieza una partida nueva desde cero. La partida no se guarda al cerrar.

## Problemas frecuentes

| Problema | Solución |
|---|---|
| No suena en el navegador | Hacer clic una vez dentro del juego |
| El teclado no responde en el navegador | Hacer clic dentro del juego |
| La web queda en blanco al abrir el archivo | Hay que usar el servidor local, no doble clic |
| No puedo entrar a una instalación | Completa primero la anterior; para Contención necesitas la tarjeta, el agua y la inyección |
