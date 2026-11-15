# Validación de la presentación TimesFM–LLR

Se generaron 24 diapositivas, con catorce gráficos locales, un mapa
original de Llauca, un mapa coroplético del skill por unidad climática y
notas para las 24 diapositivas.
Se renderizó `index.qmd` con Quarto 1.10.19. Se mantuvieron los pesos,
experimentos, predicciones y fuentes originales sin modificaciones.

Se verificaron 35 archivos pequeños contra el SHA256 del servidor. Se
ejecutaron 61 comprobaciones de integridad y cifras, registradas en
[evidence/verification.json](evidence/verification.json): intersección de
celdas-día por bloque, RMSE pooled, sesgo ponderado, fracciones de celdas,
nueve variantes, porcentajes de superaciones y concordancia del producto
real. Se comprobó que los niveles de soporte sumen las 17.027 celdas.
Se corrigió la reducción relativa de RMSE a **6,05 %**, calculada antes de
redondear a partir de 1,1536377097793789 y 1,2279270170806023 °C.

Se revisaron las 24 diapositivas en Chrome a 1280 × 720, mediante capturas
y mediciones de los límites de contenido. Se verificaron carga de imágenes,
ausencia de desbordamientos y solapamientos con la banda de fuentes,
navegación anterior/siguiente y 24 notas del presentador. Se comprobó la
identificación en escala de grises mediante etiquetas, círculos y cuadrados,
y trazos continuos y discontinuos. Se bloqueó el acceso HTTP/HTTPS durante
la comprobación del HTML autocontenido; no se requirieron recursos externos.
Se registran los resultados en
[evidence/browser_verification.json](evidence/browser_verification.json).

Se mantienen como límites del contenido la selección de TimesFM sobre el
bloque reportado, el marco espacial que excede el Perú y la ausencia de
Td observada en 2017–2020. Se excluyeron las referencias departamental y
de escala con fuga de las afirmaciones de superioridad. El registro de
20 minutos de LLR se presenta con coeficientes disponibles y hardware no
documentado en esa fuente; no se calcula un factor comparable frente al
tiempo TimesFM. La distancia de soporte se refiere al dominio clasificado,
no a la estación más cercana.

Se mantienen pendientes el ensayo oral de 15–20 minutos y la legibilidad
con el proyector previsto. No se realizaron commits ni publicación. La vista
previa se sirve localmente en `http://127.0.0.1:8790/index.html` mientras el
proceso Quarto permanezca activo.

Se ajustó la diapositiva 10 tras revisar el material MIT, pp. 4 y 56–57.
Se conservaron tres paneles con escala común y se retiró la tabla inferior.
Se amplió el gráfico y se colocaron la reducción relativa del RMSE y la
fracción de celdas mejoradas bajo el panel correspondiente. Se mantuvieron
las cifras originales y la identificación por color y marcador. La
composición elegida aplica las recomendaciones de comparación visual;
no se atribuye al MIT una prohibición de combinar tablas y gráficos.

Se incorporaron dos resultados que ya estaban en las fuentes y no se
exponían: la fracción de celdas en que TimesFM supera a LLR por bloque
(`effect_sizes_all.csv`) y la deriva de la diferencia entre productos
durante 2017–2020 (`campo.deriva`, `campo.anomalia`). Se añadió a la
diapositiva de acuerdo el contraste por soporte de
`agreement_by_tier_limpio.csv`. Se reencuadró la diapositiva de la cola
mensual: noviembre reúne 82,8 % de las superaciones de TimesFM y 96,4 %
de las de LLR, de modo que el mes es común a los dos métodos; la
diferencia entre ellos se observa en agosto–octubre y por encima de
38 °C. Se corrigió el eje de esa figura, que mostraba números de mes en
lugar de nombres porque el formateador decimal del eje x sustituía las
etiquetas fijadas.

Se añadió el 16-10-2026 la diapositiva 13, con el skill de TimesFM por
unidad climática sobre el mapa del Perú. El valor procede de `zonas` en
`evidence/artifact_datos.json` y la extensión de cada unidad, de la capa
`capas.zona`; ambos se decodifican y comprueban en `artifact_figures.py`.
El skill resulta positivo en las 33 unidades con celdas en el panel ll4,
entre 0,209 y 0,530, y supera al de LLR en las 33. El mapa es coroplético y clasifica
el skill en cuatro clases de igual amplitud —0,209–0,290; 0,290–0,370;
0,370–0,450; 0,450–0,530, con 4, 15, 11 y 3 unidades—, porque una rampa
continua no deja distinguir unidades vecinas. El valor es constante dentro
de cada unidad. El skill de cada unidad se
calcula con todas sus celdas del panel, incluidas las que caen fuera del
Perú, mientras que el dibujo recorta la extensión peruana; 2.530 celdas
peruanas pertenecen a unidades sin medición y quedan en gris.

Se retiraron los cinco apéndices a pedido. Con ello salen de la
presentación las ecuaciones de LLR, la tabla de nueve variantes, la
cobertura de los cuantiles, el alcance espacial del panel y la lista de
referencias; esos contenidos se mantienen en `REFERENCIAS.md`,
`evidence/` y el historial de `build_presentation.py`.

Se corrigió el verificador de desbordamientos, que medía la caja de
maquetación sin considerar el recorte: el párrafo oculto del fragmento de
la diapositiva 4 se contabilizaba como desbordado pese a vivir dentro de
un ancestro con `overflow: hidden`, ancho cero y opacidad cero. Ahora se
interseca la caja con la de cada ancestro que recorta.
