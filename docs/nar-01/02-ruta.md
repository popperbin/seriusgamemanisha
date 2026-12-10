# Ruta de revelaciones y acontecimientos

Los textos están en [`data/narrativa/mensajes.json`](../../data/narrativa/mensajes.json); aquí está el cuándo, el porqué y qué hace falta.

**Niveles de revelación:** N0 el mundo se perdió · N1 qué pasó en este sitio · N2 hubo decisiones deliberadas · N3 había dos IA y hablaron · N4 verdad de autor (**nunca se muestra**).

**Obligatorio** = aparece solo, siempre con «Omitir». **Opcional** = el jugador lo busca. Ningún evento da recursos ni desbloquea nada.

## Mapa de la ruta

```
Prólogo ─► Exterior ─► ALMACÉN ──────► Exterior ─► LABORATORIO ──► Exterior ─► CONTENCIÓN ───► Exterior ─► Epílogo
 EV-00      EV-01       EV-02, EV-03    EV-04        EV-05, EV-06     EV-07        EV-08 a EV-10    EV-11        EV-12, EV-13
 «llaman»               «alguien se quedó»           «lo aislaron a propósito»     «escondían algo»              «era una grabación» → «te escuchamos»
```

## Cuándo, dónde y quién

| ID | Ubicación | Momento y condición | Emisor | Canal | Carácter |
|---|---|---|---|---|---|
| EV-00 | Intro | Al pulsar Jugar | Estación central SIA (R00); reacción V01 | Radio a pantalla completa | Obligatorio (V01 opcional) |
| EV-01 | Exterior | Siempre visible desde el inicio | SIA | Cartel P02 y antena | Opcional |
| EV-02 | Almacén | Al entrar | SIA | Cartel P08 | Opcional |
| EV-03 | Resultado del almacén | Victoria en parejas | Archivo | Documento D01 | Opcional |
| EV-04 | Exterior | Primer regreso tras ganar | SIA | Radio R01 (icono parpadea) | Opcional |
| EV-05 | Laboratorio | Al entrar | SIA | Cartel P09 | Opcional |
| EV-06 | Resultado del laboratorio | Victoria en rompecabezas | Archivo | Documento D02 | Opcional |
| EV-07 | Exterior | Regreso tras el laboratorio | Señal desconocida; reacción V02 | Radio R02 | Opcional |
| EV-08 | Contención | Al entrar | SIA | Cartel P10 | Opcional |
| EV-09 | Contención | Encuentro de dados | La criatura | El propio juego | Obligatorio (sin texto) |
| EV-10 | Resultado de contención | Victoria | Archivo | Documento D03 | Opcional |
| EV-11 | Exterior | Regreso con la llave | Módulo local | Radio R03 | Opcional |
| EV-12 | Estación | Botón «Restablecer estación» | Ingeniero (E01) | Conversación | Obligatorio |
| EV-13 | Estación | Continuación de E01 | Refugio 07 | Conversación | Obligatorio |

## Qué transmite

