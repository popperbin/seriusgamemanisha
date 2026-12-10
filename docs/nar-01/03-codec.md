# Sintonía: el sistema de comunicaciones de MATNICHAN

«Sintonía» es nombre provisional (DEC-02). Referencia explícita: el Codec de *Metal Gear Solid*. Se toma su función —una voz con cara y frecuencia, que se consulta aparte de la acción y da personalidad a cada interlocutor— y no su interfaz, personajes ni sonidos.

**Aparato elegido por Mateo:** el [Medidor de campo](https://github.com/popperbin/seriusgamemanisha/pull/19). El Folio de guardia y el Receptor de manivela no se descartan: quedan como objetos del juego (OBJ-07 y OBJ-08). Propuesta de uso, sin aprobar: el Folio para abrir expedientes y el Receptor como la radio de los supervivientes.

## Qué se toma y qué se hace distinto

| Del Codec | En Sintonía |
|---|---|
| Cada interlocutor tiene frecuencia e identidad | Igual |
| Retratos con expresión mientras se lee | **Una sola ventana** que cambia según quién habla, no dos retratos enfrentados |
| Número de frecuencia protagonista, medidor central | **Dial horizontal con aguja**, como una radio de taller; el medidor analógico del Cartógrafo marca la señal |
| Llamada entrante que corta la acción | **Nunca corta**: el icono parpadea y espera |
| Estética militar digital | Latón, papel, fósforo verde: steampunk industrial |

## Pantalla

```
┌─ SINTONÍA ─────────────────────────────────────────────────────┐
│  24.0        55.5              88.0 ▼          104            │  ← dial
│ ──┴───────────┴─────────────────┴───────────────┴──────        │
├──────────────┬─────────────────────────────────────────────────┤
│              │  SIA                          ◇ AUTOMÁTICO      │
│  [ retrato   │                                                 │
│    64×64     │  Su solicitud de alimentos ha sido aprobada.    │
│    ×4 ]      │  La entrega se realizará cuando se restablezca  │
│              │  el servicio de entregas.                       │
│  señal ▮▮▮▯  │                                                 │
├──────────────┴─────────────────────────────────────────────────┤
│  [ Siguiente ]      [ Registro ]      [ Cerrar ]               │
└────────────────────────────────────────────────────────────────┘
```

Texto siempre visible; se maneja con teclado (Intro avanza, Esc cierra); nada depende solo del color o del sonido.

## Tipos de transmisión

El campo `tipo` del mensaje decide el marco.

| `tipo` | Rótulo | Ventana | Sonido | Ejemplo |
|---|---|---|---|---|
| `conversacion` | EN DIRECTO | Retrato con expresión | Estática leve | E01 |
| `automatico` | ◇ AUTOMÁTICO | Emblema sobre fósforo verde | Firma de SIA | R01, R03 |
| `desconocida` | ? SIN IDENTIFICAR | Ruido con silueta | Estática fuerte | R02 |
| `archivo` | ▤ ARCHIVO · fecha ilegible | Emblema sobre papel o cinta | Chasquido de cinta | H03 |
| `superviviente` | ● GRABACIÓN | Objeto personal, sin emblema | Voz sucia | H06 |
| `documento` | ▤ DOCUMENTO | Hoja con sello | Papel | D01 |
| `recuerdo` | ◌ RECUERDO | Sin emisor: la imagen se apaga | Silencio | M02 |
| `cartel` | — | No pasa por Sintonía: está en el escenario | — | P08 |

## Retratos y expresiones

| Quién | Expresiones |
|---|---|
| Ingeniero (el Cartógrafo) | neutra, concentrada, sorpresa, abatimiento (las mismas emociones que sus gestos ya animados) |
| SIA | estable, degradada |
| UTOPIA | estable, interrumpida |
| Desconocido | ruido (2–3 fotogramas) |
| Refugio 07 | sin rostro: onda que se mueve con el texto |

## Frecuencias (provisionales, DEC-15)

88.0 SIA · 88.4 módulos locales · 24.0 UTOPIA · 55.5 emergencia · 07.0 Refugio 07 · `--.-` sin identificar.

## Reglas de interrupción

Las de [narrativa.md §2](../narrativa.md#2-canales-de-información), sin cambios: como mucho un mensaje por regreso al mapa; nunca durante un minijuego, el menú o una lectura; sin temporizadores; los mensajes no caducan; solo la intro y el final aparecen solos.

## Alcance

| Capacidad | MVP (ya está) | MVP ampliado (P1) | Futuro (P2+) |
|---|---|---|---|
| Aviso con contador y registro de radio | ✔ | | |
| Intro y epílogo omitibles | ✔ | | |
| Textos leídos desde JSON | | ✔ | |
| Nombre del emisor, rótulo de tipo y frecuencia | | ✔ | |
| Documentos guardados en el registro | | ✔ | |
| Pantalla Sintonía con retratos y expresiones | | ✔ | |
| Señales desconocidas y archivos UTOPIA con marco propio | | | ✔ |
| El jugador gira el dial y llama (comunicaciones iniciadas por él) | | | ✔ |
| Frecuencias que se descubren en objetos y documentos | | | ✔ |
| Voces grabadas, baterías para sintonizar | | | ✔ |

En el MVP, «iniciar una comunicación» es abrir el registro y volver a escuchar. Después: girar el dial a una frecuencia conocida y obtener una emisión o un comentario del Cartógrafo.

## Estados de un mensaje

`bloqueado` → (se cumple `condicion`) → `sin leer` → (se abre) → `leído`. Reiniciar la partida lo borra todo. El estado vive en la partida, no en el JSON.

Valores de `condicion`: `inicio`, `ambiente:<lugar>`, `resultado:<instalación>`, `tras:<instalación>`, `final`, `futuro`.
