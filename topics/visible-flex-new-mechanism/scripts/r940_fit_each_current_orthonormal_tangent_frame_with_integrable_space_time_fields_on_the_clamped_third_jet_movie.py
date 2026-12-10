"""Fit the local orthonormal tangent frames of the entire attained movie with integrable space-time world fields."""
from pathlib import Path
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import minimize_scalar
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import CompleteMovie,restore,transported,blend,raw,rim,FinalPair,Chart,TAU,checkpoints,metrics,price
from r940_continue_the_sixth_short_cap_movie_with_integrable_world_fields_guided_by_the_two_endpoint_orthonormal_tangent_frames import Lattice,cardinal,selection,curvature
from r940_move_the_terminal_cap_and_every_interior_phase_toward_one_initial_metric_with_the_true_waist_and_an_explicit_time_remainder import allowed

class Patch:
    def __init__(self,root,world,registered,ys,us,ts,m=6):
        M=CompleteMovie(root,world,Chart(),registered,ys,us,[0.,1.],5)
        self.M=M
        self.y,self.u,self.shape=M.y,M.u,M.shape
        info,=root.rglob('actual-third-waist-jet-collar-on-the-same-initial-metric.json')
        metadata=json.loads(info.read_text())
        if not metadata.get('held_geometry_pass',False):raise ValueError('no independently admissible whole cap waist transition')
        self.window=metadata['chosen']
        _,parent=restore(root,M)
        self.parent=parent
        self.old=M.increments(parent)
        self.ids=np.flatnonzero(M.y<=self.window[1])
        self.ts=np.unique(np.r_[ts,M.join])
        self.base=[self.position(s) for s in self.ts]
        self.L=np.linalg.inv(np.linalg.cholesky(M.left[:,1:3]@M.left[:,1:3].swapaxes(1,2)))
        kn=np.array([0.]*4+[.33,.66]+([M.join]*3 if M.join<1 else [])+[1.]*4)
        self.timebasis=BSpline(kn,np.eye(len(kn)-4),3)
        self.nt=len(kn)-5
        B=Lattice(M,world.d,m)
        self.centers=B.centers
        self.n=len(B.centers)
        y=M.y
        a,r,ry,ap=M.w
        # Keep the complete correction identically zero throughout the positive-width transported inner collar.
        lo=self.window[0]
        width=.07
        x=np.clip((y-lo)/width,0.,1.)
        h=x**3*(10+x*(-15+6*x))
        hy=30*x*x*(1-x)**2/width
        hyy=60*x*(1-x)*(1-2*x)/width**2
        rows=np.arange(len(y))*6
        raw=[B.a[rows+i].tocsr() for i in range(6)]
        def scale(v,row):return v.multiply(row[:,None]).tocsr()
        D=[scale(v,h) for v in raw]
        D[1]+=scale(raw[0],hy/a)
        D[3]+=scale(raw[0],hyy/a**2-hy*ap/a**3)+scale(raw[1],2*hy/a)
        D[4]+=scale(raw[2],hy/a)
        D[5]+=scale(raw[0],hy*ry/(a*a*r))
        self.D=D
        self.U=scale(D[1],self.L[:,0,0])+scale(D[2],self.L[:,0,1])
        self.V=scale(D[1],self.L[:,1,0])+scale(D[2],self.L[:,1,1])
        bx,dx,_=cardinal(-B.centers[:,0])
        by,dy,_=cardinal(-B.centers[:,1])
        self.pole=m*np.stack((dx*by,bx*dy))
        self.Wpole=M.poleL@self.pole

    def position(self,t):
        M=self.M
        X=M.at(t)+M.varying(self.old,t)
        if t==0:return X
        target=transported(M,M.left,t,self.ids)
        return blend(M,X,target,self.ids,*self.window,t)

    def weights(self,t):return self.timebasis(t)[1:]
    def zero(self):return np.zeros((self.nt,self.n,3))
    def add(self,C,t):
        w=self.weights(t)
        control=np.einsum('a,aij->ij',w,C)
        return np.stack([b@control for b in self.D],axis=1),control
    def at_site(self,C,t,i):
        M=self.M
        ids=np.array([i],int)
        X=M.at(t,ids)+M.varying([d[ids] for d in self.old],t)
        if t>0 and M.y[i]<=self.window[1]:
            target=transported(M,M.left,t,ids)
            class Single: pass
            sub=Single()
            sub.w=[v[ids] for v in M.w]
            sub.y=M.y[ids]
            X=blend(sub,X,target,np.array([0]),*self.window,t)
        c=np.einsum('a,aij->ij',self.weights(t),C)
        return X+np.stack([b[ids]@c for b in self.D],axis=1)

    def exchange(self,C,E,F):
        found=[]
        for j,(a,b) in enumerate(zip(self.ts[:-1],self.ts[1:])):
            mid=(a+b)/2
            for v,which in ((E,0),(F,1)):
                ia=int(v[j].argmax());ib=int(v[j+1].argmax())
                for i in {ia,ib}:
                    cap=max(v[j][i],v[j+1][i])
                    def value(t):
                        X=self.at_site(C,t,i)
                        _,e,k=price(np.stack((self.M.left[[i]],X)),self.M.r,False)
                        return float((e if which==0 else k[1])[0])
                    if value(mid)<cap-1e-4:continue
                    sol=minimize_scalar(lambda t:-value(t),bounds=(a,b),method='bounded',options={'xatol':2e-5,'maxiter':22})
                    if -sol.fun>cap+2e-7:
                        found.append((float(-sol.fun-cap),float(sol.x),which,float(self.y[i]),float(self.u[i])))
        use=sorted(found,reverse=True)[:4]
        if use:
            lookup=dict(zip(self.ts,self.base))
            self.ts=np.unique(np.r_[self.ts,[q[1] for q in use]])
            self.base=[lookup[t] if t in lookup else self.position(t) for t in self.ts]
        return use

    def evaluate(self,C,balls):
        rows=[];errs=[];foc=[]
        for t,base in zip(self.ts,self.base):
            delta,control=self.add(C,t)
            z,e,f=price(np.stack((self.M.left,base+delta)),self.M.r,balls)
            i=int(e.argmax())
            pole=self.M.poleL@self.M.pole(self.parent,t)+self.Wpole@control
            ep=float(abs(np.linalg.eigvalsh(pole@pole.T)-1).max())
            z.update(s=float(t),where=[float(self.y[i]),float(self.u[i])],pole_peak=ep)
            if ep>z['peak']:z.update(peak=ep,where=[1.,0.])
            rows.append(z);errs.append(e);foc.append(f[-1])
        return rows,errs,foc

