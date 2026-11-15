# Diseño visual de la presentación TimesFM–LLR

Se establece una guía para una exposición de 15–20 minutos ante una audiencia
mixta de clima y ciencia de datos. Se utiliza un estilo científico sobrio:
se concede el mayor espacio a la evidencia y se mantiene una jerarquía visual
constante. Se contempla una secuencia de 12–16 diapositivas, sin contar el
apéndice. Esta cantidad se ajustará al contenido y al ensayo oral.

La composición de cada tipo de diapositiva se especifica en [LAYOUT.md](LAYOUT.md).
Se adoptó la paleta Científica por elección del usuario el 13 de octubre de
2026. Se aplica al tema principal y a las nuevas diapositivas. Se conservan
las siete muestras como registro de las alternativas evaluadas.

## Paleta adoptada: Científica

Se utiliza esta asignación en todas las composiciones de la presentación.
No se alternan paletas entre secciones ni se cambian los colores de los modelos.

| Función | Color | Variable CSS del tema |
|---|---|---|
| Fondo | `#FAFBFC` | `--tdew-bg` |
| Texto y títulos | `#172B4D` | `--tdew-text` |
| TimesFM | `#0072B2` | `--tdew-timesfm` |
| LLR de Palacios | `#B45309` | `--tdew-llr` |
| Observaciones, fuentes y texto secundario | `#4B5563` | `--tdew-muted` |
| Rejilla decorativa | `#D1D5DB` | `--tdew-grid` |
| Superficie secundaria | `#FFFFFF` | `--tdew-surface` |

Se mantienen el trazo continuo con círculo para TimesFM y el trazo
discontinuo con cuadrado para LLR. Se emplean los neutrales para las
observaciones y las fuentes. La selección fija la identidad visual;
no constituye una afirmación sobre el desempeño de los modelos.

## Referencias y decisiones de diseño

Se separan las recomendaciones de las fuentes de las medidas adoptadas para
esta presentación. Los tamaños de letra, márgenes, límites de contenido y
colores HEX de esta guía son decisiones del proyecto, no requisitos del MIT.

| Base consultada | Aplicación en TDEW |
|---|---|
| MIT, pp. 4–6 y 19: posición, longitud y otros canales de percepción | Se comparan valores mediante puntos o barras sobre una escala común. No se codifica RMSE mediante tamaños de círculos. |
| MIT, pp. 8–12: discriminación y diferencias perceptibles | Se evitan diferencias de color demasiado sutiles para identificar modelos. |
| MIT, pp. 25–27: atención previa y contraste visual | Se reserva una anotación de énfasis para el dato que sostiene el mensaje de la diapositiva. |
| MIT, pp. 38–44: redundancia e interferencia entre atributos | Se combina el color con el trazo, el marcador y la etiqueta; no se añade una segunda variable decorativa. |
| MIT, pp. 46–53: ejes y valores extremos | Se declara cualquier transformación o recorte; se mantiene visible la existencia de valores fuera de rango. |
| MIT, pp. 55–60: ejes dobles, paneles y proporciones | Se prefieren paneles separados con escalas comparables; se evita estirar el gráfico para exagerar una tendencia. |
| Schloss y Palmer, pp. 551–553 y 567–570 | Se evalúan por separado la preferencia estética, la armonía y la percepción del color sobre el fondo. No se atribuye una preferencia universal a estas paletas. |

Se consultó [MISTI GTL-AI Peru/Uruguay 2026, sesión 4](reference/GTL%20AI%202026_Comm%20with%20Data_Session%204.pdf).
Las páginas indicadas corresponden a las páginas del PDF. En la última
diapositiva se declara la adaptación del curso *Interactive Data Visualization
and Society* del MIT. Se utiliza este material como referencia de comunicación
con datos, sin adoptar su identidad institucional.

