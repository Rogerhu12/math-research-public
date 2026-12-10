"""A complementary spatial primitive along meridians, with a common translated polar patch."""
import json
import sys
from math import comb
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from r940_delay_the_actual_marked_cap_at_each_material_depth_and_restore_its_full_closed_spatial_angular_tangent import (
    Delay,Initial,NewRim,Ellipses,shape,TAU,R,raw,normalized,rates,dot,magnitude,projected,outer,EYE,matvec)

LO=.006
HI=.973
KN=np.array([0.,.25,.50,.75,1.])
NC=7
MODES=[(0,0)]+[(k,i) for k in (1,2,3,4,6,8) for i in (0,1)]
DEG=5
NF=(DEG+1)*len(MODES)

def time_weights(t):
    j=np.clip(np.searchsorted(KN,t,side='right')-1,0,len(KN)-2)
    a=(t-KN[j])/(KN[j+1]-KN[j]);w=np.zeros(len(KN));w[j:j+2]=[1-a,a]
    return w[1:]

def smooth(y,a,b):
    v=np.clip((y-a)/(b-a),0.,1.);f=v**3*(10+v*(-15+6*v))
    return f,30*v*v*(1-v)**2/(b-a)

class Rule:
    def __init__(self,y,cells,order):
        edge=np.unique(np.r_[np.linspace(LO,HI,cells+1),.032,.40,.62,.939])
        n,w=leggauss(order)
        self.nodes=np.concatenate([.5*((b-a)*n+a+b) for a,b in zip(edge,edge[1:])])
        self.y=np.unique(np.r_[y,self.nodes]);self.ix=np.searchsorted(self.y,self.nodes)
        primitive=[]
        for k in range(order):
            h=np.delete(n,k);P=Polynomial.fromroots(h)/np.prod(n[k]-h);Q=P.integ()
            primitive.append(Q-Q(-1.))
        self.mat=np.zeros((len(self.y),len(self.nodes)))
        for k,(a,b) in enumerate(zip(edge,edge[1:])):
            x=np.clip(2*(self.y-a)/(b-a)-1.,-1.,1.);c=np.stack([P(x) for P in primitive],axis=1)
            c[self.y>=b]=w;c[self.y<=a]=0.
            self.mat[:,k*order:(k+1)*order]=(b-a)*c/2
        self.full=np.concatenate([(b-a)*w/2 for a,b in zip(edge,edge[1:])])
    def total(self,v):return np.einsum('y,yu...->u...',self.full,v[self.ix],optimize=True)
    def integrate(self,v):return np.einsum('xy,yu...->xu...',self.mat,v[self.ix],optimize=True)

class Polar:
    def __init__(self,Q,G,v,k):
        self.q=magnitude(Q);self.g=magnitude(G)
        if min(self.q.min(),self.g.min())<1e-14:raise ValueError('nonregular meridian')
        self.T=Q/self.q;self.E=G/self.g;self.k=k
        self.L=(1-k)*self.q+k*self.g
        w=self.T+v;self.d=magnitude(w)
        if self.d.min()<.025 or self.L.min()<=0:raise ValueError('singular prescribed radial direction')
        self.n=w/self.d;self.F=self.L*self.n
        self.J=(self.L/self.d)[...,None]*(EYE-outer(self.n,self.n))
    def first(self,q,g,v,k):
        a=dot(self.T,q);b=dot(self.E,g)
        e=projected(self.T,q)/self.q;h=e+v;m=projected(self.n,h)/self.d
        l=(1-self.k)*a+self.k*b+k*(self.g-self.q)
        return a,b,e,h,m,l,l*self.n+self.L*m
    def D(self,q,g,v,k):return self.first(q,g,v,k)[-1]
    def H(self,Q,G,V,K,q,g,v,k):
        A,B,E,H,M,L,_=self.first(Q,G,V,K)
        a,b,e,h,m,l,_=self.first(q,g,v,k)
        a2=dot(Q,e);b2=dot(G,projected(self.E,g)/self.g)
        dl=(1-self.k)*a2+self.k*b2+K*(b-a)+k*(B-A)
        e2=-(A*e+a*E+self.T*a2)/self.q
        n2=(projected(self.n,e2)-dot(self.n,H)*m-dot(self.n,h)*M-self.n*dot(H,m))/self.d
        return dl*self.n+L*m+l*M+self.L*n2

