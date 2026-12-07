"""Weight the full physical polar residual by the Poisson price at its own latitude."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table
from r508_material_taylor import Taylor
from verified_material_wave_panels import ScalarAngular
from verified_finite_cap_trial import safe_sqrt
from material_positive_poisson import lo,hi
from strong_polar_conormal import Height,cell,trace_fees
from projected_polar_coefficients import coefficient_fees


def run(data,clock,trial,incident,domain,side,orders):
    # From the completed Poisson steps of 47783365911. The later volume failure
    # in those jobs was superseded by the all-panel proof 47790115771.
    mass,log,amplitude,growth,raw,maximum=[
        (1.550122,.00030815,2.49,1.276,.098902,6.707250),
        (.485473,.322645,4.30,3.043,.066405,10.523659)][side]
    sg=2*side-1; env=[]
    def coefficients(*v):
        extra,absolute,tab=coefficient_fees(*v,localized=True)
        amin,amax=tab[-2:]
        if lo(amin)<=0:raise ValueError('nonpositive material mass')
        env.append((lo(amin),hi(amax)))
        return extra,absolute,tab
    def poisson(t,amin):
        time=Ball(max(t,0.));f=Ball(min(amplitude,hi(Taylor.const(time*growth).exp().rng())))
        weight=Taylor.const(Ball(log)).exp().rng()/Ball(amin)
        p=f*(Ball(mass)*weight).sqrt()+raw*amplitude*(time*weight+1e-250).sqrt()
        return Ball(min(maximum,hi(p)))
    root_center=[4.671418214845624,6.230920331077978][side]
    fee=[2.501e-11,4.501e-10][side];root=Ball(root_center,fee)
    N=4096;cs=root_table(N);Z=Scalar(data/'meta.json',data/'jets.bin');AF=ScalarAngular(Z,N,cs)
    T=Height(trial,cs,orders);T.orders=orders
    rows=sorted(map(json.loads,clock.read_text().splitlines()),key=lambda z:z['l'])
    if any(a['r']!=b['l'] for a,b in zip(rows,rows[1:])):raise ValueError('metric gap')
    left=np.array([z['l'] for z in rows]);bounds=json.loads(domain.read_text())
    starts=root_center+sg*T.grid
    knots=np.r_[np.nextafter(starts-(fee+5e-15),-np.inf),np.nextafter(starts+(fee+5e-15),np.inf)]
    a,b=min(knots),max(knots)
    if left[0]>a or rows[-1]['r']<b:raise ValueError('metric does not cover trial')
    nodes=np.unique(np.r_[knots,Z.times[(Z.times>a)&(Z.times<b)],left[(left>a)&(left<b)]])
    volumes=[Ball(0.) for j in orders];jump=np.zeros(len(T.grid))
    widths=[.001,.002,.004,.008,.016,.032];heads=np.zeros((len(widths),7))
    for n,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
        i=Z.times.searchsorted(l,'right')-1;k=left.searchsorted(l,'right')-1
        if r>Z.times[i+1] or r>rows[k]['r']:raise ValueError('uncut scalar or metric seam')
        tlo=lo((Ball(min(l,r) if sg==1 else max(l,r))-root)*sg)
        thi=hi((Ball(max(l,r) if sg==1 else min(l,r))-root)*sg)
        if thi<0 or tlo>T.grid[-1]:continue
        j0=max(0,T.grid.searchsorted(tlo,'left')-1);j1=min(len(T.grid)-2,T.grid.searchsorted(thi,'right')-1)
        inc=np.zeros(len(orders))
        for j in range(j0,j1+1):
            env.clear()
            v,ab=cell(AF,T,i,j,rows[k],l,r,root,sg,bounds,coefficients=coefficients)
            if len(env)!=1:raise ValueError('unpriced material leaf')
            amin,amax=env[0];p=poisson(thi,amin)
            inc=np.maximum(inc,[hi(p*g) for g in v])
            jbeg=T.grid.searchsorted(tlo,'left');jend=T.grid.searchsorted(thi,'right')
            jump[jbeg:jend]=np.maximum(jump[jbeg:jend],hi(p*amax))
            for h,L in enumerate(widths):
                if tlo<=L:
                    heads[h]=np.maximum(heads[h],[hi(x) for x in ab]+[hi(p)])
        for h in range(len(orders)):volumes[h]+=Ball(inc[h])*(Ball(r)-Ball(l))
        if (n+1)%500==0:print('weighted polar leaves',side,n+1,len(nodes)-1,flush=True)
    target=np.load(incident);lo0,hi0=lo(root),hi(root)
    cuts=np.unique(np.r_[lo0,hi0,left[(left>lo0)&(left<hi0)],Z.times[(Z.times>lo0)&(Z.times<hi0)]])
    edge=np.zeros(len(orders));tail=np.zeros((len(orders),3))
    for l,r in zip(cuts[:-1],cuts[1:]):
        k=left.searchsorted(l,'right')-1
        if k<0 or r>rows[k]['r']:raise ValueError('uncovered turning piece')
        e,d=trace_fees(AF,T,Ball.endpoints(l,r),sg,rows[k],target,bounds,bounds=(l,r))
        edge=np.maximum(edge,[hi(z) for z in e]);tail=np.maximum(tail,[[hi(v) for v in g] for g in d])
    jumps=[Ball(0.) for j in orders]
    for j in range(1,len(T.grid)):
        if jump[j]<=0:raise ValueError('unpriced seam')
        val=Ball(T.val[j-1,-1])-Ball(T.val[j-1,-2])
        ht=val*T.deg/(Ball(T.grid[j])-Ball(T.grid[j-1]))
        if j+1<len(T.grid):ht-=(Ball(T.val[j,1])-Ball(T.val[j,0]))*T.deg/(Ball(T.grid[j+1])-Ball(T.grid[j]))
        for h in range(len(orders)):
            g=ht.at((slice(None),h))
            jumps[h]+=jump[j]*safe_sqrt(2.51*((g*g).sum()+g.at(0)*g.at(0))/2)
    out=[]
    for h,j in enumerate(orders):
        u,v,z=[Ball(f) for f in tail[h]];choices=[]
        for L,ab in zip(widths,heads):
            A,B,D,E,F,G,P=map(Ball,ab);length=Ball(L)
            # 1-3x^2+2x^3 : zero endpoint slope, |chi''| integral 3/L,
            # |chi'| integral 1, |chi| integral L/2.
            body=3*A*u/length+2*B*v+D*length*z/2+E*u+F*length*v/2+G*length*u/2
            choices.append((hi(B*v+P*body),L))
        cost,L=min(choices);total=hi(Ball(edge[h])+volumes[h]+jumps[h]+cost)
        out.append(dict(order=j,edge=edge[h],volume=hi(volumes[h]),jumps=hi(jumps[h]),traceRepair=cost,
                        repairWidth=L,complete=total))
    return dict(side=side,field='R556 P3 and alpha1693',rows=out,leaves=len(nodes)-1,angles=N,
        trialSHA=hashlib.sha256(trial.read_bytes()).hexdigest(),incidentSHA=hashlib.sha256(incident.read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ['data','clock','trial','incident','domain','output']:p.add_argument(n,type=Path)
    p.add_argument('--side',type=int,choices=(0,1),required=True)
    p.add_argument('--orders',type=int,nargs='+',default=[10,13]);a=p.parse_args()
    o=run(a.data,a.clock,a.trial,a.incident,a.domain,a.side,a.orders)
    a.output.write_text(json.dumps(o,indent=2)+'\n');print(json.dumps(o),flush=True)
