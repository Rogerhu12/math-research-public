"""Original K17 in both senses versus the 25-point relaxed L2 curves, without resolving."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

coarse = dict(zip(['D060','H010','H020','H040','H060','H080'], [
    '0825c3031d8ac119e2cf015fa48f34137b4beddb0ec21a475fe18603a0eeb717',
    'd60af3ee685663fb8da30a357a509d9323e193752168622d0eec636e4bbdcef3',
    'fc5bb532326806ad77a3ba120a8177be6b100a3515e1499e4c34e1f8508f53b8',
    'dcacf3bd4a98be0379f16dbac17f40373d76129f13028193d237fb4976242dde',
    '31be64d4d173703f9c5bcbffed94aa55822262e50dff6f69966143ac0e65e76b',
    'e50a32b5032b043090ade9578e7b87f187054f7df43cb2ae05e35fcb5190287f']))
source = 'parameters/six_free_amplitude_sweeps_measured_extrema_and_subgrids_4f20805d.json'
tags = ['from-full','from-revolution','L2']
angles = [0,30,45,60,90]
columns = ['total_J','membrane_J','bending_J','mid_abs','surface_abs']
fallback = ['U_J','Um_J','Ub_J','quadrature_mid_abs','maximum_surface_abs']


def rows(path, digest, data):
    h = sha256()
    with open(path,'rb') as f:
        for line in f:
            h.update(line)
    if h.hexdigest()!=digest:
        raise ValueError(path)
    with open(path, newline='') as f:
        for row in csv.DictReader(f):
            t = row.get('branch','L2')
            k = int(float(row.get('degree',row.get('angle_deg'))))
            i = int(row.get('index',row.get('i',row.get('i_from_full'))))
            if t=='from-revolution':
                i = 24-i
            assert (k,t,i) not in data and 0<=i<=24 and abs(float(row['C_over_C0'])-1+i/24)<1e-8
            assert row.get('stationary','True')=='True'
            if "surface_max_abs" in row:
                row["surface_abs"] = row["surface_max_abs"]
            a = [float(row.get(n,row.get(m))) for n,m in zip(columns,fallback)]
            assert min(a)>=0 and abs(a[0]-a[1]-a[2])<1e-12
            data[k,t,i] = a


def run():
    plot, tab = {}, []
    for body,h,(fine,n,digest) in json.loads(Path(source).read_bytes())['paths']:
        key = body[0]+'%03d'%round(h*100)
        parent = 'results/runs/46931697963/extension-1-free-all-'+body+'-h'+key[1:]+'-K17/output/'
        path = parent+f'4f20805d-amplitude-{body}-h{h:.1f}-s48u128k17m5-a0_30_45_60_90-n24.csv'
        obs = {}
        rows(path,coarse[key],obs)
        assert Path(fine).stat().st_size==n
        rows(fine,digest,obs)
        assert len(obs)==375
        seq = plot[key] = {}
        for k in angles:
            a,b,c = seq[k] = [[obs[k,t,i] for i in range(25)] for t in tags]
            lows = []
            for path in (a,b,c):
                u = [item[0] for item in path]
                m = u.index(min(u))
                assert (k==0 and m==0 or k==30 and 0<m<24 or k>30 and m==24)
                assert all((l>r if i<m else l<r) for i,(l,r) in enumerate(zip(u,u[1:])))
                lows.append(m)
            for j,label in enumerate(columns):
                x,y,z = [[r[j] for r in pts] for pts in (a,b,c)]
                idx = [i for i in range(25) if z[i]>0]
                assert len(idx)==25-int(k==0)
                diff = [abs(x[i]-z[i])/z[i] for i in idx]
                values = [key,k,label,len(idx),sum(d<=.02 for d in diff),max(diff),
                          idx[diff.index(max(diff))],max(x),max(y),max(z),
                          abs(max(x)-max(z))/max(z),max(abs(u-v) for u,v in zip(x,y))]
                tab.append(values + (lows if not j else [""]*3))
    with open('results/amplitude_comparison_4f20805d.csv','w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('case deg quantity n_nonzero_L2 n_within_2pct max_relative_delta i_max K17_down_peak K17_up_peak L2_peak peak_rel_delta K17_largest_abs_leg_difference total_min_i_K17_down total_min_i_K17_up total_min_i_L2'.split())
        w.writerows(tab)
    if '--plot' in sys.argv:
        subprocess.run(['node',str(Path(__file__).with_suffix('.cjs'))],input=json.dumps(plot).encode(),check=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Validation requires assertions')
    run()