def differential_check(P):
    rng=np.random.default_rng(71953)
    C=.003*rng.normal(size=P.zero().shape)
    t=.61
    control=np.einsum('a,aij->ij',P.weights(t),C)
    ids=np.flatnonzero((P.y>.036)&(P.y<.92))[::83]
    y,u=P.y[ids],P.u[ids]
    def values(y,u):
        r=np.sqrt(1-y)
        z=r[:,None]*np.column_stack((np.cos(u),np.sin(u)))
        m=6
        x=cardinal(m*z[:,0,None]-P.centers[None,:,0])[0]
        b=cardinal(m*z[:,1,None]-P.centers[None,:,1])[0]
        v=np.clip(y/.24,0,1)
        w=np.clip((y-P.window[0])/.07,0,1)
        mask=lambda v:v**3*(10-15*v+6*v*v)
        return (mask(v)*mask(w))[:,None]*((x*b)@control)
    h=2e-5
    X=values(y,u)
    yplus=values(y+h,u);yminus=values(y-h,u)
    uplus=values(y,u+h);uminus=values(y,u-h)
    mixed=(values(y+h,u+h)-values(y+h,u-h)-values(y-h,u+h)+values(y-h,u-h))/(4*h*h)
    num=np.stack((X,(yplus-yminus)/(2*h),(uplus-uminus)/(2*h),(yplus-2*X+yminus)/h**2,mixed,(uplus-2*X+uminus)/h**2),axis=1)
    analytic=raw([q[ids] for q in P.M.w],np.stack([v[ids]@control for v in P.D],axis=1))
    err=np.max(abs(num-analytic),axis=(0,2))
    # Use the real curvature-ratio frame of the attained endpoint for a second check, with two shrinking steps.
    us=np.unique(u)
    p=P.M.previous.p
    G=rim(p,us,P.M.end)
    checks=[]
    for step in (2e-5,1e-5,5e-6):
        A=rim(p,us+step,P.M.end)
        B=rim(p,us-step,P.M.end)
        e=[float(abs((A[j]-B[j])/(2*step)-G[j+1]).max()/(1+abs(G[j+1]).max())) for j in (2,3)]
        checks.append(e)
    if err.max()>4e-5 or max(checks[-1])>1e-4:raise ArithmeticError(('actual position/tensor basis or collar frame jet check',err,checks))
    return err.tolist(),checks

