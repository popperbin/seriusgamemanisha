# AUD-01 · Identidad sonora integral de MATNICHAN: Última Señal (Fase 1)

**Ejecutor:** Google Antigravity  
**Dirección creativa y aprobación:** Mateo  
**Coordinación:** Claude (narrativa), Astra (arte), Nicolain y Chanty (técnica)  
**Rama:** `audio/aud-01` (base `origin/integracion/astra-mvp-01` `8522b19`, sin modificar la candidata académica)

---

## 1. Recuperación del universo y restricciones del canon

A partir de la revisión de `NAR-01` (`origin/narrativa/nar-01`), `NAR-02` (`origin/narrativa/nar-02`), el **PR #19** (`arte/art-nar-01` y acta de Mateo), el **Expediente de Contención** (`docs/nar-02/03-contencion.md`), `docs/matnichan/05-audio.md` (`docs/dir-01-consolidacion`) y los recursos actuales en `assets/CREDITOS.md`:

- **Premisa sonora:** *El mundo dejó de hablar. Algo sigue transmitiendo.* El sonido es parte de la trama: una llamada comercial y automática que se repite durante doce años, y una señal humana incierta que rompe ese vacío.
- **Geografía y materialidad:** región montañosa latinoamericana ficticia, húmeda y lluviosa; arquitectura brutalista de hormigón, túneles, centrales hidroeléctricas, cableado aéreo, terminales de fósforo verde, latón, baquelita y cinta magnética envejecida.
- **Sintonía y Medidor de campo (DEC-13 / PR #19):** el aparato aprobado es el **Medidor de campo**. Reglas firmes:
  - El texto siempre es visible y **nada depende únicamente del sonido**.
  - La radio **nunca interrumpe** un minijuego ni usa temporizadores.
  - **Prohibido** imitar los tonos del Codec de *Metal Gear Solid*.
- **SIA vs. UTOPIA (DEC-07, DEC-08, `05-audio.md`):**
  - **SIA (88.0 / 88.4 módulos locales):** superinteligencia corporativa e hipercapitalista (*«Tú pregunta, nosotros pensamos»*). Transmite **comodidad comercial, cortesía administrativa y asistencia automatizada**. En el Capítulo 2 (`08-capitulo-2.md`), su firma también funciona como **timbre de comida** que atrae a la jauría de perros (`ENM-03`).
  - **UTOPIA (24.0):** planificación colectiva y asignación centralizada. Transmite **coordinación, simetría, distribución y orden colectivo**. Debe distinguirse de SIA por timbre, intervalo y ritmo — no solo por volumen o color.
- **El Confinado (DEC-19 / `03-contencion.md`):** es el jefe de Contención. **Regla crítica:** ni su voz ni sus sonidos ambientales pueden confirmar que fue anteriormente una persona. La duda entre organismo adaptado, accidente biológico y ocupante olvidado debe permanecer intacta.
- **Refugio 07 (DEC-04):** voz/presencia sin rostro ni nombre en el epílogo (`07.0`); parece humana sin confirmación explícita.
- **Diálogos:** no se introducen diálogos nuevos sin coordinación con Claude.

### Estado sonoro actual en el repositorio

- **En la candidata (`integracion/astra-mvp-01`):** `interfaz/cambio.ogg`, `juego/acierto.ogg`, `dado.ogg`, `derrota.ogg`, `error.ogg`, `impacto_golpe.ogg`, `impacto_metal.ogg`, `victoria_cartas.ogg` (todos CC0 de OpenGameArt/Kenney/HaelDB/rubberduck/sauer2/flush). **No hay música ni ambientes integrados.**
- **En rama artística (`arte/art-prod-01`, #12):** existen además `interfaz/clic.ogg`, `pasar.ogg`, `juego/carta_voltear.ogg`, `cartas_barajar.ogg`, `ambiente/estatica_radio.ogg`, `fabrica_bucle.ogg`, `tension.ogg` y `musica/victoria.ogg` (todos CC0).
- **Huecos pendientes en `catalogo.json`:** `SON-01` (integrar estática de mensaje nuevo), `SON-02` (firma de SIA < 1,5 s mono), `SON-03` (barrido de dial < 1 s mono), más toda la identidad musical original y biblioteca de diseño sonoro propio.

---

## 2. Verificación de herramientas

Detalle completo en [AUD-01-verificacion-herramientas.md](AUD-01-verificacion-herramientas.md).  
En síntesis:
- **Google Flow (`flow.google.com`)**: sesión activa (`matmol2044@gmail.com`), pero el servidor MCP solo cubre imagen/video y bloquea clics automatizados en proyecto por detección anti-bot (`captcha_detected`). Flow Music / Lyria 3.5 opera solo vía web manual (con SynthID).
- **Google AI Studio / Gemini Audio**: `$env:GEMINI_API_KEY` devolvió `HTTP 401 Unauthorized`; la suscripción de consumidor Google AI Pro no otorga acceso API gratuito sin vincular Google Cloud Billing.
- **Cadena local operativa ($0, 100 % reproducible y libre de derechos de terceros):** `Python 3.11.3` (`tools/audio/matnichan_dsp.py`, `generar_fase1.py`), `FFmpeg 9.0.2` + `FFprobe 9.0.2` (`masterizar_fase1.py`) y `Godot 4.7.2` (`GL Compatibility`).

---

## 3. Exploración musical: tres direcciones y fusión coherente

### Estudio de referencias (estructura, instrumentación y tratamiento, sin copiar)

| Referencia | Qué se estudia | Qué se evita |
|---|---|---|
| **JRPG clásico de cámara (*Chrono Trigger*, *Octopath Traveler*)** | Melodías memorables con leitmotiv claro de 5–7 notas que cambia de instrumentación según el capítulo; arpegios acústicos íntimos y transición limpia hacia tensión rítmica. | Orquestaciones sinfónicas grandilocuentes, coros épicos o timbres de fantasía medieval. |
| **Retrofuturismo postapocalíptico (*Fallout*)** | Contraste irónico entre música comercial/institucional optimista de época y el vacío de las ruinas; uso narrativo de radio y estática como presencia viva del mundo. | Pastiche jazz/swing de EE. UU. años 50 o copiar estándares licenciados. |
| **Comunicación táctica (*Metal Gear Solid* Codec)** | Función narrativa del pulso técnico y diferenciación instantánea de canales/frecuencias. | Copiar los pitidos digitales, la cadencia o la estética militar del Codec. |

### Las tres direcciones propuestas (muestras audicionables en Fase 1)

1. **Dirección A · JRPG orquestal y acústico (`dir_A_jrpg_acustico.ogg`)**
   - *Carácter:* íntimo, humano, melancólico y cercano al taller del Ingeniero.
   - *Instrumentación:* cuerda pulsada (modelado físico Karplus-Strong), viento madera cálido, piano con fieltro y sección reducida de cuerdas en Re menor / dórico (80 BPM, bucle de 24 s).
   - *Aporta a MATNICHAN:* empatía con el protagonista, humanidad frágil y memorabilidad melódica.
2. **Dirección B · Retrofuturismo analógico e industrial (`dir_B_retrofuturismo_industrial.ogg`)**
   - *Carácter:* maquinaria envejecida, válvulas tibias, cinta magnética con deriva de velocidad (*wow & flutter*) y precisión de relés.
   - *Instrumentación:* polisinte analógico, bajo de válvula saturado, percusión de relé y golpes metálicos amortiguados (96 BPM, bucle de 20 s).
   - *Aporta a MATNICHAN:* identidad tecnológica retrofuturista, sátira burocrática de SIA/UTOPIA y pulso de combate/maquinaria.
3. **Dirección C · Exploración melancólica y ambiental (`dir_C_ambiental_melancolico.ogg`)**
   - *Carácter:* aire húmedo de ladera montañosa, hormigón vacío, espera silenciosa y peso de los 12 años de El Silencio.
   - *Instrumentación:* viento filtrado en banda, dron grave de estación en Re2, notas aisladas de piano con cola larga y armónicos vítreos (bucle de 24 s).
   - *Aporta a MATNICHAN:* espacio para leer textos sin fatiga auditiva, misterio en exteriores y amenaza sorda en Contención.

### Propuesta de fusión coherente (A + B + C)

Se recomienda **adoptar la síntesis A + B + C** demostrada en `tema_principal_p3_sintesis.ogg`:
- **Base espacial (C):** colchón de hormigón/viento que nunca compite con el texto de Sintonía ni los minijuegos.
- **Voz del protagonista y la esperanza (A):** piano de fieltro, cuerda pulsada y madera para el motivo del Ingeniero y el Refugio 07.
- **Voz de la civilización perdida y las máquinas (B):** cinta analógica, válvulas y relés para SIA, UTOPIA, Laboratorio y combate por turnos.

---

## 4. Tres propuestas de Tema Principal (motivo compartido)

Las tres propuestas comparten exactamente el mismo **Leitmotiv «Última Señal»** (`D4 → A4 → Bb4 → A4 → F4 → E4 → D4` y respuesta ascendente hacia `C5`), a **80 BPM (bucle continuo de 36,0 s)**:

| Propuesta | Archivo OGG | Enfoque | Cuándo elegirla |
|---|---|---|---|
| **P1 · Cámara del Cartógrafo** | `tema_principal_p1_camara.ogg` | Énfasis Dirección A + tictac discreto de medidor | Si Mateo prefiere un tono predominantemente cálido, cercano a JRPG clásico de autor. |
| **P2 · Frecuencia Analógica** | `tema_principal_p2_analogico.ogg` | Énfasis Dirección B + portadora sutil de radio | Si Mateo prefiere un peso marcadamente retrofuturista, mecánico y de radio analógica. |
| **P3 · Síntesis MATNICHAN** *(Recomendada)* | `tema_principal_p3_sintesis.ogg` | Fusión progresiva C → A → A+B+C | Integra paisaje montañoso, fragilidad humana y maquinaria retrofuturista en un solo arco motívico. |

---

## 5. Identidad acústica de las instituciones y Sintonía (Fase 1)

| Recurso | Archivo OGG | Formato | Propósito narrativo y diseño acústico |
|---|---|---|---|
| **SIA · Firma comercial (`SON-02`)** | `sia_firma_son02.ogg` | Mono · 1,15 s | Tres notas cálidas ascendentes (`F4–A4–C5` + halo `E5`) en campana eléctrica de anuncio amable. Suena confiable, comercial y servicial; también funciona como timbre de dispensador para la jauría en el Capítulo 2. |
| **SIA · Módulo degradado (`88.4`)** | `sia_modulo_degradado.ogg` | Mono · 1,25 s | Misma firma de tres notas pasada por altavoz antiguo con caída de velocidad de cinta, relé de apertura y estática leve. |
| **SIA · Melodía de espera** | `sia_espera_bucle.ogg` | Estéreo · 16,0 s (bucle) | Muzak retrofuturista de vestíbulo en cinta tibia (`Fmaj7–Dm7–Bbmaj7–C7sus4`), absurdamente optimista frente a la ruina. |
| **UTOPIA · Firma (`24.0`)** | `utopia_firma.ogg` | Mono · 1,20 s | Cuatro pulsos simétricos en quintas/octavas justas (`D4–A4–D5–A4`) con órgano armónico seco y sellos de teletipo. Sin tercera mayor comercial: transmite orden colectivo y cálculo exacto. |
| **UTOPIA · Espera / Coordinación** | `utopia_espera_bucle.ogg` | Estéreo · 16,0 s (bucle) | Ostinato geométrico regular a 90 BPM sobre quinta pedal y metrónomo mecánico. |
| **Sintonía · Barrido (`SON-03`)** | `sintonia_barrido_son03.ogg` | Mono · 0,78 s | Interruptor físico de baquelita, barrido heterodino analógico y ráfaga corta de onda corta. No imita tonos de Codec. |
| **Boceto Intro · La llamada** | `intro_llamada_boceto.ogg` | Estéreo · 20,0 s | Sintonización inicial a 88.0, retransmisión automática de SIA y entrada del motivo de Última Señal en piano/cuerda. |
| **Boceto Contención · Ambiente** | `contencion_ambiente_boceto.ogg` | Estéreo · 24,0 s (bucle) | Zumbido hidráulico, tubería resonante y pulso mecánico-biológico ambiguo que **no confirma naturaleza humana**. |

---

## 6. Arquitectura planificada para Fases 2–4 (tras aprobación de Fase 1)

### Mapa de banda sonora (Fase 2) — Variaciones sobre el motivo «Última Señal»

- **Tema principal de MATNICHAN** (versión aprobada P1/P2/P3 extendida y pulida).
- **Motivo del Ingeniero:** reducción íntima a piano de fieltro y cuerda pulsada (reemplaza la épica por oficio manual y duda).
- **Identidad SIA / UTOPIA:** familias de jingles, esperas y variantes degradadas.
- **Introducción narrativa:** radio en bucle automático + entrada del motivo al encenderse el objetivo.
- **Exterior:** viento de ladera, agua filtrada y aparición fragmentada del motivo en madera/cuerda.
- **Almacén (ámbar):** pulso seco de inventario, cinta cálida, ostinato discreto que no estorbe la memoria de parejas.
- **Laboratorio (verde):** pulso armónico de osciloscopio/reparación y motivo en modo suspendido.
- **Contención (rojo):** drones graves, intervalos de tritono/cuarta tensa, metal y silencio expectante.
- **Combate por turnos:** ritmo táctico en 80–96 BPM con relés, bajo de válvula y tensión de dados sin saturar el SFX.
- **Jefe final: El Confinado:** inversión grave del motivo principal con resonancia de compuerta y fuelle ambiguo (sin rasgos vocales humanos).
- **Victoria y derrota:** resolución cálida contenida (no triunfalista) y caída seca de cinta sin melodrama.
- **Epílogo y Refugio 07:** silencio tras descubrir la grabación, seguido de una variante desnuda y luminosa del motivo cuando alguien responde.

### Biblioteca de diseño sonoro planificada (Fase 2)

Pasos por superficie (tierra húmeda, rejilla metálica, hormigón), compuertas/válvulas/maquinaria, viento/lluvia/vegetación, interiores industriales, estática/frecuencias de Sintonía, botones/navegación, inventario/papel/credenciales, tiradas de dados, impactos de combate, comportamiento acústico no-humano del Confinado y alertas institucionales diferenciadas (SIA vs. UTOPIA).

---

## 7. Escaparate sonoro en Godot 4.7.2 y entrega

- **Escena independiente:** abrir `res://escaparate/aud_01/escaparate_aud01.tscn` con **F6** en Godot 4.7.2. Permite audicionar todas las pistas, comprobar bucles, ajustar ganancia y disparar firmas/SFX encima de temas o ambientes.
- **Archivos descargables para revisión de Mateo:**
  - Maestros WAV (44.1 kHz, 16-bit PCM, excluidos de importación Godot vía `.gdignore`): `assets/audio/aud_01/maestros/*.wav`
  - Derivados Godot OGG Vorbis (44.1 kHz): `assets/audio/aud_01/ogg/*.ogg`
  - Catálogo técnico QA y trazabilidad: `assets/audio/aud_01/catalogo_fase1.json`

### Decisiones solicitadas a Mateo para pasar a Fase 2

1. **Tema principal:** elegir entre **P1 (Cámara JRPG)**, **P2 (Analógico)** o **P3 (Síntesis A+B+C, recomendada)**, e indicar ajustes de tempo, brillo o densidad.
2. **SIA (`88.0` / `88.4`) y UTOPIA (`24.0`):** confirmar si el contraste comercial/amable (SIA) frente a simétrico/colectivo (UTOPIA) funciona y si `sia_firma_son02` cumple también como timbre de comida para el Capítulo 2.
3. **Sintonía y Contención:** validar `sintonia_barrido_son03` y el tono ambiguo (no humano) de `contencion_ambiente_boceto`.
