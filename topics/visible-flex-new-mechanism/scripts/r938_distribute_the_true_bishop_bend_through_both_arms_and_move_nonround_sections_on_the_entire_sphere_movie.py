"""Change the Bishop curvature direction through both arms of a closed sphere, then release its true sections."""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import Chebyshev
from scipy.integrate import solve_ivp
from scipy.optimize import linprog, minimize_scalar
from scipy.spatial import cKDTree
import r938_roll_two_rigid_capped_elbows_about_their_common_axis_and_measure_the_entire_connecting_annulus as el

P = el.geometry_budget(1.005, 2.04, 2.14, .012, .30)
el.prepare(P)
A, R, L = P['a'], P['R'], P['length']
MID, CUT, POLE = P['d']/2, P['cut'], P['poles']
ARM = np.array([MID,MID+el.E*L,MID+(1-el.E)*L,MID+L])
TAU = 2*np.pi


def curvature(s):
    s=np.asarray(s)
    x=np.clip((abs(s)-MID)/L,0,1)
    c=el.profiles.density(x,el.E)*P['turn']/L
    y=np.clip(np.minimum(x,1-x)/el.E,0,1)
    cp=np.sign(s)*np.where(x<.5,1.,-1.)*P['turn']*30*y*y*(1-y)**2/(el.E*(1-el.E)*L**2)
    return c,cp


class Phase:
    def __init__(self,w,angle):
        self.w=w; self.angle=angle
        self.edges=np.unique(np.clip(np.r_[-ARM,ARM,-w,-.78*w,0,.78*w,w],-w,w))
        self.primitives=[]; self.total=[0.]
        for lo,hi in zip(self.edges[:-1],self.edges[1:]):
            def rate(s):
                f=el.smoother((abs(s)-.78*w)/(.22*w))[0]
                return (1-f)*(1-A*curvature(s)[0])
            poly=Chebyshev.interpolate(rate,10,domain=[lo,hi])
            ant=poly.integ(lbnd=lo)
            self.primitives.append(ant);self.total.append(self.total[-1]+ant(hi))
        self.mass=self.total[-1]

    def jets(self,s):
        s=np.atleast_1d(s);v=np.zeros((len(s),3))
        for j,(lo,hi,C) in enumerate(zip(self.edges[:-1],self.edges[1:],self.primitives)):
            mask=(s>=lo)&(s<hi)
            if mask.any():
                v[mask,0]=self.total[j]+C(s[mask])
                v[mask,1]=C.deriv(1)(s[mask]);v[mask,2]=C.deriv(2)(s[mask])
        v[s>=self.w,0]=self.mass
        return v*self.angle/self.mass


def shape(s):
    u=np.maximum(0,abs(s)-CUT)*el.CAP_RAD/A
    Y=el.CAP_STATE(u)
    phi,_,om=el.profiles.cap_data(u,1.)
    z=np.sign(s)*Y[:,2]*A/el.CAP_RAD
    rad=A-Y[:,1]*A/el.CAP_RAD
    zp=np.cos(phi);rp=-np.sign(s)*np.sin(phi)
    zpp=-np.sign(s)*om*el.CAP_RAD/A*np.sin(phi)
    rpp=-om*el.CAP_RAD/A*np.cos(phi)
    return z,rad,zp,rp,zpp,rpp


