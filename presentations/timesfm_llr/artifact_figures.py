"""Recreate artifact charts from its frozen aggregates, without model inference."""
import json
import hashlib
import base64
import zlib
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from chart_highlight import row, ring, tick


def _inflar(b64, n_esperado):
    arr = np.frombuffer(zlib.decompress(base64.b64decode(b64)), dtype=np.uint8)
    assert arr.size == n_esperado
    return arr


def _dilatar(mask, pasos=1):
    out = mask.copy()
    for _ in range(pasos):
        v = out.copy()
        v[:-1, :] |= out[1:, :]
        v[1:, :] |= out[:-1, :]
        v[:, :-1] |= out[:, 1:]
        v[:, 1:] |= out[:, :-1]
        out = v
    return out


def _hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def build(here, metrics, fig, save, blue, amber, gray):
    path = here / 'evidence/artifact_datos.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    kl = data['kl']
    bins = kl['bins']
    assert kl['n'] == 17027 * 1461
    assert all(np.isclose(sum(bins[k]), 1, atol=.001) for k in ['obs', 'timesfm', 'palacios'])
    names = [('timesfm', 'TimesFM', blue, 'o'), ('tuned', 'LLR', amber, 's'),
             ('climatology', 'Climatología', gray, 'D'), ('zone_ols', 'OLS por zona', gray, '^'),
             ('td_eq_tmin', 'Td = Tmin', gray, 'v')]
    f, axes = fig('models', height=4.3)
    ax = axes[0, 0]
    d = metrics.query("split == 'll4'").set_index('method')
    for y, (m, label, color, marker) in enumerate(names):
        v = d.loc[m, 'rmse']
        ax.plot([0, v], [y, y], color=color, lw=3)
        ax.plot(v, y, marker, color=color, ms=10)
        ax.text(v+.10, y, f'{v:.3f}'.replace('.', ','), va='center', color=color)
    ax.set(yticks=range(5), yticklabels=[x[1] for x in names], ylim=(4.6, -.6),
           xlim=(0, d.rmse.max()+.6), xlabel='RMSE (°C) · menor es mejor')
    best = int(np.argmin([d.loc[m,'rmse'] for m, *_ in names]))
    method, _, color, _ = names[best]
    row(ax, d.loc[method,'rmse'], best, color); tick(ax, best, color)
    ax.texts[best].set_fontweight('bold')
    save(f, 'models')
    f, axes = fig('skill', height=4.4, cols=2)
    splits = ['ll1', 'll2', 'll4']
    for ax, metric, title, xlabel in zip(axes[0], ['rmse', 'skill_vs_clim'],
            ['RMSE', 'Skill frente a climatología'], ['RMSE (°C) ↓', 'Skill (%) ↑']):
        for m, label, color, marker in names[:2]:
            rows = metrics.query('method == @m').set_index('split').loc[splits]
            assert np.allclose(rows.skill_vs_clim, 1-rows.rmse / metrics.query("method == 'climatology'").set_index('split').loc[rows.index].rmse)
            values = rows[metric] * (100 if metric=='skill_vs_clim' else 1)
            offset = -.12 if m=='timesfm' else .12
            ax.plot(values, np.arange(3)+offset, marker=marker, color=color,
                    ls='-' if m=='timesfm' else '--', lw=2, ms=9, label=label)
        for y, split in enumerate(splits):
            rows = metrics.query('split == @split and method in ["timesfm", "tuned"]')
            best = rows.sort_values(metric, ascending=metric=='rmse').iloc[0]
            offset = -.12 if best.method=='timesfm' else .12
            ring(ax, best[metric]*(100 if metric=='skill_vs_clim' else 1), y+offset,
                 blue if best.method=='timesfm' else amber, size=16)
        ax.set(title=title, xlabel=xlabel, yticks=range(3),
               yticklabels=['1 año · ll1', '2 años · ll2', '4 años · ll4'], ylim=(2.5,-.5))
        ax.legend(fontsize=16, loc='best')
    save(f, 'skill')
    f, axes = fig('distribution', height=4.1)
    ax = axes[0, 0]
    centers = (np.array(bins['lo']) + np.array(bins['hi']))/2
    for k, label, color, ls in [('obs', 'Td de referencia', gray, ':'), ('palacios', 'LLR', amber, '--'), ('timesfm', 'TimesFM', blue, '-')]:
        ax.plot(centers, 100*np.array(bins[k]), label=label, color=color, ls=ls, lw=2.4)
    ax.set(xlabel='Td (°C)', ylabel='Valores por intervalo de 0,5 °C (%)')
    ax.legend(fontsize=18)
    save(f, 'distribution')
    cola = data['campo']['cola']
    f, axes = fig('survival', height=4.2, cols=2)
    for ax, group, title in zip(axes[0], ['selva_sin_apoyo', 'selva_con_apoyo'], ['Selva · >200 km del dominio', 'Selva · dentro del dominio']):
        for k, label, color, ls in [('timesfm', 'TimesFM', blue, '-'), ('palacios', 'LLR', amber, '--')]:
            rows = pd.DataFrame(cola['supervivencia']).query('product == @k and group == @group').sort_values('x')
            # Missing/zero probabilities stay missing on a logarithmic axis.
            ax.plot(rows.x, rows.frac_ge.where(rows.frac_ge > 0), color=color, ls=ls, lw=2.5, label=label)
        ax.set(yscale='log', ylim=(1e-8, 1), xlim=(25, 42), title=title, xlabel='Umbral Td (°C)')
        ax.axvline(35, color=gray, ls=':', lw=2)
        ax.legend(fontsize=16)
    axes[0, 0].set_ylabel('Fracción con Td ≥ umbral')
    save(f, 'survival')
    f, axes = fig('tail_month', height=4.1)
    ax = axes[0, 0]
    for k, label, color, offset in [('timesfm', 'TimesFM', blue, .18), ('palacios', 'LLR', amber, -.18)]:
        rows = pd.DataFrame(cola['mes'])
        rows = rows[(rows['product']==k) & (rows.zone_class=="selva_A(r)A'")].sort_values('month')
        ax.bar(rows.month+offset, rows.pct_above_35, width=.36, color=color, label=label)
    # set() ordena las propiedades por nombre: xticks borraría las etiquetas puestas antes.
    ax.set(ylabel='Valores con Td >35 °C (%)', xlabel='Mes · clase climática amazónica A (r) A′')
    ax.set_xticks(range(1, 13), labels=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'])
    ax.legend(fontsize=18)
    save(f, 'tail_month', format_x=False)

    mes = pd.DataFrame(cola['mes']).query("zone_class == \"selva_A(r)A'\"")
    cuota_nov = {k: v for k, v in cola['razones']['noviembre'].items()}
    for k in ['timesfm', 'palacios']:
        total = mes.query('product == @k').above_35.sum()
        assert np.isclose(mes.query('product == @k and month == 11').above_35.iloc[0]/total, cuota_nov[k])
    tasas_nov = {k: float(mes.query('product == @k and month == 11').pct_above_35.iloc[0]) for k in ['timesfm', 'palacios']}
    def tasa(k, meses):
        d = mes[(mes['product'] == k) & mes.month.isin(meses)]
        return 100*float(d.above_35.sum())/float(d['values'].sum())
    tasas_ago_oct = {k: tasa(k, [8, 9, 10]) for k in ['timesfm', 'palacios']}
    assert all(np.isclose(tasa(k, [11]), tasas_nov[k]) for k in tasas_nov)

    deriva = {r['series']: r for r in data['campo']['deriva']}
    serie = deriva['diferencia_timesfm_menos_palacios']
    anomalia = data['campo']['anomalia']
    assert anomalia['inicio'] == '2017-01-01'
    diferencia = np.array(anomalia['timesfm']) - np.array(anomalia['palacios'])
    assert diferencia.size == serie['n_days'] == 1461
    # Las series diarias vienen redondeadas a 0,001 °C; se contrastan con tolerancia absoluta.
    assert np.isclose(diferencia[:365].mean(), serie['mean_first_year'], atol=1e-3)
    assert np.isclose(diferencia[-365:].mean(), serie['mean_last_year'], atol=1e-3)
    assert np.isclose(np.polyfit(np.arange(diferencia.size)/365.0, diferencia, 1)[0],
                      serie['slope_per_year'], atol=1e-3)
    anio = 2017 + np.arange(diferencia.size)/365.25
    f, axes = fig('drift', height=3.9)
    ax = axes[0, 0]
    ax.plot(anio, diferencia, color=blue, lw=.6, alpha=.45)
    ventana = np.convolve(diferencia, np.ones(31)/31, mode='valid')
    ax.plot(anio[15:-15], ventana, color=blue, lw=2.6, label='Media móvil de 31 días')
    ax.axhline(0, color=gray, lw=1.2)
    pendiente = serie['slope_per_year']
    centro = anio.mean()
    ax.plot(anio, diferencia.mean() + pendiente*(anio-centro), color=amber, ls='--', lw=2.4,
            label='Tendencia ajustada')
    ax.set(xlabel='Año del producto reconstruido', ylabel='TimesFM − LLR (°C)',
           xticks=[2017, 2018, 2019, 2020, 2021], xlim=(2017, 2021.05))
    ax.legend(fontsize=17, loc='upper right')
    save(f, 'drift')

    meta = data['meta']
    n_celdas = meta['nLat'] * meta['nLon']
    categoria = _inflar(data['capas']['categoria'], n_celdas).reshape(meta['nLat'], meta['nLon'])
    zona = _inflar(data['capas']['zona'], n_celdas).reshape(meta['nLat'], meta['nLon'])
    muestreo = _inflar(data['capas']['muestreo'], n_celdas).reshape(meta['nLat'], meta['nLon'])
    cola_capa = _inflar(cola['capa'], n_celdas).reshape(meta['nLat'], meta['nLon'])
    assert int((categoria == 0).sum()) == n_celdas - meta['celdasTierra']
    assert int((muestreo == 2).sum()) == meta['muestreoDentro']
    assert int((cola_capa > 0).sum()) == sum(cola['celdas'].values())

    selva = zona == 1
    medido = muestreo == 2
    excede = cola_capa > 0
    dentro_peru = categoria >= 2
    n_selva = int(selva.sum())
    n_selva_peru = int((selva & dentro_peru).sum())
    n_medido_selva = int((medido & selva).sum())
    n_excede = int(excede.sum())
    n_excede_peru = int((excede & dentro_peru).sum())
    n_excede_y_medido = int((excede & medido).sum())
    assert n_excede_peru == 0, 'se esperaba que la cola completa cayera fuera de Perú'

    # El panel de backtest no se dibuja: se confundiría con la red de estaciones real, que es otra cosa.
    SEA, LAND_EXT, LAND = _hexrgb('E7EDF0'), _hexrgb('D8DEE3'), _hexrgb('BCC8D0')
    SELVA, EXCEDE = _hexrgb('E3C68C'), _hexrgb('B02A1E')
    img = np.empty((*categoria.shape, 3), dtype=np.uint8)
    img[categoria == 0] = SEA
    img[categoria == 1] = LAND_EXT
    img[categoria >= 2] = LAND
    img[selva & (categoria >= 1)] = SELVA
    img[_dilatar(excede, 1)] = EXCEDE

    paso = meta['paso']
    extent = [meta['lonMin'], meta['lonMin'] + meta['nLon']*paso,
              meta['latMax'] - meta['nLat']*paso, meta['latMax']]
    step = 2
    fmap, axmap = plt.subplots(figsize=(8.6, 8.6*meta['nLat']/meta['nLon']), dpi=170)
    axmap.imshow(img[::step, ::step], extent=extent, interpolation='nearest')
    for feat in data['contornos']['features']:
        geom = feat['geometry']
        partes = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poligono in partes:
            for anillo in poligono:
                xs, ys = zip(*anillo)
                axmap.plot(xs, ys, color='#172B4D', lw=.5, alpha=.5)
    axmap.set_xlim(extent[0], extent[1]); axmap.set_ylim(extent[2], extent[3])
    axmap.set_aspect('equal'); axmap.axis('off')
    fmap.savefig(here / 'figures/mapa_cola.png', dpi=170, bbox_inches='tight', pad_inches=.04, facecolor='#FAFBFC')
    plt.close(fmap)

    # Mapa coroplético: un valor de skill por unidad climática, recortado al Perú.
    # El raster codifica la zona como etiqueta+1; el 0 marca ausencia de clasificación.
    skill_zona = {int(k) + 1: v['timesfm']['skill'] for k, v in data['zonas'].items() if 'timesfm' in v}
    etiquetas = data['etiquetasZona']
    assert len(skill_zona) == 33
    assert sum(v['celdas'] for v in data['zonas'].values()) == 17027
    assert min(skill_zona.values()) > 0, 'una escala secuencial exige skill positivo en todas las zonas'
    assert all(v['timesfm']['skill'] > v['tuned']['skill'] for v in data['zonas'].values())
    s_min, s_max = min(skill_zona.values()), max(skill_zona.values())
    # Cuatro clases de igual amplitud: una rampa continua no deja distinguir zonas vecinas.
    CORTES = np.linspace(s_min, s_max, 5)
    TONOS = ['#DCE9F4', '#9BC2DF', '#4E8CBE', '#0E5B8C']
    clase = lambda v: min(int(np.searchsorted(CORTES, v, side='right')) - 1, 3)

    img_z = np.empty((*categoria.shape, 3), dtype=np.uint8)
    img_z[categoria == 0] = SEA
    img_z[categoria == 1] = LAND_EXT
    img_z[categoria >= 2] = LAND
    for z, valor in skill_zona.items():
        img_z[(zona == z) & (categoria >= 2)] = _hexrgb(TONOS[clase(valor)])
    reparto = [sum(1 for v in skill_zona.values() if clase(v) == i) for i in range(4)]
    assert sum(reparto) == 33 and all(reparto), 'cada clase debe recibir al menos una zona'
    sin_medir = int(((zona > 0) & (categoria >= 2) &
                     ~np.isin(zona, list(skill_zona))).sum())

    # Se recorta a la envolvente del Perú: el dominio completo deja el país pequeño.
    filas, cols = np.where(categoria >= 2)
    m = 12
    y0, y1 = max(filas.min()-m, 0), min(filas.max()+m+1, meta['nLat'])
    x0, x1 = max(cols.min()-m, 0), min(cols.max()+m+1, meta['nLon'])
    recorte = [meta['lonMin'] + x0*paso, meta['lonMin'] + x1*paso,
               meta['latMax'] - y1*paso, meta['latMax'] - y0*paso]
    alto = (y1-y0)/(x1-x0)
    fz, axz = plt.subplots(figsize=(7.4, 7.4*alto), dpi=170)
    axz.imshow(img_z[y0:y1, x0:x1], extent=recorte, interpolation='nearest')
    for feat in data['contornos']['features']:
        geom = feat['geometry']
        partes = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poligono in partes:
            for anillo in poligono:
                xs, ys = zip(*anillo)
                axz.plot(xs, ys, color='#172B4D', lw=.55, alpha=.55)
    axz.set_xlim(recorte[0], recorte[1]); axz.set_ylim(recorte[2], recorte[3])
    axz.set_aspect('equal'); axz.axis('off')
    fz.savefig(here / 'figures/skill_zonas.png', dpi=170, bbox_inches='tight',
               pad_inches=.04, facecolor='#FAFBFC')
    plt.close(fz)

    orden = sorted(skill_zona.items(), key=lambda kv: kv[1])
    clases = [{'desde': round(float(CORTES[i]), 4), 'hasta': round(float(CORTES[i+1]), 4),
               'tono': TONOS[i], 'zonas': reparto[i]} for i in range(4)]
    extremos = {'minimo': {'zona': etiquetas[str(orden[0][0]-1)], 'skill': orden[0][1],
                           'celdas': data['zonas'][str(orden[0][0]-1)]['celdas']},
                'maximo': {'zona': etiquetas[str(orden[-1][0]-1)], 'skill': orden[-1][1],
                           'celdas': data['zonas'][str(orden[-1][0]-1)]['celdas']}}

    return {'archivo': str(path.relative_to(here)), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'origen': 'reports/timesfm_benchmark/artifact/datos.js', 'pares_kl': kl['n'],
            'cola_mes': {'cuota_noviembre': cuota_nov, 'tasa_noviembre': tasas_nov,
                         'tasa_agosto_octubre': tasas_ago_oct},
            'deriva': {k: {campo: serie_k[campo] for campo in
                           ['slope_per_year', 'ci_low', 'ci_high', 'significant',
                            'mean_first_year', 'mean_last_year']}
                       for k, serie_k in deriva.items()},
            'mapa_skill_zonas': {'zonas_medidas': len(skill_zona), 'skill_min': s_min,
                                 'skill_max': s_max, 'extremos': extremos, 'clases': clases,
                                 'zonas_peru_sin_medicion': sin_medir,
                                 'nota': 'El skill por zona se calcula con las celdas del panel, que incluyen celdas fuera del Perú; el mapa solo dibuja la extensión peruana de cada zona.'},
            'mapa_cola': {'celdas_selva': n_selva, 'celdas_selva_peru': n_selva_peru,
                           'celdas_medidas_selva': n_medido_selva, 'celdas_con_cola': n_excede,
                           'celdas_cola_dentro_peru': n_excede_peru, 'celdas_cola_y_medidas': n_excede_y_medido}}
