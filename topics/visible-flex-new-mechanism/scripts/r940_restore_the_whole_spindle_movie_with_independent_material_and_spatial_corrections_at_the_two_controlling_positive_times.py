"""Reconstruct the two changed positive-time surfaces and both independent smooth registrations."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.spatial import cKDTree
import r940_repair_the_actual_positive_time_spindle_metric_discrepancy_with_two_positive_material_maps_and_independent_spatial_deformations as repair

endpoint,tm,core=repair.endpoint,repair.tm,repair.endpoint.core


def partition(t,ts):
    m=(ts[7]+ts[8])/2
    if not ts[0]<=t<=ts[8]:raise ValueError('Time is outside the surface motion')
    if t<=ts[6] or t==m:return None
    smooth=tm.combined.early.base.full.base.smooth
    if t<m:return 7,float(smooth((t-ts[6])/(ts[7]-ts[6]) if t<=ts[7] else (m-t)/(m-ts[7])))
    return 8,float(smooth((t-m)/(ts[8]-m)))


def coefficients(src,names,material):
    result={}
    for j,path in zip((7,8),names,strict=True):
        fields=[];co=[];bound=Fraction()
        if path:
            a=endpoint.middle.read(Path(src)/path)
            for k,c in enumerate(a['co']):
                if c==0:continue
                center=a['center'][k];radius=float(a['radius'][k])
                e=a['axis'][k];v=a['direction'][k];R=Fraction(radius)
                power=1 if material else int(a['degree'][k])
                f=repair.Label(center,e,v,radius) if material else tm.Field(center,e,v,radius,power)
                if material:
                    if Fraction(float(center[0]))-R<=Fraction(12,1000) or Fraction(float(center[0]))+R>=Fraction(988,1000):
                        raise ArithmeticError('The material field left its stated open identity collar')
                elif Fraction(float(center[2]))-R<=Fraction(52,1000):raise ArithmeticError('The physical support meets the waist')
                bound+=abs(Fraction(float(c)))*endpoint.prior.norm_upper(e)*endpoint.prior.norm_upper(v)**power*(1 if power==1 else Fraction(3,16))
                fields.append(f);co.append(c)
        if bound>=Fraction(1,2):raise ArithmeticError('The disjoint-time degree-one maps have lost their uniform Lipschitz bound')
        result[j]=(fields,np.array(co),bound)
    return result


class Movie:
    def __init__(self,cfg,src):
        self.basecfg=endpoint.parent_definition(cfg);self.parent=endpoint.Movie(self.basecfg,src)
        self.ts=self.parent.ts;self.initial=endpoint.Reference(self);self.clearance=self.parent.clearance
        self.spaces=coefficients(src,cfg['spatial_fields'],False);self.memo=None

    def hard(self,t):return self.parent.hard(t)

    def active(self,t):
        p=partition(t,self.ts)
        if p is None:return None
        if self.memo is not None and self.memo[0]==t:return self.memo[1]
        j,s=p;fields,co,_=self.spaces[j]
        if not fields:return None
        H=self.hard(t);cap,rem=self.clearance(H[:2],1.49,.723,192,29);C=np.array([f.center for f in fields])
        room=np.minimum(cKDTree(cap).query(C)[0]-rem,cKDTree(H[0]).query(C)[0])-np.array([f.r for f in fields])
        smooth=tm.combined.early.base.full.base.smooth
        w=np.array([float(smooth((v-.0001)/.0005)) for v in room])
        self.memo=t,(fields,s*w*co,w);return self.memo[1]

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True);p=self.active(t)
        if p is not None:
            fields,co,_=p;W,N=tm.apply(core.pack(F),F['N'],fields,co)
            form,_,_=core.area.forms(W,N);F.update(form,frame=form['T'],I=form['G'])
        if not second:F.pop('acc',None)
        return F


class Material:
    def __init__(self,parent,bare,records):
        self.parent=parent;self.bare=bare;self.records=records;self.ts=bare.ts;self.initial=endpoint.Reference(self)

    def hard(self,t):return self.bare.hard(t)

    def eval(self,t,x,u,second=True):
        p=partition(t,self.ts)
        if p is None or not self.records[p[0]][0]:return self.parent.eval(t,x,u,second)
        fields,co,_=self.records[p[0]];Q,J,H=repair.label_jets(x,u,fields,co*p[1])
        F=self.parent.eval(t,Q[:,0],Q[:,1]%(2*np.pi),True)
        T=F['T'];acc=np.einsum('nia,njb,nabd->nijd',J,J,F['acc'])+np.einsum('nija,nad->nijd',H,T);T=J@T
        W=np.stack([F['X'],T[:,0],T[:,1],acc[:,0,0],acc[:,0,1],acc[:,1,1]])
        form,_,_=core.area.forms(W,F['N']);F.update(form,frame=form['T'],I=form['G'])
        if not second:F.pop('acc',None)
        return F


def registered(cfg,src):
    bare=Movie(cfg,src);p=bare.basecfg;old=endpoint.paired.material.MaterialMovie
    physical=old(old(bare,Path(src)/p['four_stage_material']),Path(src)/p['independent_fifth_material'])
    return Material(physical,bare,coefficients(src,cfg['material_fields'],True))


def main(cfg,src,out):
    begin=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=registered(pc,src);base=M.bare;rows=[]
    for j in (7,8):
        ref=endpoint.middle.read(src/f'accepted-true-positive-time-world-{j}-2.npz')
        ids=np.unique(np.r_[np.argsort(np.linalg.norm(ref['G'],axis=(1,2)))[-8:],np.arange(0,len(ref['x']),max(1,len(ref['x'])//17))])
        F=M.eval(M.ts[j],ref['x'][ids],ref['u'][ids],True)
        W=core.pack(F);err=np.abs(W-ref['W'][:,ids])/(1+abs(ref['W'][:,ids]))
        active=base.active(M.ts[j])
        if active is not None and not np.all(active[2]==1):raise ArithmeticError('The accepted anchor has a partial cap gate')
        if err.max()>2e-7:raise ArithmeticError(('The accepted complete surface failed to replay',j,err.max()))
        rows.append(dict(index=j,points=len(ids),errors=err.max(axis=(1,2)).tolist(),spatial_dv=float(base.spaces[j][2]),material_dv=float(M.records[j][2])))
    r=endpoint.middle.read(src/'new-pairwise-extremal-neighborhood-0.npz')
    x,u=r['x'][:5],r['u'][:5]
    if np.max(abs(M.initial.eval(x,u,True)['G']-r['G'][:5]))>4e-7:raise ArithmeticError('The published new initial metric changed')
    for t in np.linspace(M.ts[6],1,11): 
        if not np.isfinite(core.pack(M.eval(t,x,u,True))).all():raise ArithmeticError('Nonfinite intermediate surface')
    v=dict(endpoints=rows,seconds=time.perf_counter()-begin,diameter_upper=3.56055)
    print('REGISTERED_TRUE_PAIR_TIME_MOVIE',json.dumps(v),flush=True)
    (out/'summary.json').write_text(json.dumps(v,allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
