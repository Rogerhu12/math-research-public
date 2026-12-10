"""Swap the reference metric on A/B and compare recorded phase-only peaks."""
from pathlib import Path
from hashlib import sha256
import csv, json

if not __debug__:
    raise RuntimeError('Run with checks')
root = Path('results/runs')
sig = {}
def read(p,lock=None):
    raw = p.read_bytes()
    sig[str(p)] = sha256(raw).hexdigest()
    assert lock is None or sig[str(p)] == lock
    return raw

def original(job,tag):
    folder = root/'46709564962'/job
    r = json.loads(read(folder/'run.json'))
    assert r['source_sha'] == '330d45e32dd5148665a903919da37d2f45266dbc'
    def fields(ref):
        p = folder/('direct_'+ref+'_'+tag+'.json')
        return {v['alpha_deg']:v for v in json.loads(read(p,r['hashes'][p.name]))}
    b = fields('revolution')[0]
    a = fields('q151')
    return [b['Um_Nmm']/1000,b['Ub_Nmm']/1000]+[a[t]['Ub_Nmm']/1000 for t in (30,45,60,90)]

def pct(x,y):
    return abs(x-y)*100/abs(y)

nu,delta = .38,5.590867e-7
d = delta/(1-delta)
c = delta+(1+delta)*(2*d+d*d)*(1+nu)/(1-nu)
g2,g4 = original('phase-coarse','n256_g2'),original('phase-fine','n512_g4')
m,b,*q = g4
index, = root.glob('48357331095/*/output/six_complete_C_alpha_sources.json')
cases = {}
for case in json.loads(read(index))['cases']:
    r = case['h_mm']/.6
    L = 1 if case['body']=='H150' else .8268001397202
    src = case['original_csv']
    data = list(csv.DictReader(read(Path(src['path']),src['sha256']).decode().splitlines()))
    assert len(data)==145 and all(t['source_stationarity_both']=='True' for t in data)
    peak = max(float(row['total_J']) for row in data)
    total = r*L**2*m+r**3*b
    den = r**3*q[-1]
    cases[case['key']] = [total,total*c,peak,peak/den,(1+c)*total/den,
                          (1+c)*total/(r**3*min(q))]
assert len(cases)==6
digest = sha256(json.dumps(sig,sort_keys=True,separators=(',',':')).encode()).hexdigest()
assert digest == 'bc40c5d6af5dcd2ffd4c48462dcf41be93b5fe199d7083ce075c0728da829863'
print(json.dumps(dict(path_sha256_map=digest,metric_allowance=c,
    H060_J=['B_to_A_membrane','B_to_A_bending','F30_b','F45_b','F60_b','F90_b'],
    G2=g2,G4=g4,adjacent_pct=[pct(x,y) for x,y in zip(g2,g4)],
    total_adjacent_pct=pct(sum(g2[:2]),b+m),
    H060_swap_range_before_quadrature_J=[(m+b)*(1-c),(m+b)*(1+c)],
    case_columns=['B_to_A_J','swap_allowance_J','phase_peak_J','phase_peak_over_F90_b',
                  'swap_upper_over_F90_b','max_swap_upper_over_F_b'],
    cases=cases),separators=(',',':'),allow_nan=False))
