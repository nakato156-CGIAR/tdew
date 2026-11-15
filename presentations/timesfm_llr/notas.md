# Notas del presentador

## 1

Se presenta una comparación de métodos para completar el registro diario de temperatura de punto de rocío, abreviada como Td, durante 2017–2020. La pregunta es qué método permite reconstruir ese periodo y con qué límites se pueden utilizar sus resultados.

La exposición sigue el problema de datos, los métodos y la evaluación histórica. Después se revisa el producto de 2017–2020, especialmente sus valores extremos y su costo de cálculo. Desde el inicio conviene distinguir dos situaciones: en el periodo histórico se conoce una referencia para medir error; en los cuatro años por completar solo se pueden comparar las reconstrucciones entre sí.

Se pasa primero a explicar qué representa Td y para qué se necesita.

Fuente: `evidence/reports/paper/paper.qmd`, introducción; `evidence/docs/protocol/timesfm_manifest.yaml`.

## 2

La temperatura de punto de rocío es la temperatura a la que tendría que enfriarse el aire para alcanzar la saturación, manteniendo su contenido de vapor. Se expresa en grados Celsius y permite representar la humedad: un punto de rocío más alto indica mayor cantidad de vapor de agua.

Tmin significa temperatura mínima diaria del aire. Td y Tmin son variables relacionadas, pero no equivalentes. La relación cambia con el clima y la época del año; por eso no basta con asumir que siempre tienen el mismo valor.

La información de humedad se utiliza en el cálculo de evapotranspiración —la pérdida de agua por evaporación y por las plantas— y en aplicaciones agrícolas que dependen de las condiciones de humedad. El mapa muestra la diversidad climática del Perú como contexto; sus colores no representan errores ni resultados de los modelos. Esa diversidad motiva evaluar relaciones locales.

Fuente: `reference/3. PPT_llauca_pisco_2025.pptx`, diapositivas 2, 4 y 6; `evidence/reports/paper/paper.qmd`, introducción.

## 3

La línea superior representa la cobertura de Td de PISCO v1.1: el registro disponible termina en 2016. La inferior representa Tmin de PISCO v1.2, que continúa hasta 2020. El tramo que falta en Td corresponde a cuatro años completos, de 2017 a 2020. Los anchos de las franjas son esquemáticos, no proporcionales a su duración.

PISCO es un producto en cuadrícula: el territorio se divide en celdas y se asigna un valor diario a cada una. Una celda no equivale a una estación; el campo se construye a partir de observaciones y procedimientos de estimación espacial. La resolución de Td es 0,01 grados de latitud y longitud, aproximadamente un kilómetro, con variación según la ubicación.

Se necesita estimar Td de los días faltantes utilizando Tmin de esos mismos días, que ya está disponible. Por eso se habla de reconstrucción de un registro pasado. Cuando más adelante se mencione Tmin «futura», se entenderá futura respecto al último día con Td disponible, no desconocida al realizar este trabajo.

Fuente: `evidence/reports/paper/paper.qmd`, tabla de datos.

## 4

Se presentan tres enfoques. La climatología diaria asigna a cada celda y día del año su promedio histórico. Por ejemplo, para reconstruir un 15 de enero se utiliza el promedio de los 15 de enero del periodo de entrenamiento. Permite conservar el ciclo estacional, pero no responde por sí sola a las condiciones particulares de ese año.

LLR significa regresión lineal local. Se ajusta una relación entre variables utilizando información próxima en el calendario; las condiciones del ajuste pueden variar por zona climática. TimesFM es un modelo de series temporales previamente entrenado, al que se suministra historia de Td e información de Tmin. Su bloque aparece al avanzar la animación.

