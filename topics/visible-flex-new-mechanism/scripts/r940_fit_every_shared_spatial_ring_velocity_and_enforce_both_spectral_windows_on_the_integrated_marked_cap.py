"""Fit the common spatial velocity of a complete closed latitude in both metric directions."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize,linprog
from r940_close_and_integrate_two_free_spatial_tangent_components_on_every_latitude_of_the_actual_marked_macro_cap import (
    Spatial,Initial,Ellipses,NewRim,shape,TAU,ETA,R,NS,rates,raw,normalized)

NB=10
TIMES=np.array([0.,.22,.46,.68,.84,1.])
DIM=(len(TIMES)-1)*NB*3

def dot(a,b):return np.sum(a*b,axis=-1)
def unit(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-14)

def time_row(t):
    j=np.searchsorted(TIMES,t,side='right')-1;j=np.clip(j,0,len(TIMES)-2)
    w=(t-TIMES[j])/(TIMES[j+1]-TIMES[j])
    a=np.zeros(len(TIMES));a[j:j+2]=[1-w,w];return a[1:]

class Centers(Spatial):
    def __init__(self,W,rim,y,n,old,p,spatial):
        super().__init__(W,rim,y,n,old,p);self.ctrl=spatial.copy();self.extra=np.zeros(DIM);self.baseline={}
        nn=NB+6;kn=np.r_[np.zeros(6),np.linspace(0.,1.,nn-4)[1:-1],np.ones(6)]
        B=BSpline(kn,np.eye(nn)[:,3:-3],5);k=np.minimum(y/ETA,1.);on=(y<ETA)[:,None]
        self.velocity=B(k)*on;self.acceleration=B.derivative()(k)*on/ETA
        self.center=ETA*(B.antiderivative()(k)-B.antiderivative()(0.))
    def physical(self,t,p):
        if t not in self.baseline:self.baseline[t]=super().physical(t,p)
        base,st=self.baseline[t]
        if not np.any(self.extra) or t==0:return base,st
        coeff=np.einsum('a,abk->bk',time_row(t),self.extra.reshape(-1,NB,3))
        jets=np.zeros(self.base.shape)
        for j,b in ((0,self.center),(1,self.velocity),(3,self.acceleration)):
            jets[:,:,j]=(b@coeff)[:,None,:]
        out=base+normalized(self.w,jets.reshape(-1,6,3))
        return out,st

def spectral(T,Y,S,v,Yref):
    W=Y+v/S[:,None];a=dot(T,W);b=dot(W,W)-1.
    lin=2*dot(Yref,W)-dot(Yref,Yref)-1.
    ru=np.hypot(a,b/2);rl=np.hypot(a,lin/2)
    rp=np.maximum(ru,1e-14);rm=np.maximum(rl,1e-14)
    upper=.5*b+ru;lower=-.5*lin+rl
    # Gradients of maximal expansion and of the lower affine Loewner bound.
    gu=((a/rp)[:,None]*T+(1+b/(2*rp))[:,None]*W)/S[:,None]
    gl=((a/rm)[:,None]*T+(-1+lin/(2*rm))[:,None]*Yref)/S[:,None]
    return upper,lower,gu,gl

def unconstrained_ring(T,Y,S):
    v=np.zeros(3);actual0=0.
    for it in range(3):
        ref=Y+v/S[:,None]
        def vals(x):
            a,b,ga,gb=spectral(T,Y,S,x[:3],ref)
            return np.r_[x[3]-a,x[3]-b]
        def jac(x):
            a,b,ga,gb=spectral(T,Y,S,x[:3],ref)
            return np.c_[-np.vstack((ga,gb)),np.ones(2*len(S))]
        e=spectral(T,Y,S,v,ref)[:2];v0=max(float(np.max(e)),0.)
        if it==0:actual0=v0
        if v0<1e-11:break
        init=np.r_[v,v0+1e-8]
        sol=minimize(lambda x:x[3]+1e-6*dot(x[:3],x[:3]),init,
                     jac=lambda x:np.r_[2e-6*x[:3],1.],constraints=[dict(type='ineq',fun=vals,jac=jac)],
                     bounds=[(-1.5,1.5)]*3+[(0.,None)],method='SLSQP',options={'ftol':3e-10,'maxiter':60})
        if min(vals(sol.x))< -3e-6 or sol.x[3]>=v0-1e-9:break
        v=sol.x[:3]
    q=spectral(T,Y,S,v,Y+v/S[:,None])[:2]
    return v,actual0,max(float(np.max(q)),0.)

def dual_pair(T,Y,S,upper):
    # For every pair, any common center must lie in both upper ellipsoids.
    # Test a fixed separating direction, then solve the monotone scalar inequality.
    D=S[:,None]*Y;i,j=np.triu_indices(len(S),k=1)
    diff=D[i]-D[j];length=np.linalg.norm(diff,axis=1);w=unit(diff)
    a=np.minimum(1.,dot(w,T[i])**2);b=np.minimum(1.,dot(w,T[j])**2)
    lo=np.zeros(len(i));hi=np.full(len(i),max(1.,float(upper)+.02))
    for _ in range(24):
        x=.5*(lo+hi);buf=S[i]*np.sqrt(1+x-a)+S[j]*np.sqrt(1+x-b)
        bad=length>buf;lo=np.where(bad,x,lo);hi=np.where(bad,hi,x)
    k=int(np.argmax(lo));return float(lo[k]),int(i[k]),int(j[k])

def geometry(B,t):
    X,st=B.physical(t,B.pp);Z=raw(B.w,X).reshape(B.base.shape)
    I=B.base;G=I[:,:,1:3]@I[:,:,1:3].swapaxes(-1,-2)
    l=np.sqrt(G[:,:,1,1]);mu=G[:,:,0,1]/l**2;s=np.sqrt(G[:,:,0,0]-mu**2*l**2)
    T=Z[:,:,2]/l[...,None];Y=(Z[:,:,1]-mu[...,None]*Z[:,:,2])/s[...,None]
    return Z,T,Y,s

def phase_fit(B,t):
    Z,T,Y,s=geometry(B,t);vs=[];db=[];weights=[]
    for i,y in enumerate(B.y):
        if not 0.<y<ETA:continue
        v,c,e=unconstrained_ring(T[i],Y[i],s[i]);d,ia,ib=dual_pair(T[i],Y[i],s[i],c)
        vs.append(v);db.append([float(y),c,e,d,ia,ib]);weights.append(i)
    ids=np.asarray(weights);db=np.asarray(db)
    J=B.velocity[ids];w=np.sqrt(.15+db[:,1]/max(1e-7,db[:,1].max()))
    a=np.linalg.lstsq(np.vstack((J*w[:,None],.02*np.eye(NB))),np.vstack((np.asarray(vs)*w[:,None],np.zeros((NB,3)))),rcond=1e-10)[0]
    return a,db.tolist()

def prices(B,x,ts,feet):
    B.extra=x;rows=[B.prices(float(t),B.pp,feet)[0] for t in ts];c=rates(rows)
    if feet:c+=2*max(0.,max(z['ordinary'] for z in rows)-1.,1.-min(z['opposite'] for z in rows))
    return c,rows

def choose(B,x,times,dirs):
    mats=[];rhs=[]
    for t in times:
        B.extra=x;_,g,k=B.prices(t,B.pp,False);ig=np.argsort(g)[-35:];ik=np.argsort(k)[-35:];cols=[]
        h=1.e-4
        for v in dirs:
            B.extra=x+h*v;_,a,b=B.prices(t,B.pp,False)
            B.extra=x-h*v;_,c,d=B.prices(t,B.pp,False)
            cols.append(np.r_[a[ig]-c[ig],b[ik]-d[ik]]/(2*h))
        vals=np.r_[g[ig],k[ik]];J=np.zeros((len(vals),len(dirs)+2));J[:,:len(dirs)]=np.stack(cols,axis=1)
        J[:len(ig),-2]=-1;J[len(ig):,-1]=-1;mats.append(J);rhs.append(-vals)
    B.extra=x
    lp=linprog(np.r_[np.zeros(len(dirs)),1.,3.],A_ub=np.vstack(mats),b_ub=np.concatenate(rhs),
               bounds=[(-1.,1.)]*len(dirs)+[(0,None),(.985,None)],method='highs')
    return (lp.x[:-2]@dirs) if lp.success else None

def main(root,aux,out):
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    old=read('integrated-spatial-unit-tangents-and-centers-on-the-current-macro-cap.json')
    selected=read('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')['selected']
    rad=read('actual-positive-fejer-terminal-support-and-the-whole-registered-cap.json')
    if old.get('waist')!=rad.get('selected'):raise ValueError('different complete waist')
    W=Initial(root);term=Ellipses(W.p,selected['params']);mask=term.weights>0
    term.weights=term.weights[mask];term.angles=term.angles[mask]
    if old.get('waist') is not None:term=shape(W.p,term,old['waist'])
    rim=NewRim(W,term);p=np.array(old['actual_parameters']);oldc=np.array(old['turn']);sp=np.array(old['controls'])
    def discrete(n,m,z,more=()):
        yy=np.unique(np.r_[0.,.011,.047,.883,.957,.982,.9999996,(np.arange(n)+z)/n,more])
        return Centers(W,rim,yy,m,oldc,p,sp)
    B=discrete(20,87,.419);H=discrete(37,195,.613)
    held=np.unique(np.r_[np.linspace(0.,1.,17),TIMES]);x=np.zeros(DIM)
    out.mkdir(exist_ok=True);fname=out/'fitted-common-spatial-ring-velocity-windows-on-the-current-closed-cap.json'
    score,rows=prices(H,x,held,True)
    best_metric=max(v['gram'] for v in rows)
    rec=dict(parent_spatial_controls=sp.tolist(),controls=x.tolist(),steps=[],trials=[],parent=rows)
    def save():fname.write_text(json.dumps(rec))
    save()
    for k in range(5):
        B.extra=x;coeff=[];logs=[]
        for t in TIMES[1:]:
            c,d=phase_fit(B,t);coeff.append(c);logs.append(d)
        rec.setdefault('independent_per_ring_windows',[]).append(logs);save()
        dy=np.stack(coeff);all_dirs=[]
        for ax in range(3):
            for mask in (np.arange(NB)<NB//2,np.arange(NB)>=NB//2):
                a=np.zeros_like(dy);a[:,mask,ax]=dy[:,mask,ax]
                mx=np.max(abs(a))
                if mx>1e-10:all_dirs.append((a/max(1.,mx/.42)).ravel())
        for ti in range(len(TIMES)-1):
            a=np.zeros_like(dy);a[ti]=dy[ti]
            if np.max(abs(a))>1e-10:all_dirs.append((a/max(1.,np.max(abs(a))/.40)).ravel())
        if not all_dirs:break
        directions=np.stack(all_dirs)
        lp=choose(B,x,TIMES[1:],directions)
        joint=dy.ravel()/max(1.,np.max(abs(dy))/.48)
        actions=[joint]+([] if lp is None else [lp])
        trials=[]
        for j,v in enumerate(actions):
            for lam in (1.,.5,.25,.1):
                f=x+lam*v;c,_=prices(B,f,TIMES[1:],False);trials.append((c,j,lam,f))
        accepted=False;hot=[]
        for _,j,lam,f in sorted(trials,key=lambda z:z[0])[:5]:
            c,rr=prices(H,f,held,True)
            rec['trials'].append(dict(iteration=k,which=j,step=lam,score=c,terminal=rr[-1]));save()
            for m in sorted(rr,key=lambda w:max(w['focal'],w['gram']),reverse=True)[:3]:
                hot.extend([m['gram_hot'][0],m['focal_hot'][0]])
            metric=max(z['gram'] for z in rr)
            if c>=score-1e-7 or metric>=best_metric-1e-7:continue
            x=f;score=c;best_metric=metric;rec['controls']=x.tolist();rec['steps'].append(dict(iteration=k,which=j,step=lam,rows=rr));save()
            print('INTEGRATED TWO SIDED RING CENTER FIT ON THE ACTUAL COMPLETE CAP',k,score,rr[-1],flush=True);accepted=True;break
        if not accepted:break
        B=discrete(20,87,.419,np.unique(hot))
    B=discrete(45,251,.317)
    sc,rows=prices(B,x,np.unique(np.r_[np.linspace(0.,1.,23),TIMES]),True)
    # Report the strongest sampled geometric obstruction for any choice of center at a fixed ring.
    de=np.asarray(rec['independent_per_ring_windows'][-1][-1]);q=de[int(np.argmax(de[:,3]))].tolist()
    rec.update(held=rows,score=sc,terminal_two_station_window=q);save()
    print('FULL INDEPENDENT CAP AND A PAIR OF CENTER VELOCITY ELLIPSOIDS',sc,rows[-1],q,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
