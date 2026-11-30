"""Change the real inlay using smooth positive densities along the spatial tangent of each wing."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('tangent_density',HERE/'3f95_short_cooriented_tangent_density.py')
D=importlib.util.module_from_spec(sp);sp.loader.exec_module(D)
SHAPE=(2,3,6,5)


def free_rows(y,w,h,side):
    l,r=(-4*w,h) if side==0 else (h,4*w)
    phase=(y-l)/(r-l)
    return D.window(y,w,h)[:,None]*np.cos(phase[:,None]*np.arange(1,7)*np.pi)


def radial(a):
    b=1-a
    return [a*b*b,2*a*a*b,a*a*a]


def time(t):
    return np.array([1.,np.cos(t),np.sin(t),np.cos(2*t),np.sin(2*t)])


def addition(co):
    def density(y,w,h,t,a,side):
        rz=radial(a)
        coeff=co[side]@time(t)
        raw=free_rows(y,w,h,side)
        return sum((r*(raw@k) for r,k in zip(rz,coeff)),D.Jet(0.))
    return density


def whiten(g,m):
    e,f,G=np.moveaxis(g,-1,0);k=f/e;d=G-f*k
    a,b,c=np.moveaxis(m,-1,0)
    return np.stack((a/e,(b-k*a)/np.sqrt(e*d),(c-2*k*b+k*k*a)/d),-1)


def score(m):
    a,b,c=np.moveaxis(m,-1,0)
    return (abs(a+c)+np.hypot(a-c,2*b))*.5


def curvature(j):
    V,U,A,B,C=j[1:]
    N=np.cross(V,U);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
    l,m,n=[np.sum(N*q,axis=-1) for q in (A,B,C)]
    e,f,g=[np.sum(v*w,axis=-1) for v,w in ((V,V),(V,U),(U,U))]
    H=(g*l-2*f*m+e*n)/(2*area*area)
    return abs(H)+np.sqrt(np.maximum(0.,H*H-(l*n-m*m)/(area*area)))


class Mesh:
    def __init__(self,seed,x,y,ts,order):
        self.R=D.Material(seed,x,y,order)
        self.target=self.R.target()
        self.g=seed.frozen_metric(self.R.x,self.R.y,12);self.ts=ts
        self.gram=seed.first_form

    def phase(self,co,t,derivatives):
        R=self.R;ny=len(R.y);N=len(R.all_y);K=R.ordered
        if derivatives:
            delta=np.zeros((2,len(R.x),ny,*SHAPE,3))
            cached=D.coef(R.all_y,t)

        def columns(i,a,p,parts,z,zi,T0,Ty,f,q,gpos):
            _,T,_,_=D.native(cached,a,p)
            tn=np.stack([tc.values(N)[:,:2] for tc in T],axis=1)
            all_t,all_tx=tn[:,:,0],tn[:,:,1]
            for side,part in enumerate(parts):
                bn,weights,win,G,Gx=part[3]
                b=np.column_stack([v.values(N)[:,0] for v in bn])
                bx=np.column_stack([v.values(N)[:,1] for v in bn])
                inside=(R.all_y<R.seed.H_CENTER) if side==0 else (R.all_y>R.seed.H_CENTER)
                raw=free_rows(R.all_y,R.seed.WIDTH,R.seed.H_CENTER,side)
                k=np.linalg.solve(G,(b*weights[:,None]).T@raw)
                kx=np.linalg.solve(G,(bx*weights[:,None]).T@raw-Gx@k)
                h=inside[:,None]*(raw-win[:,None]*(b@k))
                hx=-inside[:,None]*win[:,None]*(bx@k+b@kx)
                ht=h[:,:,None]*all_t[:,None,:]
                hxt=hx[:,:,None]*all_t[:,None,:]+h[:,:,None]*all_tx[:,None,:]
                pack=np.concatenate((h[:,:,None],hx[:,:,None],ht,hxt),axis=2)
                _,ic=R.integrate_rows(pack.reshape(N,-1))
                obs=np.array([R.at(ic,row,v) for row,v in zip(zi,z)]).reshape(ny,6,8)
                mass,mass_x=obs[:,:,0],obs[:,:,1]
                P=obs[:,:,2:5]-T0[:,None,:]*mass[:,:,None]
                # The fixed-material longitudinal derivative differentiates both
                # the tangent and its true inverse-arclength coordinate.
                cc=c_new[i*ny:(i+1)*ny]
                _,local_t,_,_=D.native(cc,a,p)
                Tx=np.column_stack([v.values(ny)[:,1] for v in local_t])
                V=(obs[:,:,5:8]-T0[:,None,:]*mass_x[:,:,None]
                   -(Tx+Ty*(q/f)[:,None])[:,None,:]*mass[:,:,None])
                U=-(Ty*(gpos[:,0]/f)[:,None])[:,None,:]*mass[:,:,None]
                for k,r in enumerate(radial(a)):
                    delta[0,i,:,side,k]=((r.d*P+r.v*V)[:,:,None,:]*time(t)[None,None,:,None])
                    delta[1,i,:,side,k]=((r.v*U)[:,:,None,:]*time(t)[None,None,:,None])

        # The consumer takes the same inverse points as the field, never an
        # interpolated copy of the native tangent at the old material y.
        if derivatives:
            plans=D.setup(R,self.target,t,addition(co))
            c_new=D.coef(np.concatenate([item[-1] for item in plans]),t)
        j,receipts=D.field(R,self.target,t,addition(co),columns if derivatives else None)
        dev=self.gram(j)-self.g
        val=whiten(self.g,dev)
        if not derivatives:return val,curvature(j),j,receipts,None
        dV,dU=delta.reshape((2,len(R.x),ny,-1,3))
        def dot(v,d):return np.einsum('xyc,xyjc->xyj',v,d)
        V,U=j[1:3]
        dform=np.stack((2*dot(V,dV),dot(U,dV)+dot(V,dU),2*dot(U,dU)),-1)
        return val,curvature(j),j,receipts,whiten(self.g[:,:,None,:],dform)

    def observe(self,co,jac=False):
        vals=[];acts=[];best=[0.,0.,0.,np.inf,0.];worst=[None,None];ends={}
        for t in self.ts:
            val,k,js,receipt,dv=self.phase(co,t,jac)
            if jac:vals.append(val.reshape(-1,3));acts.append(dv.reshape(-1,np.prod(SHAPE),3))
            s=score(val)
            for n,field in enumerate((s,k)):
                ids=np.unravel_index(np.argmax(field),field.shape)
                if field[ids]>best[n]:
                    best[n]=float(field[ids]);worst[n]=[float(self.R.x[ids[0]]),float(self.R.y[ids[1]]),float(t)]
            best[2]=max(best[2],float(abs(self.gram(js)[...,2]-self.g[...,2]).max()))
            best[3]=min(best[3],min(v['minimum'] for v in receipt))
            best[4]=max(best[4],max(v['residual'] for v in receipt))
            if (t==0. or t==np.pi) and 0. in self.R.x and self.R.seed.H_CENTER in self.R.y:
                ix=np.where(self.R.x==0.)[0][0];iy=np.where(self.R.y==self.R.seed.H_CENTER)[0][0]
                U=js[2,ix,iy];P=js[0,ix,iy]
                ends[t]=(P[1],P[2],np.arctan2(U[2],U[1]))
        h=None
        if len(ends)==2:
            yi,zi,ai=ends[0.];_,zf,af=ends[np.pi];d=ai-af
            h=(.70960-yi)*np.sin(d)-2*.228056473465*np.sin(d/2)**2+zi*np.cos(d)-zf
        ans=dict(peak=best[0],K=best[1],G=best[2],min_density=best[3],four_moments=best[4],
                 sites=worst,held=float(h) if h is not None else None)
        return ans,(np.concatenate(vals),np.concatenate(acts)) if jac else None


def direction(models):
    a=np.concatenate([q[0] for q in models]);b=np.concatenate([q[1] for q in models])
    rows=[];rhs=[]
    for sign in (-1,1):
        theta=.5*np.arctan2(sign*2*a[:,1],sign*(a[:,0]-a[:,2]))
        c,s=np.cos(theta),np.sin(theta)
        n=sign*np.stack((c*c,2*s*c,s*s),axis=-1)
        v=(n*a).sum(-1)
        j=np.einsum('nk,nmk->nm',n,b)
        rows.append(j);rhs.append(-v)
    J=np.concatenate(rows)*1e6
    mat=np.column_stack((J,-np.ones(len(J))))
    fit=linprog(np.r_[np.zeros(J.shape[1]),1.],A_ub=mat,b_ub=np.concatenate(rhs)*1e6,
                bounds=[(-.004,.004)]*J.shape[1]+[(0.,None)],method='highs')
    if not fit.success:raise ArithmeticError(fit.message)
    return fit.x[:-1].reshape(SHAPE),fit.x[-1]*1e-6


def mesh(seed,stagger):
    if stagger==0:
        xx=np.r_[0.,.111,.151,.1682,.197,.225,.252,.284,.332,.358865,.382]
        yy=np.r_[np.linspace(-.0388,.0388,42),-.00278,.00485,.009594,.014528175]
        tt=np.linspace(0,np.pi,7)
    elif stagger==1:
        xx=np.r_[0.,-.171118,.119,.146,.171118,.207,.247,.277,.309,.351,.368,.388]
        yy=np.r_[np.linspace(-.03867,.03867,47),-.00278744,.00485,.009594,.014528175]
        tt=np.r_[0.,(np.arange(6)+.41)*np.pi/6,np.pi]
    else:
        xx=np.r_[0.,.111,.137,.162,.177,.202,.233,.252,.271,.307,.337,.358865,.379]
        yy=np.r_[np.linspace(-.0388,.0388,67),-.00278,.00485,.009594,.014528175]
        tt=np.r_[0.,(np.arange(8)+.69)*np.pi/8,np.pi]
    return Mesh(seed,np.unique(xx),np.unique(yy),np.unique(tt),5 if stagger<2 else 6)


def main(steps):
    seed=D.C.M.N.Surface(8).s
    meshes=[mesh(seed,j) for j in range(3)]
    co=np.zeros(SHAPE)
    def emit(stage,**args):print(json.dumps(dict(stage=stage,**args)),flush=True)
    # Check mixed inverse + moment derivatives against actual integrated
    # positions for a multidimensional deterministic, nonconstant direction.
    test=Mesh(seed,[.1682,.252],[.00485,.009594,-.00278],[.7],6)
    d=np.cos(np.arange(co.size)*.37).reshape(SHAPE)
    a,_,_,_,jac=test.phase(co,.7,True)
    ep=2e-6
    plus=test.phase(co+ep*d,.7,False)[0];minus=test.phase(co-ep*d,.7,False)[0]
    fd=(plus-minus)/(2*ep);exact=np.einsum('xync,n->xyc',jac,d.ravel())
    err=float(abs(fd-exact).max());signal=float(abs(exact).max())
    emit('true_position_density_jacobian',absolute=err,signal=signal)
    if err>max(8e-9,.01*signal):raise ArithmeticError(('physical Jacobian',err,signal))
    history=[m.observe(co)[0] for m in meshes]
    emit('positive_density_parent',observations=history)
    for i in range(steps):
        d,pred=direction([m.observe(co,True)[1] for m in meshes[:2]])
        choice=[]
        for scale in (1.,.5,.25,.125,.0625):
            c=co+scale*d
            try:now=[m.observe(c)[0] for m in meshes[:2]]
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                emit('density_trial_unavailable',iteration=i,scale=scale,reason=str(exc));continue
            emit('density_trial',iteration=i,scale=scale,linear_prediction=pred,selection=now)
            if all(row['peak']<old['peak']-1e-13 and row['K']<9.032 and row['G']<3e-12 and
                   row['held']>.055288557 for row,old in zip(now,history)):
                choice.append((max(row['peak'] for row in now),scale,c,now))
        if not choice:break
        _,scale,co,now=min(choice,key=lambda item:item[0])
        history=now+[meshes[2].observe(co)[0]]
        emit('physical_density_accepted',iteration=i,scale=scale,observations=history,
             sha=hashlib.sha256(co.astype('<f8').tobytes()).hexdigest(),controls=co.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=2);main(p.parse_args().steps)