La comparación completa incluye otras dos referencias: igualar Td a Tmin y ajustar una regresión lineal ordinaria por zona, llamada OLS. En esta última se estima una recta Td = a + b × Tmin para cada zona. Se utilizan como referencias sencillas para comprobar cuánto aportan los enfoques más elaborados. A continuación se explica LLR antes de comparar resultados.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/metrics_all.csv`; `evidence/reports/paper/paper.qmd`.

## 5

El diagrama se lee de izquierda a derecha. Primero se calcula la climatología de cada celda y día del año con los años de entrenamiento. Después se resta ese valor a la temperatura. La diferencia se llama anomalía: si el promedio es 20 °C y el valor del día es 22 °C, la anomalía es +2 °C. Así se separa el ciclo estacional de las variaciones respecto a ese ciclo.

El ajuste es local en el calendario: para estimar un día se da más peso a días cercanos de otros años y menos a días alejados. El kernel tricúbico es la función que asigna esos pesos; no hace falta desarrollar su fórmula para entender el procedimiento. Se ajustan coeficientes por celda y día del año, mientras la selección de variables y del ancho de la ventana se realiza por zona y día del año utilizando entrenamiento.

Los predictores son las variables de entrada. Los rezagos son valores de días anteriores. Durante la reconstrucción ya no se dispone de Td observada: la estimación de un día se utiliza como entrada para el siguiente. Esto se llama reconstrucción recursiva y permite avanzar día a día, aunque también puede propagar errores. Al final se suma la climatología para recuperar temperaturas en °C.

Fuente: `evidence/reports/paper/paper.qmd`, métodos; `evidence/docs/protocol/timesfm_manifest_addendum_2026-10-02.yaml`.

## 6

Para evaluar un método se simula un hueco en un periodo cuya Td sí está disponible. Se oculta ese tramo, se reconstruye sin mostrar sus valores de Td al modelo y luego se compara la estimación con la referencia guardada. Este procedimiento se denomina backtest.

Se utilizan tres bloques: ll1 entrena hasta 2015 y oculta 2016; ll2 entrena hasta 2014 y oculta 2015–2016; ll4 entrena hasta 2012 y oculta 2013–2016. El bloque principal es ll4 porque reproduce una ausencia de cuatro años, como la que se quiere completar. El horizonte es la duración de ese tramo por reconstruir. Tmin de los días ocultos sí se utiliza porque también está disponible en el problema real.

El panel principal contiene 17.027 celdas comunes: todos los métodos se comparan en las mismas ubicaciones y fechas. Una celda-día es un valor de una celda en una fecha. El panel incluye celdas fuera del Perú y no representa un promedio exclusivo de su territorio.

Las climatologías y la selección de LLR se calculan con entrenamiento. En TimesFM se compararon nueve configuraciones de entrada en una muestra menor de ll4 y se escogió una sin reservar otro periodo independiente. Esto puede favorecer el resultado de la configuración elegida: se denomina optimismo de selección. Se conserva esa limitación al interpretar la comparación.

Fuente: `evidence/reports/timesfm_benchmark/TRACEABILITY.md`; `evidence/docs/protocol/timesfm_manifest_addendum_2026-10-02.yaml`.

## 7

El gráfico compara el error de los cinco métodos en los cuatro años ocultos, 2013–2016. RMSE significa raíz del error cuadrático medio: se calcula la diferencia entre cada estimación y la referencia, se eleva al cuadrado, se promedia y se extrae la raíz. Se expresa en °C, penaliza más los errores grandes y un valor menor indica mejor ajuste. No significa que todos los días tengan ese mismo error.

TimesFM obtiene 1,154 °C, LLR 1,228 °C y climatología 1,535 °C. La reducción de TimesFM respecto a LLR es 6,05 %, calculada con los valores sin redondear: se divide la diferencia de RMSE entre el RMSE de LLR. Es una reducción relativa del indicador, no seis grados ni seis puntos de exactitud.

OLS por zona y Td = Tmin tienen errores mayores. La referencia es la Td en cuadrícula de PISCO; no se trata de una validación independiente con estaciones. Este resultado establece cuál reproduce mejor esa referencia en el panel histórico. A continuación se comprueba si la ventaja también se repite entre ubicaciones.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/metrics_all.csv`.

## 8

