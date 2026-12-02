"""Rebuild archived ribbon centers, accepted hull orbits and their finite sizes."""
import json
import numpy as np
from scipy.spatial.distance import cdist
from torsion_helix_whitney_constrained_center_repair import source_row,symmetry
from torsion_helix_whitney_global_skin import sample
from torsion_helix_true_band_minimax import Core,ROWS


def read(path):
    with open(path,encoding='utf-8') as f:
        return json.load(f)


class State:
    def __init__(self,source,equal,weighted=None):
        self.eq=read(equal);self.wt=read(weighted) if weighted else None
        eq=self.eq
        self.r=eq['source_r'];self.t=eq['source_shrink'];self.ns=eq['source_s'];self.nu=eq['source_u']
        self.rank=eq['source_rank']
        self.row,self.sha=source_row(source,self.rank,self.ns,self.t,self.r)
        self.core=Core(next(x for x in ROWS if x['index']==self.rank),stored_period=next(
                    x['source_period'] for x in ROWS if x['index']==self.rank))
        self.p,self.n,self.labels=sample(self.core,self.ns,self.nu,self.row['halfwidth'])
        self.rec=[]
        for x in eq['accepted']:
            self.rec.append(dict(support=x['support'],weights=x['weights'],sites=x['sites'],
                                 reps=x['reps'],group=x['group'],q2=self.r**2))
        if self.wt is not None:
            if (abs(self.wt['source_r']-self.r)>1.e-12 or self.wt['source_rank']!=self.rank or
                self.wt['source_s']!=self.ns or self.wt['source_u']!=self.nu):
                raise ArithmeticError('Inconsistent two official shape rows')
            for x in self.wt['accepted']:
                self.rec.append(dict(support=x['support'],weights=x['probability'],sites=x['sites'],
                    reps=x['reps'],group=x['group'],q2=x['squared_radius']))
        self.fractions=[]
        c,q,report=self.build(self.r,check=True)
        self.previous_reach=(self.wt['final_whole_radius'] if self.wt is not None else eq['final_radius_bound'])
        self.D=eq['D']
        if abs(report['D']-self.D)>1.e-8:
            raise ArithmeticError('Rebuilt initial diameter differs')

    def build(self,r,check=False,fraction_scale=None):
        t=self.t;base=self.p-r*self.n
        c=base.copy();q2=np.full(len(base),r*r);perm=symmetry(self.ns,self.nu)
        a0=self.row['critical_cell']
        if check and np.max(abs(c[a0]-self.row['critical_centers']))>1.e-8:
            raise ArithmeticError('Original limiting input sites differ')
        history=[]
        for j,d in enumerate(self.rec):
            ids=np.asarray(d['support'],int);w=np.asarray(d['weights'])
            if np.min(w)<-1.e-12 or abs(sum(w)-1)>1.e-10:
                raise ArithmeticError('Hull coefficients are not a positive probability')
            new=np.stack([w@c[perm[k,ids]] for k in d['reps']])
            variance=float(w@np.sum((c[ids]-w@c[ids])**2,axis=1))
            old=float(w@q2[ids]-t*variance)
            diff=new[:,None]-base[None,:]
            jmin=float(np.min(t*np.sum(diff*diff,axis=-1)-2*r*np.einsum('kni,ni->kn',diff,self.n)))
            cap=min(r*r,r*r+jmin)
            if check:
                if np.max(abs(new-np.asarray(d['sites'])))>1.e-8:
                    raise ArithmeticError('Rebuilt auxiliary orbit differs from official output')
                size=d['q2']
                if cap<old-2.e-9 or size>cap+2.e-9 or size<old-2.e-9:
                    raise ArithmeticError('An archived weight is outside its admitted interval')
                fraction=np.clip((size-old)/max(cap-old,1.e-25),0.,1.)
                self.fractions.append(float(fraction))
            else:
                fraction=self.fractions[j]
                if fraction_scale is not None:
                    fraction=np.clip(fraction*fraction_scale[j],0.,1.)
                size=old+fraction*(cap-old)
            margin=r*r+jmin-size
            history.append(dict(redundant_q2=old,cap=cap,used_q2=size,jet_margin=margin,
                                fraction=fraction,positive_interval=cap>=max(0.,old)-2.e-10))
            add=np.array([[len(c)+d['group'][g^k] for k in d['reps']] for g in range(4)])
            perm=np.column_stack((perm,add));c=np.vstack((c,new));q2=np.r_[q2,np.full(len(new),size)]
        d=float(np.sqrt(np.max(cdist(base,base,'sqeuclidean')))+2*r)
        return c,q2,dict(D=d,weight_orbits=history,rank=self.rank,original_sites=len(base),
                         finite_hull_size=len(c),auxiliary_count=len(c)-len(base))