def solve(J,err):
    return np.linalg.solve(J,err[:,:,None])[:,:,0][None,:,:]

class Meridian(Delay):
    def __init__(self,W,rim,y,n,turn,p,spatial,center,delay,cells,order):
        self.rule=Rule(y,cells,order)
        super().__init__(W,rim,self.rule.y,n,turn,p,spatial,center);self.delay=delay.copy()
        self.mpars=np.zeros(4*NC);self.controls=None;self.loaded={}
        y=self.y;on,ony=smooth(y,LO,.032);off,offy=smooth(y,.939,HI)
        w=on*(1-off);wy=ony*(1-off)-on*offy
        self.gate=w[:,None,None];self.gate_y=wy[:,None,None]
        f,fy=smooth(y,.40,.62);self.mix=f[:,None,None];self.mix_y=fy[:,None,None]
        x=np.clip((y-LO)/(HI-LO),0.,1.)
        rb=[];dy=[]
        for i in range(DEG+1):
            poly=comb(DEG,i)*Polynomial([0,1])**i*Polynomial([1,-1])**(DEG-i)
            rb.append(poly(x));dy.append(poly.deriv()(x)/(HI-LO)*((y>LO)&(y<HI)))
        B=np.stack(rb,axis=1);Dy=np.stack(dy,axis=1)
        U=np.stack([np.sin(k*self.u) if j else np.cos(k*self.u) for k,j in MODES],axis=1)
        Uu=np.stack([k*np.cos(k*self.u) if j else -k*np.sin(k*self.u) for k,j in MODES],axis=1)
        Uuu=-U*np.array([k*k for k,j in MODES])
        self.fields=[np.einsum('yi,uj->yuij',a,b).reshape(len(y),n,NF) for a,b in ((B,U),(Dy,U),(B,Uu),(B,Uuu))]
    def mother(self,t):
        if t not in self.loaded:self.loaded[t]=super().physical(t,self.pp)
        return self.loaded[t]
    def fit(self):
        co=[]
        for t in KN[1:]:
            X=raw(self.w,self.mother(float(t))[0]).reshape(self.base.shape);Q=X[:,:,1];U=X[:,:,2]
            T=Q/magnitude(Q);H=U/magnitude(U);eq=dot(self.base[:,:,1],self.base[:,:,2])/(magnitude(self.base[:,:,1])*magnitude(self.base[:,:,2]))
            V=projected(H,T);V/=np.maximum(magnitude(V),1e-10)
            desired=eq*H+np.sqrt(np.maximum(0.,1-eq*eq))*V-T
            mask=(self.y>LO)&(self.y<HI);A=self.fields[0][mask].reshape(-1,NF);B=desired[mask].reshape(-1,3)
            mat=(A.T@A);cols=np.maximum(np.sqrt(np.diag(mat)),1e-6)
            co.append(np.linalg.solve(mat/cols[:,None]/cols[None,:]+.0004*np.eye(NF),(A.T@B)/cols[:,None])/cols[:,None])
        return np.stack(co)
    def physical(self,t,p):
        parent,st=self.mother(t)
        if t==0 or not np.any(self.mpars):return parent,st
        X=raw(self.w,parent).reshape(self.base.shape);G=self.base;Q=X[:,:,1];F=G[:,:,1]
        coeff=time_weights(t)@self.mpars.reshape(4,NC);a,b,h,j=coeff[:4];shift=coeff[4:][None,:]
        w=self.gate;wy=self.gate_y;m=self.mix;my=self.mix_y
        strength=(1-m)*a+m*b;turn=(1-m)*h+m*j
        k=w*strength;ky=wy*strength+w*my*(b-a)
        basis=np.einsum('t,tnj->nj',time_weights(t),self.controls)
        A,Ay,Au,Auu=[M@basis for M in self.fields]
        U=w*turn*A;Uy=(wy*turn+w*my*(j-h))*A+w*turn*Ay;Uu=w*turn*Au;Uuu=w*turn*Auu
        bb=np.zeros((1,len(self.u),3))
        for it in range(18):
            z=Polar(Q,F,U+w*bb,k);res=self.rule.total(z.F-Q)-shift
            err=magnitude(res)[:,0]
            if np.max(err)<3e-12:break
            J=self.rule.total(w[...,None]*z.J);step=solve(J,res);changed=np.zeros(len(self.u),bool);nextb=bb.copy()
            for lam in (1.,.5,.25,.125,.0625,.03125,.015625):
                bt=bb-lam*step
                try:zz=Polar(Q,F,U+w*bt,k)
                except ValueError:continue
                v=magnitude(self.rule.total(zz.F-Q)-shift)[:,0]
                good=(v<err)&(~changed);nextb[:,good]=bt[:,good];changed|=good
                if np.all(changed|(err<3e-12)):break
            if not np.any(changed):break
            bb=nextb
        z=Polar(Q,F,U+w*bb,k);J=self.rule.total(w[...,None]*z.J)
        err=float(magnitude(self.rule.total(z.F-Q)-shift).max());sv=float(np.linalg.eigvalsh(J)[:,0].min())
        if err>3e-9 or sv<.0001:raise ValueError(('meridian endpoint or Jacobian',err,sv))
        Z=np.zeros_like(Q);qu=X[:,:,4];gu=G[:,:,4]
        bu=-solve(J,self.rule.total(z.D(qu,gu,Uu,0.)-qu))
        vu=Uu+w*bu;vy=Uy+wy*bb;Fy=z.F;Fyu=z.D(qu,gu,vu,0.)
        Fyy=z.D(X[:,:,3],G[:,:,3],vy,ky)
        edge=z.D(X[:,:,5],G[:,:,5],Z,0.)-X[:,:,5]
        rem=z.H(qu,gu,vu,0.,qu,gu,vu,0.)-z.H(X[:,:,3],G[:,:,3],vy,ky,X[:,:,5],G[:,:,5],Z,0.)+z.D(Z,Z,Uuu,0.)
        buu=-solve(J,self.rule.total(rem))
        rem+=np.einsum('yuij,yuj->yui',z.J,w*buu)
        H=X.copy();H[:,:,0]+=self.rule.integrate(Fy-Q);H[:,:,1]=Fy
        H[:,:,2]+=self.rule.integrate(Fyu-qu);H[:,:,3]=Fyy;H[:,:,4]=Fyu
        H[:,:,5]+=edge+self.rule.integrate(rem)
        out=normalized(self.w,H.reshape(-1,6,3))
        first=np.repeat(self.y<=LO,len(self.u));last=np.repeat(self.y>=HI,len(self.u))
        out[first]=parent[first];out[last]=parent[last];out[last,0]+=shift
        stats=dict(st);stats.update(meridian_closure=err,meridian_jacobian=sv,polar_shift=shift[0].tolist(),multiplier=float(abs(bb).max()))
        return out,stats

