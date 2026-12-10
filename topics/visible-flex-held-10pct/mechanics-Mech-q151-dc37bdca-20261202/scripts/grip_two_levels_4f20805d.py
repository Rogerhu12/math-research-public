"""Read both wrist-supported grip cycles. Use from the engineering root."""
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import grip_604_comparison_4f20805d as grip

B = Path(__file__).resolve().parents[1]
BASE = 'grip_two_levels_4f20805d'
STEM = B/'results'/BASE
INDEX = 'results/source_receipts/contact_first_level_original_cycles_4f20805d.csv'
columns = ['torque_Nm', 'positive_open_N', 'amplitude_ratio', 'membrane_J', 'bending_J',
           'surface_abs', 'shell_J', 'potential_J', 'upper_Nm', 'lower_Nm', 'negative_open_N']


def blob(oid, sha, n):
    cmd = ['git', '--no-lazy-fetch', 'cat-file', 'blob', oid]
    result = subprocess.run(cmd, cwd=B, capture_output=True)
    if result.returncode:
        subprocess.run(['git','fetch','--no-tags','--no-write-fetch-head','origin',oid],cwd=B,check=True)
        result = subprocess.run(['git','cat-file','blob',oid],cwd=B,capture_output=True,check=True)
    b = result.stdout
    if len(b)!=int(n) or hashlib.sha256(b).hexdigest()!=sha:
        raise ValueError(oid)
    return json.loads(b)['states']


def field(t, flavor):
    a,b = float(t['membrane_J']), float(t['bending_J'])
    if flavor=='native':
        u,v = [x['outward_center_force_N'] for x in t['fingers']]
    elif flavor=='short':
        u,v = t['plus_force_N'], t['minus_force_N']
    else:
        u,v = t['plus_outward_center_force_N'],t['minus_outward_center_force_N']
    amp = t['amplitude_ratio' if flavor=='short' else 'projected_amplitude_ratio']
    z = list(map(float,[t['drive_torque_Nm'],u,amp,a,b,t['surface_abs'],a+b,t['total_potential_J'],
                        t['upper_drive_torque_Nm'],t['lower_drive_torque_Nm'],v]))
    assert len(z)==len(columns) and all(map(math.isfinite,z)) and abs(z[8]+z[9]-z[0])<1e-9
    return z


def series(rows,n,flavor):
    assert len(rows)==n+1
    for i,t in enumerate(rows):
        assert abs(float(t['theta_deg'])-720*min(i,n-i)/n)<1e-8
        assert str(t['stationary']).lower()=='true'
    return [field(t,flavor) for t in rows]


def pair(r):
    _, height, gap, end, level = r['case'].split('-')
    key = str(int(height[1:])//10)+gap[0].upper()+end[0].upper()
    assert level=='L1'
    low = series(blob(r['git_blob'],r['original_sha256'],r['original_bytes']),72,'native')
    if key in grip.OLD:
        path, = B.glob('results/runs/'+grip.OLD[key]+'/contact_held_complete_curve_small.csv')
        rows = [v for v in grip.read(path) if v['group']=='loaded']
        mode = 'short'
    elif gap=='fixed':
        path = B/('results/contact_fixed_free_sync_completed_4f20805d_'+end+'_loaded.csv')
        rows = grip.read(path)
        mode = 'long'
    else:
        path, = B.glob('results/runs/46926975423/*060-compliant-'+end+'-L2/output/cycle.json')
        doc = json.loads(path.read_bytes())
        if 'states' in doc:
            rows = doc['states']
        else:
            src = doc['original']
            rows = blob(src['git_blob'],src['sha256'],src['bytes'])
        mode = 'native'
    high = series(rows,144,mode)
    ref, _ = grip.loadold(B,key)
    assert max(abs(row[j]-ref[i][k]) for i,row in enumerate(high)
               for k,j in enumerate([1,10,8,9,0])) < 1.e-9
    return key,low,high,str(path.relative_to(B))


def main():
    data = {}
    sources = {}
    out = []
    for r in grip.read(B/INDEX):
        key,low,high,path = pair(r)
        data[key] = [low,high]
        sources[key] = path
        for j,label in enumerate(columns):
            a,b = ([p[j] for p in seq] for seq in (low,high))
            def target(x):
                return min(x) if j==2 else max(map(abs,x))
            u,v = target(a),target(b)
            change = None if v==0 else abs(u-v)/abs(v)
            same = max(abs(x-y) for x,y in zip(a,b[::2],strict=True))
            out.append([key,label,u,v,change,same])
    assert len(data)==16
    with STEM.with_suffix('.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['case','metric','L1_abs_peak_or_min_amp','L2_abs_peak_or_min_amp',
                    'relative_to_abs_L2','max_abs_change_73_matches'])
        w.writerows(out)
    STEM.with_suffix('.json').write_text(json.dumps(dict(L1=INDEX,L2=sources),indent=2)+'\n')
    if '--plot' in sys.argv:
        subprocess.run(['node',str(B/'scripts'/(BASE+'.cjs'))],cwd=B,input=json.dumps(data).encode(),check=True)


if __name__=='__main__':
    main()
