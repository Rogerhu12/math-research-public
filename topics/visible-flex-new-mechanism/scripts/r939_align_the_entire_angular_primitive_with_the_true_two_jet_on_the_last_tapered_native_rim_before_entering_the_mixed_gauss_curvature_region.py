"""Align the angular antiderivative at the true incoming jet, then continue the shared metric only through negative stations."""
import argparse
import json
from pathlib import Path
import time
import numpy as np

import r939_propagate_the_tapered_second_form_across_the_actual_material_interface_into_the_first_negative_gauss_curvature_part_of_the_shared_free_spindle as base

arc=base.arc;spec=arc.spec;g=spec.gc;TAU=base.TAU


def shift_jet(x,d):
    return np.stack((d[0]+x*d[1]+.5*x*x*d[2],d[1]+x*d[2],d[2]))


def supplied(hard,t,W,F):
    s=base.begin(hard,t,W,F);exact=s['controls'][0]
    numerical=spec.integ.row(W,s['R'],s['q'],s['Y'],s['base'],F)[1]
    s['bias']=exact-numerical
    return s


def reuse(a,c,src,hard,bank,n,t):
    # Controls and Cartesian values come from the first integration. Only
    # the imposed quadratic adjustment is evaluated, with no new ODE solve.
    i,j=bank
    with np.load(a.input/'free_strip'/i) as p:grid,u,C=p['x'],p['u'],p['C']
    with np.load(a.input/'free_strip'/j) as p:z,v,Y=p['x'],p['u'],p['W']
    F=spec.integ.Harmonic(u);s=supplied(hard,t,g.geometric(src.read([0.],u)[:,0]),F)
    D=np.stack([shift_jet(x,s['bias']) for x in grid]);D[0]=0.
    P=arc.poly(grid,D.swapaxes(0,1))
    V=arc.project(np.stack([P(z,k) for k in range(3)]),u,v);now=Y+V
    return now,z,v,dict(bias_max=np.max(abs(s['bias']),axis=(1,2)).tolist(),
        field=spec.save_npz(a.out/f'centered-cauchy-{n}-{t}.npz',x=z,u=v,W=now),
        controls=spec.save_npz(a.out/f'centered-cauchy-controls-{n}-{t}.npz',x=grid,u=u,C=C+D))


def stage(a,c,src,hard,n,stop):
    u=TAU*(np.arange(n)+.2417)/n;F=spec.integ.Harmonic(u)
    W=g.geometric(src.read([0.],u)[:,0]);L=W;x=0.;grid=[0.]
    ss=[supplied(hard,t,W,F) for t in c['rephase']['times']]
    steps=[]
    while x<stop-1.e-14:
        speed=0.
        for p in ss:
            div=L['II'][2]+p['q'][0];m=L['II'][1]+p['q'][1]
            speed=max(speed,float(np.max((np.sqrt(np.maximum(0.,-L['det']))+abs(m))/np.maximum(abs(div),1.e-10))))
        endpoint=min([k for k in [.00035,.0006,.001,.0013,.0017,.002,.00225,stop,1.] if k>x+1.e-14])
        dt=min(stop-x,endpoint-x,.00015*1280/n,.32*TAU/(n*max(1.,speed)))
        if dt<1.e-10:break
        raw=src.read([x+dt/2,x+dt],u);M=g.geometric(raw[:,0]);R=g.geometric(raw[:,1])
        if not (base.valid(M) and base.valid(R)):break
        update=[]
        try:
            for p in ss:
                q,O,Y=g.one(L,M,R,dt,F,p['q'],p['R'],p['Y']);raw,ctl,d=spec.integ.row(R,O,q,Y,p['base'],F)
                update.append((q,O,Y,ctl+shift_jet(x+dt,p['bias'])))
        except ArithmeticError:break
        x+=dt;grid.append(x);steps.append(dt);L=R
        for p,(q,O,Y,C) in zip(ss,update):
            p.update(q=q,R=O,Y=Y);p['controls'].append(C)
    grid=np.array(grid)
    if len(grid)<2:return dict(n=n,x=0.,fields=[])
    v=TAU*(np.arange(n//2+117)+.3701)/(n//2+117)
    z=np.unique(np.r_[0.,x,.0017,grid[:-1]+.421*np.diff(grid),np.linspace(0.,x,39)])
    z=z[z<=x+1.e-14];W=src.read(z,v)
    out=dict(n=n,end=float(x),grid=grid.tolist(),fields=[])
    for p in ss:
        Y=base.reconstruct(W,z,v,F,grid,p,hard);r=g.report(np.stack((W,Y)))
        sel=z<=.0017+1.e-14;first=g.report(np.stack((W[:,sel],Y[:,sel])))
        r.update(t=p['t'],prior_interval=first,bias_max=np.max(abs(p['bias']),axis=(1,2)).tolist(),
                 field=spec.save_npz(a.out/f'actual-free-align-{n}-{p["t"]}.npz',x=z,u=v,W=Y),
                 controls=spec.save_npz(a.out/f'aligned-free-controls-{n}-{p["t"]}.npz',x=grid,u=u,C=np.asarray(p['controls'])))
        out['fields'].append(r)
    return out


def main(a,c):
    start=time.perf_counter();src=base.Native(base.original.Source(a,c));hard=arc.Hard(a,c);cfg=c['rephase']
    out=dict(status='in progress',from_stored=[],new_levels=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for n in cfg['replay']:
        w=None;rows=[]
        for t in cfg['times']:
            Y,z,v,r=reuse(a,c,src,hard,cfg['fields'][str(n)][str(t)],n,t)
            if w is None:w=src.read(z,v)
            r.update(t=t,**g.report(np.stack((w,Y))));rows.append(r)
        out['from_stored'].append(dict(n=n,rows=rows));save()
    u=TAU*(np.arange(773)+.409)/773;lo=.0017;hi=.0025;signs=[]
    for _ in range(8):
        mid=(lo+hi)/2;z=g.geometric(src.read([mid],u)[:,0]);vals=base.signrow(z);signs.append([mid,vals])
        if vals[1]<-.028 and base.valid(z):lo=mid
        else:hi=mid
    out['mixed_transition_margin_search']=signs;save()
    for n in cfg['fresh']:
        out['new_levels'].append(stage(a,c,src,hard,n,lo));save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