def choose_pole(B,t,row):
    from scipy.optimize import minimize
    parent,_=B.mother(t);X=raw(B.w,parent).reshape(B.base.shape);Q=X[:,:,1];G=B.base[:,:,1]
    a,b,h,j=row[:4];w=B.gate;m=B.mix;k=w*((1-m)*a+m*b)
    basis=np.einsum('t,tnj->nj',time_weights(t),B.controls);V=w*((1-m)*h+m*j)*(B.fields[0]@basis)
    z=Polar(Q,G,V,k);e=B.rule.total(z.F-Q);J=B.rule.total(w[...,None]*z.J)
    lam,O=np.linalg.eigh(J)
    K=(O/np.maximum(lam,.015)[:,None,:])@O.swapaxes(-1,-2)
    old=B.rule.total(Q);length=B.rule.total(z.L)[:,0]
    def req(v):
        b=matvec(K,v[None,:]-e);return dot(b,b)[:,0]
    def val(x):
        return np.r_[x[3]-req(x[:3]),length**2-dot(old+x[:3],old+x[:3])[:,0]]
    def jac(x):
        b=matvec(K,x[:3][None,:]-e)
        return np.vstack((np.c_[-2*matvec(K,b),np.ones(len(e))],np.c_[-2*(old+x[:3]),np.zeros(len(e))]))
    x=np.r_[np.zeros(3),max(req(np.zeros(3)))+.005]
    sol=minimize(lambda v:v[3]+.04*np.sum(v[:3]**2),x,jac=lambda v:np.r_[.08*v[:3],1.],
        bounds=[(-.50,.50)]*3+[(0.,None)],constraints=[dict(type='ineq',fun=val,jac=jac)],
        method='SLSQP',options={'ftol':1e-9,'maxiter':60})
    return sol.x[:3] if np.min(val(sol.x))>-.00001 else np.zeros(3)