class Curve:
    def __init__(self,p,t,tol=8e-11):
        self.p=p;self.t=t;self.parts=[]
        edges=np.unique(np.r_[-CUT,-ARM,0,ARM,p.edges,CUT])
        for side in [-1,1]:
            qq=np.sort(edges[side*edges>=0]*side)*side
            # Columns are positive material tangent, followed by two parallel normal vectors.
            first=np.array([[0,1,0],[0,0,1],[1,0,0]]).ravel()
            y=np.r_[np.zeros(3),first]
            for lo,hi in zip(qq[:-1],qq[1:]):
                j=np.clip(np.searchsorted(p.edges,.5*(lo+hi))-1,0,len(p.primitives)-1)
                ant=p.primitives[j];shift=p.total[j]
                def fun(s,y):
                    k=curvature(s)[0];g=t*p.angle*(0 if s<=-p.w else p.mass if s>=p.w else shift+ant(s))/p.mass
                    c=k*np.cos(g);d=k*np.sin(g);F=y[3:].reshape(3,3)
                    return np.r_[F[:,0],(F@np.array([[0,-c,-d],[c,0,0],[d,0,0]])).ravel()]
                sol=solve_ivp(fun,(lo,hi),y,method='DOP853',dense_output=True,rtol=tol,atol=tol*.07)
                if not sol.success:raise RuntimeError(sol.message)
                self.parts.append((min(lo,hi),max(lo,hi),sol.sol));y=sol.y[:,-1]

    def geometry(self,s,ang):
        s,ang=np.broadcast_arrays(s,ang);s=s.ravel();ang=ang.ravel()
        q,indices=np.unique(s,return_inverse=True);clip=np.clip(q,-CUT,CUT);values=np.zeros((len(q),12))
        for lo,hi,sol in self.parts:
            mask=(clip>=lo)&(clip<=hi)
            if mask.any():values[mask]=sol(clip[mask]).T
        out=values[indices];C=out[:,:3];F=out[:,3:].reshape(-1,3,3)
        T,B,E=F[:,:,0],F[:,:,1],F[:,:,2]
        phase=self.p.jets(q)[indices]*self.t
        v,g,gp=phase.T; k,kp=curvature(s)
        z,r,zp,rp,zpp,rpp=shape(q); z,r,zp,rp,zpp,rpp=[a[indices] for a in (z,r,zp,rp,zpp,rpp)]
        cos=np.cos(ang);sin=np.sin(ang);cv=np.cos(ang+v);sv=np.sin(ang+v)
        mul=lambda a,b:a[:,None]*b
        U=mul(cv,B)+mul(sv,E);V=mul(-sv,B)+mul(cv,E)
        Us=mul(-k*cos,T)+mul(g,V);Ts=mul(k*cos,U)-mul(k*sin,V)
        Uss=mul(-kp*cos+g*k*sin,T)+mul(-k*k*cos*cos-g*g,U)+mul(k*k*cos*sin+gp,V)
        Tss=mul(-k*k,T)+mul(kp*cos+k*g*sin,U)+mul(-kp*sin+k*g*cos,V)
        H=zp-r*k*cos
        X=C+mul(z,T)+mul(r,U)
        Xs=mul(H,T)+mul(rp,U)+mul(r*g,V); Xu=mul(r,V)
        Xss=mul(zpp-2*rp*k*cos-r*kp*cos+r*g*k*sin,T)+mul(H*k*cos+rpp-r*g*g,U)+mul(-H*k*sin+2*rp*g+r*gp,V)
        Xsu=mul(r*k*sin,T)+mul(rp,V)-mul(r*g,U);Xuu=-mul(r,U)
        return np.stack([X,Xs,Xu,Xss,Xsu,Xuu]),(U,Us,V,Uss,mul(k*sin,T)-mul(g,U),-U),(T,Ts,0*T,Tss,0*T,0*T)

    def poles(self):
        X=self.geometry(np.array([-POLE,POLE]),np.zeros(2))[0][0]
        return X,float(np.linalg.norm(X[1]-X[0]))


def base_budget():
    world=Curve(Phase(1.,1.),0.);s=np.linspace(0,POLE,3201)
    x=world.geometry(s,0*s)[0][0];y=world.geometry(s,0*s+np.pi)[0][0]
    center=lambda c:max(np.linalg.norm(x-[c,0,0],axis=1).max(),np.linalg.norm(y-[c,0,0],axis=1).max())
    sol=minimize_scalar(center,bounds=(0,3),method='bounded')
    diam=2*(sol.fun+1.51*POLE/6400)
    return diam,float(sol.x),world.poles()[1]


def matrix(j):
    T,U=j[1],j[2];stack=np.stack([T,U],axis=-1)
    return np.swapaxes(stack,-1,-2)@stack


def report(j,g,r):
    T,U=j[1],j[2];n=np.cross(T,U);n/=np.linalg.norm(n,axis=1)[:,None];X=j[0]
    II=np.array([np.einsum('ni,ni->n',n,i) for i in j[3:]]).T;G=matrix(j)
    a,b=el.profiles.eigen(II,np.stack([G[:,0,0],G[:,0,1],G[:,1,1]],axis=-1))
    ig=np.linalg.inv(np.linalg.cholesky(g));rel=np.linalg.eigvalsh(ig@G@np.swapaxes(ig,-1,-2))
    tree=cKDTree(X);balls=[]
    for sign in [-1,1]:
        d,i=tree.query(X+sign*r*n,k=2)
        balls.append(float(r-np.min(np.where(i[:,0]==np.arange(len(X)),d[:,1],d[:,0]))))
    return dict(error=float(np.max(abs(rel-1))),minimum=float(rel.min()),curv=float(max(np.max(abs(a)),np.max(abs(b)))),balls=balls)


def layout(n,m,shift,p):
    s=np.unique(np.r_[np.linspace(-POLE,POLE,n+2)[1:-1],-ARM,ARM,0,p.edges,-CUT,CUT])
    u=(np.arange(m)+shift)*TAU/m
    ss,uu=np.meshgrid(s,u,indexing='ij')
    return ss.ravel(),uu.ravel()


