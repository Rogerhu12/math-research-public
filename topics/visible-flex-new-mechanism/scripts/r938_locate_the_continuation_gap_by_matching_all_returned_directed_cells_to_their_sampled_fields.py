"""Compare existing finite and directed 3072-mode residual budgets.

No PDE, continuum Fourier transform, or repeated original proof. The
counterfactual comparisons swap reported coefficient groups on the same
physical subcells. Only the archived directed result is a certificate.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.linalg import expm


GROUPS={'forcing':('mean_E','sup_E'),'mass_drift':('drift',),'angular_slopes':('TV_mean','grad_sup'),
        'source_growth':('B','D','M','rs_min','rs_max','rs_mean','mean_abs_r_plus_s','smallest_square'),
        'transport_speed':('q_over_mass',),'density_floor':('min_C',)}
LOWER={'min_C','rs_min','smallest_square','D'}


def checked(root,par):
    out=[]
    for m in [dict(name='summary.json',bytes=par['summary_bytes'],sha256=par['summary_sha256']),*par['files']]:
        p=root/m['name']
        if p.stat().st_size!=m['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=m['sha256']:
            raise ValueError('Changed actual file '+p.name)
        out.append(p)
    return out


def mat(row,y,cut):
    V=max(cut,1.2*y[1]+1e-10);d=max(.0001,1.25*y[2])
    M=row['M']+V;B=row['B']
    delta=2*row['M']*V+V*V;av=V*row['mean_abs_r_plus_s']+V*V
    sq=max(0.,math.sqrt(max(0.,row['smallest_square']))-V)**2
    mu=max(0.,2*B*(row['rs_max']+delta)+max(B*M*M,-row['D']-B*sq))
    div=max(0.,B*(row['rs_mean']-row['rs_min']+av+delta))
    coef=row['q_over_mass']*math.expm1(d)/d
    b=math.pi/2*B*M;TV=row['TV_mean'];G=row['grad_sup']
    return np.array([[mu+div+b*TV,0,coef*TV,row['mean_E']],[b*G,mu,coef*G,row['sup_E']],
                     [B*M,0.,0.,row['drift']],[0.,0.,0.,0.]])


def propagate(rows,init,ends):
    y=np.array(init);record=[];mats=[];sol=[];failure=None
    for i,(l,r,row) in enumerate(rows):
        lim=.998*row['min_C']
        dt=r-l
        if lim<=0 or y[1]>=lim:failure=dict(index=i,time=l,reason='input margin');break
        cut=min(lim,1.21*y[1]+1e-8)
        for _ in range(30):
            W=mat(row,y,cut);P=expm(dt*W);z=P@np.r_[y,1.]
            if not np.isfinite(z).all():raise ArithmeticError('Nonfinite coefficient ablation')
            if z[1]<cut and z[2]<max(.00015,1.5*y[2]):break
            if cut==lim and z[1]>=lim:break
            if z[1]<cut:break
            cut=min(lim,max(1.5*cut,1.1*z[1]))
        if z[1]>=lim:
            failure=dict(index=i,time=l,projected=z[:3].tolist(),minimum_reference_C=row['min_C']);break
        sol.append(np.r_[y,1.]);mats.append(P);y=z[:3]
        if r in ends:record.append(dict(original_index=ends[r],time=r,U_V_logmass=y.tolist()))
    return dict(held=record,first_insufficient=failure,ending=y.tolist()),mats,sol


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','parents','out'):ap.add_argument('--'+name,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_PDE=0,old_continuous_field_FFTs=0,old_directed_cells_recomputed=0,
                    diagnostic_hybrids_are_continuous_enclosures=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-start;q=out/'summary.tmp'
        q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    save()
    try:
        ss,samp=checked(a.parents/'0',cfg['parents'][0]);ds,dr=checked(a.parents/'1',cfg['parents'][1])
        sr=json.loads(ss.read_bytes());dd=json.loads(ds.read_bytes());last=dd['original_native_prefix']
        if dd['completed_cells']!=891 or dd['directed_coefficients']!=cfg['parents'][1]['files'][0] or sr['readings'][0]['comparison_archive']!=cfg['parents'][0]['files'][0]:
            raise ValueError('Wrong input pair')
        exact=[json.loads(x) for x in dr.read_text().splitlines()]
        with np.load(samp,allow_pickle=False) as f:
            cols=list(f['columns']);raw=f['rows']
        ts=raw[:,cols.index('t')];ends={r['physical_t']:r['original_index'] for r in last}
        if len(ts)!=7105 or len(exact)!=891 or np.any(np.diff(ts)<0):raise ValueError('Missing actual comparison nodes')
        initial=sr['directed_registered_initial']
        init=[float(Q(int(initial[k]['numerator']))*Q(10)**int(initial[k]['power_of_ten'])) for k in ('initial_U','initial_V')]+[0.]
        keys=sum((list(z) for z in GROUPS.values()),[]);rows=[];comparisons=[]
        for i,rec in enumerate(exact):
            if rec['number']!=i or 'error' in rec:raise ValueError('Missing directed row')
            left=float(Q(rec['left']));right=float(Q(rec['right']))
            if i and left!=rows[-1][1]:raise ValueError('Incomplete original partition')
            low=max(0,int(np.searchsorted(ts,left,'right'))-1);hi=min(len(ts),int(np.searchsorted(ts,right,'left'))+1)
            if not ts[low]<=left<=right<=ts[hi-1]:raise ValueError('Uncovered material sample')
            sd={}
            for key in keys:
                name='minimum_C' if key=='min_C' else key
                v=raw[low:hi,cols.index(name)]
                sd[key]=float(v.min() if key in LOWER else v.max())
            rd={k:rec['row'][k] for k in keys}
            row=dict(number=i,native_knot=rec['knot'],time=[left,right],sample_index=[low,hi-1],sampled=sd,directed=rd)
            comparisons.append(row);rows.append((left,right,sd,rd))
        cases={'only_sampled':set(),'all_directed':set(GROUPS)}
        for g in GROUPS:
            cases['directed_'+g]={g};cases['replace_directed_'+g]=set(GROUPS)-{g}
        doc['ablations']={}
        for name,mix in cases.items():
            choose=set(k for g in mix for k in GROUPS[g]);merged=[(l,r,{k:(d[k] if k in choose else s[k]) for k in keys}) for l,r,s,d in rows]
            outcome,matrices,states=propagate(merged,init,ends)
            doc['ablations'][name]=outcome
            if name=='only_sampled':
                # Frozen sampled transition products give a first-order ranking
                # of the extra constant forcing paid by each directed cell.
                # The boxes remain valid regardless of this diagnostic priority.
                phi=np.array([0.,1.,0.,0.]);impacts=[]
                for i in reversed(range(len(matrices))):
                    l,r,s,d=rows[i];h=r-l
                    impact=h*sum(max(0.,d[k]-s[k])*abs(phi[j]) for j,k in enumerate(('mean_E','sup_E','drift')))
                    impacts.append((float(impact),i))
                    phi=phi@matrices[i]
                impacts.sort(reverse=True);doc['largest_returned_forcing_priorities']=[dict(impact=z,**comparisons[i]) for z,i in impacts[:24]]
            save()
        fp=out/'matched-old-directed-and-sampled-rows.jsonl'
        with fp.open('w') as f:
            for x in comparisons:f.write(json.dumps(x,allow_nan=False)+'\n')
        doc['complete_matched_rows']=dict(name=fp.name,bytes=fp.stat().st_size,sha256=hashlib.sha256(fp.read_bytes()).hexdigest())
        doc['status']='matched both actual archives and separated the sampled and directed comparison coefficients';save()
        for g,v in doc['ablations'].items():
            print('MASS_CAUSE_GROUP',g,v['first_insufficient'],next((r for r in v['held'] if r['original_index']==68),None),v['ending'],flush=True)
        for q in doc['largest_returned_forcing_priorities'][:10]:
            print('MASS_COEFFICIENT_PRIORITY',q,flush=True)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