def price(B,x,ts,feet):
    B.mpars=x;rows=[B.prices(float(t),B.pp,feet)[0] for t in ts]
    cost=rates(rows)
    if feet:cost+=2*max(0.,max(w['ordinary'] for w in rows)-1.,1.-min(w['opposite'] for w in rows))
    return cost,rows

def local(B,x):
    rows=[];rhs=[];n=len(x)
    for it,t in enumerate(KN[1:]):
        B.mpars=x;_,g,k=B.prices(t,B.pp,False);ig=np.argsort(g)[-30:];ik=np.argsort(k)[-34:];val=np.r_[g[ig],k[ik]]
        A=np.zeros((len(val),n+2));hh=5e-5
        for j in range(NC):
            ix=it*NC+j;v=np.zeros(n);v[ix]=hh;B.mpars=x+v;_,gp,kp=B.prices(t,B.pp,False)
            B.mpars=x-v;_,gm,km=B.prices(t,B.pp,False)
            A[:,ix]=np.r_[gp[ig]-gm[ig],kp[ik]-km[ik]]/(2*hh)
        A[:len(ig),-2]=-1;A[len(ig):,-1]=-1;rows.append(A);rhs.append(-val)
    B.mpars=x
    trust=np.tile([.32,.32,.35,.35,.11,.11,.18],4)
    lo=np.maximum(-trust,np.tile([0.,0.,-.8,-.8,-.5,-.5,-.5],4)-x)
    hi=np.minimum(trust,np.tile([1.,1.,1.4,1.4,.5,.5,.5],4)-x)
    r=linprog(np.r_[np.zeros(n),1.,2.4],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
        bounds=list(zip(lo,hi))+[(0,None),(.984,None)],method='highs')
    return r.x[:-2] if r.success else None

