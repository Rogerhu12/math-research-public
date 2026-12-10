"""Same-angle tests of thickness ordering and energy saved by relaxing B at C=S=0."""
from pathlib import Path
from hashlib import sha256
import contextlib, csv, io, json, runpy


def checked(path, digest):
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest()!=digest:
        raise ValueError(path)
    return raw


if not __debug__:
    raise RuntimeError("Use normal Python")
base = Path('scripts/phase_steps_same_space_4f20805d.py')
checked(base, '955850a08a8d30c2a4ed8fb97c4621609c25105490a0ad8bd05ee728e7533d1f')
with contextlib.redirect_stdout(io.StringIO()):
    sources = runpy.run_path(str(base))
assert sources['digest']=='01b4ba5819adbbea4f9c0cefbcec94594d0e1ad6d52672cb464e4d37bb6d55e3'
params = json.loads(checked('parameters/free_section_stiffness_and_local_barrier_rates_4f20805d.json',
    'cd370de6ade363cd35d6b67fe69039e657b19d287cf8db5510e4abad1f553a34'))
ab = json.loads(checked('results/reverse_AB_reference_4f20805d.json',
    '4706bcfc7f6313ee8f51af51c36cffb0c1d9a18ef4ddd57a229f36e821931c0e'))
keys = sources['order']
h = [.1,.2,.4,.6,.8,.6]


def history(path):
    return list(csv.DictReader(io.StringIO(checked(path,sources['signatures'][path.as_posix()]).decode())))


grids = ['47280244657/*'+case+'*/output/source.json' for case in keys[:3]]+[
    '47458606490/*step5-*/output/source.json','47339909482/*H080*/output/source.json',
    '47565662588/*/output/D060/originals/source.json','47498768423/*H060*/output/source.json']
models = []
for pat in grids:
    loc, = sources['runs'].glob(pat)
    models.append(json.loads(loc.read_bytes()))
for m in models:
    for field in ('fixed_dictionary_chart','physical_rules','explicit_native_frame'):
        assert m[field]==models[0][field]
assert models[0]['fixed_dictionary_chart']['physical_basis_independent_of_thickness']


def secants(tab, n, with_D=False):
    slopes = {}
    endpoint_error, endpoint_failures = 0., []
    margin = []
    scale = .8268001397202
    for k,l in ([(3,5),(5,4)] if with_D else [(j,j+1) for j in range(4)]):
        dx,dy = [scale if j==5 else 1. for j in (k,l)]
        x,y = h[k]/dx,h[l]/dy
        assert x<y
        for i,(u,v) in enumerate(zip(tab[k],tab[l],strict=True)):
            assert u['leg']==v['leg'] and float(u['degree'])==float(v['degree'])
            m = float(u['membrane_J'])/(h[k]*dx**2)
            p = float(v['membrane_J'])/(h[l]*dy**2)
            z = (float(u['total_J'])/h[k]**3-float(v['total_J'])/h[l]**3)/(1/x**2-1/y**2)
            if i in (0,n,2*n):
                if not m<=z<=p:
                    endpoint_failures.append([k,i])
                endpoint_error = max(endpoint_error,float(u['total_J']),float(v['total_J']))
                continue
            assert m<z<p and float(u['bending_J'])/h[k]**3>float(v['bending_J'])/h[l]**3
            margin.append((z-m)/(p-m))
            slopes[k,i]=z
    assert len(slopes)==(2 if with_D else 4)*(2*n-2)
    return slopes,dict(interior_pairs=len(slopes),normalized_position_min_max=[min(margin),max(margin)],
                         endpoint_failures=endpoint_failures,maximum_endpoint_energy_J=endpoint_error)


history5, history25, gap = [], [], {}
err = {s: [] for s in ("joint","shape_only","B_only")}
for j,(key,pat,row,ref) in enumerate(zip(keys,sources['coarse'],sources['source']['cases'],params['fixed45'],strict=True)):
    f, = sources['runs'].glob(pat)
    history5.append(history(f))
    history25.append(history(Path(row['original_csv']['path'])))
    blob = json.loads(checked(*ref))
    assert blob.get('old_path_contract',blob.get('original_historical_contract'))==models[j]['contract']
    assert blob['degree']==45 and blob['h_mm']==h[j] and blob['both_source_sections_positive']
    c = h[j]/.6
    ell = 1 if j<5 else .8268001397202
    fixed = gap[key] = {}
    for tag,refkey in [('G3','G2'),('G5','G4'),('G3','G4'),('G5','G2')]:
        q = blob['source'][tag]['fixed']
        um,ub = q['membrane_J'], q['bending_J']
        assert abs(q['C_mm'])<1e-8 and abs(q['S_mm'])<1e-8
        a = ab[refkey]
        bm,bb,iso = c*ell**2*a[0], c**3*a[1], c**3*a[-1]
        amount = (bm-um)+(bb-ub)
        allowance = ab['metric_allowance']*(bm+bb)
        assert amount>allowance and um>bm
        fixed[tag+'_'+refkey]=[um,ub,bm+bb,allowance,bb-ub,um-bm,amount,amount/iso,2*(um-bm)/iso]
    for k,label in zip(err,('G3_G2','G3_G4','G5_G2')):
        err[k].append([100*abs(a-b)/abs(b) for a,b in zip(fixed[label],fixed['G5_G4'])])
    del fixed['G3_G4'],fixed['G5_G2']
s5,t5 = secants(history5,36)
s25,t25 = secants(history25,72)
d5,u5 = secants(history5,36,True)
d25,u25 = secants(history25,72,True)
dm = [100*abs(v/d25[k,2*i]-1) for (k,i),v in d5.items()]
match = [100*abs(v/s25[k,2*i]-1) for (k,i),v in s5.items()]
print(json.dumps(dict(similar_D5=u5,similar_D25=u25,similar_max_pct=max(dm),secant_5deg=t5,secant_2p5deg=t25,secant_max_step_change_pct=max(match),
    secant_step_failures=sum(x>2 for x in match),
    zero_columns=['membrane_J','bending_J','B_at_A_J','swap_bound_J','bending_saved_J',
                  'membrane_cost_J','net_saved_J','net_over_iso','log_h_slope_of_ratio'],
    zero=gap, max_adjacent_pct={k:list(map(max,zip(*v))) for k,v in err.items()}),separators=(',',':'),allow_nan=False))
