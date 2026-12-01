"""Add signed quadratic paired-Gram cuts at actual rejected complete material fields."""
import argparse
from importlib import import_module
from pathlib import Path
import sys

import numpy as np


def tangent(C,g,c,trial,at,w,sign,cap):
    start=(0,*at[1:])
    pos,neg=(at,start) if sign==1 else (start,at)
    def data(k):
        original=C.actual_six(g,c,k)
        tested=C.actual_six(g,trial,k)
        _,v,u=C.reference_metric(original,g,k)
        _,a,b=C.reference_metric(tested,g,k)
        delta=w[0]*(a-v)+w[1]*(b-u)
        return original,tested,float(delta@delta)
    p0,p1,dp=data(pos)
    n0,n1,dn=data(neg)
    cp,bp=C.metric_covectors(p0,g,pos,w,1)
    cn,bn=C.metric_covectors(n0,g,neg,w,1)
    base=bp-bn
    if base>cap+1e-12:
        raise ValueError('the actual parent exceeds the proposed sampled cap')
    # At the full tangent of the negative square the cut is exact at the
    # witness. Anchor the negative square at zero when otherwise the cut
    # itself would exclude the already feasible origin.
    anchor=int(base-dp+dn<=cap)
    gp,_=C.metric_covectors(p1,g,pos,w,1)
    gn,_=C.metric_covectors(n1 if anchor else n0,g,neg,w,1)
    row=C.coefficient_row(g,pos,gp)-C.coefficient_row(g,neg,gn)
    intercept=base-dp+anchor*dn
    _,bp1=C.metric_covectors(p1,g,pos,w,1)
    _,bn1=C.metric_covectors(n1,g,neg,w,1)
    truth=bp1-bn1
    measured=intercept+float((row@(trial-c).ravel())[0])
    predicted=truth+(1-anchor)**2*dn
    if abs(measured-predicted)>2e-11 or intercept>cap+1e-12:
        raise ArithmeticError(('paired quadratic cut',measured,predicted,intercept,cap))
    return row,(cap-intercept),dict(anchor=anchor,positive_square=dp,negative_square=dn,
                                   parent=base,witness=truth,cut_at_witness=measured,
                                   equality_error=abs(measured-predicted))


def run(C,a):
    stage=import_module('3f95_r262_near_physical_stage')
    mean=import_module('3f95_r262_positive_branch_mean')
    append=import_module('3f95_r262_entering_phase_rays').append_packet
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for name in ('parent','shoulder','warm'):p.add_argument('--'+name,required=True,type=Path)
    for name in ('spans','modes','time-degree','exchange-radial','exchange-angles','exchange-phases',
                 'radial','angles','phases'):p.add_argument('--'+name,required=True,type=int)
    q,_=p.parse_known_args()
    h=stage.header(a.packet)
    s=C.R.Space(q.shoulder,q.parent,q.spans,q.modes,q.time_degree)
    c=C.R.load_field(q.warm,s,True)
    if h['field']!=C.R.sha(c) or h['identity']!=s.identity():raise ValueError('physical packet identity')
    with np.load(a.direction,allow_pickle=False) as z:
        d=z['direction']
        if (str(z['base'])!=h['field'] or str(z['grid_sha'])!=h['grid'] or
                C.R.sha(d)!=str(z['direction_sha']) or d.shape!=c.shape):
            raise ValueError('direction has another parent or material domain')
    if a.compensated:
        trial,compensation=import_module('3f95_r262_exact_initial_trial').candidate(c,d,a.fraction)
    else:
        trial=c+a.fraction*d
        compensation=None
    if C.R.sha(trial)!=a.expected_trial:raise ValueError('different rejected literal tensor')
    specs=[(q.radial,q.angles,q.phases,.5),(q.radial+5,q.angles+13,q.phases+2,.231),
           (q.radial+11,q.angles+25,q.phases+4,.137),(q.exchange_radial,q.exchange_angles,q.exchange_phases,.137)]
    grids=[C.R.B.Grid(s,v,u,t,o,'paired-quadratic-'+str(i)) for i,(v,u,t,o) in enumerate(specs)]
    if mean.grid_signature(grids)!=h['grid']:raise ValueError('different material points')
    rows=[];bounds=[];sites=[];nanchor=[0,0];max_error=0.;old_peak=0.;new_peak=0.
    for i,g in enumerate(grids):
        # Preserve the original chart/time material site selection; each row
        # remains a signed Rayleigh constraint in the true whitening units.
        scores,_=C.scores(g,trial)
        new_peak=max(new_peak,float(scores.max()))
        for at in C.sites(g,scores,h['ceiling'],per_chart=a.per_chart):
            if at[0]==0:continue
            ref=(0,*at[1:])
            matrix=C.reference_metric(C.actual_six(g,trial,at),g,at)[0]-C.reference_metric(C.actual_six(g,trial,ref),g,ref)[0]
            eig,ws=np.linalg.eigh(matrix)
            for k,val in enumerate(eig):
                if abs(val)<=h['ceiling']:continue
                sign=1 if val>0 else -1
                grad,slack,obs=tangent(C,g,c,trial,at,ws[:,k],sign,h['ceiling'])
                if obs['cut_at_witness']<=h['ceiling']-1e-12 or abs(obs['witness']-abs(val))>2e-11:
                    raise ArithmeticError('the selected signed cut misses its rejected true witness')
                rows.append(grad/h['ceiling']);bounds.append(slack/h['ceiling'])
                sites.append((i,*at,sign,float(ws[0,k]),float(ws[1,k]),obs['anchor']))
                nanchor[obs['anchor']]+=1
                old_peak=max(old_peak,obs['parent'])
                max_error=max(max_error,obs['equality_error'])
    if not rows:raise ValueError('no actual paired Gram violation in witness')
    import hashlib,json
    provenance=dict(kind='paired Gram signed quadratic separation',source=stage.digest(Path(__file__)),
             original_packet=stage.digest(a.packet/'manifest.json'),direction=stage.digest(a.direction),
             actual_parent=h['field'],actual_witness=C.R.sha(trial),fraction=a.fraction,
             witness_compensation=compensation,original_rows=h['matrix'][0],added_rows=len(rows),full_anchor=nanchor[1],
             zero_anchor=nanchor[0],max_cut_error=max_error,real_worst_witness=new_peak,
             selected_base_max=old_peak,site_sha=hashlib.sha256(json.dumps(sites,separators=(',',':')).encode()).hexdigest())
    identity=append(stage,a.packet,a.output,h,rows,bounds,provenance)
    C.R.emit('physical-quadratic-paired-Gram-cut-packet',packet=identity,**provenance)


def main():
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for name in ('packet','output','direction'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--expected-trial',required=True)
    p.add_argument('--fraction',type=float,required=True)
    p.add_argument('--compensated',action='store_true')
    p.add_argument('--per-chart',type=int,default=2)
    a,rest=p.parse_known_args()
    if not 0<a.fraction<=1 or a.per_chart<1:raise ValueError('positive witness fraction and selection width required')
    entry=import_module('3f95_r262_corotating_registered')
    original_load=entry.load
    def load(name):
        mod=original_load(name)
        if name=='3f95_r262_near_metric_discovery':
            original=mod.install
            def install(C,restore,*args,**kwargs):
                direction=original(C,restore,*args,**kwargs)
                restore.main=lambda active:run(active,a)
                return direction
            mod.install=install
        return mod
    entry.load=load
    sys.argv[1:]=rest
    entry.main()


if __name__=='__main__':main()
