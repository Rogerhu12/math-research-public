"""Use the measured finite spectrum and every signed chord to scale the two physically changed parallel tori."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb,ctx

import selected_two_scalar_world as parent
from selected_compact_affine_input import ID,ZIP
from full_normal_chord_prices import chords,audit
from joint_period_physical_torus_step import points,unique_rows,report
from finite_cylindrical_world_cones import spectrum
from physical_conormal_world import focal

DEN=2**42
OUTPUT='signed_geometry_and_registered_tensor_of_the_two_free_parallel_tori_with_their_actual_additional_scales.json'
COEFF='the_two_free_parallel_torus_worlds_and_their_endpoint_aware_geometry_scale_coefficients.npz'


class Source:
    def __init__(self,p):
        b=json.loads((p/'bound_complete_physical_parent.json').read_text())
        d=json.loads((p/'received_two_scalar_profile.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP or d['parent']!=parent.ID or d['selected']!=0:
            raise ArithmeticError('wrong free parallel torus')
        class Before:
            def __truediv__(self,key):
                if key=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':parent.ID,'sha256':parent.ZIP}))
                return p/key
            def __getattr__(self,k):return getattr(p,k)
            def __fspath__(self):return str(p)
        self.raw=parent.Current(Before());self.ref=self.raw.ref
        if self.raw.world!=d['world'] or self.ref.sha!=d['target']:
            raise ArithmeticError('changed frozen target or retained similarity')
        with np.load(p/'received_two_scalar_controls.npz') as z:
            if int(z['selected'])!=0 or int(z['denominator'])!=parent.profile.DEN:
                raise ArithmeticError('different dyadic physical controls')
            self.clock=z['clock'].copy();self.bank=z['ticks'][[0,4,5]].copy()
        self.D=self.raw.D;self.r=self.raw.r;self.source=d['source_witness']
        self.signed=[list(map(arb,d['signed'][i])) for i in (0,4,5)]
        self.image=[arb(d['image'][i]) for i in (0,4,5)]
        self.old=np.asarray(d['independent'])[[0,4,5]];self.invariants=np.asarray(d['invariants'])[[0,4,5]]
        self.world=self.raw.world

    def bounds(self,index,end):
        s=arb(int(end))/DEN;delta=abs(s-1)
        return ([str((s*a-delta/arb(2).sqrt()).lower()) for a in self.signed[index]],
                str((s*self.image[index]-delta*self.D).lower()))


def measure(A,times,material,physical,ids):
    H=A.ref.at(material);a=[];w=[];audits=[]
    for j,t in enumerate(times):
        _,T,n,N,_=A.raw.frame(t,material,True)
        F,U,nu,Z,_=A.raw.frame(t,physical,False)
        cfg=parent.profile.interpolate(t,A.clock,A.bank)
        row=[];pos=[]
        for i in ids:
            d,s=cfg[i];V=s*(T+d*N);G=s*(U+d*Z);Y=s*(F+d*nu)
            E=spectrum(V,H)[0]
            f0,i0=focal(V,N,limit=1);f1,i1=focal(G,Z,limit=1)
            pairs,ix=chords(Y,nu,A.r)
            if i==ids[-1] and j in (0,len(times)//2,len(times)-1):
                k=np.arange(0,len(Y),max(1,len(Y)//71))[:71]
                audits.append([float(t),audit(Y[k],nu[k],A.r)])
            row.append([float(E[:,0].max()),float(E[:,1].max()),float(A.r*np.sqrt(max(f0[0],f1[0]))),*pairs[:2]])
            spatial=material[i0[0]] if f0[0]>=f1[0] else physical[i1[0]]
            pos.append([float(t),*spatial.tolist(),*ix.reshape(-1).tolist(),float(pairs[2])])
        a.append(row);w.append(pos)
    return np.asarray(a),np.asarray(w),audits


def scale_curves(clock,raw,prior):
    needed=raw[:,2:].max(1)
    # All prior interior times receive the global floor in the plateau candidates.
    # Endpoint-fixed and genuinely moving terminal choices are separately priced.
    gap=min(clock[1]-clock[0],clock[-1]-clock[-2])/3
    bank=[];kind=[]
    for release in (False,True):
        for pad in (3e-5,2e-4):
            peak=max(1.,prior[2],float(needed.max()))+pad
            nodes=np.unique(np.r_[clock,clock[0]+gap,clock[-1]-gap])
            vals=np.full(len(nodes),peak);vals[0]=1.
            vals[-1]=max(1.,needed[-1]+pad) if release else 1.
            bank.append((nodes,np.ceil(DEN*vals).astype(np.int64)));kind.append(['plateau',pad,release])
            # Carry each endpoint of a real measured interval above both measured geometric maxima.
            neighbor=np.maximum(needed,np.r_[needed[0],needed[:-1]])
            neighbor=np.maximum(neighbor,np.r_[needed[1:],needed[-1]])
            vals=np.maximum(1.,neighbor+pad);vals[0]=1.
            if not release:vals[-1]=1.
            bank.append((clock,np.ceil(DEN*vals).astype(np.int64)));kind.append(['local',pad,release])
            # Exact scalar center for the two extreme eigenvalues, with the signed-foot floor enforced separately.
            balanced=np.sqrt(2./(2.-raw[:,0]+raw[:,1]))
            vals=np.maximum(neighbor+pad,balanced);vals[0]=1.
            if not release:vals[-1]=1.
            bank.append((clock,np.ceil(DEN*vals).astype(np.int64)));kind.append(['balanced_tensor',pad,release])
    return bank,kind


def bounds(A,i,t,raw,nodes,ticks):
    s=np.interp(t,nodes,ticks.astype(float)/DEN)
    low=1.-s*s*(1.-raw[:,0]);high=s*s*(1.+raw[:,1])-1.
    geo=raw[:,2:]/s[:,None]
    sig,im=A.bounds(i,ticks[-1])
    return dict(lower=float(low.max()),upper=float(high.max()),geometry=geo.max(0).tolist(),
                peak_times=[float(t[low.argmax()]),float(t[high.argmax()]),*[float(t[j]) for j in geo.argmax(0)]],
                signed=sig,image=im,extra_scale_range=[float(s.min()),float(s.max())],end_scale=float(ticks[-1])/DEN)


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Source(p)
    h=A.raw;hot=np.asarray(A.source)
    clock=np.unique(np.r_[A.clock,h.ts,(np.arange(91)+.677)/91])
    qm=unique_rows(np.vstack((h.qh,hot[:,1:],points((47,51),.489),points((53,61),.617))))
    qf=unique_rows(np.vstack((hot[:,1:],h.g['BG'].x[::4],points((41,47),.543))))
    raw,where,audit0=measure(A,clock,qm,qf,[0,1,2])
    curves=[];kinds=[];owners=[]
    for j in (1,2):
        x,k=scale_curves(clock,raw[:,j],A.old[j])
        for n,v in x:
            target=int(v[-1])
            for depth in range(32):
                trial=DEN+int(np.rint((target-DEN)/(2**depth)))
                ms,im=A.bounds(j,trial)
                if min(map(arb,ms))>arb('.3') and arb(im)>0:
                    v[-1]=trial;break
            else:v[-1]=DEN
        curves+=x;kinds+=k;owners+=[j]*len(x)
    middle=.412*clock[:-1]+.588*clock[1:]
    ends=np.unique(np.concatenate([n for n,_ in curves]));near=ends[(ends<clock[1])|(ends>clock[-2])]
    edge=np.min(np.diff(ends))
    edge_samples=edge*np.arange(1,9)/9
    times=np.unique(np.r_[clock,middle,near,edge_samples,1-edge_samples,(np.arange(89)+.341)/89])
    # Include all old distinct free-profile focal and finite signed-foot witnesses in the expanded physical banks.
    qh=unique_rows(np.vstack((qm,where[:,:,1:3].reshape(-1,2),points((49,53),.269))))
    qg=unique_rows(np.vstack((qf,where[:,:,1:3].reshape(-1,2),points((29,33),.293))))
    calc,found,audit1=measure(A,times,qh,qg,[0,1,2])
    budget=min(A.old[0,:2].max(),calc[:,0,:2].max())
    results=[bounds(A,j,times,calc[:,j],n,v) for j,(n,v) in zip(owners,curves)]
    valid=[i for i,z in enumerate(results) if max(z['lower'],z['upper'])<budget and max(z['geometry'])<1.
           and min(map(arb,z['signed']))>arb('.3') and arb(z['image'])>0]
    sel=min(valid,key=lambda i:max(results[i]['lower'],results[i]['upper'])) if valid else None
    pars={};table=[]
    for i,(n,v) in enumerate(curves):
        pars['knots_'+str(i)]=n;pars['ticks_'+str(i)]=v
        table.append(hashlib.sha256(n.tobytes()+v.tobytes()).hexdigest())
    np.savez_compressed(o/COEFF,denominator=DEN,selection=(-1 if sel is None else sel),**pars)
    actual=[0,4,5][owners[sel]] if sel is not None else 0
    info=dict(parent=ID,target=A.ref.sha,retained_input=A.world,selected=sel,selected_original_parallel_index=actual,
            initial_D=str(A.D),comparison_budget=budget,definitions=kinds,original_profiles=[(0,4,5)[j] for j in owners],
            profile_identities=table,scale_results=results,fit_grid=[len(clock),len(qm),len(qf)],
            independent_grid=[len(times),len(qh),len(qg)],full_unordered_chords_per_time=len(qg)*(len(qg)-1)//2,
            source_unscaled_period_and_area=A.invariants.tolist(),actual_unscaled_held=calc.max(0).tolist(),
            finite_optimal_scalar_floors=[float(np.max(np.maximum((calc[:,j,1]+calc[:,j,0])/(2+calc[:,j,1]-calc[:,j,0]),(calc[:,j,2:].max(1)**2)*(1+calc[:,j,1])-1))) for j in (1,2)],
            all_chord_audits=audit0+audit1,returned=results[sel] if sel is not None else None)
    report(o,OUTPUT,info)
    print('true all finite chords and additional positive world scales',dict(selected=sel,original=actual,
          initial_D=str(A.D),budget=budget,grid=info['independent_grid'],raw=info['actual_unscaled_held'],
          best_finite_floors=info['finite_optimal_scalar_floors'],
          results=results,returned=info['returned'],audits=info['all_chord_audits']),flush=True)


if __name__=='__main__':main()
