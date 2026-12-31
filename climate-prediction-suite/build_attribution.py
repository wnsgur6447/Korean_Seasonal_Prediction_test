from pathlib import Path
import csv,json,os
os.chdir(Path(__file__).parent)
data={}
for f in Path('climate_index_attribution/dashboard').glob('*.csv'):
    with f.open(encoding='utf-8-sig') as inp:
        data[f.stem]=list(csv.DictReader(inp))
keys=lambda r:tuple(r[k] for k in ('exp','target','scale','bin'))
assert {keys(r) for r in data['summary'] if r['scale']!='daily'}=={keys(r) for r in data['factors']}
print({k:len(v) for k,v in data.items()})
Path('attribution.html').write_text(Path('analysis.template').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf8')
