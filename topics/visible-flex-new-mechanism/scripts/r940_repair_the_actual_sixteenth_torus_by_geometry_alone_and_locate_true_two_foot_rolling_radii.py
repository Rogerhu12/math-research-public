"""Geometry-only repair of the actual sixteen-step movie. Work with true
one-sided rolling radii and refine selected continuous contact parameters."""
import json,pathlib,math
from functools import lru_cache
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from scipy.optimize import minimize,minimize_scalar,linprog
import r940_continue_the_eleventh_regular_torus_with_two_moving_normal_ball_rows_and_interior_time_extrema as mod
pa=mod.pa;TAU=pa.TAU
SIG=.95
nodes,weights=np.polynomial.legendre.leggauss(10);nodes=(nodes+1)/2;weights=weights/2

class Shape:
    def __init__(self,P,h,v,blend=0.):
        o=pa.RegularOracle(P,h,-.495*h,6)
        self.o=o;self.L=P[3];self.h=float(h)
        fit=mod.PeriodicMovie([o],24,12,self.L)
        self.cf=fit.alpha(v,0)[:39].reshape(13,3)*(1-blend*(1-h/.7)**2)
        self.anc=fit.anchors[0]
    def data(self,q,curv=False):
        q=np.asarray(q).reshape(-1,2)
        x,t,e,n,a,_,__,k,nr=self.o.read(q[:,0]*self.L,TAU*q[:,1])
        phi,g=pa.physbasis(x,self.anc);M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,self.cf)
        y=x+phi@self.cf;m=np.linalg.solve(M.swapaxes(1,2),n[...,None])[...,0];rho=np.linalg.norm(m,axis=1);nn=m/rho[:,None]
        derivatives=np.stack([self.L*a[:,None]*pa.apply(M,t),TAU*pa.apply(M,e)],axis=1)
        if not curv:return y,nn,derivatives
        tangent=np.stack([pa.apply(M,t),pa.apply(M,e)],axis=1)
        inv=np.linalg.inv(np.linalg.cholesky(tangent@tangent.swapaxes(1,2)))
        def h(v,w,b):return (np.sum(m*(pa.hess_dir(x,self.anc,v,w)@self.cf),axis=1)+b)/rho
        ii=np.stack((h(t,t,k*nr/a),h(t,e,0),h(t,e,0),h(e,e,-1)),axis=1).reshape(-1,2,2)
        values=np.linalg.eigvalsh(inv@ii@inv.swapaxes(1,2))
        return y,nn,derivatives,values
    def continuous_radius(self,z,gate,focal):
        q=z[:2]
        if focal:
            k=self.data(q,True)[3][0]
            if gate==0:return 1/max(k[1],.01)
            return -1/min(k[0],-.01)
        delta=np.exp(z[3])*np.array([np.cos(z[2])/self.L,np.sin(z[2])/TAU])
        points=np.stack((q,q+delta))
        Y,N,T=self.data(points)
        if np.linalg.norm(delta*[self.L,TAU])<.50:
            _,__,dt=self.data(q[None]+nodes[:,None]*delta)
            D=-np.einsum('p,pik,i->k',weights,dt,delta)
        else:D=Y[0]-Y[1]
        return float(radii(D[None],N[:1],N[1:],gate)[0])

def radii(D,N,V,g):
    d2=np.einsum('ij,ij->i',D,D)
    if g<2:
        den=-2*(1 if g==0 else -1)*np.einsum('ij,ij->i',D,N)
    else:
        v=np.einsum('ij,ij->i',D,N+V)
        n2=np.sum((N-V)**2,axis=1)
        den=np.sqrt(np.maximum(0,v*v+d2*n2))-v
    return np.divide(d2,den,out=np.full(len(D),100.),where=(den>d2/100))

