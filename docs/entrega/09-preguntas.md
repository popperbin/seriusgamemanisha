# Preguntas probables y respuestas

Responder corto y mostrar la pantalla o el archivo.

**¿Por qué es un videojuego serio y no solo entretenimiento?**
Porque cada desafío tiene un objetivo de aprendizaje: administrar recursos, reconocer suministros de emergencia, resolver un problema por pasos y valorar un riesgo. La historia es el motivo para hacerlo.

**¿Cómo saben que se aprende algo?**
Todavía no lo sabemos: no hicimos pruebas con usuarios. Lo que sí podemos observar en una partida son los intentos usados, los movimientos, las veces que se gasta energía y los recursos finales. El siguiente paso es una prueba antes y después con un grupo pequeño.

**¿De dónde salen los consejos de emergencia?**
Se basan en las guías de los CDC sobre emergencias por radiación: entrar a un edificio, permanecer adentro y seguir los avisos. Las referencias están en el informe.

**¿Cuál es el público objetivo?**
Jóvenes y adultos desde 14 años, en aula o taller, con una conversación después de jugar.

**¿Cuál es el MVP y qué quedó fuera?**
Menú, mapa, tres desafíos, recursos, inventario, radio, victoria y derrota. Quedó fuera: guardado, objetos utilizables, resumen de aprendizaje y la segunda historia.

**¿Qué mecánicas y dinámicas hay?**
Mecánicas: caminar, formar parejas, deslizar piezas, tirar dados, gastar energía. Dinámica que producen: reservar recursos porque cada entrada cuesta y cada fallo duele.

**En los dados, ¿conviene gastar energía?**
Sí, cuando importa ganar: con el impulso se gana el turno 21 de 36 veces en lugar de 15, y la probabilidad de ganar el combate sube de 50 % a 81 %. El coste es energía.

**¿Cómo está organizado el proyecto en Godot?**
Una escena principal que controla las pantallas, un *autoload* llamado `Estado` para los recursos y una escena por desafío. Se comunican con señales: cada desafío emite `terminado` con victoria, derrota o abandono.

**¿Por qué los minijuegos no cambian los recursos directamente?**
Para que cada uno se pueda programar y probar solo, y para que un premio no se aplique dos veces.

**¿Usaron TileMap?**
No en esta versión. El exterior son cuatro imágenes grandes y las colisiones son formas colocadas a mano. Sí usamos nodos, escenas instanciadas, señales, `CharacterBody2D`, `Area2D`, `Camera2D`, partículas y shaders.

**¿Qué hizo cada integrante?**
Mateo: dirección, narrativa e identidad. Nicolain: minijuegos, dados e inventario. Chanty: mapa exterior.

**¿Usaron inteligencia artificial? ¿Entonces qué hicieron ustedes?**
Sí, bastante: Claude, Astra, Antigravity y ChatGPT, en código, arte, audio y documentación. Nosotros definimos el juego, programamos las mecánicas y el mapa, decidimos qué se aceptaba y probamos. Está declarado en los créditos y se puede rastrear en los commits.

**¿Los recursos tienen licencia?**
Los externos son CC0, SIL OFL o CC BY 3.0; los iconos CC BY aparecen atribuidos dentro del juego. Quedan por documentar la herramienta de los fondos del exterior y la licencia del repositorio.

**¿Por qué no dice qué es la criatura ni quién contesta?**
Es un misterio deliberado: el juego deja sospechar, no comprobar, y se presta para discutirlo.

**¿Cuánto dura una partida?**
El diseño apunta a 5–10 minutos. *(Si antes de exponer alguien la cronometra, dar el dato real.)*

**¿Qué fue lo más difícil?**
Integrar el trabajo hecho en paralelo. Lo resolvió el contrato de señales y que cada tarea tuviera su rama. *(Cada expositor puede sumar su experiencia.)*

**¿Qué harían con más tiempo?**
Probarlo con usuarios, añadir el resumen de aprendizaje y dar consecuencia a cada recurso.