def solve(P,C,E,F,radius):
    n=C.size
    sub=np.arange(0,len(P.y),8)
    peak=max(q.max() for q in E)
    lin=np.zeros((P.nt*P.n,3))
    H=sparse.csr_matrix((P.nt*P.n,P.nt*P.n))
    rows=[];limits=[]
    def restrict(A,b,epi):
        rows.append(sparse.hstack((A,sparse.csr_matrix(np.full((len(b),1),epi))),format='csr'))
        limits.append(np.asarray(b))
    for j,t in enumerate(P.ts):
        if t==0:continue
        tw=P.weights(t)
        X=P.base[j]+P.add(C,t)[0]
        ids=np.unique(np.r_[sub,selection(P,E[j],5)])
        T=P.L[ids]@X[ids,1:3]
        S=T@T.swapaxes(1,2)
        ev,O=np.linalg.eigh(S)
        if np.min(ev)<=0:raise ArithmeticError('physical rank lost')
        # Nearest orthonormal rows in the fixed initial frame at this time and this site.
        target=(O*(1/np.sqrt(ev))[:,None,:])@O.swapaxes(1,2)@T
        weight=(.01+(E[j][ids]/max(1e-14,peak))**8)/len(ids)
        U,V=P.U[ids],P.V[ids]
        Uw=U.multiply(weight[:,None]);Vw=V.multiply(weight[:,None])
        h=(U.T@Uw+V.T@Vw).tocsr()
        H+=sparse.kron(sparse.csr_matrix(np.outer(tw,tw)),h,format='csr')
        l=Uw.T@(T[:,0]-target[:,0])+Vw.T@(T[:,1]-target[:,1])
        lin+=np.einsum('a,ij->aij',tw,l).reshape(-1,3)
        # Exact extreme eigen-directions of the current full two-by-two Gram.
        active=selection(P,E[j],4)
        tangent=P.L[active]@X[active,1:3]
        vals,vecs=np.linalg.eigh(tangent@tangent.swapaxes(1,2))
        for k,sign in ((0,-1),(1,1)):
            vec=vecs[:,:,k]
            proj=np.einsum('ni,nij->nj',vec,tangent)
            b=(P.U[active].multiply(vec[:,0,None])+P.V[active].multiply(vec[:,1,None])).tocsr()
            Vsite=sparse.hstack([b.multiply((2*sign*proj[:,i])[:,None]) for i in range(3)],format='csr')
            perm=np.arange(3*P.n).reshape(3,P.n).T.ravel()
            Vsite=Vsite[:,perm]
            restrict(sparse.kron(sparse.csr_matrix(tw[None]),Vsite,format='csr'),sign*(1-vals[:,k]),-1.)
        control=np.einsum('a,aij->ij',tw,C)
        Tp=P.M.poleL@P.M.pole(P.parent,t)+P.Wpole@control
        eig,Q=np.linalg.eigh(Tp@Tp.T)
        for k,sign in ((0,-1),(1,1)):
            ray=Q[:,k]
            row=2*sign*np.outer(ray@P.Wpole,ray@Tp).ravel()
            restrict(sparse.kron(sparse.csr_matrix(tw[None]),sparse.csr_matrix(row[None]),format='csr'),np.array([sign*(1-eig[k])]),-1.)
        foot=selection(P,F[j],4)
        phi=np.stack([b[foot].toarray() for b in P.D],axis=1)
        Xrow,rhs=curvature(X[foot],phi,P.M.r)
        if len(rhs):
            # Keep the original curvature selection gate at 0.87, with a linear working ceiling of at least the parent's actual peak.
            lim=max(.991,max(f.max() for f in F))
            restrict(sparse.kron(sparse.csr_matrix(tw[None]),sparse.csr_matrix(Xrow),format='csr'),rhs+(lim-.985),0.)
    eye=sparse.eye(n,format='csr')
    for s in (1,-1):restrict(s*eye,np.full(n,radius),0.)
    H=8*H/max(1,len(P.ts)-1)+.23*sparse.eye(H.shape[0],format='csr')
    obj=sparse.block_diag((sparse.kron(H,sparse.eye(3)),sparse.csc_matrix((1,1))),format='csc')
    A=sparse.vstack(rows,format='csc')
    b=np.concatenate(limits)
    cfg=clarabel.DefaultSettings()
    cfg.verbose=False
    cfg.max_iter=120
    sol=clarabel.DefaultSolver(sparse.triu(obj,format='csc'),np.r_[8*lin.ravel()/max(1,len(P.ts)-1),1.],A,b,[clarabel.NonnegativeConeT(len(b))],cfg).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None
    return np.asarray(sol.x[:-1]).reshape(C.shape)