El promedio anterior podría mejorar aunque algunas ubicaciones empeoren. Aquí se calcula el RMSE de cada método por separado en cada celda y se cuenta en cuántas TimesFM tiene menor error que LLR. La comparación es pareada: se usan la misma celda y las mismas fechas para ambos.

En ll4, TimesFM mejora en 99,24 % de las 17.027 celdas. Ese porcentaje cuenta ubicaciones, no días ni porcentaje de territorio peruano. La diferencia agregada de RMSE es aproximadamente 0,074 °C a favor de TimesFM. El intervalo de confianza del 95 %, de 0,074 a 0,075 °C, resume la incertidumbre estimada mediante el remuestreo aplicado; no es el rango de todos los errores individuales.

Si se consultan los estadísticos adicionales: d de Cohen, 2,07, expresa la separación entre métodos en relación con la variabilidad de sus diferencias por celda. El valor p de permutación, 0,0002, indica que una diferencia de esta magnitud sería poco frecuente bajo la hipótesis de igualdad usada por la prueba; no es la probabilidad de que TimesFM sea correcto.

La proporción favorable es 98,95 % en ll2 y 77,82 % en ll1. La ventaja resulta más extendida en los bloques largos de esta evaluación. Esto no demuestra por sí solo que la causa sea la recursión de LLR. Tampoco las pruebas corrigen la selección previa de variantes sobre ll4. Se pasa ahora a explicar cómo se utilizó TimesFM.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/effect_sizes_all.csv`.

## 9

Un modelo fundacional, o foundational model, es un modelo previamente entrenado para reutilizarse en distintas tareas de series temporales. En este trabajo se evaluó TimesFM 3.0 con sus pesos disponibles. Los pesos son los parámetros aprendidos durante ese entrenamiento previo.

Zero-shot significa que no se volvieron a entrenar esos pesos con los datos del proyecto. Sí se configuró qué información entraba y cómo se transformaba; por eso zero-shot no significa ausencia de decisiones de selección. En LLR, en cambio, se estiman coeficientes directamente con el registro climático del proyecto.

TimesFM entrega una mediana y nueve deciles, de q10 a q90. La mediana, q50, es el valor central de la distribución predictiva y se utiliza como estimación puntual. Los deciles son niveles que describen esa distribución: q10 corresponde al nivel del 10 % y q90 al del 90 %. Para interpretar q10–q90 como una cobertura efectiva del 80 % se necesita comprobar su calibración, es decir, si las frecuencias observadas coinciden con esos niveles. La forma de entrenamiento no explica por sí sola la ventaja: se revisa qué entradas se suministraron.

Fuente: `evidence/docs/protocol/timesfm_manifest.yaml`; `evidence/experiments/timesfm/variants.py`.

## 10

El cribado es una comparación inicial de configuraciones para elegir cuál llevar al panel principal. Aquí se muestran cuatro formas de entrada: Td sin transformar, anomalías de Td, Td acompañada de Tmin y anomalías de ambas variables. Las barras expresan RMSE; una barra menor indica menos error.

Los valores son aproximadamente 1,312; 1,278; 0,872 y 0,839 °C, respectivamente. Se observa una reducción pequeña al transformar únicamente Td en anomalías y una reducción mayor al incorporar Tmin. La combinación de anomalías de Td y Tmin obtiene el menor RMSE entre las configuraciones mostradas.

Esta comparación usa 1.092 celdas comunes, concentradas en el dominio con soporte, y 1.595.412 valores celda-día. No es el panel principal de 17.027 celdas. Por eso 0,839 °C no debe compararse directamente con 1,154 °C como si fueran resultados sobre la misma muestra. Además, la configuración se escogió usando este bloque, de modo que su resultado puede ser optimista. Se explica a continuación cómo se aplica la entrada elegida.

Fuente: `evidence/reports/timesfm_benchmark/cribado_limpio/leaderboard.csv`; `evidence/reports/timesfm_benchmark/TRACEABILITY.md`.

## 11

El proceso se lee de izquierda a derecha. A la historia de Td se le resta su climatología de entrenamiento. Se hace lo mismo con Tmin, utilizando su propia climatología. Así ambas series expresan cuánto se aparta cada día de su valor habitual.

Tmin actúa como covariable: una entrada adicional que ayuda a reconstruir Td. Se suministra tanto su historia como sus valores en los días por completar. Aquí «futura» significa posterior al último día con Td disponible; esa Tmin ya se conoce al realizar la reconstrucción. No se suministra Td observada del bloque oculto.

Inferencia significa ejecutar el modelo para obtener estimaciones. Se mantienen sus pesos congelados, es decir, sin entrenamiento adicional. Después se suma la climatología de Td a la mediana y a los cuantiles para volver de anomalías a grados Celsius. Se conservan valores negativos, porque una temperatura de punto de rocío bajo cero puede ser válida.

El contexto es el tramo histórico que recibe el modelo, en esta configuración desde 1981; el horizonte es el tramo que debe completar. Con la entrada ya definida, se vuelve al panel principal para comparar distintos horizontes.

Fuente: `evidence/experiments/timesfm/variants.py`; `evidence/reports/timesfm_benchmark/TRACEABILITY.md`.

## 12

Se presentan dos indicadores en gráficos separados. RMSE mide error en °C y se prefiere un valor bajo. Skill mide la mejora relativa frente a climatología y se prefiere un valor alto. Aquí se define como 1 − RMSE del método dividido entre RMSE de climatología, siempre dentro del mismo bloque y muestra.

Un skill de 0 significa igual RMSE que climatología; 0,25 significa una reducción del 25 % en RMSE; un valor negativo significa que el método tiene más error que climatología. No es un porcentaje de días acertados.

TimesFM tiene menor RMSE y mayor skill que LLR en los tres bloques. En ll4, el skill es aproximadamente 0,249 para TimesFM y 0,200 para LLR. La referencia de estos dos valores es climatología, no la comparación directa entre TimesFM y LLR. Dentro de cada bloque, RMSE y skill expresan el mismo orden mediante escalas distintas; no son pruebas independientes.

Los bloques comparten parte de sus fechas y cambian tanto los años evaluados como la longitud de entrenamiento. Por eso no se atribuyen sus diferencias únicamente a reconstruir más años. Se revisa ahora cómo varía el resultado por zona climática.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/metrics_all.csv`.

