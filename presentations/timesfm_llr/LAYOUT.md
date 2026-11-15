# Composición de diapositivas TimesFM–LLR

Se especifican diez composiciones para una presentación de 15–20 minutos.
Se utilizan la tipografía, la identidad de modelos y las reglas de evidencia
de [DESIGN.md](DESIGN.md). Cada esquema representa distribución, no un
resultado científico. Los detalles extensos se conservan en notas o apéndices.

Se adopta Científica en las diez composiciones: fondo `#FAFBFC`, texto
`#172B4D`, TimesFM `#0072B2` y LLR `#B45309`. Se mantienen observaciones
y fuentes en `#4B5563`. La elección de paleta no modifica los márgenes,
las proporciones ni los límites de contenido definidos a continuación.

## Lienzo, bandas y alineación

Se adopta un lienzo 16:9 de 1280 × 720 px. Se mide desde la esquina superior
izquierda y se conserva un margen lateral de 64 px. Se utiliza una zona de
contenido de 1152 px de ancho y una separación de 32 px entre paneles.
Los porcentajes de columnas se aplican al ancho restante tras descontar
la separación: por ejemplo, dos columnas iguales miden 560 px cada una.

| Zona | Coordenadas | Función |
|---|---|---|
| Título y orientación | `x=64…1216`, `y=40…128` | Se sitúan el título y un identificador breve. |
| Contenido | `x=64…1216`, `y=144…620` | Se sitúan gráficos, diagramas y explicación. |
| Fuentes y condiciones | `x=64…1152`, `y=640…684` | Se reserva espacio para hasta dos líneas de 20 px. |
| Numeración | Esquina inferior derecha | Se mantiene libre de fuentes y etiquetas. |

Se utiliza un título de una línea por defecto. Si necesita dos líneas,
se omite el identificador secundario y se amplía la zona del título hasta
`y=160`; el contenido comienza en `y=176`. Se divide la diapositiva si
el contenido deja de caber en el espacio restante.

```text
┌────────────────────────────────────────────────────────┐
│  Título / identificador                           40 px  │
│                                                        │
│  ┌──────────────── contenido ──────────────────────┐    │
│  │                                                │    │
│  │                                                │    │
│  └────────────────────────────────────────────────┘    │
│  Fuente · periodo · condiciones               número    │
└────────────────────────────────────────────────────────┘
   64 px                                        64 px
```

Se alinean los títulos, gráficos y fuentes con la misma guía izquierda.
Se evitan paneles de distinto tamaño para métodos que se comparan en
igualdad de condiciones. Los límites siguientes son máximos; no se llenan
las áreas si el mensaje necesita menos contenido.

## 1. Portada

Se introduce el tema y la relación entre TimesFM y LLR. Se utiliza una
composición 60/40, sin gráfico de resultados. Se permite una ilustración
vectorial abstracta de series temporales en la zona derecha.

```text
┌───────────────────────────────┬────────────────────┐
│  TDEW / contexto              │                    │
│                               │  Motivo visual     │
│  Título, hasta tres líneas    │  de series         │
│  Subtítulo, dos líneas        │  temporales        │
│                               │                    │
│  Autoría · institución · fecha│                    │
└───────────────────────────────┴────────────────────┘
```

Se sitúa la autoría en la zona inferior de la columna izquierda. Se incorpora
solo cuando se conozcan los nombres; no se generan autores ni afiliaciones.
Se propone «TimesFM en el proyecto TDEW» con el subtítulo «Comparación con
la regresión lineal local de Palacios».

## 2. Contexto o concepto

Se introduce una variable o una necesidad del proyecto con una explicación
35/65. Se reserva la columna mayor para la figura. Se utilizan hasta tres
enunciados breves y una única relación visual.

```text
┌────────────────────────────────────────────────────┐
│  Título                                            │
├──────────────────┬─────────────────────────────────┤
│  Definición      │  Figura, mapa o esquema          │
│  Uso en TDEW     │                                 │
│  Condición       │  Una anotación                  │
├──────────────────┴─────────────────────────────────┤
│  Fuente y condiciones                              │
└────────────────────────────────────────────────────┘
```

Se puede introducir el significado de `Td` mediante un esquema o mostrar
la cobertura espacial mediante un mapa. No se combina la definición,
el mapa nacional y el historial completo del proyecto en una misma pantalla.

