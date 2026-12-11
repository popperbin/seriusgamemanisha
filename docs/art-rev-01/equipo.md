# Equipo de campo · entrega para Nicolain

La mochila, la radio y el botiquín se revisan ahora en [muestras nativas de 24×24](muestras/README.md). La siguiente ficha corresponde a la entrega anterior.

Astra dibujó el equipo con ImageGen integrado, tomando como referencia el Cartógrafo A de INT-02. La [lámina original](maestros/equipo.png) y el [exportador](../../tools/art_rev_01/equipo.py) permiten repetir el corte y la composición de estados.

[Atlas transparente de 256×256](equipo.png) · [PNG individuales](../../assets/art_rev_01/equipo). Cada celda mide 64×64, tiene origen en la esquina superior izquierda y se centra en (32,32). Importación sin mipmaps y muestreo por vecino más próximo.

| Fila | Columna 1 | Columna 2 | Columna 3 | Columna 4 |
|---|---|---|---|---|
| 1 | mochila | mochila_abierta | radio | botiquin |
| 2 | agua | barras | racion | inyeccion |
| 3 | caja | inventario_normal | inventario_enfocado | inventario_activo |
| 4 | radio_pendiente | | | |

Los seis identificadores de suministros y la señal `suministro_recuperado(id, nombre, icono)` siguen siendo los de Nicolain. El mismo PNG de cada suministro aparece en las cartas y en la mochila. El indicador de radio usa el contador existente de mensajes sin leer.
