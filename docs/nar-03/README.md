# NAR-03 · Capítulo 2: El agua primero

El capítulo 2 escrito y jugable, para revisión de dirección. No cambia el juego ni la candidata académica.

## Jugarlo

Con Godot 4.7.2, desde la carpeta del repositorio:

```powershell
& "$env:USERPROFILE\Downloads\Godot_v4.7.2-stable_win64.exe\Godot_v4.7.2-stable_win64.exe" --path . res://prototipos/capitulo2/capitulo2.tscn
```

Dura unos 10 minutos. Es texto y botones: sirve para juzgar historia, decisiones y consecuencias, no el aspecto. Los minijuegos y los dados se simulan eligiendo el resultado.

## Leerlo

| # | Documento |
|---|---|
| 1 | [Estructura, encuentros y consecuencias](01-estructura.md) |
| 2 | [Los cuatro personajes](02-personajes.md) |
| 3 | [Facciones: cómo cambian y qué cambian](03-facciones.md) |
| 4 | [Guion completo](04-guion.md) (se genera desde los datos) |
| 5 | [Lo que viene: instalaciones, pueblos, regiones](05-continuidad.md) |
| 6 | [Recursos que hacen falta](06-recursos.md) |

## Qué es firme

| Aprobado por Mateo | Propuesto aquí, por revisar |
|---|---|
| El agua primero (DEC-24) y el quinto cable (DEC-25) | Todas las escenas y diálogos |
| Encuentros sin combate (DEC-21) | Las salidas concretas de cada encuentro y sus costos |
| Los cuatro personajes y sus rostros (DEC-22, DEC-17) | Sus arcos y relaciones |
| Las ocho criaturas (DEC-20) | Cómo aparecen en este capítulo |
| | La progresión de las facciones y los capítulos 3 y 4 |

## Para tu revisión

Juega una vez y responde lo que no te guste. Estos cuatro puntos cambian el esquema anterior o rozan un misterio:

1. **El certificado ya no se entrega a la fuerza.** En el esquema había una sola salida en la puerta; ahora hay tres y puedes conservarlo.
2. **El peaje entra en la ruta principal**, como tercer encuentro.
3. **UTOPIA habla dos veces:** al elegir turnos («Nadie encendió ese altavoz») y en la última escena.
4. **El quinto cable se puede escuchar.** La aguja sube de noche. El Ingeniero piensa en una bomba, una estufa o un reloj. No se dice más.

## Editar

Los textos se cambian en [`capitulo2.json`](../../data/narrativa/capitulo2.json). Después:

```powershell
python tools/guion_capitulo2.py
```

```powershell
& "$env:USERPROFILE\Downloads\Godot_v4.7.2-stable_win64.exe\Godot_v4.7.2-stable_win64_console.exe" --headless --path . -s res://prototipos/capitulo2/probar.gd
```

El segundo juega 20.000 partidas y avisa si alguna escena, opción o línea queda inalcanzable.
