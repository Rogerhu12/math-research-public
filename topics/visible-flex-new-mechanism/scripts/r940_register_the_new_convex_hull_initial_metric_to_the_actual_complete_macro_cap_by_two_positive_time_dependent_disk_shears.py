"""Use the actual induced initial metric on both sides of a material diffeomorphism."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import numpy as np
from scipy.interpolate import BSpline, RectBivariateSpline
from scipy.optimize import linprog
from r940_move_the_actual_initial_cap_inside_its_original_convex_hull_and_corotate_the_same_integrable_displacement_through_the_entire_movie import (
    NR, NU, NM, NK, ETA, TAU, raw, Worlds, read_state, anchors)
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import time_row
LFT=.006
WIDTH=ETA-LFT
TIMES=np.linspace(0.,1.,7)
nr=NR+6
kn=np.r_[np.zeros(6),np.linspace(0.,1.,nr-4)[1:-1],np.ones(6)]
rs=BSpline(kn,np.eye(nr)[:,3:-3],5)
us=BSpline.basis_element(np.arange(7),extrapolate=False)
DY=np.array([5/(WIDTH*(kn[i+6]-kn[i+1])) for i in range(nr-1)])
def basis(x,v,full=False):
    y=(x-LFT)/WIDTH;mask=(y>0.)&(y<1.)
    a=[rs(np.clip(y,0.,1.),nu=i)*mask[:,None]/WIDTH**i for i in range(3 if full else 2)]
    d=(v[:,None]*NU-np.arange(NU)+NU/2)%NU-NU/2
    b=[np.nan_to_num(us(d+3,nu=i),nan=0.)*NU**i for i in range(3 if full else 2)]
    return [np.einsum('ni,nj->nij',a[i],b[j]).reshape(-1,NM)
            for i,j in (((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)) if full else ((0,0),(1,0),(0,1)))]

def shear(x,v,c):
    a,b=c
    A=basis(x,v);Y=x+A[0]@a;B=basis(Y,v,True)
    by=B[1]@b;ay=1+A[1]@a;av=A[2]@a
    V=v+B[0]@b
    J=np.stack((ay,av,by*ay,1+B[2]@b+by*av),axis=1).reshape(-1,2,2)
    return Y,V,J,A,B

def pdot(a,b):return np.einsum('ni,ni->n',a,b)
def sy(a,b):
    h=a@b.swapaxes(-1,-2)
    return h+h.swapaxes(-1,-2)
def forms(z):
    T=z[:,1:3];G=T@T.swapaxes(-1,-2)
    return G,np.stack((sy(z[:,[3,4]],T),sy(z[:,[4,5]],T)),axis=1)
def angular_units(z):
    return z*np.array([1.,1.,TAU,1.,TAU,TAU**2])[None,:,None]

class InitialMetric:
    def __init__(self,W,c):
        self.W=W;self.c=c;self.q=np.einsum('mj,mjk->mk',c,anchors(W));self.d=c.sum(axis=1)
    def actual(self,y,v):
        zz,_,w=self.W.world(y,TAU*v);z=angular_units(raw(w,zz))
        if not self.c.any():return forms(z)
        B=basis(y,v,True);d=np.stack([q@self.d for q in B],axis=1)
        U=np.stack([q@self.q for q in B],axis=1)-d[:,:,None]*z[:,0,None,:]
        U[:,1:]-=d[:,0,None,None]*z[:,1:]
        U[:,3]-=2*d[:,1,None]*z[:,1];U[:,4]-=d[:,1,None]*z[:,2]+d[:,2,None]*z[:,1]
        U[:,5]-=2*d[:,2,None]*z[:,2]
        return forms(z+U)
    def setup(self):
        y=np.linspace(0.,ETA+.002,113);v=np.arange(193)/193
        Y,V=np.meshgrid(y,v,indexing='ij');g=self.actual(Y.ravel(),V.ravel())[0]
        L=np.linalg.cholesky(g);f=np.stack((np.log(L[:,0,0]),L[:,1,0],np.log(L[:,1,1])),axis=1).reshape(len(y),len(v),3)
        vv=np.r_[v[-4:]-1,v,v[:4]+1]
        self.sp=[RectBivariateSpline(y,vv,np.c_[f[:,-4:,i],f[:,:,i],f[:,:4,i]],s=0) for i in range(3)]
    def approx(self,x,v):
        # Only the active annulus is sampled here. Cholesky coordinates keep the interpolant positive.
        z=[np.stack([s.ev(x,v%1,dx=a,dy=b) for s in self.sp],axis=1) for a,b in ((0,0),(1,0),(0,1))]
        a,b,c=z[0].T;a=np.exp(a);c=np.exp(c);L=np.zeros((len(a),2,2));L[:,0,0]=a;L[:,1,0]=b;L[:,1,1]=c
        grad=[]
        for j in (1,2):
            D=np.zeros_like(L);D[:,0,0]=a*z[j][:,0];D[:,1,0]=z[j][:,1];D[:,1,1]=c*z[j][:,2]
            grad.append(sy(D,L))
        return L@L.swapaxes(-1,-2),np.stack(grad,axis=1)

def min_derivative(c):
    # Every coefficient and knot in these two lower bounds is its exact stored binary value.
    f=Fraction.from_float;w=f(ETA)-f(LFT);a,b=c.reshape(2,NR,NU)
    a=np.pad(a,((3,3),(0,0)));lo1=Fraction(1);lo2=Fraction(1)
    for i in range(nr-1):
        q=5/(w*(f(float(kn[i+6]))-f(float(kn[i+1]))))
        for j in range(NU):
            lo1=min(lo1,1+q*(f(float(a[i+1,j]))-f(float(a[i,j]))))
    for i in range(NR):
        for j in range(NU):
            lo2=min(lo2,1+NU*(f(float(b[i,(j+1)%NU]))-f(float(b[i,j]))))
    return lo1,lo2

class Grid:
    def __init__(self,W,rim,table,phi,hull,rule,metric,y,n):
        self.W=Worlds(W,rim,table,phi,y,n);self.W.set(hull,rule);self.ref=metric
        self.y=self.W.xy;self.v=self.W.uu/TAU;self.active=(self.y>LFT)&(self.y<ETA)
        self.H=forms(angular_units(self.W.a+self.W.du))[0];self.G={}
    def state(self,t,c,genuine=False,ids=None):
        if t not in self.G:
            T=angular_units(self.W.physical(t))[:,1:3];self.G[t]=T@T.swapaxes(-1,-2)
        if ids is None:ids=np.arange(len(self.y))
        y=self.y[ids];v=self.v[ids];Y,V,J,A,B=shear(y,v,c)
        active=self.active[ids];H=self.H[ids].copy();grad=np.zeros((len(y),2,2,2))
        if active.any() and (not genuine or np.any(c)):
            H[active],grad[active]=(self.ref.actual if genuine else self.ref.approx)(Y[active],V[active])
        K=J.swapaxes(-1,-2)@H@J
        inv=np.linalg.inv(np.linalg.cholesky(K));eig,E=np.linalg.eigh(inv@self.G[t][ids]@inv.swapaxes(-1,-2))
        vec=inv.swapaxes(-1,-2)@E
        return eig,vec,H,grad,J,A,B
    def prices(self,t,c,genuine=False):
        eig=self.state(t,c,genuine)[0];err=abs(eig-1);i,k=np.unravel_index(err.argmax(),err.shape)
        return dict(t=float(t),error=float(err[i,k]),eig=float(eig[i,k]),native=[float(self.y[i]),float(self.v[i])])

def active_rows(grid,t,c,ids):
    eig,vec,H,grad,J,A,B=grid.state(t,c,False,ids);c1=c[1]
    by=B[1]@c1;byy=B[3]@c1;byv=B[4]@c1
    rows=[]
    for k in (0,1):
        e=vec[:,:,k];p=(J@e[:,:,None])[:,:,0];h=(H@p[:,:,None])[:,:,0]
        mu=np.einsum('ni,nkij,nj->nk',p,grad,p)
        de=A[1]*e[:,0,None]+A[2]*e[:,1,None]
        ra=(mu[:,0]+mu[:,1]*by+2*h[:,1]*(byy*p[:,0]+byv*e[:,1]))[:,None]*A[0]+2*(h[:,0]+h[:,1]*by)[:,None]*de
        rb=mu[:,1,None]*B[0]+2*h[:,1,None]*(B[1]*p[:,0,None]+B[2]*e[:,1,None])
        rows.append(-eig[:,k,None]*np.c_[ra,rb])
    return eig,np.stack(rows,axis=1)

def slope_rows():
    eye=np.eye(NM).reshape(NR,NU,NM);pad=np.pad(eye,((3,3),(0,0),(0,0)))
    a=(np.diff(pad,axis=0)*DY[:,None,None]).reshape(-1,NM);b=(NU*(np.roll(eye,-1,axis=1)-eye)).reshape(-1,NM)
    return np.block([[a,np.zeros_like(a)],[np.zeros_like(b),b]])
SLOPE=slope_rows()

def proposal(grid,t,c,trust,kept):
    eig=grid.state(t,c)[0];pk=np.max(abs(eig-1),axis=1)
    ids=np.unique(np.r_[np.argsort(pk)[-125:],np.arange(0,len(eig),max(1,len(eig)//130)),kept])
    ids=ids.astype(int);ids=ids[grid.active[ids]]
    eig,J=active_rows(grid,t,c,ids);A=J.reshape(-1,2*NM);b0=(eig-1).ravel()
    rows=np.vstack((np.c_[A,-np.ones(len(A))],np.c_[-A,-np.ones(len(A))],np.c_[-SLOPE,np.zeros(len(SLOPE))]))
    rhs=np.r_[-b0,b0,.87+SLOPE@c.ravel()]
    lp=linprog(np.r_[np.zeros(2*NM),1.],A_ub=rows,b_ub=rhs,bounds=[(-trust,trust)]*(2*NM)+[(0,None)],method='highs')
    if not lp.success:return np.zeros_like(c),[]
    return lp.x[:-1].reshape(c.shape),ids[np.argsort(pk[ids])[-40:]].tolist()

def at(t,c):
    j,v=time_row(float(t),TIMES);return (1-v)*c[j]+v*c[j+1]
def scan(g,tt,c,genuine=False):
    rows=[g.prices(float(t),at(t,c),genuine) for t in tt]
    return max(x['error'] for x in rows),rows
def check(g):
    rng=np.random.default_rng(73113)
    ids=np.flatnonzero(g.active)[::max(1,g.active.sum()//73)]
    c=.00025*rng.normal(size=(2,NM));v=rng.normal(size=c.shape);v/=np.linalg.norm(v)
    eig,J=active_rows(g,.693,c,ids);h=2e-6
    fd=(g.state(.693,c+h*v,False,ids)[0]-g.state(.693,c-h*v,False,ids)[0])/(2*h)
    a=np.einsum('nik,k->ni',J,v.ravel());distinct=(eig[:,1]-eig[:,0])>1.e-5
    err=float(np.max(abs(fd[distinct]-a[distinct])/(1+abs(a[distinct]))))
    if err>3e-5:raise ArithmeticError(('actual two-shear generalized-eigenvalue derivative',err))
    e0=g.state(.693,c,False,ids)[0];e1=g.state(.693,c,True,ids)[0]
    return dict(differential=err,metric_interpolation=float(np.max(abs(e0-e1))))

def main(root,aux,out):
    W,rim,table,phi=read_state(root,aux)
    f,=aux.rglob('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    last=json.loads(f.read_text());hull=np.asarray(last['coeff']);rule=last['rule']
    # The earlier two physical changes introduced a new initial metric. Compare them with the untouched
    # initial surface on exactly the independently sampled native coordinates before selecting the input.
    from r940_move_the_actual_initial_cap_inside_its_original_convex_hull_and_corotate_the_same_integrable_displacement_through_the_entire_movie import cost
    yy=np.unique(np.r_[0.,.006,.032,.26,.41,.527,.72,.874,.94,.973,.982,.9999996,(np.arange(63)+.389)/63])
    measure=Worlds(W,rim,table,phi,yy,197);tt=np.unique(np.r_[np.linspace(0.,1.,25),table['time']])
    identity=([0.,0.,1.],0.);zero=np.zeros_like(hull)
    old=cost(measure,zero,identity,tt,True)
    rr=last['independent'];ng=max(q['gram'] for q in rr);nk=max(q['focal'] for q in rr)
    new=ng+3*max(0.,nk-.994)+2*max(0.,-min(q['mirror'] for q in rr))+2*max(0.,max(q['ordinary'] for q in rr)-1.,1.-min(q['opposite'] for q in rr))
    chosen='convex';side=[list(old[:3]),[new,ng,nk]]
    if old[0]<=new:chosen='original';hull=zero;rule=identity
    print('BOTH PHYSICAL PARENTS ON THE IDENTICAL INDEPENDENT STATIONS',side,chosen,flush=True)
    del measure;phi.cache.clear()
    yprobe=np.unique(np.r_[table['y'],.981,.982,.983,.987,.99,.995,.999,.9997]);yprobe=yprobe[(yprobe<1)&(yprobe>=0)]
    probe=Worlds(W,rim,table,phi,yprobe,51);probe.set(hull,rule);z=probe.a+probe.du
    n=np.cross(z[:,1],z[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
    knor=(pdot(n,z[:,5])/pdot(z[:,2],z[:,2])).reshape(len(yprobe),-1)
    cap=z[probe.xy>=.982,0];cap=cap-cap.mean(axis=0);_,_,axes=np.linalg.svd(cap,full_matrices=False)
    polar=dict(plane_residual=float(abs(cap@axes[-1]).max()),latitude_normal_curvature_extrema=[
        [float(y),float(a.min()),float(a.max())] for y,a in zip(yprobe,knor)])
    print('ACTUAL POLAR PATCH AND LATITUDE NORMAL CURVATURE AT ALL TABLE INTERFACES',polar,flush=True)
    del probe;phi.cache.clear();target=InitialMetric(W,hull);target.setup()
    def grid(n,m,s):
        ys=np.unique(np.r_[0.,.006,.034,.25,.417,.628,.876,.951,.970,.982,.9999996,(np.arange(n)+s)/n])
        return Grid(W,rim,table,phi,hull,rule,target,ys,m)
    B=grid(26,89,.491);H=grid(34,113,.537);c=np.zeros((len(TIMES),2,NM))
    ts=np.unique(np.r_[np.linspace(0.,1.,19),TIMES,table['time']])
    audit=check(B);print('MATERIAL DIFFERENTIAL AND DIRECT INITIAL METRIC COMPARISON',audit,flush=True)
    obj,rows=scan(H,ts,c);truth,exact=scan(B,TIMES,c,True)
    out.mkdir(exist_ok=True);file=out/'positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json'
    rec=dict(hull_nonzero=bool(np.any(hull)),world_rule=rule,chosen=chosen,same_mesh_parents=side,polar=polar,initial_exact=exact,baseline_held=rows,checks=audit,
             time=TIMES.tolist(),coeff=c.tolist(),steps=[],trials=[])
    def save():file.write_text(json.dumps(rec))
    save();print('ACTUAL INDUCED INITIAL CAP METRIC AND IDENTITY MATERIAL MAP',obj,truth,exact[-1],flush=True)
    trust=.019;kept=[[] for t in TIMES]
    for it in range(14):
        d=np.zeros_like(c)
        for j,t in enumerate(TIMES[1:],start=1):d[j],kept[j]=proposal(B,float(t),c[j],trust,kept[j])
        tests=[]
        for al in (1.,.5,.25,.125,.0625):
            cand=c+al*d
            mins=[min_derivative(z) for z in cand]
            if min(min(z) for z in mins)<=Fraction(1,10):continue
            v,rs=scan(H,ts,cand);rec['trials'].append([it,al,v])
            if v<obj-1e-6:tests.append((v,al,cand))
        accepted=False
        for val,alpha,cand in sorted(tests,key=lambda q:q[0])[:2]:
            # Actual newly induced target, sampled directly on a second bank. Never accept on splines alone.
            real,rr=scan(B,TIMES,cand,True)
            if real>=truth-1e-6:continue
            c=cand;obj=val;truth=real;accepted=True
            lo=[min_derivative(z) for z in c]
            item=dict(i=it,alpha=alpha,held=val,actual=real,actual_rows=rr,axis_minima=[[str(a),str(b)] for a,b in lo])
            rec['steps'].append(item);rec['coeff']=c.tolist();save()
            print('ACCEPTED ACTUAL INITIAL METRIC ON THE POSITIVE TWO-SHEAR MATERIAL DISK',it,alpha,obj,truth,flush=True)
            break
        if accepted:trust=min(.026,trust*1.15)
        else:
            trust*=.47;save()
            if trust<.00065:break
    phi.cache.clear()
    F=grid(45,127,.399);tt=np.unique(np.r_[np.linspace(0.,1.,23),table['time'],TIMES])
    final,rr=scan(F,tt,c,True);phi.cache.clear()
    rec.update(independent=rr,independent_error=final);save()
    print('INDEPENDENT TRUE INITIAL FIRST FORM AGAINST ALL THREE REGISTERED PHYSICAL GRAM ENTRIES',final,rr[-1],
          'GLOBAL EXACT POSITIVE FACTORS',min(float(min(min_derivative(z))) for z in c),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