def raw_foot(shape,q,collect,rad=SIG):
    Y,N,_,k=shape.data(q,True);ds=list((1/max(k[:,1].max(),.01),-1/min(k[:,0].min(),-.01),100.))
    records=[]
    for g,ids in enumerate((np.argmax(k[:,1]),np.argmin(k[:,0]))):
        records.append((float(ds[g]),g,True,q[ids].tolist()))
    obj=[Y,Y+rad*N,Y-rad*N];trees=[cKDTree(z) for z in obj]
    for g,(i,j) in enumerate(((1,0),(2,0),(1,2))):
        d,ix=trees[j].query(obj[i],k=7)
        a=np.repeat(np.arange(len(q)),7);b=ix.ravel()
        t=(a!=b)&(d.ravel()<rad*(2 if g==2 else 1)+.05)
        a=a[t];b=b[t]
        if len(a)==0:continue
        R=radii(Y[a]-Y[b],N[a],N[b],g)
        ds[g]=min(ds[g],R.min())
        if collect:
            order=np.argsort(R)[:min(400,len(R))];patch=set()
            for jz in order:
                key=tuple((q[a[jz]]*[7,5]).astype(int))
                if key in patch:continue
                patch.add(key)
                delta=(q[b[jz]]-q[a[jz]]+.5)%1-.5
                dsdu=delta*[shape.L,TAU]
                z=q[a[jz]].tolist()+[float(np.arctan2(dsdu[1],dsdu[0])),float(np.log(np.linalg.norm(dsdu)))]
                records.append((float(R[jz]),g,False,z))
                if len(patch)==4:break
    return np.asarray(ds),records,Y
def grid(nx,ny,stagger=False):
    q=np.stack(np.meshgrid((np.arange(nx)+(.5 if stagger else 0))/nx,(np.arange(ny)+(.5 if stagger else 0))/ny,indexing='ij'),axis=-1)
    return q.reshape(-1,2)
def refined(sh,r):
    val,g,fo,z=r;z=np.array(z);L=sh.L
    lim=[(z[0]-.025,z[0]+.025),(z[1]-.115,z[1]+.115)]
    if not fo:
        lim+=[(z[2]-.86,z[2]+.86),(max(np.log(.035),z[3]-1.7),min(np.log(L),z[3]+.9))]
    fn=lambda x:sh.continuous_radius(x,g,fo)
    # The radial lower cut is explicit; the zero-separation limit is tested separately by true focus.
    z=np.asarray([np.clip(x,a,b) for x,(a,b) in zip(z,lim)])
    opt=minimize(fn,z,method='L-BFGS-B',bounds=lim,options={'ftol':1e-13,'gtol':2e-7,'maxiter':45,'eps':1.4e-7})
    if opt.fun>fn(z):return dict(r=float(fn(z)),g=g,focal=fo,z=z.tolist(),seed=val)
    return dict(r=float(opt.fun),g=g,focal=fo,z=opt.x.tolist(),seed=val)
def diameter(Y):
    return float(pdist(Y[ConvexHull(Y).vertices]).max())
def Hphi(x):
    return np.array([1.,x,4*x*(1-x),4*x*(1-x)*(2*x-1),16*x*x*(1-x)*(1-x)])