def main(root,aux,out):
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    sp=read('integrated-spatial-unit-tangents-and-centers-on-the-current-macro-cap.json')
    ce=read('fitted-common-spatial-ring-velocity-windows-on-the-current-closed-cap.json')
    de=read('whole-marked-macro-cap-with-radial-phase-delay-and-exact-angular-lengths.json')
    wa=read('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')['selected']
    if sp['controls']!=ce['parent_spatial_controls'] or ce['controls']!=de['parent_center']:raise ValueError('inconsistent spatial parent')
    # A mixed derivative checks the two independent old tangent norms, the support slope and direction at once.
    rng=np.random.default_rng(78021)
    Q=rng.normal(size=(2,3,3));G=Q+.24*rng.normal(size=Q.shape)
    v=.12*rng.normal(size=Q.shape);k=np.full((2,1,1),.42)
    A=(rng.normal(size=Q.shape),rng.normal(size=Q.shape),.2*rng.normal(size=Q.shape),.2)
    Bv=(rng.normal(size=Q.shape),rng.normal(size=Q.shape),.2*rng.normal(size=Q.shape),-.17)
    z=Polar(Q,G,v,k);pred=z.H(*A,*Bv);hh=1.e-5
    plus=Polar(Q+hh*A[0],G+hh*A[1],v+hh*A[2],k+hh*A[3]).D(*Bv)
    minus=Polar(Q-hh*A[0],G-hh*A[1],v-hh*A[2],k-hh*A[3]).D(*Bv)
    herr=float(np.max(abs((plus-minus)/(2*hh)-pred)/(1+abs(pred))))
    if herr>2e-6:raise ArithmeticError(('prescribed radial tangent Hessian',herr))
    W=Initial(root);term=Ellipses(W.p,wa['params']);ok=term.weights>0;term.weights=term.weights[ok];term.angles=term.angles[ok]
    if sp.get('waist') is not None:term=shape(W.p,term,sp['waist'])
    rim=NewRim(W,term);p=np.array(sp['actual_parameters']);turn=np.array(sp['turn'])
    spatial=np.array(sp['controls']);held_center=np.array(ce['controls']);delay=np.array(de['controls'])
    def bank(n,m,shift,mc,mo,extra=()):
        ys=np.unique(np.r_[0.,.005,.02,.975,.982,.9999996,(np.arange(n)+shift)/n,extra])
        return Meridian(W,rim,ys,m,turn,p,spatial,held_center,delay,mc,mo)
    B=bank(16,73,.47,9,4);B.controls=B.fit()
    H=bank(32,157,.533,13,6);H.controls=B.controls.copy()
    held=np.unique(np.r_[np.linspace(0.,1.,13),KN]);x=np.zeros(4*NC)
    out.mkdir(exist_ok=True);dest=out/'prescribed-speed-spatial-meridian-cap-with-common-polar-patch.json'
    score,rr=price(H,x,held,True);err=max(q['gram'] for q in rr)
    rec=dict(mixed_Hessian_check=herr,parent_phase_delay=delay.tolist(),direction_predictor=B.controls.tolist(),controls=x.tolist(),steps=[],trials=[],parent=rr)
    def save():dest.write_text(json.dumps(rec))
    save();print('ACTUAL MERIDIAN PARENT AND SINGLE COMMON POLAR PATCH',score,rr[-1],flush=True)
    starts=[]
    for a,b,h,j in ((1.,1.,0.,0.),(.4,1.,.65,.65),(1.,.4,.8,.35),(.7,.7,1.,1.),(0.,0.,1.,1.)):
        mat=[]
        for t in KN[1:]:
            row=np.array([t*a,t*b,t*h,t*j,0.,0.,0.])
            try:row[4:]=choose_pole(B,float(t),row)
            except (ValueError,np.linalg.LinAlgError):pass
            mat.append(row)
        starts.append(np.stack(mat).ravel())
    for it in range(6):
        trial=[]
        try:lp=local(B,x)
        except (ValueError,np.linalg.LinAlgError):lp=None
        dirs=([lp] if lp is not None else [])+([q-x for q in starts] if it==0 else [])
        for j,delta in enumerate(dirs):
            for lam in (1.,.5,.25,.1):
                nextx=x+lam*delta
                try:c,row=price(B,nextx,KN[1:],False)
                except (ValueError,np.linalg.LinAlgError):continue
                trial.append((c,j,lam,nextx))
        take=False
        for _,j,lam,nextx in sorted(trial,key=lambda q:q[0])[:6]:
            try:c,row=price(H,nextx,held,True)
            except (ValueError,np.linalg.LinAlgError) as ex:
                rec['trials'].append(dict(it=it,j=j,lam=lam,error=str(ex)));save();continue
            g=max(q['gram'] for q in row);rec['trials'].append(dict(it=it,j=j,lam=lam,metric=g,score=c,last=row[-1]));save()
            if c>=score-1e-7 or g>=err-1e-7:continue
            x=nextx;err=g;score=c;rec['controls']=x.tolist();rec['steps'].append(dict(it=it,j=j,lam=lam,full=row));save()
            print('ACCEPTED ONE ACTUAL POLAR PATCH AND ALL OF ITS INHOMOGENEOUS MERIDIANS',it,c,g,row[-1],flush=True);take=True;break
        if not take:break
    hy=5e-5;yc=.43731;stencil=yc+hy*np.array([-1.,-.5,0.,.5,1.])
    F=bank(37,191,.371,17,7,stencil);F.controls=B.controls
    sc,rows=price(F,x,np.unique(np.r_[np.linspace(0.,1.,17),KN]),True)
    F.mpars=x
    A=raw(F.w,F.physical(1.,p)[0]).reshape(F.base.shape)
    O=raw(F.w,F.mother(1.)[0]).reshape(F.base.shape)
    dv=A-O;ids=np.searchsorted(F.y,stencil);Z=dv[ids]
    fd=[]
    for i,j,h in ((0,4,hy),(1,3,hy/2)):
        fd.append([float(np.max(abs((Z[j,:,0]-Z[i,:,0])/(2*h)-Z[2,:,1])/(1+abs(Z[2,:,1])))),
                   float(np.max(abs((Z[j,:,0]+Z[i,:,0]-2*Z[2,:,0])/h**2-Z[2,:,3])/(1+abs(Z[2,:,3]))))])
    modes=np.fft.fftfreq(len(F.u))*len(F.u);pos=np.fft.fft(Z[2,:,0],axis=0)
    angular=[float(np.max(abs(np.fft.ifft((1j*modes[:,None])**n*pos,axis=0).real-Z[2,:,j])/(1+abs(Z[2,:,j])))) for n,j in ((1,2),(2,5))]
    rec.update(independent=rows,independent_score=sc,independent_y_differences=fd,angular_position_differences=angular);save()
    print('INDEPENDENT FULL CAP WITH PRESCRIBED MERIDIAN SPEEDS AND MOVED POLAR PATCH',sc,rows[-1],flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
