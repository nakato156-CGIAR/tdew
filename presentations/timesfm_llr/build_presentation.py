"""Build presentation figures and check source aggregates without rerunning models."""
from pathlib import Path
import hashlib
import json
import html
import re
import zipfile
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from artifact_figures import build as build_artifact_figures
from chart_highlight import row, ring, tick

HERE = Path(__file__).resolve().parent
E = HERE / 'evidence'
B = E / 'reports/timesfm_benchmark'
F = HERE / 'figures'
BLUE, AMBER, INK, GRAY, BG = '#0072B2', '#B45309', '#172B4D', '#4B5563', '#FAFBFC'
plt.rcParams.update({'font.family': 'Segoe UI', 'font.size': 19,
    'axes.labelsize': 21, 'xtick.labelsize': 18, 'ytick.labelsize': 18,
    'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': GRAY,
    'xtick.color': GRAY, 'ytick.color': GRAY, 'figure.facecolor': BG,
    'axes.facecolor': BG, 'svg.fonttype': 'none'})

def num(x, digits=3):
    return f'{x:.{digits}f}'.replace('.', ',').replace('-', '−')

def fig(name, height=4.4, cols=1):
    return plt.subplots(1, cols, figsize=(11.52, max(height, 4.7)), squeeze=False, layout='constrained')

def save(f, name, format_x=True):
    for ax in f.axes:
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(axis='x', color='#D1D5DB', linewidth=.7)
        ax.set_axisbelow(True)
        # La coma decimal solo se aplica a ejes numéricos: no se pisan las etiquetas de texto.
        if format_x:
            ax.xaxis.set_major_formatter(FuncFormatter(lambda value, pos: f'{value:g}'.replace('.', ',')))
    f.savefig(F / f'{name}.svg')
    plt.close(f)

def image(name, alt, cls='chart'):
    return f'<img class="{cls}" src="figures/{name}" alt="{html.escape(alt)}">'

