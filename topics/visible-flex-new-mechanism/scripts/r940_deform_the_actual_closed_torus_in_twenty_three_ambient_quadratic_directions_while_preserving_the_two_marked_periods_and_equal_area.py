"""Use actual quadratic ambient deformations of the closed torus to release curvature while keeping both marked periods and equal area."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import geometry as E
from harm_world import Periods
from affine_prior import baseworld,matrix,D,radius
from joint_all import signed_witness
from parallel_affine import tr
from forward_material import interpolate,inverse

S=np.zeros((23,3,3));S[:5]=D
HESS=np.zeros((23,3,3,3))
pairs=[(i,j) for i in range(3) for j in range(i,3)]
for k in range(3):
    for a,(i,j) in enumerate(pairs):
        HESS[5+6*k+a,k,i,j]=HESS[5+6*k+a,k,j,i]=1.

def vector(x,m):
    return np.einsum('...ij,...j->...i',m,x,optimize=True)
def norm(v):
    return np.linalg.norm(v,axis=-1)
def quad(data,T):
    return np.einsum('pki,rij,pnj->pknr',T,data,T,optimize=True)
def prepare(W,coeff,J=None):
    T=W[:,1:3];X=W[:,0]
    N=np.cross(T[:,0],T[:,1]);N/=norm(N)[:,None]
    B=np.einsum('pa,pija->pij',N,W[:,[3,4,4,5]].reshape(-1,2,2,3))
    shape=B@np.linalg.inv(T@tr(T))
    L=np.linalg.cholesky(matrix(coeff[:5]));h=coeff[5]
    nh=N@np.linalg.inv(L.T);den=norm(nh)
    tangent=(T-h*shape@T)@L
    second=(B-h*shape@B)/den[:,None,None]
    if J is not None:
        k=np.linalg.inv(J);tangent=tr(k)@tangent;second=tr(k)@second@k
    return ((X+h*N)@L,tangent,nh/den[:,None],second)

def warped(c,base,geometry=False):
    x,T,n,B=base
    aff=np.eye(3)+np.tensordot(c,S,axes=1)
    Hess=np.tensordot(c,HESS,axes=1)
    V=np.einsum('dij,pj->pdi',Hess,x,optimize=True)
    A=aff+V;Y=x@aff.T+.5*vector(x,V);Ty=T@tr(A)
    if not geometry:return Y,Ty
    ai=np.linalg.inv(A);nn=vector(n,tr(ai));alpha=norm(nn);nn/=alpha[:,None]
    curv=B/alpha[:,None,None]+np.einsum('pd,pkld->pkl',nn,quad(Hess,T))
    return Y,Ty,nn,curv,ai,alpha,Hess

def variations(x):
    """All exact trial displacements and gradients at the selected current points."""
    hh=np.einsum('kdij,pj->pkdi',HESS,x,optimize=True)
    dy=np.einsum('pkdi,pi->pkd',S[None]+.5*hh,x)
    return dy,hh+S[None]

class Station:
    def __init__(self,w,C,t,coeff,K,g,ig,gg,mg):
        self.sh=ig.shape;self.integ=prepare(baseworld(w,C,t,ig),coeff)
        self.geometry=prepare(baseworld(w,C,t,gg),coeff)
        x,J=inverse(interpolate(K,t),mg.y)
        W=E.Basis(x,81,73,2).jets(w.controls(t)[0])+E.Basis(x,8,10,2).jets((E.hats(t)@C)[:240].reshape(8,10,3))
        self.material=prepare(W,coeff,J)
        tensor=E.Basis(mg.y,81,73,0).jets(g)[:,0]
        self.R=np.linalg.inv(np.linalg.cholesky(tensor[:,[0,1,1,2]].reshape(-1,2,2)))

    def periods(self,c,loads):
        _,T=warped(c,self.integ)
        p=Periods(T.reshape(*self.sh,2,3))
        H=p.H;det=np.sqrt(np.linalg.det(H));ai=p.inverse
        v=np.array([np.log(H[0,0]/det),H[0,1]/det]);area=p.density.mean()
        if not loads:return v,area
        mat=(np.diag([1/H[0,0],0])-.5*np.linalg.inv(H),np.array([[0.,.5],[.5,0.]])/det-.5*v[1]*np.linalg.inv(H))
        x,t,_,_=self.integ;rows=[]
        for m in (*mat,None):
            if m is None:stress=.5*p.density[...,None,None]*ai/area
            else:
                z=p.D@m@tr(p.D)
                stress=p.density[...,None,None]*(.5*np.einsum('...ij,...ij->...',z,ai)[...,None,None]*ai-ai@z@ai)
            force=2*tr(T)@stress.reshape(-1,2,2)@t/p.density.size
            rows.append(np.einsum('di,kdi->k',force.sum(axis=0),S)+np.einsum('dij,kdij->k',np.einsum('pdi,pj->dij',force,x,optimize=True),HESS))
        return v,area,np.array(rows)

    def state(self,c,A0,loads=True):
        h,area,J=self.periods(c,True);s=np.sqrt(A0/area)
        x,t,n,B=self.geometry;Y,T,N,II,ai,alpha,hess=warped(c,self.geometry,True)
        Q=np.linalg.inv(np.linalg.cholesky(T@tr(T)));kap,ev=np.linalg.eigh(Q@II@tr(Q))
        idx=np.arange(len(Y));l=np.argmax(abs(kap),axis=1);f=radius*abs(kap[idx,l])/s
        tree=cKDTree(Y*s)
        aa=[];bb=[]
        for sig in (-1,1):
            _,near=tree.query(Y*s+sig*radius*N,k=8)
            a=idx.repeat(8);b=near.ravel();ok=a!=b;aa.append(a[ok]);bb.append(b[ok])
        a=np.concatenate(aa);b=np.concatenate(bb);ch=Y[b]-Y[a];nd=(N[a]*ch).sum(1)
        lens=(ch*ch).sum(1);ball=2*radius*abs(nd)/(s*lens)
        mx,mt=warped(c,self.material);lm,uv=np.linalg.eigh(self.R@(s*s*mt@tr(mt))@tr(self.R));err=abs(lm-1)
        out=dict(H=h,area=area,scale=s,J=J,focal=float(f.max()),ball=float(ball.max()),metric=float(err.max()),marks=s*mx)
        if not loads:return out
        ff=np.argsort(f)[-55:];kk=np.argsort(ball)[-100:]
        def shape_rows(ids):
            _,dA=variations(x[ids]);q=N[ids]
            dw=-np.einsum('pdi,pkji,pj->pkd',tr(ai[ids]),dA,q,optimize=True)
            logalp=np.einsum('pd,pkd->pk',q,dw)
            return dw-logalp[:,:,None]*q[:,None],logalp,dA
        dN,la,dA=shape_rows(ff)
        d=np.einsum('pji,pj->pi',Q[ff],ev[ff,:,l[ff]])
        tau=np.einsum('pi,pij->pj',d,t[ff]);tphys=np.einsum('pi,pij->pj',d,T[ff])
        b0=np.einsum('pi,pij,pj->p',d,B[ff],d)/alpha[ff]
        ht=np.einsum('pi,dij,pj->pd',tau,hess,tau,optimize=True)
        dt=np.einsum('pi,pkdi->pkd',tau,dA,optimize=True)
        db=-b0[:,None]*la+np.einsum('pkd,pd->pk',dN,ht)+np.einsum('pd,pi,kdij,pj->pk',N[ff],tau,HESS,tau,optimize=True)
        cur=kap[ff,l[ff]]
        fr=f[ff,None]*(db/cur[:,None]-2*np.einsum('pd,pkd->pk',tphys,dt)+.5*J[2])
        aa,bb=a[kk],b[kk];dN,_,_=shape_rows(aa)
        vv=variations(x[bb])[0]-variations(x[aa])[0]
        br=ball[kk,None]*((np.einsum('pkd,pd->pk',dN,ch[kk])+np.einsum('pd,pkd->pk',N[aa],vv))/nd[kk,None]-2*np.einsum('pd,pkd->pk',ch[kk],vv)/lens[kk,None]+.5*J[2])
        ia,il=np.unravel_index(np.argsort(err.ravel())[-60:],err.shape)
        d=np.einsum('pji,pj->pi',self.R[ia],uv[ia,:,il]);tau=np.einsum('pi,pij->pj',d,self.material[1][ia])
        tt=np.einsum('pi,pij->pj',d,mt[ia]);delta=np.einsum('pkdi,pi->pkd',variations(self.material[0][ia])[1],tau,optimize=True)
        mr=np.sign(lm[ia,il]-1)[:,None]*(2*s*s*np.einsum('pd,pkd->pk',tt,delta)-lm[ia,il,None]*J[2])
        return out,np.r_[f[ff],ball[kk]],np.vstack((fr,br)),err[ia,il],mr


def fit_period(st,c,H0):
    for _ in range(6):
        h,a,J=st.periods(c,True);res=h-H0
        if max(abs(res))<4e-11:break
        step=np.linalg.lstsq(J[:2],-res,rcond=1e-11)[0]
        for u in (1.,.5,.25,.125,.0625):
            q=c+u*step
            if max(abs(q))>.08:continue
            v,_=st.periods(q,False)
            if max(abs(v-H0))<max(abs(res)):c=q;break
        else:break
    return c

def optimize(st,c,H0,A0):
    q,prices,gr,me,mr=st.state(c,A0)
    high=prices.max();geometry=high>.9973
    obj,load,gate,rows,limit=(prices,gr,me,mr,q['metric']+.012) if geometry else (me,mr,prices,gr,max(.9978,high+.00001))
    n=len(c)
    cons=np.vstack((np.c_[load,-np.ones(len(load))],np.c_[rows,np.zeros(len(gate))]))
    eq=np.c_[q['J'][:2],np.zeros(2)]
    bounds=[(max(-.009,-.045-x),min(.009,.045-x)) for x in c]+[(0,2.)]
    sol=linprog(np.r_[np.zeros(n),1.],A_ub=cons,b_ub=np.r_[-obj,limit-gate],A_eq=eq,b_eq=H0-q['H'],bounds=bounds,method='highs')
    if not sol.success:return c,None
    for alpha in (1.,.5,.25,.125,.0625,.03125):
        z=fit_period(st,c+alpha*sol.x[:n],H0);out=st.state(z,A0,False);p=max(out['focal'],out['ball'])
        if max(abs(out['H']-H0))>1e-9:continue
        if geometry and (p>=high-2e-6 or out['metric']>limit+1e-7):continue
        if not geometry and (p>limit+1e-7 or out['metric']>=q['metric']-1e-5):continue
        return z,[bool(geometry),alpha,float(p),out['metric']]
    return c,None

def check(st,c,A0):
    r=np.random.default_rng(913).normal(size=len(c));r/=norm(r)
    q,g,gr,e,er=st.state(c,A0)
    raw=np.r_[q['J']@r,gr[np.argmax(g)]@r,er[np.argmax(e)]@r]
    tests=[]
    for h in (2e-6,3e-7):
        v=[]
        for a in (-h,h):
            z=st.state(c+a*r,A0,False)
            v.append(np.r_[z['H'],np.log(z['area']),max(z['focal'],z['ball']),z['metric']])
        tests.append(abs((v[1]-v[0])/(2*h)-raw).tolist())
    if max(np.min(tests,axis=0))>1.2e-4:raise ValueError('actual quadratic shape derivative '+str(tests))
    return tests

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    K=np.fromfile(p/'complete-forward-area-shear-material-charts.bin','<f8').reshape(69,81,73,3)
    g=np.fromfile(p/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(81,73,3)
    prior=np.load(p/'complete-shape-first-offset-affinities.npz')
    prev=json.loads((p/'complete-geometry-first-period-and-area-physical-stations.json').read_text())
    h=np.asarray(prev['held']);work=np.asarray(prev['work'])
    # Lift genuine worst final-geometry phases as well as a regular set of stations.
    bad=np.argsort(np.maximum(h[:,3],h[:,4]))[-5:]
    chosen=np.unique(np.r_[np.arange(13)/12,h[bad,0],0.,1.])
    g0=(E.grid(79,87,.179),E.grid(97,107,.241),E.grid(43,51,.283))
    gv=(E.grid(109,119,.273),E.grid(135,147,.313),E.grid(49,57,.283))
    base=np.stack([np.interp(chosen,prior['times'],prior['coeff'][:,j]) for j in range(6)],axis=1)
    c=np.zeros(23);initial=[];refined=[];held=[];allc=[];hist=[];fd=[]
    for i,t in enumerate(chosen):
        st=Station(w,C,t,base[i],K,g,*g0)
        if i==0:H0,A0=st.periods(c,False)
        if i==len(chosen)//2:fd=check(st,np.zeros(23),A0)
        raw=st.state(np.zeros(23),A0,False)
        initial.append([t,*raw['H'],raw['focal'],raw['ball'],raw['metric']])
        if i:
            starts=[fit_period(st,v,H0) for v in (c,np.zeros(23))]
            def rank(v):
                o=st.state(v,A0,False);return max(.997,max(o['focal'],o['ball']))+.001*o['metric']
            c=min(starts,key=rank)
            steps=[]
            for it in range(6):
                c,rec=optimize(st,c,H0,A0)
                if rec is None:break
                steps.append(rec)
        else:steps=[]
        out=st.state(c,A0,False);allc.append(c.copy());hist.append(steps)
        refined.append([t,*out['H'],out['focal'],out['ball'],out['metric']])
        print('quadratic whole shape and positive material chart',i,initial[-1],refined[-1],steps,flush=True)
        np.savez_compressed(o/'ambient-quadratic-physical-torus-and-periods.npz',times=chosen[:i+1],coeff=allc,base=base[:i+1])
    heldtimes=np.unique(np.r_[chosen,(chosen[1:]+chosen[:-1])/2])
    for t in heldtimes:
        c=np.array([np.interp(t,chosen,np.asarray(allc)[:,j]) for j in range(23)])
        b=np.array([np.interp(t,prior['times'],prior['coeff'][:,j]) for j in range(6)])
        st=Station(w,C,t,b,K,g,*gv)
        if t==0:HH,AA=st.periods(c,False)
        q=st.state(c,AA,False);held.append([t,*q['H'],q['focal'],q['ball'],q['metric']])
        if t==0:start=q['marks']
        if t==1:motion=[signed_witness(start,q['marks'],sg)['lower']/2.66478 for sg in (1,-1)]
    def describe(rows):
        a=np.asarray(rows);return dict(H_range=np.ptp(a[:,1:3],axis=0).tolist(),focal_ball_metric=a[:,3:6].max(axis=0).tolist())
    report=dict(initial=describe(initial),updated=describe(refined),independent=describe(held),signed_motion=motion,
                actual_directional_derivative_errors=fd,total_steps=sum(map(len,hist)),initial_rows=initial,work_rows=refined,held_rows=held,history=hist)
    (o/'true-ambient-quadratic-torus-audit.json').write_text(json.dumps(report,indent=1,default=lambda value:value.item()))
    print('complete independent quadratic geometry and common tensor', {k:v for k,v in report.items() if k not in ('initial_rows','work_rows','held_rows','history')},flush=True)
if __name__=='__main__':main()