## 3. Método o proceso

Se describe el recorrido de los datos mediante un flujo horizontal de
hasta cinco etapas. Se limita cada etapa a un nombre y una explicación
breve. Se añade debajo una sola condición metodológica.

```text
┌────────────────────────────────────────────────────┐
│  Título                                            │
│                                                    │
│  Entrada → Preparación → Modelo → Salida → Medición│
│                                                    │
│  Condición o restricción metodológica               │
│  Fuente                                            │
└────────────────────────────────────────────────────┘
```

Se puede representar el flujo de contexto, inferencia y reconstrucción.
Se muestra LLR y TimesFM en diapositivas consecutivas cuando sus procesos
necesiten más detalle. No se fuerza una arquitectura distinta a compartir
etapas que no le corresponden.

## 4. Protocolo experimental

Se muestra una línea temporal en la mitad superior del contenido. Debajo
se sitúan dos grupos de condiciones, con igual ancho: datos y evaluación.
Se rotulan las ventanas temporales y los bloques ocultos con sus fechas reales.

```text
┌────────────────────────────────────────────────────┐
│  Título                                            │
│  Contexto ───────────│ Bloque evaluado ───────────  │
│  Fechas              │ Fechas                      │
├─────────────────────────┬──────────────────────────┤
│  Datos y disponibilidad │  Métricas y comparación   │
│  Hasta tres condiciones │  Hasta tres condiciones   │
├─────────────────────────┴──────────────────────────┤
│  Versión del protocolo                             │
└────────────────────────────────────────────────────┘
```

Se indica qué variable se oculta, qué información se permite como contexto
y qué se mide. Se conserva la distinción entre reconstrucción de `Td` y
pronóstico de `Td(t+1)`. Se toman las fechas del protocolo del experimento;
no se utilizan fechas ilustrativas en una diapositiva de resultados.

## 5. Comparación de métodos

Se comparan dos columnas iguales. Se mantiene el mismo orden de categorías:
entrada, operación y salida. Se identifica cada método con el color y el
trazo definidos en DESIGN.md; el nombre permanece visible.

```text
┌────────────────────────────────────────────────────┐
│  Título                                            │
├─────────────────────────┬──────────────────────────┤
│  TimesFM                │  LLR de Palacios          │
│  Entrada                │  Entrada                  │
│  Operación              │  Operación                │
│  Salida                 │  Salida                   │
├─────────────────────────┴──────────────────────────┤
│  Condición común de comparación                    │
└────────────────────────────────────────────────────┘
```

Se utiliza para explicar las diferencias del enfoque sin anticipar un
ganador. Se omiten categorías sin evidencia suficiente o se declara su
disponibilidad. Se limita cada columna a tres bloques de hasta dos líneas.

## 6. Resultado principal

Se utiliza una composición 72/28: el gráfico ocupa 806,4 px del ancho
entre paneles y la explicación 313,6 px. Se incorpora una anotación principal
y hasta dos condiciones en la columna derecha.

```text
┌────────────────────────────────────────────────────┐
│  Mensaje respaldado por el resultado               │
├────────────────────────────────────┬───────────────┤
│                                    │  Lectura      │
│  Gráfico con ejes y unidades        │  Condición    │
│  Etiquetas o leyenda cercana        │  Alcance      │
│                                    │               │
├────────────────────────────────────┴───────────────┤
│  Fuente · periodo · población · métrica             │
└────────────────────────────────────────────────────┘
```

Se utiliza para RMSE, una comparación pareada o un ejemplo temporal.
Se limita a tres series simultáneas y una anotación central. Si se comparan
muchas variantes, se utiliza otro gráfico o el apéndice. Se mantiene el
sentido de la métrica y se define cualquier diferencia con signo.

## 7. Resultados por región

Se utilizan cuatro paneles en una cuadrícula 2 × 2. Se mantienen escalas,
unidades, proporciones y colores. Se reserva una leyenda compartida arriba
y la fuente debajo. Se evita repetir una leyenda completa en cada panel.

```text
┌────────────────────────────────────────────────────┐
│  Título / leyenda compartida                       │
├─────────────────────────┬──────────────────────────┤
│  Región A               │  Región B                 │
│  Gráfico                │  Gráfico                  │
├─────────────────────────┼──────────────────────────┤
│  Región C               │  Región D                 │
│  Gráfico                │  Gráfico                  │
├─────────────────────────┴──────────────────────────┤
│  Fuente y condición común                          │
└────────────────────────────────────────────────────┘
```