def main():
    book=np.load(next(pathlib.Path('.').rglob('actual-torus-after-interior-time-and-normal-contact-exchange.npz')))
    v=book['final'];P=pa.bsh.prep(384,12288);hh=np.linspace(0,.7,57)
    qq=grid(192,64);coarse=grid(104,40);start=[]
    # Reduce the original material-independent ambient displacement near the initial end only if needed.
    # No change to the previous material map or other time's baseline tube is implied.
    for blend in (0.,.03,.07,.12,.20,.30,.44,.6,.8,1.):
        s=Shape(P,0.,v,blend);rs,recs,Y=raw_foot(s,qq,True)
        rr=[refined(s,r) for r in sorted(recs)[:8]]
        D=diameter(Y);low=min(min(rs),min(r['r'] for r in rr))
        # Leave space for an independent diameter upper bound and all unseen contacts.
        lo=.956/low;hi=9.465/D
        start.append(dict(blend=blend,rho=rs.tolist(),local=rr,D=D,scale_required=lo,scale_upper=hi))
        if lo<hi:break
    if lo>=hi:raise RuntimeError('initial true geometry has no feasible amplitude in the tested family')
    scales=[];candidates=[];table=[];rows=[]
    for j,h in enumerate(hh):
        sh=Shape(P,h,v,blend);R,rec,Y=raw_foot(sh,qq,True)
        if j%4==0 or j==56:
            for use in sorted(rec)[:5]:
                k=refined(sh,use);R[k['g']]=min(R[k['g']],k['r']);k['h']=float(h);candidates.append(k)
        table.append(R);rows.append(dict(h=h,r=R.tolist()))
    table=np.asarray(table)
    A=[];b=[]
    for h,R in zip(hh,table):
        p=Hphi(h/.7);A.append(-p);b.append(-.9565/min(R))
        A.append(p);b.append(1.09)
    A.append(Hphi(0));b.append(hi)
    # Minimize the integrated scale among the positive margin choices.
    lin=linprog(np.mean([Hphi(h/.7) for h in hh],axis=0),A_ub=A,b_ub=b,bounds=[(0.9,1.08)]+[(-.15,.15)]*4,method='highs')
    if not lin.success:raise RuntimeError('no full shape and temporal-scale feasible geometry candidate')
    coeff=lin.x
    verification=[];worst=[]
    for j,h in enumerate(np.linspace(0,.7,113)):
        s=Shape(P,h,v,blend);Q=grid(224,72,j%2==1);R,rec,Y=raw_foot(s,Q,True)
        l=float(Hphi(h/.7)@coeff);worst.extend([(r[0]*l,h,r) for r in rec])
        verification.append(dict(h=float(h),scale=l,rho=(l*R).tolist(),D=l*diameter(Y) if j in (0,112) else None))
    selected=[];keys=set()
    for _,h,r in sorted(worst,key=lambda p:p[0]):
        key=(int(round(h/.7*8)),r[1],r[2],int(r[3][0]*7),int(r[3][1]*5))
        if key in keys:continue
        keys.add(key);selected.append((h,r))
        if len(selected)==24:break
    highP=pa.bsh.prep(384,49152)
    @lru_cache(maxsize=14)
    def higher(h):
        return Shape(highP,h,v,blend)
    continuous=[]
    for h,r in selected:
        n=refined(higher(float(h)),r);z=np.array(n['z']);gate=n['g'];focal=n['focal']
        fn=lambda hs:float(Hphi(hs/.7)@coeff)*higher(float(hs)).continuous_radius(z,gate,focal)
        if .000001<h<.699999:
            opt=minimize_scalar(fn,bounds=(max(0,h-.7/112),min(.7,h+.7/112)),method='bounded',options={'xatol':.00025,'maxiter':10})
            tau=float(opt.x) if opt.fun<fn(h) else float(h)
        else:tau=float(h)
        f=refined(higher(tau),(n['r'],gate,focal,z.tolist()))
        f.update(h=tau,scaled=f['r']*float(Hphi(tau/.7)@coeff),clock=49152);continuous.append(f)
    # Independent relative-metric measurement on registered points. The accepted step was geometry only.
    oo=[pa.RegularOracle(P,h,-.495*h,6) for h in hh];model=mod.PeriodicMovie(oo,144,48,P[3]);idx=np.arange(144*48);G=[];mk=[]
    for j,h in enumerate(hh):
        mm=model.composed(j,v,idx);cf=mm['cf']*(1-blend*(1-h/.7)**2);phi,g=pa.physbasis(mm['X'],model.anchors[j])
        M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,cf);l=float(Hphi(h/.7)@coeff)
        q=l*(mm['X']+phi@cf);mk.append(np.linalg.norm(q[144//8*48]-q[5*144//8*48]))
        t=l*pa.apply(M,mm['ss'][:,None]*mm['XS']+mm['us'][:,None]*mm['Xu'])
        b2=l*pa.apply(M,mm['su'][:,None]*mm['XS']+mm['uu'][:,None]*mm['Xu'])
        G.append(np.stack((np.sum(t*t,1),np.sum(t*b2,1),np.sum(b2*b2,1)),axis=1))
    finite=np.asarray([q['rho'] for q in verification]);best=min(x['scaled'] for x in continuous)
    out=dict(blend=blend,scale=coeff.tolist(),start=start,raw=rows,local=candidates,verification=verification,continuous_search=continuous,
        summary=dict(blend=blend,scale=coeff.tolist(),sample_radii=finite.min(0).tolist(),refined_min=best,
        first_D=verification[0]['D'],last_D=verification[-1]['D'],macro=abs(mk[-1]-mk[0])/2,pair_log=pa.am.eigpair(np.array(G))[0]))
    with open('whole-torus-geometry-only-repair-and-continuous-two-foot-radii.json','w') as f:json.dump(out,f)
    np.savez_compressed('geometry-only-repaired-whole-torus.npz',parent=v,blend=blend,scale=coeff,phase=hh,local=finite,marks=mk)
    print('RESULT '+json.dumps(out['summary'],separators=(',',':')))
if __name__=='__main__':main()
