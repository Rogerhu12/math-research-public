"""Search signed motion weights at fresh material points and rigorously transport their names through every actual endpoint shear."""
import json
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize_scalar
from flint import arb,ctx
from selected_embedded_reference import load_world,material
from affine_conformal_rows import points,Basis,SH,DEN
from endpoint_conformal_proof import transformed,BDEN,quadratic
from time_dependent_material_clocks_of_frozen_section import arbfloat,at
from constant_area_parallel_repair import report

def fare(x):return arb(x.numerator)/x.denominator
def phi_at(q,anchors,R):
    hits=[]
    for i,c in enumerate(anchors):
        d=[F(float(a))-F(float(b)) for a,b in zip(q,c)]
        d=[a-(a+F(1,2))//1 for a in d];f=1-sum(x*x for x in d)/R**2
        if f>0:hits.append((i,f**3))
    if len(hits)>1:raise ArithmeticError('overlapping true anchor disks')
    return hits

class Endpoint:
    def __init__(self,K,g,e):
        self.K=K[e];self.b=[arb(int(z))/int(g['maps']['denominator']) for z in g['maps']['centers'][e]]
        self.shift=g['f']['registered_shift'][e];self.anchors=g['locks'].q;self.radius=F(float(g['locks'].radius));self.tables=[]
        extra=[(co[e],g['chart_den'],True) for _,co in g['extra']]
        std=[(co[e],int(g['chart']['denominator']),False) for co in g['chart']['layers']]
        std.append((g['c']['chart'][g['ix']][e],int(g['c']['chart_denominator']),False))
        for C,den,masked in extra+std:
            for k in range(2):
                P=np.zeros((*C.shape[:2],3),dtype=np.int64);P[:,:,0]=C[:,:,k]
                amp=int(abs(C[:,:,k]).max());lip=[arb(C.shape[d])*int(abs(np.roll(C[:,:,k],1,axis=d)-C[:,:,k]).max())/den for d in range(2)]
                if masked:lip=[z+arb(43)*amp/(25*den*fare(self.radius)) for z in lip]
                mark=[at(P,c,den)[0] for c in self.anchors] if masked else None
                self.tables.append((k,P,den,lip,mark))
        self.lipschitz=[[arb(SH[d])*int(abs(np.roll(self.K[...,k],1,axis=d)-self.K[...,k]).max())/DEN for d in range(2)] for k in range(3)]
    def point(self,q):
        x=np.asarray(q,float).copy();err=[arb(0),arb(0)]
        for k,P,den,L,anchors in self.tables:
            v=at(P,x,den)[0]
            if anchors is not None:
                for i,phi in phi_at(x,self.anchors,self.radius):v-=fare(phi)*anchors[i]
            z=arbfloat(x[k])+v;c=float(z.mid());err[k]=(err[k]+sum(a*b for a,b in zip(L,err))+abs(z-arbfloat(c))).upper();x[k]=c
        for k in range(2):
            z=arbfloat(x[k])+arbfloat(self.shift[k]);x[k]=float(z.mid());err[k]=(err[k]+abs(z-arbfloat(x[k]))).upper()
        X=at(self.K,x,DEN)
        for k in range(3):X[k]+=arb(0,sum(a*b for a,b in zip(self.lipschitz[k],err)).upper())
        return transformed(X,self.b)

def direction(x,y,w,sign):
    w=w/w.sum();a=x-w@x;b=y-w@y
    U,s,V=np.linalg.svd((a.T*w)@b)
    R=(U*np.array([1.,1.,sign*np.linalg.det(U@V)]))@V
    d=np.sum((b-a@R)**2,axis=1)
    return float(w@d),d

def choose(x,y,w,sign):
    w=w.copy();w/=w.sum()
    for it in range(460):
        d,g=direction(x,y,w,sign);j=int(np.argmax(g));active=np.flatnonzero(w>1e-13);i=int(active[np.argmin(g[active])])
        if g[j]-g[i]<1e-7:break
        # Mass-transfer Frank-Wolfe; all prices are recomputed at the actual
        # maximizer of each concave one-dimensional Procrustes objective.
        if i==j:break
        def obj(t):
            v=w.copy();v[i]-=t;v[j]+=t
            return -direction(x,y,v,sign)[0]
        upper=w[i];r=minimize_scalar(obj,bounds=(0.,upper),method='bounded',options=dict(xatol=3e-12,maxiter=45))
        h=min((0.,float(r.x),upper),key=obj)
        if not h:break
        w[i]-=h;w[j]+=h
    return w

def main():
    ctx.prec=194;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,g,_=load_world();which='spatial quadratic eighth';pr=g['proof']
    qstep=p/'true_off_knot_physical_update_on_the_actual_quadratic_registered_torus.json'
    wstep=p/'actual_full_spatial_torus_response_and_finite_geometry_guarded_spectral_steps.json'
    if qstep.exists() or wstep.exists():
        if qstep.exists() and wstep.exists():raise ArithmeticError('select one physical successor')
        from registered_torus_changed_physical_proof import accepted
        K,_,_,pr,which=accepted()
    old=points((25,29));q=np.vstack((old,points((43,51),.413),points((37,45),.769)))
    ends=[Endpoint(K,g,e) for e in (0,-1)];ys=[]
    for e,t in ((0,0.),(-1,1.)):
        z,_=material(q,t,g);X=Basis(z,*SH,0).jets(K[e]/DEN)[:,0];b=g['maps']['centers'][e]/int(g['maps']['denominator'])
        w=1-2*(X@b)+(b@b)*(X*X).sum(1)
        ys.append((X-np.sum(X*X,axis=1)[:,None]*b)/w[:,None])
    sl,su=map(arb,pr['relative_scales']);D=arb(pr['raw_diameter']);Y=[ys[0],float(((sl+su)/2).mid())*ys[1]]
    records=[]
    for s,prev in zip((1,-1),pr['signed']):
        w=np.zeros(len(q));w[prev['labels']]=prev['weights'];w=choose(*Y,w,s)
        ids=np.flatnonzero(w>1e-11);ww=w[ids];ww/=ww.sum()
        xy=[[e.point(q[i]) for i in ids] for e in ends]
        A,B,C=quadratic(*xy,dict(labels=list(range(len(ids))),weights=ww.tolist(),sign=s))
        if C/B<sl:v=A+B*sl**2-2*C*sl
        elif C/B>su:v=A+B*su**2-2*C*su
        else:v=A-C*C/B
        if not v>0:raise ArithmeticError('signed lower bound')
        low=(v.sqrt()/D).lower();records.append(dict(sign=s,lower=str(low),labels=q[ids].tolist(),weights=ww.tolist(),old=prev['lower']))
        print('true fresh anchored-chart marks',s,len(ids),str(low),prev['lower'],flush=True)
    report(o,'new_arbitrary_registered_material_points_and_exact_two_sign_motion_witnesses.json',
        dict(labels_in_search=len(q),chart_layers=g['selected_layers'],world=which,diameter=pr['initial_physical_diameter'],signed=records))
if __name__=='__main__':main()