def scalar(s,u,t,key):
    kind,c,w,m,k=key; x=(s-c)/w; z=np.maximum(0,1-x*x)
    raw=z**3;rs=-6*x*z*z/w;rss=np.where(z>0,(-6*z*z+24*x*x*z)/w**2,0)
    if m>0: v=np.sin(m*u);vp=m*np.cos(m*u)
    elif m<0: v=np.cos(m*u);vp=-m*np.sin(m*u)
    else:v=np.ones_like(u);vp=0*u
    tm=(1-t) if k==0 else t
    return tm*np.array([raw*v,rs*v,raw*vp,rss*v,rs*vp,-m*m*raw*v])


def product(f,j):
    a=[i[:,None] for i in f];Y,Ys,Yu,Yss,Ysu,Yuu=j
    return np.stack([a[0]*Y,a[1]*Y+a[0]*Ys,a[2]*Y+a[0]*Yu,
        a[3]*Y+2*a[1]*Ys+a[0]*Yss,a[4]*Y+a[1]*Yu+a[2]*Ys+a[0]*Ysu,
        a[5]*Y+2*a[2]*Yu+a[0]*Yuu])


class Trial:
    def __init__(self,p,ts,keys):
        self.units=[Curve(p,t) for t in ts];self.keys=keys;self.ts=ts
    def read(self,c,s,v,keep=False):
        rows=[];minjac=1.
        for obj,t in zip(self.units,self.ts):
            orig=(s,v);q=np.zeros((6,len(s)));u=np.zeros_like(q)
            q[0]=s;q[1]=1;u[0]=v;u[2]=1
            for a,key in zip(c,self.keys):
                if a and key[0] in ['s','a']:
                    z=scalar(*orig,t,key)
                    if key[0]=='s':q+=a*z
                    else:u+=a*z
            minjac=min(minjac,float(np.min(q[1]*u[2]-q[2]*u[1])))
            J,U,T=obj.geometry(q[0],u[0])
            for a,key in zip(c,self.keys):
                if a and key[0] in ['w','z']:
                    J+=a*product(scalar(q[0],u[0],t,key),U if key[0]=='w' else T)
            B=[i[:,None] for i in q];G=[i[:,None] for i in u]
            X,Xs,Xu,Xss,Xsu,Xuu=J
            der=lambda i,j,k:Xss*B[i]*B[j]+Xsu*(B[i]*G[j]+G[i]*B[j])+Xuu*G[i]*G[j]+Xs*B[k]+Xu*G[k]
            J=np.stack([X,Xs*B[1]+Xu*G[1],Xs*B[2]+Xu*G[2],der(1,1,3),der(1,2,4),der(2,2,5)])
            rows.append(J if keep else matrix(J))
        return np.array(rows),minjac


def comparison(I):
    g=(I[0]+I[-1])/2
    ig=np.linalg.inv(np.linalg.cholesky(g));rel=ig@I@np.swapaxes(ig,-1,-2)
    vals,vs=np.linalg.eigh(rel)
    return g,vals,np.swapaxes(ig,-1,-2)@vs


