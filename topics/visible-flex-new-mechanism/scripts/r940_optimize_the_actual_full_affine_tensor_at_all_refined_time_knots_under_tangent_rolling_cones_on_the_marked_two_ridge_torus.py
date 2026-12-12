"""Optimize complete physical affine laws together over the actual clock of the supported two-ridge torus."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from flint import ctx
import returned_physical_and_material_law as donor

RUN=48953615202
HASH='47c887f565a85bf63dfe211209e386b0e8d7b203a794b78b4f2cbfbaf49657cf'
OUT='complete_time_coupled_affine_metric_exchange_on_the_retained_marked_two_ridge_world.json'
PAR='accepted_true_positive_affine_control_law_on_the_refined_physical_clock_of_the_marked_torus.npz'
source=donor.source
I=np.eye(3)
def six(P):
    return P[..., [0,1,2,0,0,1],[0,1,2,1,2,2]]
def matrix(v):
    return np.einsum('...a,aij->...ij',v,donor.BASIS)
def radius_windows(P):
    ev=np.linalg.eigvalsh(P);m,M=ev[:,0],ev[:,-1]
    high=m+np.sqrt(np.maximum(0.,m*m-M))
    return np.maximum(1024,np.floor(1024*np.minimum(np.minimum(m[:-1],m[1:]),np.minimum(high[:-1],high[1:]))-.01)).astype(np.int64)
def realize(P,slopes):
    unit=source.UNIT;uu=unit**2;eye=np.eye(3,dtype=object)
    if np.max(abs(P-I))<1e-13 and all(a==1024 for a in slopes):return source.EYE*unit,[uu,uu]
    a=np.array(slopes)/1024;Q=P.copy()
    for _ in range(6):
        e=np.linalg.eigvalsh(Q);delta=max(0.,1+3e-7-e[0],np.max((a*a+e[-1]+1.7e-6-2*a*e[0])/(2*a-1)))
        Q+=delta*I;C=np.rint(unit*np.linalg.cholesky(Q)).astype(np.int64);M=C.astype(object)@C.astype(object).T
        ev=np.linalg.eigvalsh(np.asarray(M,float));lo=int(np.floor(ev[0]))-8;hi=int(np.ceil(ev[-1]))+8
        if lo>=uu and all(1024**2*hi<=2*1024*int(v)*lo-int(v)**2*uu for v in slopes) and source.parent.psd(M-lo*eye) and source.parent.psd(hi*eye-M):return C,[lo,hi]
        Q+=4e-6*I
    raise ArithmeticError('no exact affine rolling certificate after rounding')
class Rows:
    def __init__(self,n):
        self.n=n;self.i=[];self.j=[];self.a=[];self.b=[]
    def put(self,idx,val,b):
        self.i.extend([len(self.b)]*len(idx));self.j.extend(idx);self.a.extend(val);self.b.append(b)
    def array(self):
        return coo_matrix((self.a,(self.i,self.j)),shape=(len(self.b),self.n)).tocsr()
def exchange(samples,base,slopes,trust):
    n=len(base);rows=Rows(7*n+1);current=base.copy();v=six(base);bounds=[]
    for j,x in enumerate(v):
        bounds.extend([(v0-(trust if j else 0),v0+(trust if j else 0)) for v0 in x]+[(1.,1.55)])
    bounds.append((0.,2.))
    obj=np.zeros(7*n+1);obj[-1]=1;history=[];saved=None
    for iteration in range(17):
        for j,P in enumerate(current):
            e,V=np.linalg.eigh(P);idx=list(range(7*j,7*j+6))+[7*j+6]
            rows.put(idx,[*(-source.coeff(V[:,0])),1.],0.)
            for a in np.unique(slopes[max(0,j-1):min(n-1,j+1)]/1024):
                rows.put(idx,[*source.coeff(V[:,-1]),-2*a],-a*a)
        peak=0.
        for j,h,R in samples:
            P=(1-h)*current[j]+h*current[j+1];ev,E=np.linalg.eigh((R@P)@R.swapaxes(1,2))
            for k,sg in ((0,-1.),(1,1.)):
                loss=sg*(ev[:,k]-1);peak=max(peak,float(loss.max()))
                ids=np.argpartition(loss,-4)[-4:]
                coeff=source.coeff(np.einsum('qi,qij->qj',E[ids,:,k],R[ids]))
                for u in coeff:
                    idx=list(range(7*j,7*j+6))+list(range(7*(j+1),7*(j+1)+6))+[7*n]
                    rows.put(idx,[*(sg*(1-h)*u),*(sg*h*u),-1.],sg)
        opt=linprog(obj,A_ub=rows.array(),b_ub=rows.b,bounds=bounds,method='highs')
        if not opt.success:break
        history.append([iteration,float(peak),float(opt.fun),len(rows.b)])
        if saved is not None and peak<opt.fun+1.e-6:break
        saved=matrix(opt.x[:-1].reshape(n,7)[:,:6]);current=saved
    return saved,history

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=185
    d=json.loads((p/donor.OUT).read_text());pick=d['selected']
    if not d['finished'] or pick!=2 or d['source']!=donor.RUN or d['zip']!=donor.HASH:raise ValueError('different full physical and material law')
    a=donor.previous.World(p)
    with np.load(p/donor.PAR,allow_pickle=False) as z:
        if int(z['source'])!=donor.RUN or int(z['unit_world'])!=source.UNIT or not np.array_equal(z['nodes'],a.mt):raise ValueError('different node or material identity')
        coeff=z['material'][pick].copy();centers=z['centers'].copy();rads=z['radii4096'].copy();translate=z['translation'].copy();tri=z['triangles'][pick].copy()
    unit=source.UNIT;oldP=(tri/unit)@(tri/unit).swapaxes(1,2);original=(a.M/unit)@(a.M/unit).swapaxes(1,2)
    nodes=np.unique(np.r_[a.mt,(a.mt[1:]+a.mt[:-1])/2,np.linspace(0.,.68,15)])
    def interp(t,kn,vals):
        j,h=donor.parent.at(float(t),kn);return (1-h)*vals[j]+h*vals[j+1]
    base=np.array([interp(t,a.mt,oldP) for t in nodes]);slopes=radius_windows(base)
    def frame(q,t):
        x,J,_=donor.fields.warp(q,centers,rads,translate,interp(t,a.mt,coeff)/donor.fields.UNIT)
        return (J@a.frame(x,t))@np.linalg.inv(np.linalg.cholesky(interp(t,a.mt,original)))
    site=donor.parent.core.parent.points;worst=np.asarray(d['worst'])[:,:,1:].reshape(-1,2)
    q=np.unique(np.vstack([site((49,53),.433),site((43,47),.731),centers,worst,*(g['q'] for g in a.guards)]),axis=0)
    W=np.linalg.inv(np.linalg.cholesky(a.target(q)))
    train=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,(np.arange(55)+.47)/55]);samples=[]
    for t in train:
        j,h=donor.parent.at(float(t),nodes);samples.append((j,h,W@frame(q,t)))
    laws=[];proof=[];models=[];meta=[]
    for tr,sl in ((.036,np.full_like(slopes,1024)),(.082,slopes),(.17,slopes)):
        sol,hist=exchange(samples,base,sl,tr);models.append(hist)
        if sol is None:continue
        for frac in (1.,.5,.125):
            L=[];cert=[]
            for j,P in enumerate((1-frac)*base+frac*sol):
                if j==0:
                    if np.max(abs(P-I))>1e-8 or sl[0]!=1024:raise ValueError('initial diameter changed')
                    L.append(source.EYE*unit);cert.append([unit**2,unit**2]);continue
                C,z=realize(P,sl[max(0,j-1):min(len(sl),j+1)]);L.append(C);cert.append(z)
            laws.append(np.array(L));proof.append(cert);meta.append([tr,frac,sl.tolist()])
    _,_,unmarked=a.endpoint_budget()
    ends=[source.terminal(a.K,a.den,a.cap,a.chart,a.guards,a.A[-1],a.first[-1],a.second[-1],z[-1],unmarked) for z in laws]
    D=dict(finished=False,source=RUN,zip=HASH,donor=pick,target=d['target'],model=meta,training=models,certificates=proof,endpoint=ends)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    if not laws:D.update(finished=True,selected=None);save();return
    np.savez_compressed(o/'all_refined_physical_affine_laws_after_exchange.npz',triangles=laws,nodes=nodes,denominator=unit,parent=RUN)
    qf=np.unique(np.vstack([q,site((79,83),.393),site((67,71),.817),site((53,73),.517)]),axis=0)
    wf=np.linalg.inv(np.linalg.cholesky(a.target(qf)))
    times=np.unique(np.r_[a.tk,a.st,a.ft,a.mt,nodes,(a.tk[1:]+a.tk[:-1])/2,(np.arange(199)+.651)/199,(np.arange(151)+.531)/151]);ht=set(np.r_[a.mt,nodes[::3],1.])
    times=np.unique(np.r_[times,list(ht)]);shape=(41,43);qh=site(shape,.511)
    wh=np.linalg.inv(np.linalg.cholesky(np.array(a.d['reference_area_periods'][1:]).reshape(2,2)))
    lp=[(C/unit)@(C/unit).swapaxes(1,2) for C in laws];l=np.full(len(laws)+1,np.inf);u=-l.copy();where=np.zeros((len(l),2,3));hh=[[] for _ in l]
    for i,t in enumerate(times):
        R=wf@frame(qf,t);rawh=frame(qh,t) if t in ht else None
        matrices=[interp(t,a.mt,oldP),*[interp(t,nodes,P) for P in lp]]
        for j,P in enumerate(matrices):
            G=(R@P)@R.swapaxes(1,2);a0,b,c=G[:,0,0],G[:,0,1],G[:,1,1];v=(a0+c)*.5;h=np.hypot((a0-c)*.5,b);xl=v-h;xu=v+h;p0=xl.argmin();p1=xu.argmax()
            if xl[p0]<l[j]:l[j]=xl[p0];where[j,0]=[t,*qf[p0]]
            if xu[p1]>u[j]:u[j]=xu[p1];where[j,1]=[t,*qf[p1]]
            if t in ht:hh[j].append([float(t),*donor.harmonic(rawh,np.linalg.cholesky(P),wh,shape)])
        if i%160==0:D.update(priced=i,lower=l.tolist(),upper=u.tolist());save()
    peaks=np.maximum(1-l,u-1);ok=[j for j in range(len(laws)) if ends[j]['valid'] and peaks[j+1]<peaks[0]-1e-8]
    selected=min(ok,key=lambda j:peaks[j+1],default=None);D.update(finished=True,selected=selected,lower=l.tolist(),upper=u.tolist(),worst=where.tolist(),harmonic=hh,grid=[len(times),len(qf)]);save()
    if selected is not None:np.savez_compressed(o/PAR,triangles=laws[selected],nodes=nodes,slope_numerators1024=meta[selected][2],denominator=unit,source=RUN,source_pick=pick,released_pick=selected)
    print('global temporal affine clock with actual material and new positive spatial law',selected,D['grid'],l,u,[max(z[1] for z in b) for b in hh],flush=True)
    if selected is not None:print('true endpoint and both worst addresses',ends[selected],where[selected+1],flush=True)
if __name__=='__main__':main()