## 13

El mapa muestra el skill de TimesFM frente a climatología en ll4. Las unidades corresponden a la clasificación climática de Thornthwaite, que agrupa condiciones de humedad y temperatura. Sus códigos, como A (r) A′, son etiquetas climáticas; no identifican modelos ni estaciones.

El azul más intenso representa mayor reducción relativa de RMSE respecto a climatología. Cada unidad tiene un único valor, calculado con las celdas del panel que pertenecen a ella. Se agrupan esos valores en cuatro intervalos de igual amplitud. No se está mostrando el error de cada píxel ni variación dentro de una unidad. El gris indica ausencia de celdas evaluadas, no ausencia de mejora.

El skill es positivo en las 33 unidades medidas y el de TimesFM supera al de LLR en todas ellas. Va aproximadamente de 0,209 en la clase amazónica A (r) A′ a 0,530 en E (d) A′. Las muestras son desiguales: la primera aporta 7.091 celdas y la segunda 267. El valor máximo procede de una muestra menor, cuya representatividad requiere más cautela.

El cálculo incluye celdas del panel fuera del Perú, aunque el mapa solo dibuja la extensión peruana de cada unidad. Se interpreta como un resultado por clase climática de la muestra, no como una medición completa de todo el territorio coloreado. Se pasa después a revisar si también se reproduce la distribución de temperaturas.

Fuente: `evidence/artifact_datos.json`, `zonas` y `capas.zona`, decodificados y verificados en `artifact_figures.py`; `evidence/reports/timesfm_benchmark/nacional_limpio/metrics_all.csv`.

## 14