Se puede utilizar para Lima, Cusco, Loreto y San Martín cuando el panel
evaluado corresponda a esos sitios. No se presupone que todos los experimentos
usen la misma cobertura. Si las etiquetas no caben con 24 px, se divide
la comparación en dos diapositivas con dos regiones cada una.

## 8. Tabla de métricas

Se centra una tabla de hasta seis filas de datos y cinco columnas. Se
alinean los nombres a la izquierda y los valores numéricos a la derecha.
Se mantiene la misma precisión dentro de cada métrica.

```text
┌────────────────────────────────────────────────────┐
│  Título                                            │
│                                                    │
│  Método     Métrica A     Métrica B     Condición   │
│  …          …             …             …         │
│                                                    │
│  Lectura breve                                     │
│  Fuente / definición de métricas                    │
└────────────────────────────────────────────────────┘
```

Se limita el énfasis a una comparación justificada. Se puede utilizar para
resumir error y costo; se declaran sus unidades. No se coloca una tabla
completa de variantes, splits y departamentos en la exposición principal.

## 9. Síntesis final

Se sitúa una afirmación respaldada por la evidencia en la parte superior.
Debajo se utilizan dos columnas iguales para evidencia y limitaciones.
Se reserva una línea inferior para la decisión o cuestión pendiente.

```text
┌────────────────────────────────────────────────────┐
│  Mensaje principal                                 │
├─────────────────────────┬──────────────────────────┤
│  Evidencia disponible   │  Límites de interpretación│
│  Hasta dos enunciados   │  Hasta dos enunciados      │
├─────────────────────────┴──────────────────────────┤
│  Decisión o cuestión pendiente                     │
│  Referencias                                       │
└────────────────────────────────────────────────────┘
```

Se delimita dónde se observaron las diferencias entre métodos. No se
reemplaza la evidencia por una promesa general sobre modelos fundacionales.
Si todavía no se cuenta con resultados, se presenta una pregunta de
evaluación y se declara ese estado.

## 10. Apéndice

Se reutilizan las composiciones de resultado o tabla. Se identifica la
diapositiva como apéndice y se incorpora una referencia desde las notas
del resultado correspondiente. Se mantiene el mismo tamaño de letra.

```text
┌────────────────────────────────────────────────────┐
│  Apéndice · título específico                       │
│                                                    │
│  Gráfico o tabla con la misma composición           │
│  que en la exposición principal                    │
│                                                    │
│  Condiciones y fuente completa                     │
└────────────────────────────────────────────────────┘
```

Se incluyen variantes, sensibilidad, incertidumbre y condiciones de
reproducción cuando se requieran para interpretar los resultados. Se
dividen las tablas largas en varias diapositivas.

## Secuencia y comprobación

Se propone una portada, dos diapositivas de contexto, tres o cuatro de
método y protocolo, cuatro a seis de evidencia y una de síntesis. Se
reajusta esa secuencia al ensayo de 15–20 minutos; no se considera una
obligación de llenar todas las plantillas.

Se comprueba que se lea el mensaje sin recurrir a las notas y que los
gráficos mantengan unidades, identidad de modelos y condiciones. Se
inspecciona cada diapositiva en formato 16:9 y en pantalla completa. Se
divide cualquier composición que exceda sus bandas; se evita el
desplazamiento vertical y el escalado automático de texto para ocultar
desbordamientos.

En [style-lab.qmd](style-lab.qmd) se muestran portada, comparación de
métodos y resultado principal bajo las siete paletas. Para evaluarlas se
utilizan las mismas composiciones y los mismos datos simulados. El resto
de las composiciones queda especificado en esta guía para su uso al
desarrollar las diapositivas científicas.

Se utilizan las recomendaciones de percepción, ejes y proporciones del
[material MIT, sesión 4](reference/GTL%20AI%202026_Comm%20with%20Data_Session%204.pdf),
pp. 4–6, 19, 25–27, 38–44 y 46–60. La cuadrícula, las medidas y los
límites de esta guía son decisiones del proyecto. Se utiliza el soporte
de columnas y notas de [Quarto Reveal.js](https://quarto.org/docs/presentations/revealjs/)
al trasladarlas a la presentación.