def action(trial,c,s,u):
    I,_=trial.read(c,s,u);G,ev,vec=comparison(I)
    err=abs(ev-1).reshape(-1);order=np.argsort(err)
    ids=np.unique(np.r_[order[-440:],order[::max(1,len(order)//620)]])
    it,im,side=np.unravel_index(ids,ev.shape);v=vec[it,im,:,side]
    value=ev[it,im,side];sg=np.sign(value-1)
    D=[]
    for j in range(len(c)):
        z=c.copy();z[j]+=1e-5
        It,_=trial.read(z,s,u);dg=(It[0]+It[-1])/2-G
        d=It[it,im]-I[it,im]-value[:,None,None]*dg[im]
        D.append(np.einsum('ni,nij,nj->n',v,d,v)*sg/1e-5)
    res=linprog(np.r_[0*c,1.],A_ub=np.c_[np.stack(D,axis=1),-np.ones(len(ids))],
        b_ub=-err[ids],bounds=[(-.024,.024)]*len(c)+[(0,None)],method='highs')
    if not res.success:raise RuntimeError(res.message)
    return res.x[:-1],float(err.max()),float(res.fun)


def measure(trial,c,sz,sh,p,d0):
    s,u=layout(*sz,sh,p);jets,mj=trial.read(c,s,u,True)
    I=np.stack([matrix(x) for x in jets]);g,_,_=comparison(I)
    # The centers and angles in the material chart cannot enlarge the image.
    # The two physical ordinate changes each have basis max at most one.
    dupper=d0+2*sum(abs(a) for a,k in zip(c,trial.keys) if k[0] in ['w','z'] and k[-1]==0)
    vals=[report(j,g,.1*dupper) for j in jets]
    # Infinity-norm sufficient true angular/radial Jacobian guard via I+D and row sums.
    lip=max([sum(abs(a)*(6/(k[2])+abs(k[3])) for a,k in zip(c,trial.keys)
                 if k[0]==kind and k[-1]==time) for time in [0,1] for kind in ['a','s']])
    return dict(error=max(v['error'] for v in vals),min_stretch=min(v['minimum'] for v in vals),
          curvature=max(v['curv'] for v in vals),normal_balls=np.max([v['balls'] for v in vals],axis=0).tolist(),
          diameter_upper=dupper, chart_min=mj, chart_derivative_bound=lip,frames=vals)


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);d0,center,pole0=base_budget()
    result=dict(initial_diameter=d0,center=center,initial_polar_chord=pole0,screen=[],steps=[])
    def save():
        (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    for w in cfg['widths']:
        for angle in cfg['turns']:
            p=Phase(w,angle*np.pi)
            pts,d1=Curve(p,1.).poles()
            # Rate is proportional to the smallest directional lapse, with cutoff at most one.
            shear=A*p.angle/(2*p.mass)
            exact=shear/np.hypot(1,shear);macro=(d1-pole0)/2;de=(d1-d0)/2
            score=float(exact+3*max(0,.3*d0+.04-macro)+2*max(0,.12-de))
            row=dict(width=w,angle=angle,endpoint_chord=d1,macro=macro,hausdorff=de,error_bound=exact,score=score)
            result['screen'].append(row)
    selected=min(result['screen'],key=lambda z:z['score']);print('BISHOP_SELECTED',json.dumps(selected),flush=True)
    for v in result['screen']:print('BISHOP_ENDPOINT',json.dumps(v),flush=True)
    p=Phase(selected['width'],np.pi*selected['angle']);ts=np.linspace(0,1,9)
    keys=[]
    for t in [0,1]:
        for kind in ['w','z','s','a']:
            for c in [-1.65,0.,1.65]:
                for m in ((0,1,-1) if kind in ['w','z'] else (0,1)):
                    keys.append((kind,c,2.05,m,t))
    trial=Trial(p,ts,keys);train=Trial(p,ts[::2],keys);c=np.zeros(len(keys))
    work=measure(trial,c,cfg['guard'],.06,p,d0);result['baseline']=work
    print('BISHOP_BASE',json.dumps({k:v for k,v in work.items() if k!='frames'}),flush=True);save()
    for iteration in range(cfg['stages']):
        s,u=layout(*cfg['training'],.051+.173*iteration,p)
        step,old,bound=action(train,c,s,u)
        rows=[];chosen=None;best=work['error']
        for amp in [1.,.5,.2,.07,.025]:
            y=c+amp*step
            z=measure(trial,y,cfg['guard'],.06,p,d0)
            safe=(z['chart_derivative_bound']<.82 and z['curvature']*.1*z['diameter_upper']<.996 and
                  max(z['normal_balls'])<2e-7 and selected['macro']>.3*z['diameter_upper'] and selected['endpoint_chord']>z['diameter_upper'])
            rows.append([amp,z['error'],z['curvature'],z['normal_balls'],z['diameter_upper'],safe])
            if safe and z['error']<best-1e-8:best=z['error'];chosen=(y,z)
        if chosen is not None:c,work=chosen
        rec=dict(stage=iteration,training=old,linear_bound=bound,trials=rows,accepted=chosen is not None,
                 accepted_error=work['error'],step=step.tolist(),controls=c.tolist())
        result['steps'].append(rec);save();print('BISHOP_STEP',json.dumps({k:v for k,v in rec.items() if k not in ['step','controls']}),flush=True)
    result['held']=[measure(trial,c,lay,sh,p,d0) for lay,sh in zip(cfg['held'],[.137,.371])]
    result['keys']=keys;result['controls']=c.tolist()
    result['time_end_poles']=[x.poles()[0].tolist() for x in trial.units]
    print('BISHOP_HELD',json.dumps([{k:v for k,v in z.items() if k!='frames'} for z in result['held']]),flush=True);save()
    np.savez_compressed(out/'recover.npz',controls=c,keys=np.array(keys),times=ts,width=p.w,angle=p.angle,
       parameters=[A,R,P['turn'],L,MID,POLE],poles=np.array(result['time_end_poles']))

if __name__=='__main__':main()