Un histograma reúne los valores en intervalos de temperatura y muestra su frecuencia. El eje horizontal indica Td en °C; la altura permite comparar qué temperaturas son más frecuentes en la referencia y en cada reconstrucción. Se reúnen 24.876.447 pares celda-día de 2013–2016, sin conservar en este gráfico el orden de los días.

La divergencia KL resume cuánto difiere la distribución de un método de la distribución de referencia. Un valor menor indica mayor parecido según esa medida. TimesFM obtiene 0,007333 y LLR 0,011026 nats. «Nats» es la unidad asociada al logaritmo natural utilizado; estos valores no son grados ni porcentajes de error.

El histograma mostrado agrupa temperaturas cada 0,5 °C. La KL se calculó con intervalos de 0,1 °C y un pseudoconteo de 0,5: una pequeña cantidad añadida a los conteos para evitar problemas de cálculo con intervalos vacíos. Se mantienen iguales estas decisiones para comparar métodos.

Una distribución parecida no garantiza que se haya asignado la temperatura correcta a cada día o lugar. Se podría reproducir la cantidad de días cálidos y ubicarlos en fechas equivocadas. Por eso este resultado complementa el RMSE. A continuación se revisan diferencias según el respaldo espacial de los datos.

Fuente: `evidence/artifact_datos.json`, `kl`; snapshot de `reports/timesfm_benchmark/artifact/datos.js`.

## 15

El soporte observacional se refiere al respaldo de mediciones que tienen los campos de origen. Aquí no se dispone de una medida directa de ese respaldo en cada celda: se utiliza como indicador la distancia al área cubierta por los polígonos de clasificación climática del SENAMHI. No es distancia a la estación más cercana, y estar dentro no garantiza una estación en cada celda.

Se separan cinco grupos: dentro del dominio, fuera a 0–50 km, a 50–100 km, a 100–200 km y a más de 200 km. Si aparecen las etiquetas inglesas, corresponden a within, near, marginal, extrapolated y unsupported. «Sin soporte» es el nombre del último grupo; no demuestra ausencia absoluta de toda observación.

El RMSE aumenta al alejarse de ese dominio. TimesFM conserva menor RMSE que LLR en los cinco grupos. El sesgo se muestra por separado: es el promedio de estimación menos referencia. Un sesgo positivo indica sobreestimación media y uno negativo, subestimación; cuanto más cerca de cero, menor desplazamiento medio. Errores positivos y negativos pueden cancelarse, de modo que menor sesgo no garantiza menor RMSE. En esta comparación el sesgo absoluto puede favorecer a LLR.

