"""True first-coordinate position corrections preserving the transverse metric of the non-reflected inlay."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('nonreflected',HERE/'3f95_short_unequal_nonreflected_position.py')
N=importlib.util.module_from_spec(spec);spec.loader.exec_module(N)
B=N.base
SCALE=1.e-8
NS=8
NX=NS-1
NY=5
NT=5
SHAPE=(NX,NY,NT)
X0=.125
X1=.37


def radial(x,order):
    """Literal C2-supported clamped quintics, odd physical first coordinate."""
    x=np.asarray(x);s=abs(x);kk=np.r_[[X0]*5,np.linspace(X0,X1,NS+1),[X1]*5]
    values=BSpline(kk,np.eye(NS+5),5)(s,nu=order)[:,3:-3]
    values[(s<=X0)|(s>=X1)]=0.
    return values*((np.sign(x) if order%2==0 else np.ones_like(x))[:,None])


def cross(y,edge,order):
    z=np.asarray(y)[:,None]/edge
    v=1-z*z
    k=np.pi*np.arange(NY)[None,:]
    c=np.cos(k*z);s=np.sin(k*z)
    if order==0:f=v**3*c
    elif order==1:f=(-6*z*v*v*c-v**3*k*s)/edge
    else:f=((-6*v*v+24*z*z*v-v**3*k*k)*c+12*z*v*v*k*s)/edge**2
    f[abs(z[:,0])>=1]=0.
    return f


def temporal(t):
    return np.array([1.,np.cos(2*t),np.sin(2*t),np.cos(4*t),np.sin(4*t)])


def source_change(rule,t,wdata,xdata):
    coef=rule.coefficient
    if coef is None:return wdata,xdata
    m=np.einsum('ilt,t->il',coef,temporal(t))*SCALE
    Y=rule.yder;R=rule.rder
    def value(a,b,knots):
        sig=Y[b][rule.ordered:] if knots else Y[b]
        return (R[a]@m)@sig.T
    return (tuple(v+value(a,b,False) for v,(a,b) in zip(wdata,((0,1),(1,1),(2,1),(0,2)))),
            tuple(v+value(a,0,True) for a,v in enumerate(xdata)))


class Rule(N.Rule):
    phase=N.rebind(B.Rule.phase,[
        ('s=self.seed;a=self.a;v=(self.p*np.sign(self.all_y)*s.cosines(t)[self.num])[None,:]','s=self.seed;a=self.a;v,vy=TURN(self,t)'),
        ('        vy=(self.dp*s.cosines(t)[self.num])[None,:]',''),
        ('_,(w,wx,wxx,wy),(x,Xx,Xxx)=self.native(t)','_,wd,xd=self.native(t)\n        (w,wx,wxx,wy),(x,Xx,Xxx)=CHANGE(self,t,wd,xd)')],dict(TURN=N.turning,CHANGE=source_change))

    def __init__(self,seed,x,y,order,coefficient=None):
        super().__init__(seed,x,y,order)
        self.coefficient=coefficient
        self.yder=[cross(self.all_y,4*seed.WIDTH,j) for j in range(3)]
        self.rder=[radial(self.x,j) for j in range(3)]

    def response(self,t,gg,field,beta):
        """Three basis responses per transverse mode. R, R_x, R_y at the requested knots."""
        k=self.ordered;idx=self.knot_id+k
        a=self.a
        v,_=N.turning(self,t)
        _,wd,xd=self.native(t)
        (w,wx,_,_),_=source_change(self,t,wd,xd)
        L=np.sqrt(1+gg[0]-w*w);Lx=(gg[1]/2-w*wx)/L
        ang=(a*beta)[:,None]*v
        sn=np.sin(ang);co=np.cos(ang)
        def ave(f):return np.einsum('nk...,k->n...',f[:,:k],self.w)
        den=ave(L*v*sn)
        active=(abs(self.x)>X0)&(abs(self.x)<X1)
        def rat(num):
            z=np.zeros_like(num)
            if num.ndim==1:z[active]=num[active]/den[active]
            else:z[active]=num[active]/den[active,None]
            return z
        ax=rat(ave(Lx*co))[:,None]*v
        denx=ave((Lx*sn+L*co*ax)*v)
        cy=self.yder[1][None,:,:]
        dL=-(w/L)[:,:,None]*cy
        dLx=-(wx/L-w*Lx/(L*L))[:,:,None]*cy
        z=rat(ave(dL*co[:,:,None]))
        zx=rat(ave(dLx*co[:,:,None]-dL*(sn*ax)[:,:,None])-z*denx[:,None])
        z=z[:,None,:]*v[:,:,None];zx=zx[:,None,:]*v[:,:,None]
        C,S=co[:,:,None],sn[:,:,None]
        e=np.concatenate((C,S),axis=-1);n=np.concatenate((-S,C),axis=-1)
        yy=dL[:,:,:,None]*e[:,:,None,:]+(L[:,:,None]*z)[:,:,:,None]*n[:,:,None,:]
        d1=dLx-(L*ax)[:,:,None]*z
        d2=dL*ax[:,:,None]+Lx[:,:,None]*z+L[:,:,None]*zx
        mixed=d1[:,:,:,None]*e[:,:,None,:]+d2[:,:,:,None]*n[:,:,None,:]
        def prim(f):
            v=self.spline_primitive(f[:,:k].reshape(len(a),k,NY*2))
            return v[:,idx].reshape(len(a),len(idx),NY,2)
        def stack(x,s):
            return np.concatenate((np.broadcast_to(x,s.shape[:-1])[...,None],s),axis=-1)
        r=stack(self.yder[0][idx][None,:,:],prim(yy))
        rx=stack(0.,prim(mixed))
        ry=stack(self.yder[1][idx][None,:,:],yy[:,idx])
        return r,rx,ry


class Grid:
    def __init__(self,seed,nx,ny,nt,shift,order):
        x=np.unique(np.r_[0.,seed.FLAT,.252,seed.FLAT+seed.LENGTH*np.arange(9)/8, np.linspace(0,seed.END,nx+1),(.18+.18*(np.arange(nx-1)+shift)/nx)])
        y=np.unique(np.r_[seed.Y_KNOTS,seed.H_CENTER,.0096,-.0096, np.linspace(-4*seed.WIDTH,4*seed.WIDTH,ny+1),
                          (2*(np.arange(ny)+shift)/ny-1)*4*seed.WIDTH])
        self.t=np.unique(np.r_[0.,np.pi,(np.arange(nt)+shift)*np.pi/nt])
        self.rule=Rule(seed,x,y,order)
        self.target=seed.frozen_metric(x,y,order)
        self.gg=self.rule.target()
        self.x=x;self.y=y
        self.name=(len(x),len(y),len(self.t))

    def sample(self,coef,price=False):
        R=self.rule;R.coefficient=coef
        rr=[];jj=[];peak=0.;curv=0.;maxg=0.;where=None
        e,f,g=np.moveaxis(self.target,-1,0)
        b=f/e;d=g-b*f
        for t in self.t:
            field,beta=R.phase(t,self.gg)
            _,V,U,A,B2,D=field
            E,F,G=np.moveaxis(R.seed.first_form(field)-self.target,-1,0)
            wa=E/e;wb=(F-b*E)/np.sqrt(e*d);wc=(G-2*b*F+b*b*E)/d
            val=(abs(wa+wc)+np.hypot(wa-wc,2*wb))/2
            z=float(val.max())
            if z>peak:
                peak=z;i,j=np.unravel_index(val.argmax(),val.shape);where=[float(self.x[i]),float(self.y[j]),float(t)]
            maxg=max(maxg,float(abs(G).max()))
            no=np.cross(V,U);area=np.linalg.norm(no,axis=-1);no/=area[:,:,None]
            l,m,n=(np.einsum('...c,...c->...',k,no) for k in (A,B2,D))
            em,fm,gm=E+e,F+f,G+g
            h=(l*gm-2*m*fm+n*em)/(2*area**2)
            curv=max(curv,float((abs(h)+np.sqrt(np.maximum(0,h*h-(l*n-m*m)/area**2))).max()))
            if not price:continue
            r,rx,ry=R.response(t,self.gg,field,beta)
            # Include both eigenbranches at every retained material point.
            # Sector maxima plus the global largest entries avoid weighting one pulse by its refinement density.
            ix=np.minimum((abs(self.x)/.42*12).astype(int),11)
            iy=np.minimum((abs(self.y)/(.0388)*12).astype(int),11)
            points=set()
            for i0 in range(12):
                xi=np.flatnonzero(ix==i0)
                if not xi.size:continue
                for j0 in range(12):
                    yi=np.flatnonzero(iy==j0)
                    if not yi.size:continue
                    ii,jj0=np.unravel_index(val[np.ix_(xi,yi)].argmax(),(len(xi),len(yi)))
                    points.add((xi[ii],yi[jj0]))
            for z0 in np.argpartition(val.ravel(),-16)[-16:]:
                points.add(np.unravel_index(z0,val.shape))
            ii,jj0=np.array(sorted(points)).T
            P=(ii,jj0);tt=temporal(t)
            dv=R.rder[1][ii,:,None,None]*r[P][:,None,:,:]+R.rder[0][ii,:,None,None]*rx[P][:,None,:,:]
            du=R.rder[0][ii,:,None,None]*ry[P][:,None,:,:]
            de=2*np.einsum('sc,silc->sil',V[P],dv)*SCALE
            df=(np.einsum('sc,silc->sil',U[P],dv)+np.einsum('sc,silc->sil',V[P],du))*SCALE
            dg=2*np.einsum('sc,silc->sil',U[P],du)*SCALE
            jacA=de/e[P][:,None,None]
            jacB=(df-b[P][:,None,None]*de)/np.sqrt(e[P]*d[P])[:,None,None]
            jacC=(dg-2*b[P][:,None,None]*df+(b[P]**2)[:,None,None]*de)/d[P][:,None,None]
            th=.5*np.arctan2(2*wb[P],wa[P]-wc[P])
            for sig,angle in ((1.,th),(-1.,th+np.pi/2)):
                q=np.cos(angle);u=np.sin(angle);k=q*q;v=2*u*q;w=u*u
                vals=sig*(k*wa[P]+v*wb[P]+w*wc[P])
                J=sig*(k[:,None,None]*jacA+v[:,None,None]*jacB+w[:,None,None]*jacC)
                rr.append(vals);jj.append((J[:,:,:,None]*tt).reshape(len(ii),-1))
        obs=dict(grid=self.name,peak=peak,K=curv,G=maxg,site=where)
        return (obs,np.concatenate(rr),np.concatenate(jj)) if price else obs


def metric_fd():
    seed=N.Surface(12).s
    grid=Grid(seed,5,7,3,.31,10);r=grid.rule;t=.76
    i,j,h=3,2,1
    c=np.zeros(SHAPE);c[1,1,0]=.43
    r.coefficient=c;field,beta=r.phase(t,grid.gg)
    p,px,py=r.response(t,grid.gg,field,beta)
    idx=r.rder[0][:,i,None,None]
    ds=r.rder[1][:,i,None,None]*p[:,:,j]+idx*px[:,:,j]
    du=idx*py[:,:,j]
    d=np.zeros(SHAPE);d[i,j,h]=1
    eps=.01
    r.coefficient=c+eps*d;aa=r.phase(t,grid.gg)[0]
    r.coefficient=c-eps*d;bb=r.phase(t,grid.gg)[0]
    out=[]
    for a,b,pred in [(aa[1],bb[1],ds),(aa[2],bb[2],du)]:
        lhs=(a-b)/(2*eps);rhs=pred*(SCALE*temporal(t)[h])
        out.append([float(abs(lhs-rhs).max()),float(abs(rhs).max())])
    if max(e[0] for e in out)>3e-12 or min(e[1] for e in out)<1e-10:raise ValueError(out)
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--solve',type=int)
    args=p.parse_args()
    if args.fixture:
        print(json.dumps(dict(actual_first_coordinate_finite_derivative=metric_fd())),flush=True)
    if not args.solve:return
    seed=N.Surface(12).s
    grids=[Grid(seed,15,18,9,.26,8),Grid(seed,22,26,13,.69,10)]
    coef=np.zeros(SHAPE);rows=[g.sample(coef) for g in grids]
    print(json.dumps(dict(stage='parent',objective='same-69d-48-exact-G',rows=rows)),flush=True)
    for step in range(args.solve):
        obs,val,J=grids[0].sample(coef,price=True)
        scale=1e6
        res=linprog(np.r_[np.zeros(J.shape[1]),1.],A_ub=np.c_[J*scale,-np.ones(len(J))],b_ub=-val*scale,
                    bounds=[(-2.,2.)]*J.shape[1]+[(0,None)],method='highs')
        if not res.success:raise RuntimeError((res.status,res.message))
        proposals=[]
        for alpha in [1.,.5,.25,.125,.0625,.03125]:
            c=coef+alpha*res.x[:-1].reshape(SHAPE);candidate=[g.sample(c) for g in grids]
            if all(v['peak']<o['peak']-1e-13 and v['K']<9.025 and v['G']<4e-15 for v,o in zip(candidate,rows)):
                proposals.append((max(v['peak'] for v in candidate),alpha,c,candidate))
            print(json.dumps(dict(stage='line',index=step,alpha=alpha,real=candidate)),flush=True)
        if not proposals:break
        _,alpha,coef,rows=min(proposals,key=lambda t:t[0])
        print(json.dumps(dict(stage='accepted',index=step,alpha=alpha,rows=rows,coef=hashlib.sha256(coef.tobytes()).hexdigest())),flush=True)
    # A third independent mesh checks the selected physical position against the same control-free parent.
    third=Grid(seed,34,44,21,.47,12)
    print(json.dumps(dict(stage='third',parent=third.sample(np.zeros(SHAPE)),child=third.sample(coef),
                          accepted_nonzero=bool(np.any(coef)),controls=coef.tolist())),flush=True)


if __name__=='__main__':main()
