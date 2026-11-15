# Referencias de la presentación TimesFM–LLR

Se utilizaron las siguientes fuentes para el contenido científico:

- Palacios, P. y Juarez, H. *Extending the PISCO gridded dew-point record for
  Peru (2017–2020) from the continued minimum-temperature record, using
  per-climate-zone seasonal model selection*. Manuscrito en preparación,
  sin año de publicación asignado. Se consultó el snapshot `fe63e921` del
  13 de octubre de 2026. Se conserva la copia en
  [evidence/reports/paper/paper.qmd](evidence/reports/paper/paper.qmd).
  Se toman de este archivo la cobertura de Td y Tmin, las ecuaciones LLR,
  el marco espacial y las limitaciones del producto.
- Llauca, H. (2025). *Datos grillados PISCO y su utilidad para la modelación
  hidrológica y estudios de cambio climático*. Presentación SENAMHI.
  Se utilizaron las diapositivas 2, 4 y 6 para el contexto; la fecha se
  identifica mediante el nombre del archivo suministrado. Se conserva el
  [PPT original](reference/3.%20PPT_llauca_pisco_2025.pptx) y se registra
  su SHA256 en `evidence/manifest.json`.
- Huerta, A., Aybar, C., Lavado-Casimiro, W. et al. (2022). *PISCOeo_pm,
  a reference evapotranspiration gridded database based on FAO
  Penman–Monteith in Peru*. Scientific Data, 9, artículo 328.
  [doi:10.1038/s41597-022-01373-8](https://doi.org/10.1038/s41597-022-01373-8).
  Se conserva la ficha bibliográfica del proyecto en
  [evidence/reports/paper/references.bib](evidence/reports/paper/references.bib).
- Hwang, J., Orenstein, P., Cohen, J., Pfeiffer, K. y Mackey, L. (2019).
  *Improving Subseasonal Forecasting in the Western U.S. with Machine
  Learning*. Proceedings of the 25th ACM SIGKDD International Conference
  on Knowledge Discovery and Data Mining.
  [doi:10.1145/3292500.3330674](https://doi.org/10.1145/3292500.3330674).
  Se utiliza como antecedente MultiLLR citado por el manifiesto; las
  ecuaciones y la implementación específica TDEW se toman de Palacios.
- Google Research. *TimesFM: README y License notice for pretrained
  weights*. [Repositorio oficial](https://github.com/google-research/timesfm#license-notice-for-pretrained-weights).
  Consulta: 13 de octubre de 2026. Se conservan
  [la copia del README](evidence/timesfm_official_README.md) y
  [el aviso con fecha de consulta](evidence/timesfm_license_notice.json).
  Se distingue la licencia de código de las restricciones de los pesos
  descargados de la versión 3.0 y de las condiciones de servicios autorizados.

Las cifras de la presentación se toman de tablas del proyecto, no de las
referencias bibliográficas generales. Se utiliza la raíz de evidencia
`evidence/reports/timesfm_benchmark/`:

| Diapositivas | Archivo utilizado | Definición y condiciones |
|---|---|---|
| 7–8 y apéndice B | `cribado_limpio/leaderboard.csv`, `sesgo_seleccion_ll4.csv` | Nueve variantes; 1.092 celdas comunes; bloque ll4; selección sin un examen independiente. La diferencia mejor–mediana es descriptiva. |
| 9–10 y 15–16 | `nacional_limpio/metrics_all.csv`, `effect_sizes_all.csv` | 17.027 celdas; RMSE pooled sobre celdas-día; comparación LLR limpia. La fracción de victorias utiliza RMSE por celda. |
| 11 | `nacional_limpio/tiers_texto_limpio.csv` | Cinco niveles de distancia al dominio clasificado; RMSE y sesgo por separado. |
| 12 | `coste_throughput.csv`, `README.md`, `limitaciones.md` | Sondeo de 32 celdas en RTX A2000; se separan corrida de escala, reconstrucción LLR y entrenamiento previo. No se calcula aceleración entre trabajos de cobertura y hardware distintos. |
| 13 | `real_limpio/agreement_overall_limpio.csv` | Diferencias TimesFM − LLR; 3.183.266.247 pares. No se dispone de Td observada en 2017–2020. |
| 14 | `real_limpio/tail_summary_limpio.csv`, `tail_by_tier_limpio.csv` | Porcentaje de valores diarios >35 °C; número de celdas afectadas como cantidad distinta. |
| Apéndice C | `nacional_limpio/leaderboard.csv` | Cobertura q10–q90 agregada; CRPS aproximado con nueve deciles, sin estimar colas. |
| Apéndice D | `TRACEABILITY.md`, `panels/nacional_17027.csv` | Panel de buckets de la caja PISCO; incluye celdas fuera del Perú. No se volvió a calcular la intersección geoespacial. |

Se incorporan el manifiesto original y las adendas del 2 y 12 de octubre,
además de la adenda del producto real. Se registran las versiones del
checkpoint y de las configuraciones en `evidence/experiments/timesfm/variants.py`.
Las rutas originales, fechas y hashes se reúnen en
[evidence/manifest.json](evidence/manifest.json). La proveniencia específica
de las corridas se conserva en los sidecars `.provenance.json`.

Para el diseño se conservaron las fuentes ya aprobadas en [DESIGN.md](DESIGN.md):
*MISTI GTL-AI Peru/Uruguay 2026, sesión 4*,
[PDF suministrado](reference/GTL%20AI%202026_Comm%20with%20Data_Session%204.pdf);
y Schloss, K. B. y Palmer, S. E. (2011), *Aesthetic response to color
combinations: preference, harmony, and similarity*, Attention, Perception,
& Psychophysics, 73, 551–571,
[doi:10.3758/s13414-010-0027-0](https://doi.org/10.3758/s13414-010-0027-0).
La paleta Científica y las dimensiones de las composiciones son decisiones
del proyecto, no prescripciones de esas fuentes.
