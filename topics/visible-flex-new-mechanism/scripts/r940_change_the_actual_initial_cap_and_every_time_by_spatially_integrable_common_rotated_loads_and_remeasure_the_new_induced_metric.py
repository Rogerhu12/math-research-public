"""Change one initial cap and every later physical world in one common displacement with an exact finite Gram-difference pencil."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from r940_evaluate_the_actual_six_registered_position_derivatives_after_connecting_both_macro_cap_world_segments import Registered,report
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import spatial,selection,curvature,price,metrics,inverse_frame

def rot(t,end,kind):
    axis,amp=[([0.,0.,1.],1.2),([0.,1.,0.],1.5),([1.,0.,0.],-1.35),([1.,1.,1.],1.8),([0.,0.,1.],-.9)][kind]
    a=np.asarray(axis)/np.linalg.norm(axis);x,y,z=a
    K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    v=amp*np.sin(np.pi*t/(2*end))
    return np.eye(3)+np.sin(v)*K+(1-np.cos(v))*K@K

def diameter(old,coef,exact=False):
    if not exact:return old+2*np.max(np.linalg.norm(coef,axis=1))
    sq=max(sum(Fraction.from_float(float(x))**2 for x in v) for v in coef)
    scale=2**90
    numerator=sq.numerator*scale**2
    upper=isqrt(numerator//sq.denominator)
    if upper**2*sq.denominator<numerator:upper+=1
    return float(np.nextafter(float(Fraction.from_float(float(old))+2*Fraction(upper,scale)),np.inf))

def pack(x):return np.stack(((x[0,0]+x[1,1])/2,(x[0,0]-x[1,1])/2,x[0,1]))

class Bank:
    def __init__(self,reg,n,m,more):
        self.reg=reg;S=reg.S;self.end=S.extended;self.oldD=S.world.D
        parent=report(reg.Z.aux,'actual-spatial-time-exchange.json')
        sel=int(parent['selected'][-1])
        hotspots=[q for j,rr,pk in parent['audited'] if j==sel for k in ('0','1') for q in pk[k]]
        hot=np.asarray(hotspots)
        for row in hot:
            yy,uu=reg.preimage(row[1],row[2:3],row[3:4]);row[2:4]=[yy[0],uu[0]]
        self.ts=np.unique(np.r_[0.,np.linspace(0,self.end,more),reg.Z.tc,.15,S.T,np.linspace(S.T,self.end,6),hot[:,1]])
        ys=np.unique(np.r_[0.,(np.arange(n)+.34)/n,np.arange(9,512,19)/512,np.arange(1,9)/128,hot[:,2],1-4e-7]);ys=ys[ys<1]
        us=np.unique(np.r_[2*np.pi*(np.arange(m)+.21)/m,hot[:,3]])
        y,u=np.meshgrid(ys,us,indexing='ij');self.y=y.ravel();self.u=u.ravel();self.shape=y.shape
        self.base=[[] for _ in self.ts];D=[[] for _ in range(6)]
        for i in range(0,len(self.y),128):
            sl=slice(i,i+128);Y=self.y[sl];U=self.u[sl]
            P=S.patch(Y,U);phi,ep=spatial(P.sites,S,5)
            # Omit the narrow trigonometric supports: the remaining cardinal values
            # are nonnegative and sum to at most one, giving the true diameter bound.
            self.n=ep.shape[1]-27
            self.ep=ep[:,:self.n]
            for k in range(6):D[k].append(sparse.csr_matrix(phi[:,k,:self.n]))
            for j,t in enumerate(self.ts):self.base[j].extend(reg.evaluate(t,Y,U))
        self.base=np.asarray(self.base);self.D=[sparse.vstack(d,format='csr') for d in D]
        self.pole=np.stack([reg.pole(t,self.ep) for t in self.ts])
    def zero(self):return np.zeros((self.n,3))
    def jets(self,C):return np.stack([q@C for q in self.D],axis=1)
    def fields(self,hist):
        X=self.base.copy();pole=self.pole.copy();cs=self.zero()
        for k,c in hist:
            cp=self.ep@c;d=self.jets(c);cs+=c
            for j,t in enumerate(self.ts):
                R=rot(t,self.end,k)
                X[j]+=d@R.T;pole[j]+=cp@R.T
        return X,pole,cs
    def rates(self,X,poles,cs,balls,exact=False):
        D=diameter(self.oldD,cs,exact);result=[];E=[];F=[]
        L=inverse_frame(poles[0])
        for j,t in enumerate(self.ts):
            v,e,f=price(np.stack((X[0],X[j])),D/10,balls)
            T=L@poles[j];pe=max(abs(np.linalg.eigvalsh(T@T.T)-1))
            i=int(e.argmax())
            v.update(peak=max(float(pe),v['peak']),where=[float(self.y[i]),float(self.u[i])] if pe<=e[i] else [1.,0.],s=float(t))
            result.append(v);E.append(e);F.append(f)
        return result,np.asarray(E),np.asarray(F)
    def linear(self,X,poles,cs,E,F,kind,trust,target):
        n=cs.size;R0=(diameter(self.oldD,cs)/10)
        L=inverse_frame(X[0,:,1:3]);Lp=inverse_frame(poles[0])
        forms=[];rhs=[];cones=[]
        def push(A,b,cone):
            forms.append(sparse.csc_matrix(A));rhs.extend(np.asarray(b).ravel());cones.append(cone)
        def add(D,tail):return sparse.hstack((sparse.csr_matrix(D),sparse.csr_matrix(tail)),format='csr')
        def metric(T0,T1,B,O):
            # Gnew(t)-Gnew(0) is affine in the common material displacement.
            # The squared increment is equal in both actions and cancels exactly.
            def mat(T):
                a=np.einsum('id,ja->ijda',B,T)
                return (a+a.swapaxes(0,1)).reshape(2,2,n)
            dh=mat(T0);drel=mat(T1@O-T0)
            rr=T1@T1.T-np.eye(2)
            for sign in (1,-1):
                D=target*dh+sign*drel
                tail=np.zeros((3,3));tail[0,0]=-1
                push(add(-pack(D),tail),pack(target*np.eye(2)+sign*rr),clarabel.SecondOrderConeT(3))
        for j,t in enumerate(self.ts):
            O=rot(t,self.end,kind)
            if j:
                ids=selection(self,E[j],3)
                B=L[ids]@np.stack([self.D[k][ids].toarray() for k in (1,2)],axis=1)
                for t0,t1,b in zip(L[ids]@X[0,ids,1:3],L[ids]@X[j,ids,1:3],B):metric(t0,t1,b,O)
                metric(Lp@poles[0],Lp@poles[j],Lp@self.ep,O)
            # Each physical world and the changing initial cap pays the same new radius.
            ids=selection(self,F[j,-1],3)
            phi=np.stack([d[ids].toarray() for d in self.D],axis=1)
            K,f=curvature(X[j,ids],phi,R0)
            if len(f):
                km=(.985-f)/R0
                K=(K.reshape(-1,self.n,3)@O).reshape(-1,n)
                tail=np.zeros((len(f),3));tail[:,1]=.2*km;tail[:,2]=-1.
                oldU=(R0*10-self.oldD)/2
                push(add(K,tail),f+.009+.2*oldU*km,clarabel.NonnegativeConeT(len(f)))
        for i,v in enumerate(cs):
            A=sparse.csr_matrix((-np.ones(3),(np.arange(3),3*i+np.arange(3))),shape=(3,n))
            tail=np.zeros((4,3));tail[0,1]=-1
            push(add(sparse.vstack((sparse.csr_matrix((1,n)),A)),tail),np.r_[0.,v],clarabel.SecondOrderConeT(4))
        for sign in (1,-1):push(add(sign*sparse.eye(n),np.zeros((n,3))),np.full(n,trust),clarabel.NonnegativeConeT(n))
        tail=np.zeros((2,3));tail[0,1]=1;tail[1,2]=-1
        push(add(sparse.csr_matrix((2,n)),tail),[.006,0.],clarabel.NonnegativeConeT(2))
        H=sparse.diags(np.r_[np.full(n,.16),0.,0.,0.],format='csc')
        cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=100
        sol=clarabel.DefaultSolver(H,np.r_[np.zeros(n),1.,.03,.45],sparse.vstack(forms,format='csc'),np.array(rhs),cones,cfg).solve()
        if str(sol.status) not in ('Solved','AlmostSolved'):return None
        return np.asarray(sol.x[:n]).reshape(self.n,3)

def score(rows):
    peak,tip,g=metrics(rows)
    violation=max(0.,g[0]-1.,g[2]-1.000003,.999997-g[3],-g[1])
    return violation,peak,tip,g

def check_identity(B,X,kind):
    rng=np.random.default_rng(73091)
    C=rng.normal(size=B.zero().shape)/5000
    W=B.jets(C)[:,1:3];left=X[0,:,1:3];worst=0.
    for j,t in enumerate(B.ts):
        R=rot(t,B.end,kind);T=X[j,:,1:3]
        xt=T+W@R.T;x0=left+W
        rr=(xt@xt.swapaxes(1,2)-x0@x0.swapaxes(1,2))-(T@T.swapaxes(1,2)-left@left.swapaxes(1,2))
        v=(T@R-left)@W.swapaxes(1,2)
        worst=max(worst,float(abs(rr-v-v.swapaxes(1,2)).max()))
    if worst>4e-12:raise ArithmeticError(('finite common-load tensor identity',worst))
    return worst

def main(root,aux,out):
    out.mkdir(exist_ok=True)
    reg=Registered(root,aux)
    B=Bank(reg,21,29,7);hist=[];trace=[]
    X,ep,cs=B.fields(hist);rows,E,F=B.rates(X,ep,cs,True)
    identity=check_identity(B,X,0);orig=score(rows);trust=.0011
    print('TRUE CONNECTED REGISTERED PARENT AND EXACT FINITE DIFFERENCE',orig,identity,flush=True)
    for j in range(15):
        kind=j%5;v0,p0,t0,g0=score(rows)
        step=B.linear(X,ep,cs,E,F,kind,trust,max(.000001,.84*p0))
        took=False
        if step is not None:
            phi=B.jets(step);pole_step=B.ep@step
            dw=np.stack([phi@rot(t,B.end,kind).T for t in B.ts])
            dp=np.stack([pole_step@rot(t,B.end,kind).T for t in B.ts])
            for k in range(10):
                alpha=2.**-k
                Y=X+alpha*dw;P=ep+alpha*dp;c=cs+alpha*step
                r,e,f=B.rates(Y,P,c,False)
                pk=max(a['peak'] for a in r);fc=max(max(a['focal']) for a in r)
                if fc>=max(1.,g0[0])+1e-10 or pk>p0+.0002:continue
                r,e,f=B.rates(Y,P,c,True);vl,p,tip,g=score(r)
                if v0>0:
                    if vl>=v0-1e-8 or p>p0+.0002:continue
                elif vl>0 or p>=p0-1e-7:continue
                hist.append((kind,alpha*step));cs,X,ep,rows,E,F=c,Y,P,r,e,f
                DD=diameter(B.oldD,c,True)
                trace.append((j,k,DD,p,tip,g))
                np.savez_compressed(out/('full-family-moving-initial-step-%02d.npz'%len(hist)),kinds=[i for i,_ in hist],fields=[v for _,v in hist],D0_upper=DD,end=B.end)
                took=True
                print('TRUE FULL FAMILY WITH NEW INDUCED INITIAL METRIC',trace[-1],flush=True);break
        trust=min(.0016,trust*1.1) if took else max(.0001,trust*.8)
    fine=Bank(reg,49,67,19);held=[]
    X,ep,cs=fine.fields([])
    rr,_,_=fine.rates(X,ep,cs,True,True);old=score(rr);best=old[1] if old[0]==0 else np.inf;selected=None
    for j,(kind,c) in enumerate(hist):
        d=fine.jets(c);t=fine.ep@c
        for l,r in enumerate(fine.ts):
            O=rot(r,fine.end,kind);X[l]+=d@O.T;ep[l]+=t@O.T
        cs+=c
        rr,_,_=fine.rates(X,ep,cs,True,True);v,p,tip,g=score(rr);DD=diameter(fine.oldD,cs,True)
        held.append((j,v,p,tip,g,DD))
        if v==0 and p<best:
            selected=j;best=p
            np.savez_compressed(out/'selected-full-family-and-new-induced-initial-metric.npz',kinds=[i for i,_ in hist[:j+1]],fields=[v for _,v in hist[:j+1]],D0_upper=DD,end=fine.end)
    result=dict(parent=old,selected=selected,held=held,work=trace,finite_identity_error=identity,macro_end=fine.end,material_station_count=len(fine.y),time_count=len(fine.ts))
    (out/'full-common-world-moving-initial-return.json').write_text(json.dumps(result))
    print('INDEPENDENT NEW INITIAL AND ALL TRUE WORLDS',json.dumps(result),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
