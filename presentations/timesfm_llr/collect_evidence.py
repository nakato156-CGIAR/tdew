"""Collect small, read-only source artifacts; never fetch prediction parquet files."""
from pathlib import Path
import subprocess
import hashlib
import json
from datetime import datetime, timezone
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
HOST = '172.25.14.45'
REMOTE = '/home/cvelasquez/Code/tdew'
PATHS = [
    'reports/timesfm_benchmark/' + p for p in [
        'README.md', 'TRACEABILITY.md', 'INPUTS.sha256', 'coste_throughput.csv',
        'limitaciones.md', 'cribado_limpio/leaderboard.csv',
        'cribado_limpio/sesgo_seleccion_ll4.csv',
        'nacional_limpio/metrics_all.csv', 'nacional_limpio/leaderboard.csv',
        'nacional_limpio/effect_sizes_all.csv', 'nacional_limpio/tiers_texto_limpio.csv',
        'real_limpio/agreement_overall_limpio.csv',
        'real_limpio/agreement_by_tier_limpio.csv',
        'real_limpio/tail_summary_limpio.csv', 'real_limpio/tail_by_tier_limpio.csv',
        'panels/nacional_17027.csv', 'panels/cribado_estratificado.csv',
    ]
] + [
    'docs/protocol/timesfm_manifest.yaml',
    'docs/protocol/timesfm_manifest_addendum_2026-10-02.yaml',
    'docs/protocol/timesfm_manifest_addendum_2026-10-12.yaml',
    'docs/protocol/timesfm_manifest_addendum_real_2017_2020.yaml',
    'reports/paper/paper.qmd', 'reports/paper/references.bib',
    'experiments/timesfm/variants.py', 'experiments/timesfm/probabilistic.py',
]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def collect():
    code = '''import pathlib, hashlib, json, subprocess, datetime
root=pathlib.Path(%r)
paths=%r
rows=[]
for rel in paths:
 p=root/rel
 if not p.exists(): continue
 for f in [p, pathlib.Path(str(p)+'.provenance.json')]:
  if not f.exists(): continue
  rows.append(dict(path=str(f.relative_to(root)), original_path=str(f),
   sha256=hashlib.sha256(f.read_bytes()).hexdigest(), size=f.stat().st_size,
   modified_utc=datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).isoformat()))
print(json.dumps(dict(server_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),files=rows)))
''' % (REMOTE, PATHS)
    proc = subprocess.run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15', HOST,
                           f'cd {REMOTE} && /home/cvelasquez/.local/bin/uv run --no-sync python -'],
                          input=code, capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    data['retrieved_utc'] = datetime.now(timezone.utc).isoformat()
    data['host'] = HOST
    for row in data['files']:
        source = ROOT / row['path']
        dest = HERE / 'evidence' / row['path']
        dest.parent.mkdir(parents=True, exist_ok=True)
        if source.exists() and digest(source) == row['sha256']:
            dest.write_bytes(source.read_bytes())
            row['transfer'] = 'copia local verificada contra SHA256 remoto'
        else:
            subprocess.run(['scp', '-q', '-o', 'BatchMode=yes',
                            f"{HOST}:{row['original_path']}", str(dest)], check=True)
            row['transfer'] = 'descarga SSH de archivo pequeño'
        assert digest(dest) == row['sha256'], row['path']
        if row['path'].endswith('.provenance.json'):
            row['experimental_provenance'] = json.loads(dest.read_text())
    ppt = HERE / 'reference' / '3. PPT_llauca_pisco_2025.pptx'
    extracted = []
    with zipfile.ZipFile(ppt) as z:
        slides = sorted([n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')],
                        key=lambda n: int(n.split('slide')[-1].split('.')[0]))
        for name in slides:
            tree = ET.fromstring(z.read(name))
            texts = [t.text for t in tree.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}t') if t.text]
            extracted.append({'slide': name, 'text': texts})
    target = HERE / 'evidence' / 'llauca_text.json'
    target.write_text(json.dumps(extracted, ensure_ascii=False, indent=2), encoding='utf-8')
    data['local_references'] = [{'path': str(ppt.relative_to(HERE)), 'sha256': digest(ppt),
                                  'text_extraction': 'evidence/llauca_text.json'}]
    (HERE / 'evidence' / 'manifest.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f"Verified {len(data['files'])} files at {data['server_commit']}; extracted {len(slides)} PPT slides")

if __name__ == '__main__':
    collect()