Se consultó también [Schloss y Palmer (2011), *Aesthetic response to color
combinations: preference, harmony, and similarity*](reference/13414_2010_Article_27.pdf),
*Attention, Perception, & Psychophysics*, 73, 551–571,
[doi:10.3758/s13414-010-0027-0](https://doi.org/10.3758/s13414-010-0027-0).
Los resultados proceden de experimentos con pares de colores; no se consideran
una validación de legibilidad de diapositivas ni de accesibilidad de estas paletas.

## Jerarquía, texto y tipografía

Se utiliza una sola familia: `Segoe UI`, con alternativas `Arial, sans-serif`.
Se emplean pesos 400 para cuerpo y 600 para títulos. Se evitan fuentes finas,
mayúsculas en párrafos y texto justificado. Se alinea el texto a la izquierda.

| Elemento | Tamaño en el lienzo de 1280 × 720 | Límite de uso |
|---|---:|---|
| Título de portada | 54 px | Tres líneas como máximo |
| Título de diapositiva | 46 px | Dos líneas como máximo, con composición ajustada según LAYOUT.md |
| Texto principal | 30 px | Interlineado 1,25; hasta tres enunciados breves |
| Subtítulo o anotación | 26 px | Hasta tres líneas |
| Etiquetas de gráficos y tablas | 24 px | Se mantienen legibles al proyectar |
| Fuente, condiciones y pie | 20 px | Dos líneas como máximo en la zona de fuentes |
| Identificador de sección o paleta | 20 px | Se utiliza como orientación secundaria |

Se conserva una idea principal por diapositiva. Cuando exista una medición
verificada, se utiliza un título que describa el resultado y delimite su
alcance. Antes de contar con evidencia, se utiliza un título descriptivo, por
ejemplo «Comparación pareada de TimesFM y LLR». Se evita anticipar que un
método es mejor sin una comparación válida.

Se redacta en español y con voz impersonal, conforme a
`ESTILO_REDACCION.md`. Se presenta la temperatura como `TDEW` o `Td`, con
la notación definida al introducirla. Se explican `LLR` y `zero-shot` antes
de usarlos sin desarrollo. Se trasladan las explicaciones extensas a las
notas del presentador; no se reduce la letra para incorporar más contenido.

## Registro de las siete paletas evaluadas

Se mantiene la misma función para cada color en todas las alternativas.
Se incluyen dos colores de modelos y neutrales; no se agregan colores nuevos
para cada diapositiva. Las denominaciones describen alternativas de diseño,
sin atribuirles efectos psicológicos medidos.

| Función | Científica | Océano | Andes | Granate | Nocturna |
|---|---|---|---|---|---|
| Fondo | `#FAFBFC` | `#F7FBFA` | `#FAFAF6` | `#FFFAF8` | `#111827` |
| Texto y títulos | `#172B4D` | `#153E46` | `#23382C` | `#34262B` | `#F3F4F6` |
| TimesFM | `#0072B2` | `#007F7A` | `#287547` | `#9E1B34` | `#56B4E9` |
| LLR | `#B45309` | `#B64A2B` | `#7952A3` | `#246B8E` | `#F0C75E` |
| Observaciones, fuentes y texto secundario | `#4B5563` | `#4B5563` | `#4B5563` | `#4B5563` | `#CBD5E1` |
| Rejilla decorativa | `#D1D5DB` | `#D1D5DB` | `#D1D5DB` | `#D1D5DB` | `#475569` |
| Superficie secundaria | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#1F2937` |

Se seleccionó Científica, con fondo claro y separación azul–ámbar. Se
conserva la comparación con Océano para una variante verde
azulada, Andes para una variante verde–violeta, Granate para una variante
granate–azul y Nocturna para una variante de fondo oscuro. No se utiliza el
logotipo del MIT ni se presenta Granate como una paleta institucional oficial.

Se reservan las superficies secundarias para áreas puntuales, como una
anotación. Se evita convertir cada párrafo en una tarjeta. Se permite una
banda de incertidumbre con baja opacidad, siempre acompañada por una
definición del intervalo. Su relleno no sustituye a las líneas ni a las etiquetas.

### Dos propuestas adicionales de Claude

Se solicitó a Claude Code una revisión de ambos PDF para añadir dos
alternativas. Se conserva la propuesta y su atribución en
[claude-palettes.json](reference/claude-palettes.json). No se sustituyen las
cinco paletas originales. Estas propuestas se conservan como referencia;
se adoptó Científica para la presentación.

| Función | Volcánica | Orquídea |
|---|---|---|
| Fondo | `#19140F` | `#FAF7F2` |
| Texto y títulos | `#F5EFE6` | `#2B2730` |
| TimesFM | `#4FB3BF` | `#9C2B6E` |
| LLR | `#FF8F66` | `#1C6E5D` |
| Observaciones, fuentes y texto secundario | `#C9BBA8` | `#5B5560` |
| Rejilla decorativa | `#3A322B` | `#DAD3C8` |
| Superficie secundaria | `#241D17` | `#FFFDFA` |

Volcánica: Se propone un fondo oscuro cálido con turquesa para TimesFM y coral para LLR. Se conserva la identificación mediante trazo y marcador según los ejemplos de discriminación y redundancia del MIT. Se considera la distinción de Schloss y Palmer entre preferencia por el conjunto, armonía y preferencia por una figura sobre su fondo. El fondo y los matices son decisiones propias para añadir una alternativa a Nocturna; no se supone que el contraste de matiz garantice armonía, preferencia estética o identificación bajo cualquier condición de visión cromática.

Se remite al material MIT, páginas PDF 8, 11, 26, 38, 42, y al artículo de Schloss y Palmer, páginas PDF 5, 7, 14, 17. Los colores HEX son decisiones de diseño; no se presentan como una paleta prescrita por esas fuentes.

Orquídea: Se propone un fondo claro cálido con magenta oscuro para TimesFM y verde azulado para LLR. Se utilizan posición y longitud para cantidades, y color, trazo y marcador para identidad, conforme al material MIT. Se considera el contraste de luminosidad entre figura y fondo estudiado por Schloss y Palmer, manteniendo separadas la preferencia estética y la armonía. La legibilidad se comprueba con las razones de contraste; la elección de estos matices no constituye un resultado del artículo ni una prueba de accesibilidad cromática de esta paleta.

Se remite al material MIT, páginas PDF 8, 11, 15, 16, 19, 38, y al artículo de Schloss y Palmer, páginas PDF 1, 6, 19. Los colores HEX son decisiones de diseño; no se presentan como una paleta prescrita por esas fuentes.

## Identidad de los datos

| Serie | Color | Trazo | Marcador y etiqueta |
|---|---|---|---|
| TimesFM | Color TimesFM de la paleta | Continuo, 4 px | Círculo; etiqueta «TimesFM» |
| LLR de Palacios | Color LLR de la paleta | Discontinuo `10 7`, 4 px | Cuadrado; etiqueta «LLR» |
| Observaciones | Neutral de observaciones | Continuo, 3 px | Sin marcador por defecto; etiqueta «Observaciones» |

Se mantiene esta identidad entre diapositivas, aunque cambie la posición de
los paneles. Se utilizan etiquetas directas cuando exista espacio y una
leyenda cercana cuando las series se crucen. En gráficos densos se colocan
marcadores solo en una submuestra declarada de puntos, sin eliminar datos.

Se utiliza color categórico para modelos. Para cantidades espaciales se
emplea una escala secuencial; para diferencias con signo se utiliza una
escala divergente centrada en cero y se declara qué significa cada extremo.
Se evita codificar una cantidad mediante una sucesión arbitraria de colores
de modelos. Una escala común se conserva al comparar mapas o regiones.

## Gráficos, métricas y evidencia

Se muestran la unidad, el periodo, la población evaluada y la definición de
la métrica junto al resultado o en su fuente. Se comparan los modelos sobre
las mismas celdas y fechas cuando se presenta una comparación pareada.
Se distingue reconstrucción de `Td` de pronóstico de `Td(t+1)`; no se
combinan resultados de ambos protocolos como si fueran equivalentes.

Se utilizan barras con origen en cero. En series temporales o gráficos de
puntos se admite otro intervalo cuando el rango se identifica claramente.
Se evitan ejes dobles para error y costo: se utilizan paneles separados o un
diagrama de puntos con ambas unidades en ejes distintos. Se mantiene la
proporción del gráfico entre métodos y regiones.

Los valores extremos no se eliminan para facilitar la lectura. Si se utiliza
una ampliación, se acompaña de una vista completa o una indicación explícita
de los valores fuera de rango. Se declara una escala logarítmica y se evita
aplicarla directamente a diferencias que incluyen cero o valores negativos.

Se identifica la incertidumbre por su significado y nivel; no se utiliza
una banda decorativa. Se limita la precisión a la respaldada por los datos.
Se reserva el énfasis para la comparación que se explica, sin colorear cada
número favorable ni usar rojo y verde como único código de desempeño.

Se registran fuentes abreviadas en la diapositiva y referencias completas
en el apéndice o en las notas. Para cifras del proyecto se incluye el
archivo o experimento, su versión o ejecución y las condiciones que
permiten interpretarlas. Las muestras de diseño se rotulan «Datos simulados».

## Contraste y evaluación de las alternativas

Se adopta un contraste mínimo de 4,5:1 para todo texto informativo,
incluido el texto secundario, como criterio de diseño conservador. Se toma
como referencia [WCAG 2.2, contraste de texto](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
Para trazos y marcadores informativos se comprueba al menos 3:1 frente al
fondo según [WCAG 2.2, contraste no textual](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).
La rejilla es decorativa: no se necesita para identificar los valores y no
se utiliza como único límite informativo.

Se calcularon las siguientes razones mediante luminancia relativa sRGB.
Se muestran dos decimales, pero se comprueban los valores sin redondear.
Se presentan como comprobación de estas combinaciones, no como garantía
de accesibilidad completa ni de funcionamiento con cualquier proyector.

| Paleta | Texto/fondo | TimesFM/fondo | LLR/fondo |
|---|---:|---:|---:|
| Científica | 13,61:1 | 5,01:1 | 4,85:1 |
| Océano | 11,13:1 | 4,66:1 | 5,03:1 |
| Andes | 11,99:1 | 5,39:1 | 5,66:1 |
| Granate | 13,91:1 | 7,62:1 | 5,68:1 |
| Nocturna | 16,12:1 | 7,69:1 | 11,01:1 |
| Volcánica | 16,00:1 | 7,43:1 | 8,16:1 |
| Orquídea | 13,69:1 | 6,58:1 | 5,72:1 |

Se comparan las alternativas en [style-lab.qmd](style-lab.qmd), con la misma
portada, explicación del método y serie temporal para cada paleta. Se
mantienen constantes los datos simulados, el contenido y las dimensiones.
Se generan 24 diapositivas: dos de orientación, veintiuna muestras y una
de evaluación. Se puede visualizar `_output/style-lab.html` después del renderizado.

Se registra una puntuación de 1 a 5 por criterio, con 5 como valoración
más favorable. No se suman las puntuaciones para ocultar una dificultad
de lectura. Se descarta cualquier alternativa cuyo texto o identidad de
modelos no pueda leerse en las condiciones de exposición.

| Criterio | Comprobación |
|---|---|
| Legibilidad | Se leen títulos, ejes y fuentes desde el fondo de la sala. |
| Identificación | Se distinguen TimesFM, LLR y observaciones, también en escala de grises. |
| Preferencia estética | Se registra cuánto agrada la composición completa. |
| Armonía | Se registra si los colores se perciben como un conjunto coherente. |
| Figura sobre fondo | Se registra la percepción de líneas y etiquetas sobre su fondo. |

Se evalúa la muestra con el proyector previsto cuando esté disponible.
Una comprobación de contraste y de escala de grises no sustituye a una
evaluación de visión cromática ni a una prueba de proyección.

## Aplicación en Quarto

Se aplica Científica a la presentación principal mediante `theme.scss`,
con las variables de color de la tabla de la paleta adoptada. Se usa un tema
independiente para la muestra, con variables CSS por paleta y estilos
limitados a sus diapositivas. Se utiliza el soporte de
[temas Reveal.js de Quarto](https://quarto.org/docs/presentations/revealjs/themes.html).

Se conserva el tamaño 1280 × 720, navegación lineal, recursos incrustados
y transiciones sin desplazamientos en la muestra. Se evita el desplazamiento
vertical dentro de una diapositiva. Se conserva la muestra de siete paletas
para documentar la selección; sus alternativas no cambian el tema principal.
