"""Both marked endpoints and full metric/curvature/normal-ball rows of the actual ambient motion."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.distance import pdist
from r935_material_six_jets_of_the_compact_bicycle_displacements import charts
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,edges
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_replay_both_closed_tangent_measures_with_all_material_and_physical_rows import Fixed
from r935_global_ambient_conformal_motion_and_ordered_normal_ratio_transform import (
    INNER,controls,transform,geometry,directed_ratios,extrema,conformal_rows)


def length(x,e):return np.linalg.norm(x[e[0]]-x[e[1]])


class World:
    def __init__(self,old,state,grid,cfg):
        p=self.power=[np.asarray(v) for v in state['power_controls']]
        self.C,self.B,self.R=charts(old['meridian_model'],grid,list(map(tuple,old['stages'])),
                    old['degree'],old['radial_degree'],old['phase_degree'],p[0],Fraction(old['turn']),state['fields'])
        self.sides=(self.C,self.B);self.cfg=cfg;self.cache={};self.initial={}

    def source(self,t,i):
        key=(t,i)
        if key not in self.cache:self.cache[key]=self.sides[i].six(value(self.power,t))
        return self.cache[key]

    def at(self,t,i,q):
        return transform(self.source(t,i),q,t,i)

    def endpoint(self,q):
        return [Fixed(side,self.at(1.,i,q)) for i,side in enumerate(self.sides)]

    def read(self,q,loads,upper=None):
        ends=self.endpoint(q);a=anchor(*ends,self.R,None,self.cfg,False)
        tau=.1*a['D'] if upper is None else np.nextafter(float(upper/10),np.inf)
        phases=[]
        for t in loads:
            for i,side in enumerate(self.sides):
                Y=self.at(t,i,q);r=physical(Fixed(side,Y),None,tau,self.cfg)
                X,N,gram,k=geometry(Y,side.L)
                # Ball search here is the original undivided nearest-ball-center quantity.
                r.update(leg=i,load=t,conformal_angular_anisotropy=float(np.max((gram[:,1]-gram[:,0])/gram.sum(axis=1))))
                phases.append(r)
        arr=[max(r['eta'] for r in phases),max(r['curvature_ratio'] for r in phases),
             min(r['ball_gap'] for r in phases),a['material_ratio_to_observed_D']]
        return dict(metrics=arr,anchor=a,phases=phases,tau=tau)

    def active(self,q,loads,nactive):
        ends=self.endpoint(q);X=[s.Y[:,0] for s in ends];ds=[pdist(v) for v in X]
        Dedge=edges(ds[0].argmax(),len(X[0]));D=ds[0].max()
        choose=np.argsort(abs(ds[0]-ds[1]))[-nactive:]
        chords=[(edges(j,len(X[0])),np.sign(ds[1][j]-ds[0][j])) for j in choose]
        blocks=[]
        for t in loads:
            for i,side in enumerate(self.sides):
                Y=self.at(t,i,q);x,n,g,k=geometry(Y,side.L);ids=np.arange(len(x))
                lo,hi=extrema(x,n)
                ratios=np.column_stack([directed_ratios(x,n,ids,lo),directed_ratios(x,n,ids,hi)])
                oldkey=(t,i)
                if oldkey not in self.initial and not np.any(q):
                    self.initial[oldkey]=(x,n,g,k,ratios)
                order=np.argsort(np.max(abs(g-1),axis=1))[-nactive:]
                ko=np.argsort(np.max(abs(k),axis=1))[-nactive:]
                ballids=[np.argsort(-ratios[:,0])[-nactive:],np.argsort(ratios[:,1])[-nactive:]]
                bs=np.r_[ballids[0],ballids[1]]
                bt=np.r_[lo[ballids[0]],hi[ballids[1]]]
                allids=np.unique(np.r_[order,ko,bs,bt])
                m,c,s,p=[np.searchsorted(allids,v) for v in (order,ko,bs,bt)]
                blocks.append((t,i,self.source(t,i)[allids],side.L[allids],m,c,s,p))
        def rows(x):
            A,B=[s.Y[:,0] for s in self.endpoint(x)]
            D=length(A,Dedge);tau=.1*D
            groups=[[],[],[],[]]
            for t,i,y,l,m,c,s,p in blocks:
                X,N,g,k=geometry(transform(y,x,t,i),l)
                groups[0].extend((1-g[m,0],g[m,1]-1))
                groups[1].extend((-tau*k[c,0]-1,tau*k[c,1]-1))
                ratio=directed_ratios(X,N,s,p);j=len(s)//2
                groups[2].extend((-tau*ratio[:j]-1,tau*ratio[j:]-1))
            # Each true sampled two-label chord is an O(3) material lower bound.
            # Keep the current strongest signed witness in the directional macro row.
            e,sig=chords[-1]
            groups[3].append(np.asarray([.3-sig*(length(B,e)-length(A,e))/(2*D)]))
            return [np.concatenate(g) for g in groups]
        return rows

    def preview(self,q,loads):
        # Exact finite signed spectra on every available uncut sphere sample, for conformal-only proposals.
        if np.any(q[:,4:]):raise ValueError('pure conformal preview requires zero shear')
        X=[s.Y[:,0] for s in self.endpoint(q)]
        ds=[pdist(v) for v in X];D=ds[0].max()
        peak=np.zeros(3);used=0
        for t in loads:
            for i,side in enumerate(self.sides):
                x,n,g,k,ball=self.initial[t,i]
                w,s,a,b=controls(q,t,i)
                if np.max(np.linalg.norm(x,axis=1))<=INNER:
                    gn,kn,bn=conformal_rows(x,n,g,k,ball,w,s);used+=1
                else:
                    xn,N,gn,kn=geometry(self.at(t,i,q),side.L);ids=np.arange(len(xn))
                    lo,hi=extrema(xn,N)
                    bn=np.column_stack((directed_ratios(xn,N,ids,lo),directed_ratios(xn,N,ids,hi)))
                peak=np.maximum(peak,[np.max(abs(gn-1)),.1*D*np.max(abs(kn))-1,.1*D*np.max(abs(bn))-1])
        amp=np.max(abs(ds[1]-ds[0]))/(2*D)
        return np.r_[peak,max(0,.3-amp)],used


def direction(grids,q,loads,index,weights,trust,active):
    callbacks=[g.active(q,loads,active) for g in grids]
    def collect(c):
        g=[f(c) for f in callbacks]
        return [np.concatenate(row) for row in zip(*g)]
    values=collect(q);count=[len(v) for v in values];v=np.concatenate(values)
    deriv=np.zeros((len(v),len(index)));eps=1.5e-5
    for j,k in enumerate(index):
        plus=q.copy();minus=q.copy();plus.flat[k]+=eps;minus.flat[k]-=eps
        deriv[:,j]=(np.concatenate(collect(plus))-np.concatenate(collect(minus)))/(2*eps)
    one=np.repeat(np.eye(4),count,axis=0)
    lp=linprog(np.r_[np.zeros(len(index)),weights],A_ub=np.column_stack((deriv,-one)),b_ub=-v,
               bounds=[(-h,h) for h in trust]+[(0,None)]*4,method='highs')
    if not lp.success:return None,lp.message
    out=np.zeros_like(q);out.flat[index]=lp.x[:len(index)]
    return out,dict(predicted=lp.x[-4:].tolist(),frozen_row_count=count)