def table(headers, rows, cls=''):
    return '<table class="'+cls+'"><thead><tr>'+''.join(f'<th>{v}</th>' for v in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table>'

def pair(left, right, cls=''):
    return f'<div class="pair {cls}"><div>{left}</div><div>{right}</div></div>'

def process(steps):
    return '<div class="process">'+''.join(f'<div><span class="step">{i+1:02}</span><h3>{t}</h3><p>{p}</p></div>' for i,(t,p) in enumerate(steps))+'</div>'

def main():
    F.mkdir(exist_ok=True)
    metrics = pd.read_csv(B/'nacional_limpio/metrics_all.csv')
    effects = pd.read_csv(B/'nacional_limpio/effect_sizes_all.csv')
    screen = pd.read_csv(B/'cribado_limpio/leaderboard.csv')
    tiers = pd.read_csv(B/'nacional_limpio/tiers_texto_limpio.csv')
    probs = pd.read_csv(B/'nacional_limpio/leaderboard.csv')
    cost = pd.read_csv(B/'coste_throughput.csv')
    agreement = pd.read_csv(B/'real_limpio/agreement_overall_limpio.csv').iloc[0]
    agreement_tiers = pd.read_csv(B/'real_limpio/agreement_by_tier_limpio.csv').set_index('tier')
    tail = pd.read_csv(B/'real_limpio/tail_summary_limpio.csv')
    tail_tiers = pd.read_csv(B/'real_limpio/tail_by_tier_limpio.csv')
    select = pd.read_csv(B/'cribado_limpio/sesgo_seleccion_ll4.csv').iloc[0]
    ll4 = metrics.query("split == 'll4'").set_index('method')
    improvement = 100*(1-ll4.loc['timesfm','rmse']/ll4.loc['tuned','rmse'])
    checks = []
    def check(name, condition):
        assert condition, name
        checks.append({'comprobacion':name,'resultado':'conforme'})
    check('RMSE pooled: raíz de media de errores cuadrados; 6,05 % al redondeo', round(improvement,2)==6.05)
    for split, days in [('ll1',366),('ll2',731),('ll4',1461)]:
        d = metrics.query('split == @split')
        check(f'{split}: 17.027 celdas y {days} días; intersección idéntica',
              (d.cells==17027).all() and (d.n==17027*days).all())
        r = effects.query("split == @split and comparison == 'timesfm_vs_tuned'").iloc[0]
        vals=d.set_index('method')
        check(f'{split}: reducción relativa coincide con effect_sizes',
              np.isclose(r.skill,1-vals.loc['timesfm','rmse']/vals.loc['tuned','rmse']))
    check('Los cinco niveles suman 17.027 celdas', tiers.cells.sum()==17027)
    for method in ['timesfm','tuned','climatology']:
        check(f'{method}: RMSE agregado por n, nunca promedio simple de RMSE',
              np.isclose(np.sqrt(np.average(tiers[f'{method}_rmse']**2,weights=tiers.cells)),ll4.loc[method,'rmse']))
        check(f'{method}: sesgo agregado ponderado',
              np.isclose(np.average(tiers[f'{method}_bias'],weights=tiers.cells),ll4.loc[method,'bias']))
    check('Cribado: nueve variantes sobre 1.092 celdas',
          screen.method.str.startswith('timesfm:').sum()==9 and (screen.cells==1092).all())
    check('Brecha mejor–mediana verificada; no se interpreta como corrección del sesgo',
          np.isclose(screen[screen.method.str.startswith('timesfm:')].rmse.median()-select.rmse_mejor,select.dispersion_rmse))
    check('Acuerdo: 2.178.827 × 1.461 valores, sin observación 2017–2020',agreement.n==2178827*1461)
    for _, r in tail.iterrows():
        check(f"Cola {r['product']}: porcentaje usa celdas-día, no celdas",np.isclose(r.pct_above_35,100*r.above_35/r.n))
    for split in ['ll1','ll2','ll4']:
        r = effects.query("split == @split and comparison == 'timesfm_vs_tuned'").iloc[0]
        check(f'{split}: la fracción de celdas ganadas es pareada sobre las 17.027 celdas',
              r.n_cells==17027 and 0 <= r.frac_cells_focal_wins <= 1)
    check('Acuerdo por soporte: los cinco niveles suman los 3.183.266.247 pares',
          agreement_tiers.n.sum()==agreement.n)
    check('Cero superaciones de 35 °C dentro de within en ambos productos',
          (tail_tiers.query("tier == 'within'").above_35==0).all())
    manifest=json.loads((E/'manifest.json').read_text(encoding='utf-8'))
    for r in manifest['files']:
        check('SHA256 '+r['path'],hashlib.sha256((E/r['path']).read_bytes()).hexdigest()==r['sha256'])
    selected = ['timesfm:uni_td_full','timesfm:uni_anom_full','timesfm:tmin_td_full','timesfm:tmin_anom_full']
    labels = ['Td, sin covariable','Anom Td, sin covariable','Td + Tmin','Anom Td + Anom Tmin']
    f, axes=fig('screen'); ax=axes[0,0]
    vals=screen.set_index('method').loc[selected,'rmse'].to_numpy()
    ax.plot(vals,np.arange(4),'o',color=BLUE,markersize=10)
    for x,y in zip(vals,range(4)): ax.text(x+.025,y,num(x),va='center',fontsize=21)
    ax.axvline(screen.set_index('method').loc['tuned','rmse'],color=AMBER,ls='--',lw=2,label='LLR')
    ax.axvline(screen.set_index('method').loc['climatology','rmse'],color=GRAY,ls=':',lw=2,label='Climatología')
    ax.set(yticks=range(4),yticklabels=labels,xlim=(.75,1.46),xlabel='RMSE (°C) · menor es mejor')
    best = int(np.argmin(vals))
    row(ax, vals[best], best, BLUE); tick(ax, best, BLUE)
    ax.invert_yaxis(); ax.legend(loc='lower right',fontsize=18); save(f,'screen')
    f,axes=fig('headline'); ax=axes[0,0]
    for y,(m,label,c,marker) in enumerate([('timesfm','TimesFM',BLUE,'o'),('tuned','LLR',AMBER,'s'),('climatology','Climatología',GRAY,'D')]):
        v=ll4.loc[m,'rmse']; ax.plot([0,v],[y,y],color=c,lw=3,ls='--' if m=='tuned' else '-'); ax.plot(v,y,marker,color=c,ms=11)
        ax.text(v+.035,y,num(v)+' °C',va='center',fontsize=23,color=c)
    ax.set(yticks=range(3),yticklabels=['TimesFM','LLR','Climatología'],xlim=(0,1.9),xlabel='RMSE pooled (°C) · 2013–2016')
    best = int(np.argmin([ll4.loc[m,'rmse'] for m in ['timesfm','tuned','climatology']]))
    row(ax, ll4.loc[['timesfm','tuned','climatology'][best],'rmse'], best, [BLUE,AMBER,GRAY][best]); tick(ax, best, [BLUE,AMBER,GRAY][best])
    ax.invert_yaxis(); save(f,'headline')
    f,axes=fig('horizons',height=4,cols=3)
    for ax,(split,title) in zip(axes[0],[('ll1','1 año · 2016'),('ll2','2 años · 2015–2016'),('ll4','4 años · 2013–2016')]):
        d=metrics.query('split == @split').set_index('method')
        for y,(m,c,marker) in enumerate([('timesfm',BLUE,'o'),('tuned',AMBER,'s'),('climatology',GRAY,'D')]):
            x=d.loc[m,'rmse']; ax.plot(x,y,marker,color=c,ms=10); ax.text(x+.025,y,num(x),va='center',fontsize=20)
        ax.set(title=title,yticks=range(3),yticklabels=['TimesFM','LLR','Clim.'],xlim=(1.05,1.95),ylim=(2.6,-.6),xlabel='RMSE (°C)')
        methods = ['timesfm','tuned','climatology']
        best = int(np.argmin([d.loc[m,'rmse'] for m in methods]))
        color = [BLUE,AMBER,GRAY][best]
        row(ax, d.loc[methods[best],'rmse'], best, color); tick(ax, best, color)
    save(f,'horizons')
    tier_labels=['Dentro','0–50 km','50–100 km','100–200 km','>200 km']
    f,axes=fig('tiers',height=4.15,cols=2)
    for ax,metric,label in zip(axes[0],['rmse','bias'],['RMSE (°C)','Sesgo predicción − referencia (°C)']):
        for method,c,marker,ls,label_m in [('timesfm',BLUE,'o','-','TimesFM'),('tuned',AMBER,'s','--','LLR')]:
            ax.plot(tiers[f'{method}_{metric}'],range(5),color=c,marker=marker,ls=ls,lw=2.5,ms=8,label=label_m)
        ax.set(yticks=range(5),yticklabels=tier_labels,xlabel=label); ax.invert_yaxis()
        for y, (_, r) in enumerate(tiers.iterrows()):
            method = min(['timesfm','tuned'], key=lambda m: abs(r[f'{m}_{metric}']))
            ring(ax, r[f'{method}_{metric}'], y, BLUE if method=='timesfm' else AMBER, size=15)
        if metric=='bias': ax.axvline(0,color=GRAY,lw=1)
        ax.legend(fontsize=18,loc='upper right')
    save(f,'tiers')
    f,axes=fig('cost',height=3.65); ax=axes[0,0]
    c=cost.query('batch == 16 and horizon == 1461').sort_values('context')
    ax.plot(c.context,c.seconds,color=BLUE,marker='o',lw=3,ms=10)
    for _,r in c.iterrows(): ax.text(r.context,r.seconds+.4,num(r.seconds,2)+' s',ha='center',fontsize=21)
    ax.set(xlabel='Contexto (días)',ylabel='Segundos / 32 celdas',ylim=(0,12),xticks=c.context)
    save(f,'cost')
    f,axes=fig('tail',height=3.85,cols=2)
    for ax,col,label in zip(axes[0],['pct_above_35','cells_affected'],['Valores >35 °C (%)','Celdas con algún valor >35 °C']):
        for m,c,marker,ls,l in [('timesfm',BLUE,'o','-','TimesFM'),('palacios',AMBER,'s','--','LLR')]:
            d=tail_tiers.query('product == @m'); values=d[col]/1000 if col=='cells_affected' else d[col]
            ax.plot(values,range(5),color=c,marker=marker,ls=ls,lw=2,ms=8,label=l)
        ax.set(yticks=range(5),yticklabels=tier_labels,xlabel=label); ax.invert_yaxis(); ax.legend(fontsize=18)
        if col=='cells_affected': ax.set_xlabel('Celdas afectadas (miles)')
    save(f,'tail')
    won = effects.query("comparison == 'timesfm_vs_tuned'").set_index('split').loc[['ll1','ll2','ll4']]
    f,axes=fig('cells',height=3.75); ax=axes[0,0]
    ax.barh(range(3),100*won.frac_cells_focal_wins,height=.52,color=BLUE)
    ax.axvline(50,color=GRAY,ls=':',lw=2)
    ax.text(50,-.75,'Empate: 50 %',ha='center',fontsize=18,color=GRAY)
    for y,(_,r) in enumerate(won.iterrows()):
        ax.text(100*r.frac_cells_focal_wins-1.5,y,num(100*r.frac_cells_focal_wins,1)+' %',
                va='center',ha='right',color='#FFFFFF',fontsize=23)
        ax.text(101,y,'Δ '+num(r.delta_rmse_C)+' °C',va='center',fontsize=19,color=GRAY)
    ax.set(yticks=range(3),yticklabels=['1 año · ll1','2 años · ll2','4 años · ll4'],ylim=(2.6,-.6),
           xlim=(0,118),xticks=[0,25,50,75,100],xlabel='Celdas donde TimesFM obtiene menor RMSE que LLR (%)')
    save(f,'cells')
    f,axes=fig('coverage',height=3.2); ax=axes[0,0]
    p=probs[probs.method.str.startswith('timesfm:')].set_index('split').loc[['ll1','ll2','ll4']]
    ax.plot(100*p.cobertura_80,range(3),'o-',color=BLUE,lw=3,ms=10,label='Cobertura observada')
    ax.axvline(80,ls=':',color=GRAY,lw=2,label='Nominal: 80 %')
    for y,v in enumerate(p.cobertura_80): ax.text(100*v+.2,y,num(100*v,1)+' %',va='center')
    ax.set(yticks=range(3),yticklabels=['ll1','ll2','ll4'],xlabel='Cobertura del intervalo q10–q90 (%)',xlim=(77,83.5),ylim=(2.5,-.5)); ax.legend(loc='lower left',fontsize=18)
    save(f,'coverage')
    artifact_source = build_artifact_figures(HERE, metrics, fig, save, BLUE, AMBER, GRAY)
    # Reuse an unmodified source map, rather than assigning model colors to climate types.
    with zipfile.ZipFile(HERE/'reference/3. PPT_llauca_pisco_2025.pptx') as z:
        (F/'llauca_climate.png').write_bytes(z.read('ppt/media/image12.png'))
        # Diapositiva 3 del mismo PPT: red de observación con estaciones convencionales.
        (F/'llauca_estaciones.png').write_bytes(z.read('ppt/media/image13.png'))
    parts=re.split(r'(?m)^## (\d+)\s*$', (HERE/'notas.md').read_text(encoding='utf-8'))
    notes_by_slide={int(parts[i]):parts[i+1].strip() for i in range(1,len(parts),2)}
    assert sorted(notes_by_slide)==list(range(1,25)), 'Se requieren notas para las 24 diapositivas'
    slides=[]
    def slide(title,body,source,cls=''):
        number = len(slides)+1
        notes=notes_by_slide[number]
        removed = []
        def to_notes(match):
            text = html.unescape(re.sub(r'<[^>]+>', ' ', match.group(0)))
            removed.append(re.sub(r'\s+', ' ', text).strip())
            return ''
        # Keep interpretation in speaker notes; let the charts carry the result.
        body = re.sub(r'<p class="(?:takeaway|muted|caution(?: large)?)">.*?</p>', to_notes, body)
        body = re.sub(r'<div class="(?:horizon-summary|cost-note)">.*$', to_notes, body)
        if body.startswith('<img') or (body.startswith('<div class="stats') and 'Producto real' in source):
            body = re.sub(r'<p>.*?</p>', to_notes, body)
        body = body.replace('class="short-chart"', 'class="chart"').replace('class="horizon-chart"', 'class="chart"')
        if removed:
            notes += '\n\n' + '\n\n'.join(removed)
        slides.append(f'## {title} {{.{cls or "standard"}}}\n\n<div class="content">{body}</div>\n\n<div class="source">{source}</div>\n\n::: {{.notes}}\n{notes}\n:::\n')
    slide('Reconstrucción de Td: de la comparación a la elección',
          '<p class="eyebrow">RECONSTRUCCIÓN DIARIA · 2017–2020</p><p class="lead">Se evalúan alternativas para completar el registro diario de punto de rocío.</p><div class="cover-rule"></div><p class="muted">24 diapositivas · 23–28 minutos</p>',
          'Proyecto TDEW · evidencia revisada el 13 de octubre de 2026','cover')
    slide('La información de humedad se necesita para aplicaciones hidrológicas y agrícolas',
          pair('<p>Se utiliza la temperatura de punto de rocío <strong>Td</strong> para representar la humedad del aire.</p><p>Se requiere en evapotranspiración, riesgo de enfermedades y modelos de cultivo.</p><p class="muted">PISCO proporciona campos grillados sobre costa, Andes y Amazonía.</p>',image('llauca_climate.png','Mapa climático nacional reproducido de Llauca, diapositiva 2; imagen de contexto, sin escala de resultados.','map')),
          'Llauca (2025), diap. 2, 4 y 6 · Palacios y Juarez, introducción')
    slide('El registro de Td termina en 2016 y Tmin continúa hasta 2020',
          '<div class="timeline"><div class="years"><span>1981</span><span>2016</span><span>2020</span></div><div class="track"><b>Td · PISCO v1.1</b><span class="observed">Registro disponible</span><span class="gap">Hueco de 4 años</span></div><div class="track"><b>Tmin · PISCO v1.2</b><span class="observed full">Registro disponible hasta 2020</span></div></div><p class="takeaway">Se reconstruye Td en 2017–2020 utilizando Tmin de esos mismos días.</p><p class="muted">Esquema de cobertura; anchos no proporcionales al tiempo.</p>',
          'Palacios y Juarez, tabla de datos · Td en °C; resolución 0,01°')
    slide('De dos enfoques ya evaluados a un foundational model',
          '<div class="approaches"><div class="approach existing"><span class="tag">Enfoque ya evaluado</span><h3>Climatología diaria</h3><p>Repite el promedio histórico por celda y día del año.</p></div><div class="approach existing"><span class="tag">Enfoque ya evaluado</span><h3>LLR sobre anomalías</h3><p>Regresión local ponderada; receta por zona SENAMHI.</p></div><div class="approach new fragment"><div class="approach-inner"><span class="tag">Se incorpora ahora</span><h3>TimesFM</h3><p>Foundational model con historia de Td y Tmin.</p></div></div></div>',
          'Benchmark histórico · cinco modelos evaluados · misma referencia Td')
    slide('LLR aprende relaciones locales sobre anomalías',
          process([('Climatología','Se resta la media histórica por celda y día del año.'),('Ajuste local','Se ponderan días vecinos con un kernel tricúbico.'),('Receta por zona','Se seleccionan variables y ventana en años de entrenamiento.'),('Reconstrucción','Se recuperan °C; Td estimada alimenta los rezagos siguientes.')]),
          'LLR = regresión lineal local · selección por zona SENAMHI × día del año')
    slide('Se valida ocultando años con Td conocida',
          table(['Bloque','Entrenamiento','Td oculta','Horizonte'],[['ll1','1981–2015','2016','366 días'],['ll2','1981–2014','2015–2016','731 días'],['ll4','1981–2012','2013–2016','1.461 días']])+ '<p>Se comparan las mismas <strong>17.027 celdas</strong> y fechas, con climatología calculada solo en entrenamiento.</p><p class="caution">Las nueve variantes TimesFM se cribaron en ll4, sin un bloque de desarrollo independiente.</p>',
          'Referencia LLR limpia · Tmin del bloque oculto disponible en ambos métodos')
    slide('TimesFM obtiene el menor RMSE entre los cinco modelos',
          image('models.svg','Comparación ll4 de TimesFM, LLR, climatología, OLS por zona y Td igual a Tmin. TimesFM obtiene 1,154 °C y reduce el RMSE en 6,05 % frente a LLR.','short-chart'),
          'll4 limpio · 17.027 celdas · 24.876.447 celdas-día · reducción relativa del RMSE')
    ll4_efecto = effects.query("split == 'll4' and comparison == 'timesfm_vs_tuned'").iloc[0]
    slide('La ventaja se repite en casi todas las celdas',
          image('cells.svg','Celdas donde TimesFM obtiene menor RMSE que LLR: 77,8 % en ll1; 98,9 % en ll2; 99,2 % en ll4.','short-chart')
          +'<p class="takeaway">ll4: '+num(100*ll4_efecto.frac_cells_focal_wins,1)+' % de 17.027 celdas · Δ RMSE '+num(ll4_efecto.delta_rmse_C)+' °C, IC95 '+ll4_efecto.delta_ci95.replace('.',',')+'.</p>'
          +'<p class="muted">d de Cohen '+num(ll4_efecto.cohens_d,2)+'; p permutacional '+num(ll4_efecto.perm_p_value,4)+'. Se cuentan celdas, no valores diarios; en ll1, de un solo año, la ventaja alcanza 77,8 % de las celdas.</p>',
          'Tamaños de efecto por bloque · pareado por celda frente a la referencia LLR limpia')
    slide('TimesFM utiliza un foundational model para reconstruir Td',
          pair('<p class="eyebrow">LLR · AJUSTE LOCAL</p><p>Se estiman coeficientes con el registro climático del proyecto.</p><p>Se adapta la relación a cada celda y estación del año.</p>',
               '<p class="eyebrow blue">TIMESFM · FOUNDATIONAL MODEL</p><p>Se suministra la historia a un foundational model ya entrenado.</p><p>Se obtienen la mediana y nueve deciles, sin modificar pesos.</p>')+'<p class="takeaway">Zero-shot: se configura la entrada; no se reentrena el modelo.</p>',
          'Versión evaluada: TimesFM 3.0 · checkpoint google/timesfm-3.0-pytorch')
    slide('En TimesFM, incorporar Tmin reduce el error',
          image('screen.svg','RMSE de cuatro variantes: Td sin covariable 1,312; anomalía de Td sin covariable 1,278; Td con Tmin 0,872; anomalía de Td con anomalía de Tmin 0,839 °C.'),
          'Cribado limpio · ll4 · 1.092 celdas comunes · 1.595.412 celdas-día')
    slide('La entrada seleccionada combina anomalías de Td y Tmin',
          process([('Historia','Se resta a Td la climatología de entrenamiento.'),('Covariable','Se transforma Tmin histórica y futura con su climatología.'),('Inferencia','Se procesan las anomalías con pesos congelados.'),('Escala física','Se suma la climatología Td a mediana y cuantiles.')])+'<p class="takeaway">Tmin futura disponible + historia de Td → reconstrucción en °C.</p>',
          'Contexto completo desde 1981 · sin recorte de temperaturas negativas')
    slide('La mejora frente a LLR se mantiene en los tres horizontes',
          image('skill.svg','Dos gráficos separados: RMSE y skill frente a climatología para TimesFM y LLR en ll1, ll2 y ll4.','short-chart')+'<p class="takeaway">Skill = 1 − RMSE / RMSE climatológico. Mayor es mejor.</p><p class="muted">La referencia cambia entre bloques; RMSE y skill se leen juntos.</p>',
          'Backtest limpio · 17.027 celdas · ll1, ll2 y ll4 · skill basado en RMSE')
    mapa = artifact_source['mapa_skill_zonas']
    slide('El skill se mantiene positivo en las 33 unidades climáticas medidas',
          pair(image('skill_zonas.png','Mapa del Perú con cada unidad climática coloreada por el skill de TimesFM frente a la climatología; el azul más intenso indica mayor skill.','map'),
               '<p class="eyebrow blue">SKILL DE TIMESFM FRENTE A CLIMATOLOGÍA</p>'
               +'<p>Se asigna a cada unidad climática un único valor, calculado con las celdas del panel que le corresponden.</p>'
               +'<div class="map-legend stack">'+''.join('<span><i style="background:'+c['tono']+'"></i>'+num(c['desde'],2)+'–'+num(c['hasta'],2)+'</span>' for c in mapa['clases'])+'</div>'
               +'<p class="takeaway">TimesFM supera a LLR en las 33 unidades, no solo en el promedio nacional.</p>'
               +'<p class="muted">El valor es constante dentro de cada unidad; el mapa no muestra variación entre celdas. Las unidades sin celdas en el panel quedan en gris.</p>','zonal')+'<p class="caution">El skill por unidad se calcula con celdas del panel que exceden el Perú; el mapa dibuja solo la extensión peruana de cada unidad.</p>',
          'Artifact · ll4 limpio · 17.027 celdas · skill = 1 − RMSE / RMSE climatológico por unidad climática')
    slide('La distribución de TimesFM se acerca más a la referencia',
          image('distribution.svg','Histogramas de Td de referencia, TimesFM y LLR sobre 24.876.447 pares.','short-chart'),
          'Artifact · backtest limpio 2013–2016 · 24.876.447 pares celda-día')
    slide('El error aumenta cuando disminuye el soporte observacional',
          image('tiers.svg','RMSE aumenta de dentro del dominio a más de 200 km; se presenta el sesgo por separado.'),
          'll4 limpio · distancia al dominio clasificado; no a la estación más cercana')
    slide('En 2017–2020 se mide acuerdo entre reconstrucciones',
          '<div class="stats four"><div><strong>2.178.827</strong><span>celdas comunes</span></div><div><strong>'+num(agreement.rmse)+'</strong><span>°C · RMSE entre productos</span></div><div><strong>+'+num(agreement.bias)+'</strong><span>°C · media TimesFM − LLR</span></div><div><strong>'+num(agreement_tiers.loc['within','rmse'],2)+' / '+num(agreement_tiers.loc['unsupported','rmse'],2)+'</strong><span>°C · dentro del dominio / sin soporte</span></div></div><p class="caution large">No se dispone de Td observada en 2017–2020: el acuerdo no demuestra exactitud.</p><p>Se comparan 3.183.266.247 pares diarios sobre los 1.461 días. Los productos se separan más donde falta soporte observacional.</p>',
          'Producto real · comparación pareada TimesFM − LLR; no es error frente a observaciones')
    deriva = artifact_source['deriva']['diferencia_timesfm_menos_palacios']
    slide('El acuerdo no se degrada a lo largo de los cuatro años',
          image('drift.svg','Diferencia diaria media TimesFM − LLR durante 2017–2020, con media móvil de 31 días y tendencia ajustada casi plana.','short-chart')
          +'<p class="takeaway">Pendiente '+num(deriva['slope_per_year'])+' °C/año, IC95 ['+num(deriva['ci_low'],3)+'; '+num(deriva['ci_high'],3)+']: compatible con cero.</p>'
          +'<p class="muted">Media del primer año +'+num(deriva['mean_first_year'])+' °C; del último '+num(deriva['mean_last_year'])+' °C. Error estándar HAC; mide acuerdo entre productos, no exactitud.</p>',
          'Artifact · campo.deriva y campo.anomalia · 1.461 días sin Td observada')
    slide('La cola cálida se concentra fuera del dominio con soporte',
          image('tail.svg','Superaciones de 35 °C por soporte y celdas afectadas; cero dentro del dominio en ambos productos.','short-chart')+ '<p class="takeaway">Valores >35 °C: <span class="blue">TimesFM '+num(tail.iloc[0].pct_above_35,4)+' %</span> · <span class="amber">LLR '+num(tail.iloc[1].pct_above_35,4)+' %</span>.</p><p>Dentro del dominio: <strong>cero en ambos</strong>.</p>',
          '2017–2020 · porcentajes sobre celdas-día; celdas afectadas se muestran por separado')
    mc = artifact_source['mapa_cola']
    mapa_leyenda = '<div class="map-legend">'+''.join(
        f'<span><i style="background:{color}"></i>{label}</span>' for color, label in
        [('#BCC8D0','Perú'), ('#E3C68C',"Zona climática A (r) A′"), ('#B02A1E','Td > 35 °C')]
    )+'</div>'
    slide('La cola cálida aparece donde la red de estaciones no llega',
          pair('<p class="eyebrow">RED DE OBSERVACIÓN SENAMHI</p>'
               +image('llauca_estaciones.png','Mapa de SENAMHI con las estaciones convencionales: densas en costa y sierra, muy escasas en el llano amazónico y ausentes al otro lado de la frontera nororiental.','map-pair'),
               '<p class="eyebrow">CELDAS CON Td &gt; 35 °C EN 2017–2020</p>'
               +image('mapa_cola.png','Mapa de la cuadrícula PISCO ampliada: Perú en gris azulado, zona climática A (r) A′ en ámbar y celdas con superaciones de 35 °C en rojo, todas al nororiente fuera del Perú.','map-pair')
               +mapa_leyenda)
          +'<p class="muted">Zona climática A (r) A′: '+f"{mc['celdas_selva']:,}".replace(',','.')+' celdas ('+f"{mc['celdas_selva_peru']:,}".replace(',','.')+' en Perú). Cola: '+f"{mc['celdas_con_cola']:,}".replace(',','.')+' celdas, 100 % fuera del Perú; el panel de backtest cubre solo '+str(mc['celdas_medidas_selva'])+' de sus 8.272 celdas en esa zona y ninguna coincide con la cola.</p>',
          'Izquierda: Llauca (2025), diap. 3, reproducida sin modificar · Derecha: evidence/artifact_datos.json, capas y campo.cola.capa')
    slide('En la selva sin soporte, TimesFM presenta una cola más pesada',
          image('survival.svg','Curvas de excedencia en la selva a más de 200 km y dentro del dominio. Eje vertical logarítmico.','short-chart')+'<p class="takeaway">Se reduce el error histórico y persisten extremos en el producto reconstruido.</p><p class="muted">Línea vertical: 35 °C; escala logarítmica; ceros omitidos.</p>',
          'Artifact · 2017–2020 · fracción de valores diarios con Td ≥ umbral · sin Td observada')
    cm = artifact_source['cola_mes']
    slide('La cola de noviembre es común a los dos métodos',
          image('tail_month.svg','Porcentaje mensual de valores de Td sobre 35 °C en la clase amazónica A (r) A′: noviembre domina en ambos productos y los demás meses quedan cerca de cero.','short-chart')
          +'<p class="takeaway">Noviembre concentra '+num(100*cm['cuota_noviembre']['timesfm'],1)+' % de las superaciones de TimesFM y '+num(100*cm['cuota_noviembre']['palacios'],1)+' % de las de LLR, con tasas parecidas ('+num(cm['tasa_noviembre']['timesfm'],2)+' % y '+num(cm['tasa_noviembre']['palacios'],2)+' %).</p>'
          +'<p class="muted">La separación entre métodos aparece en agosto–octubre ('+num(cm['tasa_agosto_octubre']['timesfm'],3)+' % frente a '+num(cm['tasa_agosto_octubre']['palacios'],3)+' %) y por encima de 38 °C. 35 °C es un umbral diagnóstico; no un límite físico universal.</p>',
          'Artifact · productos 2017–2020 · porcentajes sobre valores diarios de cada mes')
    slide('El contexto largo aumenta el costo de TimesFM',
          image('cost.svg','Con horizonte de 1.461 días y lote 16, 32 celdas requieren 1,51; 3,46; 10,15 segundos para contextos de 731; 4.018; 11.688 días.','short-chart')+ '<div class="cost-note"><span><strong>TimesFM:</strong> 23 h 48 min medidos / 436.519 celdas, TF32.</span><span><strong>LLR:</strong> ≈20 min / grid completo, coeficientes disponibles.</span></div>',
          'Sondeo TimesFM: RTX A2000 12 GB · cuantiles y covariable · 32 celdas por medición')
    slide('El menor error histórico convive con límites de uso',
          pair('<h3>Evidencia disponible</h3><p>Se reduce el RMSE histórico ll4 en <strong>6,05 %</strong> con TimesFM.</p><p>LLR presenta menor sesgo agregado ll4 y permite reconstrucción rápida con coeficientes disponibles.</p>',
               '<h3>Límites de interpretación</h3><p>Se mantiene optimismo de selección y una cobertura que excede el Perú.</p><p>El acuerdo 2017–2020 no valida exactitud; la cola cálida requiere revisión fuera del dominio.</p>')+'<p class="takeaway">Se requiere validación independiente de 2017–2020 antes de atribuir exactitud al producto.</p>',
          'Comparación con referencia limpia · sin afirmar superioridad para cualquier región')
    slide('La elección depende del objetivo y las condiciones de uso',
          table(['Criterio','TimesFM 3.0 evaluado','LLR evaluado'],[
              ['RMSE histórico ll4','1,154 °C','1,228 °C'],
              ['Sesgo agregado ll4','+0,104 °C','−0,033 °C'],
              ['Cuantiles','q10–q90; calibración por revisar','Salida determinista'],
              ['Costo','Depende del contexto y GPU','Reconstrucción rápida con coeficientes'],
              ['Cola cálida 2017–2020','Más valores >35 °C','Menos valores >35 °C'],
              ['Uso de esta versión','Pesos: investigación no comercial','Se evalúan condiciones del proyecto'],
          ],'decision')+'<p class="caution">Pesos descargados de TimesFM 3.0: uso no comercial y fuera de producción. Servicios autorizados de Google Cloud: condiciones distintas.</p>',
          'Resultados históricos de este panel · aviso de licencia oficial consultado el 13-10-2026')
    check('Porcentaje de celdas fuera del Perú al redondeo',round(100*8755/17027,1)==51.4)
    check('24 diapositivas, sin apéndices',len(slides)==24)
    front='---\npagetitle: "Reconstrucción de Td: de la comparación a la elección"\nformat:\n  revealjs:\n    theme: [white, theme.scss]\n    html-math-method: plain\n    auto-stretch: false\n    slide-level: 2\n---\n\n'
    (HERE/'index.qmd').write_text(front+'\n'.join(slides),encoding='utf-8')
    (E/'verification.json').write_text(json.dumps({'checks':checks,'reduction_rmse_percent':improvement,'artifact':artifact_source,
        'scope':'Verificación de CSV y trazabilidad; no reinferencia ni validación observacional nueva.'},ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Built {len(slides)} slides, {len(list(F.glob("*.svg")))} charts; {len(checks)} source checks passed')

if __name__=='__main__':
    main()
