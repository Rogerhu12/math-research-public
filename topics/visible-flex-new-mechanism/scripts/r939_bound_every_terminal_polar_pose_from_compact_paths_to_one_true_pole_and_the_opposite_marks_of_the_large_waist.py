"""Directed restrictions on an arbitrary terminal pole, independent of the terminal cap or its orientation."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.optimize import linprog
from flint import arb,ctx
import r939_enclose_the_unchanged_true_waist_to_complete_polar_disk_distance_gap_of_the_five_frame_schur_world_and_both_compact_mirror_bending_ranges as old
a=old.a


def cap_grid(t,pose,n,nt):
    w=t**3*(10-15*t+6*t*t);wa=a(w);h=a('.93')-a('.09')*wa;eta=a('.13')-a('.25')*wa
    S=a('1.02');sn=h*eta.sin();cs=(1-sn**2).sqrt()
    H,P,phi,yaw=map(lambda v:a(Q(v)),pose)
    cy=(-arb.pi()*a(t)/2+yaw*wa).cos();sy=(-arb.pi()*a(t)/2+yaw*wa).sin()
    dist=wa*(P**2-H**2).sqrt()
    tx=dist*phi.cos();ty=dist*phi.sin();height=a('1.30')+(H-a('1.30'))*wa
    constant=old.cap.ends.gate.ell_integral(eta.sin(),h)
    pts=[];leg=[];labels=[]
    for i in range(nt+1):
        theta=a('.71')*i/nt;s,c=theta.sin(),theta.cos()
        for j in range(n if i else 1):
            u=2*arb.pi()*j/n;x=s*u.cos();y=eta.cos()*s*u.sin()+eta.sin()*c;z=eta.cos()*c-eta.sin()*s*u.sin()
            b=(1-y*y).sqrt();v=(x/z).atan()/h
            p=S*h*b*v.sin();v0=S*(old.cap.ends.gate.ell_integral(y,h)-constant);v1=S*h*(b*v.cos()-eta.cos())
            q=cs*v0-sn*v1;z=sn*v0+cs*v1
            pts.append((tx+cy*p-sy*q,ty+sy*p+cy*q,height+z));leg.append(S*theta);labels.append((i,j))
    return pts,leg,labels


def norm(v):return sum(x*x for x in v).sqrt()
def floats(points):return np.array([[float(x.mid()) for x in v] for v in points])


def paths(W,s,t,pose,o,waist_err,delta):
    n=o['angles'];m=o['cap_latitudes'];shift=t*n/4
    assert shift.denominator==1
    waist=[old.waist((i+int(shift))%n,n)[0] for i in range(n)]
    cap,legs,labels=cap_grid(t,pose,n,m)
    cells=np.unique([np.argmin(abs(s-v*s[-1])) for v in np.linspace(.008,.992,o['layers'])])
    raw=[np.rint(W[0,i]*1e8).astype(np.int64) for i in cells];L=len(raw)+1
    nodes=[floats(waist)]+[v*1e-8 for v in raw]+[floats(cap)]
    corners={};rad=.274;pad=[float(waist_err.upper())]+[float(delta.mid())]*len(raw)+[0.]
    values=[None]*len(nodes);values[-1]=np.array([float(v.mid()) for v in legs])
    for j in reversed(range(L)):
        z=np.full(len(nodes[j]),np.inf);key=np.zeros((len(z),2),dtype=int)
        for k in range(j+1,L+1):
            d=cdist(nodes[j],nodes[k])+pad[k]+pad[j]
            arc=np.where(d<2*rad,2*rad*np.arcsin(np.minimum(1.,d/(2*rad))),np.inf)+values[k][None,:]
            ix=np.argmin(arc,axis=1);new=arc[np.arange(len(z)),ix];take=new<z
            key[take,0]=k;key[take,1]=ix[take];z[take]=new[take]
        values[j]=z;corners[j]=key
    theta=2*np.pi*np.arange(n)/n
    shift=np.abs(theta[:,None]-theta[None,:]);dtheta=np.minimum(shift,2*np.pi-shift)
    ii=np.argmin(values[0][None,:]+dtheta,axis=1)
    out=[];r=a('.274')
    for i,q in enumerate(ii):
        j=0;v=int(q);total=2*arb.pi()*min((v-i)%n,(i-v)%n)/n
        xyz=waist[v];e=waist_err;ctl=[];edge_max=a(0)
        if not np.isfinite(values[0][v]):out.append(None);continue
        while j<L:
            j,v=map(int,corners[j][v])
            if j==L:
                nxt=cap[v];ne=a(0);ctl.append(dict(angle=list(labels[v])))
            else:
                center=raw[j-1][v];nxt=[a(Q(int(x),10**8)) for x in center];ne=delta;ctl.append(dict(world_center=center.tolist()))
            chord=norm([b-c for b,c in zip(nxt,xyz)])+e+ne
            if not chord<2*r:break
            total+=2*r*(chord/(2*r)).asin();xyz=nxt;e=ne;edge_max=max(edge_max,chord.upper())
        else:
            total+=legs[v];out.append((total.upper(),dict(initial_waist=int(q),path=ctl,cost=str(total),largest_chord=str(edge_max))));continue
        out.append(None)
    return out


def witness(cost,n,eps,pfloor,e):
    good=[i for i in range(n) if cost[i] is not None]
    if not good:return None
    circ=[old.waist((i+n//4)%n,n)[0][:2] for i in range(n)]
    approx=floats(circ);gt=np.array(good);cost2=np.array([float(cost[i][0])**2 for i in good])
    P=linprog(cost2-(approx[gt]**2).sum(axis=1),A_eq=np.r_[np.ones((1,len(gt))),approx[gt].T],b_eq=[1.,0.,0.],bounds=(0.,None),method='highs')
    measures=[([i,(i+n//2)%n],[1,1],True) for i in range(n//2) if i in good and i+n//2 in good]
    if P.success:
        w=np.rint(P.x*1e10).astype(np.int64);ids=np.flatnonzero(w)
        if len(ids):measures.append((gt[ids].tolist(),w[ids].tolist(),False))
    best=None;risk=None;scale=(1+eps)/(1-eps)
    for ids,nums,pair in measures:
        weights=[a(Q(v,sum(nums))) for v in nums]
        c=sum(w*cost[i][0]**2 for i,w in zip(ids,weights))
        h=sum(w*(norm(circ[i])-e)**2 for i,w in zip(ids,weights))
        mu=a(0) if pair else norm([sum(w*circ[i][k] for i,w in zip(ids,weights)) for k in range(2)])+e
        rad=a('.01')+mu+(scale*c-h+mu**2).sqrt()
        b=a(pfloor)-a('.01')
        if not b>mu:continue
        square=(b*b-2*b*mu+h)/c
        lower=(square-1)/(square+1)
        data=dict(indices=ids,integers=nums,antipodes=pair,weighted_waist_center_upper=str(mu.upper()),
                  pole_norm_upper=str(rad.upper()),epsilon_lower_for_target=str(lower.lower()),
                  costs=[str(cost[i][0]) for i in ids],active=[cost[i][1] for i in ids])
        if best is None or float(rad.upper())<best[0]:best=(float(rad.upper()),data)
        if risk is None or float(lower.lower())>risk[0]:risk=(float(lower.lower()),data)
    return None if best is None else dict(norm_certificate=best[1],error_certificate=risk[1])


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['free_placement'];ctx.prec=160
    args.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='computing actual paths to the complete cap',families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    try:
        e=(1/a('.31')-a('.21'))*a('.15')**2*a(Q(73,449))/2
        assert e<a('.0056') and 2*(old.waist(0,o['angles'])[1]-e)>a('2.74')
        for family in o['cases']:
            row=dict(name=family['name'],bounds=[]);doc['families'].append(row);records=[]
            for delta in o['delta']:
                allcost=[]
                for ref in family['fields']:
                    slot,key=ref['slot'],ref['key'];item=cfg[slot][key];file=args.input/slot/item['name'];raw=file.read_bytes()
                    assert len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256']
                    with np.load(file,allow_pickle=False) as z:c=paths(z['W'],z['s'][:,0],Q(ref['time']),family['pose'],o,e,a(delta))
                    allcost.append(c)
                costs=[]
                for i in range(o['angles']):
                    choices=[(v[i][0],dict(**v[i][1],source_time=ref['time'])) for v,ref in zip(allcost,family['fields']) if v[i] is not None]
                    costs.append(min(choices,key=lambda z:float(z[0])) if choices else None)
                evidence=witness(costs,o['angles'],a('.000001'),family['target'],e)
                if evidence is None:row['bounds'].append(dict(delta=delta,missing=True));continue
                records.append(dict(delta=delta,**evidence));q=evidence['norm_certificate'];u=evidence['error_certificate']
                row['bounds'].append(dict(delta=delta,norm_upper=q['pole_norm_upper'],required_error=u['epsilon_lower_for_target'],
                        indices=u['indices'],source_times=[z['source_time'] for z in u['active']],finite=sum(x is not None for x in costs)));write()
            name='terminal-pole-support-'+family['name']+'.json';p=args.out/name
            p.write_text(json.dumps(records,separators=(',',':'),allow_nan=False)+'\n')
            row['certificates']=dict(name=name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest());write()
        doc['status']='complete';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
