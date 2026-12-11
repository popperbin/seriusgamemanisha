# MATNICHAN: Última Señal · Manual de usuario

## Instalar y abrir

**Windows:** descomprimir `MATNICHAN-Windows-cf9ffb7.zip` y abrir `MATNICHAN.exe`. No necesita instalación. Si Windows avisa de que el programa es de un editor desconocido, es porque no está firmado digitalmente.

**En línea:** abrir <https://matnichan.vercel.app> en un computador con teclado. No requiere instalar ni crear cuenta.

**Navegador sin Internet:** descomprimir `MATNICHAN-Web-cf9ffb7.zip`, abrir una terminal en esa carpeta, ejecutar `python -m http.server 8000 --bind 127.0.0.1` y entrar a <http://127.0.0.1:8000>. Hacer clic en el juego para que reciba el teclado y se active el sonido.

## Controles

| Acción | Control |
|---|---|
| Caminar | Flechas del teclado |
| Entrar a una instalación | **E** o **Intro** frente a su puerta |
| Elegir botones, cartas y piezas | Clic, o teclado y **Intro** |
| Cerrar la radio | **Esc** |

## Objetivo

Alguien pide por radio que restablezcan la conexión. Recupera las tres instalaciones, en orden, y vuelve a poner en marcha la estación. Que tu salud no llegue a cero.

![Exterior](evidencias/05-exterior.png)

A la izquierda están tus recursos, tu objetivo, la **Radio**, la **Mochila** y el menú. Abajo, el minimapa: el punto verde eres tú.

## Recursos

Empiezas con 60 de agua, comida, salud y energía. Entrar a una instalación cuesta 10 de agua, 8 de comida y 10 de energía, aunque después salgas sin terminar. Perder un desafío quita 15 de salud.

## Los tres desafíos

### 1. Almacén · Parejas

Voltea dos cartas por turno. Tienes 18 intentos para encontrar las seis parejas. Cada una te da un suministro y un consejo de emergencia. **Ganas:** +25 agua, +20 comida.

![Almacén](evidencias/06-almacen.png)

### 2. Laboratorio · Credencial

Haz clic en una pieza junto al hueco para deslizarla, hasta que la tarjeta quede como en la imagen de referencia. No hay límite. **Ganas:** +25 salud y la tarjeta de acceso.

![Laboratorio](evidencias/12-laboratorio.png)

### 3. Contención · Dados

Tú y el Confinado tienen 3 puntos de vida. **Tirar dados:** el número mayor quita un punto al otro. **Impulsar:** gastas 5 de energía y sumas 1 a tu dado. **Retirarse:** abandonas. **Ganas:** +25 energía y la llave de la estación.

![Contención](evidencias/14-contencion.png)

## Radio y mochila

Después de cada instalación llega un mensaje. Es opcional: léelo cuando quieras. La mochila muestra los suministros recuperados.

## Final

Con las tres instalaciones completas aparece **Restablecer estación**. Si la salud llega a cero, la expedición termina y puedes **Reiniciar**. La partida no se guarda al cerrar.

## Problemas frecuentes

| Problema | Solución |
|---|---|
| No suena en el navegador | Hacer clic una vez dentro del juego |
| El teclado no responde en el navegador | Hacer clic dentro del juego |
| La web queda en blanco al abrir el archivo | Hay que usar el servidor local, no doble clic |
| No puedo entrar a una instalación | Completa primero la anterior |