Hasta aquí se midió error sobre años con Td de referencia. Se cambia ahora a 2017–2020, donde esa referencia no está disponible y cambia lo que se puede concluir.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/tiers_texto_limpio.csv`; `evidence/reports/paper/paper.qmd`, análisis de soporte.

## 16

Se comparan los dos productos reconstruidos de 2017–2020 en 2.178.827 celdas comunes. Son 1.461 días y 3.183.266.247 pares diarios. Cada par contiene un valor de TimesFM y uno de LLR para el mismo lugar y fecha.

El RMSE entre productos es 0,465 °C. Se calcula como antes, pero la diferencia es entre dos estimaciones; por tanto mide su separación, no error respecto a la realidad. La media TimesFM menos LLR es +0,053 °C: TimesFM resulta ligeramente más cálido en promedio. Una media pequeña puede ocultar diferencias positivas y negativas que se cancelan.

La separación por soporte es aproximadamente 0,36 °C dentro del dominio y 0,65 °C en el grupo a más de 200 km. Los productos se parecen más en el primer grupo. Ambos utilizan Tmin y pueden compartir errores de sus datos de origen; coincidir no garantiza exactitud.

Se revisa después si esa diferencia aumenta con el tiempo y si el acuerdo promedio oculta comportamientos distintos en los valores extremos.

Fuente: `evidence/reports/timesfm_benchmark/real_limpio/agreement_overall_limpio.csv`; `evidence/reports/timesfm_benchmark/real_limpio/tail_summary_limpio.csv`.

## 17

El eje horizontal recorre 2017–2020. La serie representa la diferencia media diaria TimesFM menos LLR. Los valores por encima de cero indican que TimesFM es más cálido en promedio ese día; por debajo, que es más frío. La media móvil de 31 días suaviza las oscilaciones diarias para facilitar la lectura.

La pendiente ajustada resume si la separación crece o disminuye sistemáticamente. Se estima en −0,005 °C por año, con intervalo de confianza del 95 % de −0,043 a +0,033. Como el intervalo incluye cero, no se detecta una tendencia clara de separación con este análisis. Esto no demuestra que la diferencia sea exactamente constante. La media del primer año es +0,064 °C y la del último, −0,007 °C.

HAC es el ajuste empleado para estimar la incertidumbre admitiendo que los días vecinos pueden estar relacionados y que la variabilidad no tiene que ser constante. Evita tratar cada diferencia diaria como completamente independiente.

El resultado describe acuerdo entre productos, no exactitud ni ausencia de error acumulado frente a la realidad. Por separado, sus anomalías respecto a climatología aumentan durante estos cuatro años, pero ese cambio corto no permite concluir una tendencia climática de largo plazo. Se pasa a los valores extremos.

Fuente: `evidence/artifact_datos.json`, `campo.deriva` y `campo.anomalia`.

## 18

La cola cálida corresponde a los valores más altos de la distribución de temperatura de rocío; aquí se revisan los que superan 35 °C. La palabra «cola» se refiere al extremo de la distribución, no a una duración larga en el tiempo.

El dominio con soporte se aproxima mediante el área cubierta por los polígonos de clasificación climática del SENAMHI. Se usa la distancia a esa área como indicador del respaldo observacional de los campos de origen. No se mide la distancia a la estación más cercana ni se garantiza que cada celda interior tenga una estación.

El gráfico separa dos cantidades. El porcentaje de superaciones cuenta valores diarios: una celda con diez días sobre el umbral aporta diez superaciones. El recuento de celdas afectadas cuenta esa misma ubicación una sola vez, aunque supere el umbral varios días.

En 2017–2020 no aparece ninguna superación de 35 °C dentro del dominio clasificado en ninguno de los dos productos. Las superaciones se concentran principalmente a más de 200 km de él. TimesFM presenta 0,1715 % de valores sobre el umbral y LLR 0,1326 %, respecto al conjunto de valores diarios de cada producto.

El patrón es consistente con una limitación en zonas de extrapolación, pero por sí solo no demuestra su causa ni que cada superación sea un error. Los 35 °C son un umbral de diagnóstico, no un límite físico universal. Se revisa ahora dónde están esas celdas.

Fuente: `evidence/reports/timesfm_benchmark/real_limpio/tail_summary_limpio.csv`; `evidence/reports/timesfm_benchmark/real_limpio/tail_by_tier_limpio.csv`.

## 19

A la izquierda se muestra la red de estaciones de la presentación de SENAMHI de 2025; a la derecha, la ubicación de las superaciones de 35 °C en las reconstrucciones. En el mapa derecho el gris azulado representa Perú, el ámbar la clase climática amazónica A (r) A′ y el rojo las celdas con al menos una superación en alguno de los productos.

La comparación visual sitúa la cola en el sector nororiental de la cuadrícula ampliada, más allá del Perú, hacia una región con menor cobertura de la red mostrada. La clasificación A (r) A′ describe condiciones de clima, no presencia de estaciones. Abarca 909.274 celdas, de las cuales 276.132 están dentro del Perú; por tanto, pertenecer a esa clase no equivale a estar fuera del país ni a carecer de soporte.

La unión de celdas con alguna superación en los dos productos contiene 151.845 ubicaciones, todas fuera del Perú. Ninguna coincide con las celdas del panel de backtest. Así se entiende por qué un menor error histórico en ese panel no resuelve la evaluación de esta cola: no se midió exactamente sobre sus ubicaciones.

PISCO es un campo estimado a partir de observaciones y puede tener menor respaldo donde escasean estaciones. Este es un mecanismo plausible para el patrón compartido, no una causalidad demostrada por estos mapas. La red ilustrada corresponde a 2025; no se dispone aquí de las coordenadas históricas necesarias para cuantificar la distancia a las estaciones utilizadas en 1981–2016. Se revisa a continuación cuántos valores quedan por encima de distintos umbrales.

Fuente: `reference/3. PPT_llauca_pisco_2025.pptx`, diapositiva 3; `evidence/artifact_datos.json`, `capas.categoria`/`zona`/`muestreo` y `campo.cola.capa`, decodificados y verificados en `artifact_figures.py`.

## 20

Estas son curvas de excedencia: para cada temperatura del eje horizontal, la altura indica qué proporción de valores la supera. Por ejemplo, a 35 °C se lee la fracción de temperaturas de rocío mayores que 35 °C. Una curva más alta indica más superaciones del mismo umbral.

Se mantiene la misma clase climática amazónica y se comparan dos grupos: celdas a más de 200 km del dominio y celdas dentro de él. Esto permite revisar si la diferencia también aparece dentro de una misma clase, en lugar de atribuirla solo a comparar climas distintos.

El eje vertical es logarítmico: distancias iguales representan cambios por un factor, como pasar de una frecuencia a otra diez veces menor, y no restas iguales. Se usa para poder ver eventos muy poco frecuentes. Las probabilidades cero se omiten porque no tienen representación en esa escala; una curva que termina no implica datos faltantes.

En la selva alejada del dominio, TimesFM tiene una cola más pesada: produce más valores por encima de los umbrales altos. «Más pesada» describe mayor frecuencia de extremos. No determina cuál método se aproxima más a la realidad, porque en 2017–2020 falta Td independiente para comprobarlo. Se revisa después si esos extremos aparecen en los mismos meses.

Fuente: `evidence/artifact_datos.json`, `campo.cola.supervivencia`.

## 21

El eje horizontal muestra los meses. Se cuenta qué porcentaje de los valores diarios de la clase amazónica A (r) A′ supera 35 °C en cada mes de 2017–2020. Noviembre presenta el mayor porcentaje en ambos productos: aproximadamente 4,14 % para TimesFM y 3,73 % para LLR.

Se deben distinguir dos porcentajes. La tasa de noviembre divide sus superaciones entre todos los valores diarios de ese mes y clase climática. La concentración anual divide las superaciones de noviembre entre todas las superaciones del periodo: noviembre reúne 82,8 % de las de TimesFM y 96,4 % de las de LLR. No significa que el 82,8 % de las temperaturas de noviembre supere 35 °C.

La coincidencia de mes sugiere un componente compartido de los datos o del ciclo estacional, pero no prueba su origen. TimesFM también presenta más superaciones entre agosto y octubre: 0,246 % frente a 0,031 % en LLR. Por encima de 38 °C tiene alrededor de 1,41 veces la cantidad de valores de LLR, es decir, aproximadamente 41 % más.

Se delimita así la revisión por ubicación, rango de temperatura y mes. El siguiente criterio es el tiempo de cálculo necesario para generar el producto.

Fuente: `evidence/artifact_datos.json`, `campo.cola.mes`.

## 22

El contexto es la cantidad de días históricos que se suministra al modelo; el horizonte es la cantidad de días que se reconstruye. En este sondeo se mantiene un horizonte de 1.461 días y se aumenta el contexto. Se mide el tiempo para procesar 32 celdas con lotes de 16; un lote es un grupo de series procesadas juntas.

En una GPU RTX A2000 de 12 GB, los contextos de 731, 4.018 y 11.688 días requieren aproximadamente 1,51; 3,46 y 10,15 segundos, respectivamente. Se incluyen covariable y cuantiles. Más historia implica más tiempo en esta medición; el gráfico no demuestra por sí mismo que ese costo produzca una mejora de exactitud.

En otra corrida medida, TimesFM procesó 436.519 celdas en 23 horas y 48 minutos con TF32, una modalidad numérica que acelera ciertos cálculos en GPU. Es un tiempo observado para esa configuración, no para toda la cuadrícula nacional.

La referencia de LLR de unos 20 minutos parte de coeficientes ya calculados, usa otra cobertura y no documenta aquí el hardware. No se divide un tiempo por otro para afirmar cuántas veces es más rápido: faltaría igualar recursos, cobertura y operaciones incluidas. Con este límite se incorpora el costo a la decisión de uso.

Fuente: `evidence/reports/timesfm_benchmark/coste_throughput.csv`; `evidence/reports/timesfm_benchmark/README.md`; `evidence/reports/timesfm_benchmark/limitaciones.md`.

## 23

Se reúnen los resultados sin reducir la decisión a un único indicador. En el panel histórico de cuatro años, TimesFM tiene un RMSE 6,05 % menor que LLR. Esto significa que reproduce mejor la Td de referencia según esa medida en esa muestra.

LLR presenta menor sesgo absoluto agregado en ll4: −0,033 °C frente a +0,104 °C de TimesFM. Un sesgo cercano a cero indica menor desplazamiento medio, pero puede coexistir con errores individuales mayores. Por eso es posible que TimesFM tenga mejor RMSE y LLR menor sesgo. Ese orden del sesgo tampoco se conserva necesariamente en todos los bloques.

La interpretación está limitada por la selección de la configuración TimesFM usando ll4 y por un panel que excede el territorio peruano. Para 2017–2020 se observó acuerdo entre reconstrucciones, pero no se midió exactitud independiente. Ambos productos tienen una cola cálida fuera del dominio clasificado y TimesFM presenta más superaciones.

El resultado respalda continuar la evaluación de TimesFM, especialmente donde se busque menor RMSE, y mantener la revisión de extremos y del respaldo de los datos. La última diapositiva organiza estos criterios para elegir según la aplicación.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/metrics_all.csv`; `evidence/reports/timesfm_benchmark/real_limpio/agreement_overall_limpio.csv`; `evidence/reports/timesfm_benchmark/TRACEABILITY.md`.

