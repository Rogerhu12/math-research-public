"""Joint longitudinal-coordinate and transverse turning shape with one fixed metric and exact G."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
X=load('3f95_short_unequal_longitudinal_position');E=load('3f95_short_unequal_longitudinal_exchange')
N=X.N
SHAPE=(2,X.NX,X.NY,5)
SCALE=np.array([X.SCALE,.004])


def time(t):return np.array((1.,np.cos(t),np.sin(t),np.cos(2*t),np.sin(2*t)))


class Rule(X.Rule):
    def __init__(self,seed,x,y,order):
        super().__init__(seed,x,y,order)
        edge=4*seed.WIDTH;z=self.all_y[:,None]/edge
        k=np.pi*np.arange(1,X.NY+1)[None,:];window=np.maximum(0.,1-z*z)
        self.turn=np.sin(k*z)*window**3
        self.turn_y=(k*np.cos(k*z)*window**3-6*z*np.sin(k*z)*window**2)/edge

    def data(self,t,g):
        _,wd,xd=self.native(t)
        c=np.einsum('hilt,t->hil',self.coefficient,time(t))
        d,a=c*SCALE[:,None,None]   # physical position and dimensionless turn amplitudes
        def term(mat,i,y,even=False):
            b=self.rder[i]
            if even:b=b*np.sign(self.x)[:,None]
            return (b@mat)@y.T
        w,wx,wxx,wy=tuple(h+term(d,i,self.yder[j]) for h,(i,j) in zip(wd,((0,1),(1,1),(2,1),(0,2))))
        xx,Xx,Xxx=tuple(h+term(d,i,self.yder[0][self.ordered:]) for i,h in enumerate(xd))
        vb,vyb=N.turning(self,t)
        v=vb+term(a,0,self.turn,True);vx=term(a,1,self.turn,True);vxx=term(a,2,self.turn,True);vy=vyb+term(a,0,self.turn_y,True)
        z=g[0]-w*w;L=np.sqrt(1+z);Lm=z/(1+L)
        Lx=(g[1]/2-w*wx)/L;Lxx=(g[2]/2-wx*wx-w*wxx-Lx**2)/L;Ly=(g[3]/2-w*wy)/L
        k=self.ordered;amp=self.a;active=amp>0;bet=np.full(amp.shape,self.seed.THETA)
        for i in np.flatnonzero(active):
            ai=amp[i];vi=v[i,:k]
            def residual(b):
                return self.w@(Lm[i,:k]/ai**2-2*L[i,:k]*(np.sin(ai*b*vi/2)/ai)**2)
            lo=.02;hi=.08
            if not(residual(lo)>0>residual(hi)):raise ArithmeticError(('closure',self.x[i],t,residual(lo),residual(hi)))
            for _ in range(46):
                q=(lo+hi)/2
                if residual(q)>0:lo=q
                else:hi=q
            bet[i]=(lo+hi)/2
        lam=(amp*bet)[:,None];theta=lam*v;sn=np.sin(theta);co=np.cos(theta)
        def av(f):return np.einsum('nk...,k->n...',f[:,:k],self.w)
        den=av(L*v*sn)
        def divide(a):
            b=np.zeros_like(a)
            if b.ndim==1:b[active]=a[active]/den[active]
            else:b[active]=a[active]/den[active,None]
            return b
        lx=divide(av(Lx*co-L*sn*lam*vx))[:,None]
        thx=lx*v+lam*vx
        lxx=divide(av((Lxx-L*thx**2)*co-(2*Lx*thx+L*(2*lx*vx+lam*vxx))*sn))[:,None]
        thxx=lxx*v+2*lx*vx+lam*vxx
        e=np.stack((co,sn),axis=-1);n=np.stack((-sn,co),axis=-1)
        def xy(f,h):return f[:,:,None]*e+h[:,:,None]*n
        Y=xy(L,0*L);Yx=xy(Lx,L*thx);Yxx=xy(Lxx-L*thx**2,2*Lx*thx+L*thxx)
        XY=self.spline_primitive(np.concatenate((Y[:,:k],Yx[:,:k],Yxx[:,:k]),axis=-1))[:,k:]
        XY[:,:,0]-=4*self.seed.WIDTH
        def vec(H,Q):return np.concatenate((H[:,:,None],Q),axis=-1)[:,self.knot_id]
        knot=np.arange(len(self.knots))+k
        field=(vec(xx,XY[:,:,:2]),vec(Xx,XY[:,:,2:4]),vec(w[:,knot],Y[:,knot]),
               vec(Xxx,XY[:,:,4:]),vec(wx[:,knot],Yx[:,knot]),vec(wy[:,knot],xy(Ly,L*lam*vy)[:,knot]))
        closure=np.max(abs(XY[:,-1,:]-np.array([4*self.seed.WIDTH,0,0,0,0,0])))
        if closure>1e-9:raise ArithmeticError(('six-jet closure',closure))
        self.state=(v,vx,lam,lx,thx,w,wx,L,Lx,sn,co,e,n,den,divide,av)
        return field,bet

    def phase(self,t,g):return self.data(t,g)

    def response(self):
        v,vx,lam,lx,thx,w,wx,L,Lx,sn,co,e,n,den,divide,av=self.state
        dy=self.yder[1][None,:,:];dLy=-(w/L)[:,:,None]*dy
        dLx=-(wx/L-w*Lx/L**2)[:,:,None]*dy
        dH=av((Lx*v+L*vx)*sn+L*v*co*thx)
        k=self.ordered;idx=k+self.knot_id
        d0=av(dLy*co[:,:,None])
        f=self.turn[None,:,:]
        a0=-av((L*sn*lam)[:,:,None]*f)
        d0x=av(dLx*co[:,:,None]-dLy*(sn*thx)[:,:,None])
        a0x=-av(((Lx*sn+L*co*thx)*lam+L*sn*lx)[:,:,None]*f)
        def make(top,topx,dl,dlx,f,first,firsty):
            h=divide(top);hx=divide(topx-dH[:,None]*h)
            q=h[:,None,:]*v[:,:,None]+lam[:,:,None]*f
            qx=hx[:,None,:]*v[:,:,None]+h[:,None,:]*vx[:,:,None]+lx[:,:,None]*f
            yy=dl[:,:,:,None]*e[:,:,None,:]+(L[:,:,None]*q)[:,:,:,None]*n[:,:,None,:]
            uu=dlx-(L*thx)[:,:,None]*q
            zz=dl*thx[:,:,None]+Lx[:,:,None]*q+L[:,:,None]*qx
            mixed=uu[:,:,:,None]*e[:,:,None,:]+zz[:,:,:,None]*n[:,:,None,:]
            def prim(a):return self.spline_primitive(a[:,:k].reshape(len(self.x),k,X.NY*2))[:,idx].reshape(len(self.x),len(idx),X.NY,2)
            def pack(x,y):return np.concatenate((np.broadcast_to(x,y.shape[:-1])[...,None],y),axis=-1)
            return np.array((pack(first,prim(yy)),pack(0.,prim(mixed)),pack(firsty,yy[:,idx])))
        zero=np.zeros_like(dLy)
        p=make(d0,d0x,dLy,dLx,0.,self.yder[0][idx][None,:,:],self.yder[1][idx][None,:,:])
        a=make(a0,a0x,zero,zero,f,0.,0.)
        return np.stack((p,a),axis=1)


class Grid(X.Grid):
    def __init__(self,*args):
        super().__init__(*args)
        seed=args[0];order=args[-1]
        self.rule=Rule(seed,self.x,self.y,order)
    def physical(self,c):return super().sample(c)


def jac_site(R,t,indices,field):
    r,rx,ry=R.response();ii,jj=indices
    b=R.rder[0][ii,:,None,None];bd=R.rder[1][ii,:,None,None]
    V,U=field[1][indices],field[2][indices]
    rows=[]
    for j in range(2):
        dv=bd*r[j,ii,jj][:,None,:,:]+b*rx[j,ii,jj][:,None,:,:]
        du=b*ry[j,ii,jj][:,None,:,:]
        scaled=SCALE[j]
        if j==1:scaled=scaled*np.sign(R.x[ii])[:,None,None]
        rows.append(np.stack((2*np.einsum('sc,silc->sil',V,dv),
                              np.einsum('sc,silc->sil',V,du)+np.einsum('sc,silc->sil',U,dv),
                              2*np.einsum('sc,silc->sil',U,du)),axis=1)*(scaled[:,None] if np.ndim(scaled) else scaled))
    return np.stack(rows,axis=2)[:,:,:,:,:,None]*time(t)


def fixture():
    s=N.Surface(12).s;xx=np.array([-.361,-.252,-.163,.129,.163,.219,.252,.297,.339,.361]);yy=np.array([.0027,.00485,.0096,.0194,.02649,.03391])
    R=Rule(s,xx,yy,12);gg=R.target();t=.76
    c=np.zeros(SHAPE);c[0,3,1,0]=.43;c[1,4,2,1]=-.37
    R.coefficient=c;field,beta=R.phase(t,gg)
    ix=np.indices((len(xx),len(yy)));sel=(ix[0].ravel(),ix[1].ravel())
    jac=jac_site(R,t,sel,field)
    vals=[]
    for gid in (0,1):
        i,j,h=3,2,2;v=np.zeros(SHAPE);v[gid,i,j,h]=1.
        eps=.004;R.coefficient=c+eps*v;plus=R.phase(t,gg)[0];R.coefficient=c-eps*v;minus=R.phase(t,gg)[0]
        true=(s.first_form(plus)-s.first_form(minus))/(2*eps)
        p=jac[:,:,gid,i,j,h];vals.append([float(abs(p-true[sel]).max()),float(abs(p).max())])
    if max(z[0] for z in vals)>5e-12 or min(z[1] for z in vals)<1e-10:raise ValueError(vals)
    print(json.dumps(dict(genuine_nonzero_gram_derivatives=vals)),flush=True)


def price(grid,coef):
    R=grid.rule;R.coefficient=coef
    e,f,g=np.moveaxis(grid.target,-1,0);mu=f/e;d=g-mu*f
    F=[];J=[]
    for ti,t in enumerate(grid.t):
        field,beta=R.phase(t,grid.gg)
        ee,ff,gg=np.moveaxis(R.seed.first_form(field)-grid.target,-1,0)
        A=ee/e;B=(ff-mu*ee)/np.sqrt(e*d);C=(gg-2*mu*ff+mu*mu*ee)/d
        vals=(abs(A+C)+np.hypot(A-C,2*B))/2
        ix=np.minimum((abs(grid.x)/.42*15).astype(int),14);iy=np.minimum((abs(grid.y)/.0388*13).astype(int),12)
        points={(i,j) for i in range(ti%5,len(ix),5) for j in range(ti%7,len(iy),7)}
        for i in range(15):
            xi=np.flatnonzero(ix==i)
            if not xi.size:continue
            for j in range(13):
                yi=np.flatnonzero(iy==j)
                if not yi.size:continue
                w=np.unravel_index(vals[np.ix_(xi,yi)].argmax(),(len(xi),len(yi)));points.add((xi[w[0]],yi[w[1]]))
        ii,jj=np.array(sorted(points)).T;idx=(ii,jj);j=jac_site(R,t,idx,field).reshape(len(ii),3,-1)
        m=mu[idx][:,None];a,b,c=j[:,0],j[:,1],j[:,2]
        b0=(b-m*a)/np.sqrt(e[idx]*d[idx])[:,None];c0=(c-2*m*b+m*m*a)/d[idx][:,None]
        J.append(np.stack((a/e[idx][:,None],b0,c0),axis=1));F.append(np.column_stack((A[idx],B[idx],C[idx])))
    return np.concatenate(F),np.concatenate(J)


def exchange(F,J,steps=28):
    F=F*1e6;J=J*1e6;n,_,p=J.shape
    parent,th=E.spectral(F);ii,bb=np.unravel_index(np.argsort(-parent.ravel())[:480],parent.shape)
    A,B=E.wall(J,F,ii,th[ii]+bb*np.pi/2,1-2*bb)
    ids=np.unique(np.linspace(0,n-1,min(n,350),dtype=int))
    for w in (0.,np.pi/2,np.pi/4,-np.pi/4):
        for s in (-1.,1.):
            a,b=E.wall(J,F,ids,np.full(len(ids),w),np.full(len(ids),s));A=np.r_[A,a];B=np.r_[B,b]
    best=np.zeros(p);bp=float(parent.max());upper=bp
    for it in range(steps):
        sol=linprog(np.r_[np.zeros(p),1.],A_ub=np.c_[A,-np.ones(len(A))],b_ub=-B,bounds=[(-.25,.25)]*p+[(0,None)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        x=sol.x[:-1]
        direction=np.einsum('skp,p->sk',J,x)
        # The conic objective along a fixed segment is convex. Keep every true affine spectral trial even if
        # the full LP point crosses an unpriced shear branch before separation completes.
        for weight in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625]:
            vv,ang=E.spectral(F+weight*direction);m=float(vv.max())
            if m<bp:bp=m;best=weight*x
        vv,ang=E.spectral(F+direction);upper=float(vv.max())
        if upper<sol.fun+1e-5:break
        worst=np.flatnonzero(vv.ravel()>sol.fun+1e-6);worst=worst[np.argsort(-vv.ravel()[worst])[:144]]
        ii,bb=np.unravel_index(worst,vv.shape);a,b=E.wall(J,F,ii,ang[ii]+bb*np.pi/2,1-2*bb);A=np.r_[A,a];B=np.r_[B,b]
    print(json.dumps(dict(stage='exchange',supports=len(A),parent=float(parent.max())/1e6,segment=bp/1e6,lp=sol.fun/1e6,last=upper/1e6)),flush=True)
    return best.reshape(SHAPE)


def run(n):
    s=N.Surface(12).s
    tr=[Grid(s,19,21,12,.16,9),Grid(s,29,30,15,.69,10)]
    verify=Grid(s,39,44,21,.47,11);grids=tr+[verify];coef=np.zeros(SHAPE)
    old=[g.physical(coef) for g in grids];print(json.dumps(dict(stage='parent',rows=old)),flush=True)
    for k in range(n):
        blocks=[price(g,coef) for g in tr]
        F=np.concatenate([x[0] for x in blocks]);J=np.concatenate([x[1] for x in blocks]);del blocks
        step=exchange(F,J);del F,J
        if not np.any(step):break
        choices=[]
        for alpha in (1.,.75,.5,.25,.125,.0625):
            c=coef+alpha*step;rows=[g.physical(c) for g in grids]
            print(json.dumps(dict(stage='line',index=k,alpha=alpha,rows=rows)),flush=True)
            if all(z['peak']<y['peak']-1e-13 and z['K']<9.025 and z['G']<5e-15 for z,y in zip(rows,old)):
                choices.append((max(z['peak'] for z in rows),alpha,c,rows))
        if not choices:break
        _,alpha,coef,old=min(choices,key=lambda q:q[0])
        print(json.dumps(dict(stage='accepted',index=k,alpha=alpha,rows=old,sha=hashlib.sha256(coef.tobytes()).hexdigest())),flush=True)
    hold=Grid(s,54,63,31,.38,12)
    print(json.dumps(dict(stage='independent',parent=hold.physical(np.zeros(SHAPE)),selected=hold.physical(coef),
                          controls=coef.tolist(),sha=hashlib.sha256(coef.tobytes()).hexdigest())),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--steps',type=int)
    a=p.parse_args()
    if a.fixture:fixture()
    if a.steps:run(a.steps)
