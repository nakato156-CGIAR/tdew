# Presentación de TimesFM y LLR

Se configuró un proyecto Quarto con salida Reveal.js, idioma español,
diapositivas de 1280 × 720 y notas del presentador. Se requiere Quarto
1.10.19 o una versión posterior. Reveal.js se distribuye con Quarto; no se
requiere una instalación mediante npm. Se utilizó la
[documentación oficial de Reveal.js en Quarto](https://quarto.org/docs/presentations/revealjs/).

En este equipo se instaló la distribución portátil oficial de Quarto 1.10.19
en `%LOCALAPPDATA%/Programs/Quarto`. Se añadió su carpeta `bin` al PATH del
usuario. En las terminales abiertas antes de la instalación se requiere
reiniciar la sesión de terminal para que se reconozca `quarto`.

Se edita `build_presentation.py` para desarrollar las diapositivas; se genera `index.qmd` al ejecutar el constructor. La configuración se
mantiene en `_quarto.yml` y el tema en `theme.scss`. Se conserva el PPT
original en `reference/3. PPT_llauca_pisco_2025.pptx`.

Las notas se editan en [notas.md](notas.md), con una sección numerada por
diapositiva. `build_presentation.py` las incorpora en `index.qmd` al
regenerar la presentación. Se separan las explicaciones para la exposición
de las fuentes, que aparecen al final de cada nota.

Desde la raíz del repositorio, se genera el HTML con:

```powershell
uv run --no-sync quarto render presentations/timesfm_llr
```

Se inicia la vista previa con recarga automática con:

```powershell
uv run --no-sync quarto preview presentations/timesfm_llr
```

Se escribe el resultado en `presentations/timesfm_llr/_output/index.html`.
Se incrustan los recursos en el HTML para su distribución. Los archivos
generados se excluyen de Git. Con la presentación abierta, se pulsa `S`
para acceder a las notas del presentador y `F` para la pantalla completa.

Se desarrollaron 24 diapositivas en `index.qmd`, con catorce gráficos
regenerados en `figures/`, un mapa coroplético del skill por unidad
climática, notas del presentador y HTML autocontenido. Se retiraron los
cinco apéndices el 16-10-2026 a pedido; sus referencias bibliográficas se
conservan en `REFERENCIAS.md` y su contenido sigue disponible en el
historial de `build_presentation.py`. Se utilizaron las referencias LLR limpias
y se distinguió el error histórico del acuerdo entre productos sin Td
observada en 2017–2020. No se ejecutaron nuevamente los experimentos.

Se corrigió el redondeo del plan: los RMSE originales dan una reducción de
6,049977 % en `ll4`, presentada como **6,05 %**. El 6,1 % surge al redondear
primero el skill a 0,0605 y después convertirlo a porcentaje con un decimal.
Se conservan los valores originales en los CSV.

## Evidencia y reproducción de la presentación

Se consultó `/home/cvelasquez/Code/tdew` por SSH con operaciones de lectura.
Se copiaron 35 archivos pequeños; se reutilizaron copias locales cuando su
SHA256 coincidió con el archivo del servidor. Se conservan rutas originales,
fechas, SHA256, commit del servidor y sidecars experimentales en
[evidence/manifest.json](evidence/manifest.json). Se mantienen los archivos
de predicciones en el servidor. El commit del snapshot consultado no
sustituye al commit de cada corrida, registrado en sus sidecars.

Se regenera la evidencia y luego la presentación con:

```powershell
uv run --no-sync python presentations/timesfm_llr/collect_evidence.py
uv run --no-sync python presentations/timesfm_llr/build_presentation.py
uv run --no-sync quarto render presentations/timesfm_llr/index.qmd
```

`collect_evidence.py` requiere acceso SSH a `172.25.14.45`, con la clave ya
configurada y `BatchMode=yes`. No se requiere acceso al servidor para
regenerar los gráficos desde la evidencia reunida. Se extrae sin modificar
el mapa climático de la diapositiva 2 del PPT de Llauca; sus categorías
conservan los colores originales. Los gráficos de resultados utilizan
la paleta Científica y marcadores distintos para TimesFM y LLR.

Se registran las comprobaciones numéricas y de integridad en
[evidence/verification.json](evidence/verification.json). Se comprueban
intersecciones, agregados ponderados, porcentajes de celdas-día y la
separación entre error y acuerdo. La verificación del navegador se ejecuta
con Chrome local y Playwright, sin modificar `uv.lock`:

```powershell
uv run --no-sync --with playwright python presentations/timesfm_llr/check_slides.py
```

Se registran las dimensiones, carga de imágenes, desbordamientos y
navegación en `evidence/browser_verification.json`; se guardan las capturas
de revisión en `_output/review/`. Las referencias extendidas se reúnen en
[REFERENCIAS.md](REFERENCIAS.md). Se conserva una copia fechada del aviso
oficial de licencia en `evidence/timesfm_license_notice.json`.

Se mantienen pendientes el ensayo oral de 20–25 minutos y la legibilidad
con el proyector previsto. No se realizaron commits ni publicación.

## Guías de diseño y composición

Se adoptó Científica como paleta de la presentación y se aplica mediante
`theme.scss`. Se documentan el estilo, la tipografía, las referencias y
el registro de siete alternativas en [DESIGN.md](DESIGN.md). Se especifican diez composiciones,
sus medidas y límites de contenido en [LAYOUT.md](LAYOUT.md).

Se comparan las paletas en [style-lab.qmd](style-lab.qmd), mediante tres
diapositivas idénticas por alternativa. Se utilizan datos simulados,
identificados en la muestra. Se utiliza Científica en el tema de `index.qmd`;
la muestra utiliza `style-lab.scss` de forma independiente.

Al renderizar el proyecto se generan `index.html` y `style-lab.html` en
`_output/`. Se puede abrir únicamente la muestra con:

```powershell
uv run --no-sync quarto preview presentations/timesfm_llr/style-lab.qmd
```

Se utilizan las flechas para avanzar y `O` para ver el conjunto de
diapositivas. La muestra se conserva como referencia de la selección;
la paleta adoptada es Científica.

## Secuencia narrativa revisada

Se parte de la necesidad de humedad y del hueco de Td. Se presentan las cinco
alternativas antes de desarrollar cualquiera de ellas. Se define LLR como
referencia local y se establece el backtest común. La comparación global
precede al detalle de TimesFM: pesos preentrenados, elección de entrada y
transformación a anomalías.

Se regresa al panel principal para revisar horizontes, distribución y soporte.
Se pasa después al producto 2017–2020: acuerdo, superaciones por soporte,
curvas de excedencia y concentración mensual. El costo se incorpora tras la
revisión del producto. Se reúnen las evidencias y se termina en «La elección
depende del objetivo y las condiciones de uso». Se mantienen los gráficos
ampliados y las explicaciones en las notas del presentador.

Se conserva el agregado del HTML original en `evidence/artifact_datos.json`,
procedente de `reports/timesfm_benchmark/artifact/datos.js`. Se recrean sus
curvas con la paleta de la presentación mediante `artifact_figures.py`.
Su SHA256 se registra en `evidence/verification.json`. No se repiten las
inferencias. La distribución utiliza intervalos de 0,5 °C y la KL reportada
utiliza 0,1 °C. El skill se define con RMSE y se declara su referencia.

Se ampliaron los gráficos al retirar los párrafos explicativos de las
diapositivas. Se conservan las explicaciones en las notas del presentador;
los resultados se muestran con título, gráfico y fuente.