## 24

La tabla se lee por criterio. En RMSE histórico ll4, TimesFM obtiene 1,154 °C y LLR 1,228 °C. En sesgo agregado, LLR queda más cerca de cero. No hay contradicción: RMSE resume magnitud de errores, mientras el sesgo resume su dirección media.

TimesFM entrega q10–q90 además de la mediana. Estos cuantiles pueden ser útiles para describir incertidumbre, pero su calibración debe comprobarse antes de presentarlos como intervalos fiables. La versión LLR evaluada entrega una estimación puntual, llamada salida determinista.

En operación, TimesFM requiere considerar longitud del contexto y recursos de GPU. LLR permite reconstruir con rapidez cuando ya se dispone de coeficientes. En los extremos de 2017–2020, LLR presenta menos valores sobre 35 °C, aunque falta una referencia independiente para decidir cuáles corresponden a condiciones reales.

La fila de uso recoge el aviso de licencia archivado y consultado el 13 de octubre de 2026: los pesos descargados de la versión TimesFM 3.0 evaluada tienen condiciones de investigación no comercial y fuera de producción. No se confunde la licencia de los pesos con la del código; los servicios autorizados de Google Cloud tienen condiciones distintas. Para un cambio de uso se deben revisar las condiciones aplicables.

Si el objetivo es reducir el RMSE histórico y evaluar salidas con cuantiles, los resultados apoyan seguir con TimesFM. Si se necesita interpretar los ajustes locales o reconstruir rápidamente con coeficientes disponibles, LLR conserva ventajas. Se cierra con una decisión condicionada por el uso: antes de atribuir exactitud al producto de 2017–2020 se necesita validación independiente, especialmente en los extremos y en las zonas con menor soporte.

Fuente: `evidence/reports/timesfm_benchmark/nacional_limpio/metrics_all.csv`; `evidence/reports/timesfm_benchmark/README.md`; `evidence/timesfm_license_notice.json`.