def main(root,out):
    out.mkdir(exist_ok=True)
    f,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    world=FinalPair(root,f)
    z,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz')
    chart=np.load(z)['chart']
    end,join,ts,sites=checkpoints(root)
    third,=root.rglob('actual-third-waist-jet-collar-on-the-same-initial-metric.json')
    third=json.loads(third.read_text())
    def grid(n,m):
        y=np.unique(np.r_[0.,(np.arange(n)+.351)/n,np.arange(0,512,9)/512,1-5e-7,sites[:,0],third['worst']['where'][0],third['terminal']['where'][0]])
        y=y[y<1]
        u=np.unique(np.r_[TAU*(np.arange(m)+.162)/m,sites[:,1],third['worst']['where'][1],third['terminal']['where'][1]])
        return y,u
    ts0=np.unique(np.r_[np.linspace(0,1,12),ts[::5],join,third['worst']['s'],.5*(join+1)])
    M=Patch(root,world,chart,*grid(59,73),ts0)
    fd=differential_check(M)
    print('INDEPENDENT PHYSICAL DIFFERENTIALS',fd,flush=True)
    C=M.zero()
    rows,E,F=M.evaluate(C,True)
    print('FULL FIXED METRIC OF THE TRANSPORTED CAP PARENT',metrics(rows),C.shape,flush=True)
    accepted=[];history=[];time_exchange=[];trust=.0014
    for it in range(12):
        if it in (0,4,8):
            bound=M.exchange(C,E,F);time_exchange.extend(bound)
            if bound:rows,E,F=M.evaluate(C,True)
        d=solve(M,C,E,F,trust)
        moved=False
        if d is not None:
            for k in range(9):
                new=C+2.**-k*d
                rr,ee,ff=M.evaluate(new,False)
                pk=max(q['peak'] for q in rr)
                old,_,guard=metrics(rows)
                if pk>=old-2e-8 or max(f.max() for f in ff)>max(.996,guard[0])+1e-9:continue
                rr,ee,ff=M.evaluate(new,True)
                if not allowed(metrics(rr)[2],guard,.996):continue
                C,rows,E,F=new,rr,ee,ff
                accepted.append(C.copy())
                np.savez_compressed(out/('actual-stiefel-cap-time-step-%02d.npz'%len(accepted)),coeff=C,centers=M.centers,times=M.timebasis.t,window=M.window,tstop=end)
                history.append((it,k,metrics(rows)))
                print('ACCEPTED INTEGRABLE SPACE-TIME UPDATE',history[-1],flush=True)
                moved=True
                break
        trust=np.clip(trust*(1.20 if moved else .45),.000015,.0024)
    fine=Patch(root,world,chart,*grid(109,127),np.unique(np.r_[ts,M.ts,third['phases'],np.linspace(0,1,23)]))
    baseline,_,_=fine.evaluate(fine.zero(),True)
    best=metrics(baseline)[0]
    selected=None;checks=[]
    for j,c in enumerate(accepted):
        cur,_,_=fine.evaluate(c,True)
        p,tip,g=metrics(cur)
        checks.append((p,tip,g))
        if p<best and allowed(g,metrics(baseline)[2],.997):
            selected=j;best=p
            np.savez_compressed(out/'selected-local-frames-full-cap-movie.npz',coeff=c,centers=fine.centers,times=fine.timebasis.t,window=fine.window,tstop=end)
    result=dict(parent=metrics(baseline),held=checks,selected=selected,work=history,new_time_peaks=time_exchange,actual_differentials=fd,m=6,window=M.window,tstop=end)
    (out/'actual-local-frames-full-cap-movie.json').write_text(json.dumps(result))
    print('INDEPENDENT PHYSICAL MOVIE',json.dumps(result),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