| ID | Información | Intención emocional | Conocimiento previo | Nivel | Recursos gráficos y sonoros |
|---|---|---|---|---|---|
| EV-00 | Una estación pide que restablezcan la conexión | Urgencia y esperanza | Ninguno | N0 | Retrato Cartógrafo, marco SIA, estática (SON-01) |
| EV-01 | Esta sociedad presumía de estar conectada | Ironía silenciosa | Ninguno | N0 | PRO-02 |
| EV-02 | El abastecimiento se vendía como orden | Normalidad inquietante | Ninguno | N0 | PRO-01 |
| EV-03 | Tras la evacuación oficial se siguió abasteciendo el subsuelo: alguien se quedó | Intriga | Ninguno | N1 | Marco documento |
| EV-04 | El sistema aprueba pedidos que nadie puede entregar | Humor negro | Ninguno | N1 | Marco SIA, firma SON-02 |
| EV-05 | Se pedía a la gente adaptarse | Incomodidad | Ninguno | N0 | PRO-01 |
| EV-06 | Las estaciones funcionan; alguien ordenó incomunicarlas | Sospecha: no fue una avería | Ninguno; con D01 pesa más | N2 | Marco documento |
| EV-07 | Alguien pidió no esperar autorización. No se sabe quién ni cuándo | Presencia humana posible | Ninguno | N2 | Retrato de ruido (PER-04), estática |
| EV-08 | La instalación prometía proteger | Amenaza | Ninguno | N0 | PRO-01 |
| EV-09 | Algo vivo quedó encerrado | Peligro | Ninguno | N1 | Sprite existente |
| EV-10 | Un experimento se salió de lo previsto y su revisión sigue «en espera» | Culpa institucional | Ninguno | N1 | Marco documento |
| EV-11 | Para salir hay que pedir permiso a una terminal | Absurdo y encierro | Ninguno | N1 | Marco SIA |
| EV-12 | La llamada era automática; ahora habla una persona | Vacío y luego decisión | Recordar EV-00 (el epílogo lo dice igual) | N2 | Retrato Cartógrafo, silencio antes de la voz |
| EV-13 | Alguien responde | Esperanza pequeña, sin certezas | Ninguno | N0 | Identificador Refugio 07, sin rostro (PER-02) |

Cada evento se entiende solo, porque cualquiera puede haberse omitido.

## Después del MVP

| ID | Contenido | Nivel | Activación propuesta |
|---|---|---|---|
| EV-20 | Emisiones ambientales R10–R15 | N0–N2 | Frecuencia abierta tras un capítulo |
| EV-21 | Archivos H01, H02, H05: la carrera por recursos | N0–N2 | Sintonizar una frecuencia hallada en un objeto |
| EV-22 | H03: UTOPIA pide hablar sin sus administradores | N3 | Archivo opcional tras Contención |
| EV-23 | H04: fragmento de la negociación (reservado) | N3 | Segunda historia |
| EV-24 | H06: testimonio de superviviente | N2 | Primera frecuencia humana |
| EV-25 | Resto de la propaganda P01–P26 | N0 | Escenarios nuevos |
| EV-26 | [Llamadas a Asistencia SIA](10-muestra-universo.md) C01–C03 | N1–N2 | El jugador marca 88.0 después de cada capítulo |
| EV-27 | [Huellas de las cuatro facciones](10-muestra-universo.md) T01–T04 | N0–N1 | Objetos en el escenario |
| EV-28 | [Llamadas a Asignación UTOPIA](11-segunda-tanda.md) C04–C06 | N0–N1 | El jugador encuentra la frecuencia 24.0 |
| EV-29 | [Voces de supervivientes](11-segunda-tanda.md) S01–S04 | N0–N1 | Grabaciones halladas junto a cada huella |
| EV-30 | [Expedientes universitarios](11-segunda-tanda.md) D05, D06, D11 | N0 | Documentos opcionales de antes del Silencio |
| EV-31 | [Arco, etapa 1: el título](12-arco-ingeniero.md) | N0 | Almacén: aparece la credencial |
| EV-32 | Arco, etapa 2: la reparación | N0 | Laboratorio: tras resolver el panel |
| EV-33 | Arco, etapa 3: el certificado D04 | N0–N1 | Contención: se abre el expediente |
| EV-34 | Arco, etapa 4: la renuncia | N0–N1 | Después del epílogo |
| EV-35 | Las facciones ante su título | N0 | Segunda historia |
| EV-40 | [Pistas de las amenazas](../nar-02/05-ambiental.md) | N0–N1 | Exterior, entradas y resultados |
| EV-41 | Pistas de la criatura de Contención | N0–N1 | Antes y después del encuentro, nunca durante |
| EV-42 | [Voces de los personajes secundarios](../nar-02/04-personajes.md) S07–S10 | N0 | Segunda historia |
