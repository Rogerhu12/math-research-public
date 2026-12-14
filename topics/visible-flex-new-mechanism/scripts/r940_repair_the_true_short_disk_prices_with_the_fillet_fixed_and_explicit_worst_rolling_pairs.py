"""Vary the genuine two radial surfaces against the certified whole-rim signal.

Shape comparisons use Stokes pairs of independent smooth world functions in
both directions. No common interior map participates in the optimization.
All displayed geometric diagnostics after deformation are finite samples.
"""
import os
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from scipy.linalg import eigh,svd
from r940_test_the_short_spindle_receivers_by_independent_world_functions_on_their_complete_disks import (
    rays,basis,boundary_jets,spindle,S,V
)
from r940_sample_the_complete_corridor_trimmed_initial_body_and_two_short_spindle_receivers import Short


def directions(n):
    j=np.arange(n)
    z=1-2*(j+.5)/n
    az=(j+.31)*2.399963229728653
    return np.column_stack((np.sqrt(1-z*z)*np.cos(az),np.sqrt(1-z*z)*np.sin(az),z))


def actuator(a):
    t=np.linspace(-V,V,1101)
    side=S(t)
    s=np.linspace(-S(V),S(V),1101)
    values=[spindle(a,k*side,t)[0] for k in [-1,1]]
    values +=[spindle(a,s,k*V+0*s)[0] for k in [-1,1]]
    rim=np.vstack(values);rim/=np.linalg.norm(rim,axis=1)[:,None]
    tree=cKDTree(rim)
    sigma=.9294921875 if a==.83 else .9091796875
    physical=Short(a,sigma).receiver
    direction=physical.x/np.linalg.norm(physical.x,axis=1)[:,None]
    critical=cKDTree(direction)
    center=[];width=[]
    for n,nominal_width in [(530,.72),(1280,.44),(2200,.27)]:
        pts=directions(n)
        pts=pts[(pts[:,1]>0)&(pts[:,2]>0)]
        # The material latitude on the star projection of the prescribed patch.
        true=spindle(a,0*t,t)[0]
        zp=true[:,2]/np.linalg.norm(true,axis=1)
        v=np.interp(pts[:,2],zp,t)
        yes=(pts[:,2]<=zp[-1]) & (np.arctan2(pts[:,1],pts[:,0])<S(v)/a)
        pts=pts[~yes]
        dist,_=tree.query(pts)
        crease,_=critical.query(pts)
        w=np.minimum(np.minimum(nominal_width,.91*np.maximum(0.,dist-.012)),.83*np.maximum(0.,crease-.012))
        keep=w>max(.12,nominal_width*.38)
        center.extend(pts[keep]);width.extend(w[keep])
    return np.array(center),np.array(width)


def basis_shape(n,centers,widths):
    B=np.zeros((len(n),len(centers)))
    D=np.zeros((len(n),3,len(centers)))
    H=np.zeros_like(B)
    for sy,sz in [(1,1),(-1,1),(1,-1),(-1,-1)]:
        c=centers*np.array([1,sy,sz])
        dot=n@c.T
        q=np.maximum(0.,1-2*(1-dot)/widths**2)
        B+=q**4
        V=c.T[None,:,:]-n[:,:,None]*dot[:,None,:]
        D+=V*(8*q**3/widths**2)[:,None,:]
        H+=48*q**2*(1-dot**2)/widths**4-16*q**3*dot/widths**2
    return B,D,H


def inverse_root(E):
    v,O=eigh(E)
    keep=v>v[-1]*2.e-10
    return O[:,keep]/np.sqrt(v[keep])


class Surface:
    def __init__(self,a,sigma,rule,degree,centers,widths):
        self.a=a
        obj=Short(a,sigma)
        self.n,self.w=rays(a,rule)
        self.X,self.normal=obj.surface(self.n)
        self.ro=np.linalg.norm(self.X,axis=1)
        c=(self.n*self.normal).sum(1)
        self.h=self.n-self.normal/c[:,None]
        self.B,self.D,self.H=basis_shape(self.n,centers,widths)
        _,self.grad=basis(self.n,degree)
        b,bd,wt=boundary_jets(a,2*rule)
        val,G=basis(b,degree);self.trace=val
        self.dtrace=np.einsum('ni,nib->nb',bd,G)*wt[:,None]
        self.area0=self.w@(self.ro**2/c)
        self.L=(self.H.T*self.w)@self.H
        # Uniform whole-sphere probes include the hard part; free sites alone
        # would miss cross comparisons to the true retained positions.
        full=directions(5500 if rule<45 else 9100)
        self.fb,self.fd,_=basis_shape(full,centers,widths)
        self.xx,self.nn=obj.surface(full)
        proj=(full*self.nn).sum(1)
        self.base_h=full-self.nn/proj[:,None]
        self.full=full
        old=cKDTree(self.xx)
        _,near=old.query(self.xx,k=22)
        rng=np.random.default_rng(80814)
        i=np.r_[np.repeat(np.arange(len(full)),7),np.repeat(np.arange(len(full)),3)]
        j=np.r_[near[:,[1,2,3,5,8,13,21]].ravel(),rng.integers(len(full),size=3*len(full))]
        d=self.xx[j]-self.xx[i]
        keep=(np.sum(d*d,axis=1)>2.e-4)&(np.sum(d*d,axis=1)<.90)
        self.p,self.q=i[keep],j[keep]
        sep=self.xx[self.q]-self.xx[self.p]
        self.allow=np.maximum(1.,2*.201*np.abs(np.sum(self.nn[self.p]*sep,axis=1))/np.sum(sep**2,axis=1)+.001)

    def metric(self,coeff):
        psi=self.B@coeff
        h=self.h+np.einsum('nik,k->ni',self.D,coeff)
        w=np.sqrt(1+(h*h).sum(1))
        H=np.einsum('ni,nib->nb',h,self.grad)
        wv=self.w*w
        n=len(w);m=H.shape[1]
        G=(self.grad*np.sqrt(wv)[:,None,None]).reshape(3*n,m)
        E=G.T@G-(H.T*(self.w/w))@H
        area=(self.ro**2*np.exp(2*psi))*wv
        da=2*(area@self.B)+np.einsum('n,ni,nik->k',area/w**2,h,self.D,optimize=True)
        return E,h,w,area.sum(),da

    def energy_grad(self,fields,h,w,load):
        grad=np.einsum('nib,b->ni',self.grad[:,:,:len(fields)],fields)
        pair=(h*grad).sum(1)
        derivative=(np.sum(grad*grad,axis=1)/w+pair*pair/w**3)[:,None]*h-2*(pair/w)[:,None]*grad
        return np.einsum('n,ni,nik->k',load*self.w,derivative,self.D,optimize=True)

    def rolling(self,coeff,penalty):
        h=self.base_h+np.einsum('nik,k->ni',self.fd,coeff)
        w=np.sqrt(1+(h*h).sum(1))
        N=(self.full-h)/w[:,None]
        X=self.xx*np.exp(self.fb@coeff)[:,None]
        i,j=self.p,self.q
        delta=X[j]-X[i]
        d2=np.sum(delta*delta,axis=1)
        normal=(N[i]*delta).sum(1)
        signed=2*.201*normal/d2
        bad=np.maximum(0.,np.abs(signed)-self.allow)
        # Smooth fourth-power tail cost penalizes the actual large deviations.
        ntop=min(180,len(bad))
        ix=np.argpartition(bad,-ntop)[-ntop:]
        weight=np.full(len(i),.15/len(i))
        weight[ix]+=.85/ntop
        cost=penalty*(weight@(bad**4+bad**2))
        price=penalty*weight*np.sign(signed)*(4*bad**3+2*bad)
        s=2*.201/d2
        source=(price*s)[:,None]*N[i]-(2*price*signed/d2)[:,None]*delta
        gx=np.zeros_like(X);gn=np.zeros_like(N)
        np.add.at(gx,j,source);np.add.at(gx,i,-source)
        np.add.at(gn,i,(price*s)[:,None]*delta)
        dh=-(gn-(gn*N).sum(1)[:,None]*N)/w[:,None]
        grad=self.fb.T@np.sum(gx*X,axis=1)+np.einsum('ni,nik->k',dh,self.fd,optimize=True)
        return cost,grad,np.quantile(abs(signed),[.95,.99,.999,1]).tolist()


class Fit:
    def __init__(self,rule,degree,acts):
        self.g=[Surface(a,sigma,rule,degree,*ac) for (a,sigma),ac in
                zip([(.83,.9294921875),(.66,.9091796875)],acts)]

    def evaluate(self,allc,degrees,amplitude,rolling,bending,details=False):
        c=np.split(allc,[self.g[0].B.shape[1]])
        state=[o.metric(coeff) for o,coeff in zip(self.g,c)]
        C=[np.zeros_like(d) for d in c];cost=0.;st=[];rr=[];changes=[]
        for degree in degrees:
            m=(degree+1)*(degree+2)//2-1
            E=[x[0][:m,:m] for x in state]
            A,V=[inverse_root(Y) for Y in E]
            Q=self.g[0].trace[:,:m].T@self.g[1].dtrace[:,:m]
            U,s,H=svd(A.T@Q@V,full_matrices=False)
            # Penalize every positive Stokes price in this test space.
            log=np.maximum(0.,2*np.log(s.clip(1e-12)))
            wt=1/len(degrees)
            cost+=wt*(np.sum(log**2)+log[0]**2)
            for k in np.flatnonzero(log>0):
                load=-2*wt*log[k]*(2 if k==0 else 1)
                for j,vec in enumerate([A@U[:,k],V@H[k]]):
                    C[j]+=self.g[j].energy_grad(vec,state[j][1],state[j][2],load)
            st.append(float(max(0.,(s[0]**2-1)/(s[0]**2+1))))
        for j,(o,coeff) in enumerate(zip(self.g,c)):
            E,h,w,ar,da=state[j]
            diff=ar-o.area0
            cost+=amplitude*diff**2+bending*coeff@o.L@coeff
            C[j]+=2*amplitude*diff*da+2*bending*(o.L@coeff)
            rc,dr,rolling_price=o.rolling(coeff,rolling)
            cost+=rc;C[j]+=dr
            rr.append(rolling_price)
            changes.append([float(ar),float(np.max(abs(o.B@coeff))),
                            float(np.max(np.linalg.norm(h-o.h,axis=1)))])
        if not details:return float(cost),np.concatenate(C)
        return dict(prices=st,area_radius_slope=changes,rolling=rr,cost=float(cost))


def held_boundary_response(acts,vector,level):
    from scipy.sparse.linalg import splu
    from r940_balance_the_harmonic_disk_clocks_and_area_measures_of_three_short_physical_receivers import (
        local,stiffness,radial,material,transition,boundary,mesh
    )
    from r940_match_the_complete_boundary_response_matrices_of_three_short_spindle_disks import harmonic_traces
    radial.radius=boundary
    material.twist=transition
    r,t,points,faces=mesh(level,4*level)
    fi=np.flatnonzero(r<1);bd=np.flatnonzero(r==1)
    s,v,_=radial.coords(r,t)
    trace=harmonic_traces(len(bd),14)[:,1:]
    S0=.5*(trace.T@np.roll(trace,-1,axis=0)-np.roll(trace,-1,axis=0).T@trace)
    piece=np.split(vector,[len(acts[0][0])])
    grams=[]
    for (a,sigma),(centers,widths),coeff in zip([(.83,.9294921875),(.66,.9091796875)],acts,piece):
        obj=Short(a,sigma)
        direction=obj.axis(s,v)
        direction=direction/np.linalg.norm(direction,axis=1)[:,None]
        X=obj.surface(direction)[0]
        for k in range(0,len(X),1000):
            B=basis_shape(direction[k:k+1000],centers,widths)[0]
            X[k:k+1000]*=np.exp(B@coeff)[:,None]
        F,inv,A=local(X,faces)
        L=stiffness(inv,A,faces,len(X))
        U=np.empty((len(X),trace.shape[1]));U[bd]=trace
        U[fi]=splu(L[fi][:,fi].tocsc()).solve(-L[fi][:,bd]@trace)
        E=trace.T@(L@U)[bd];grams.append((E+E.T)/2)
    A,B=[inverse_root(m) for m in grams]
    mv=svd(A.T@S0@B,compute_uv=False)[0]**2
    lam=eigh(grams[0],grams[1],eigvals_only=True)
    ratio=max(lam[-1],1/lam[0])
    return dict(rings=level,stokes=float((mv-1)/(mv+1)),
                direct=float((ratio-1)/(ratio+1)))


def main():
    rule=int(os.environ.get('RINGS','28'))
    acts=[actuator(a) for a in [.83,.66]]
    print('PHYSICAL_ACTUATORS',[len(a[0]) for a in acts],flush=True)
    train=Fit(rule,5,acts);hold=Fit(rule+15,7,acts)
    x=np.zeros(sum(len(a[0]) for a in acts))
    rows=[]
    for stage,(deg,rp,bp) in enumerate([([2],.0,.0),([2],.15,.000025),([2,4],1.5,.000035),([2,5],20.,.000045),([2,5],300.,.000045)]):
        if stage:
            if stage==1:
                rng=np.random.default_rng(76313)
                u=rng.normal(size=len(x));u/=np.linalg.norm(u)
                pt=.0005*rng.normal(size=len(x))
                eps=2.e-7
                fd=(train.evaluate(pt+eps*u,deg,4.,rp,bp)[0]-train.evaluate(pt-eps*u,deg,4.,rp,bp)[0])/(2*eps)
                grad=train.evaluate(pt,deg,4.,rp,bp)[1]@u
                print('TRUE_WORLD_SHAPE_GRADIENT',fd,grad,flush=True)
                assert abs(fd-grad)<3.e-5*(1+abs(fd))
            opt=minimize(lambda y:train.evaluate(y,deg,4.,rp,bp),x,jac=True,method='L-BFGS-B',
                         bounds=[(-.22,.22)]*len(x),options=dict(maxiter=90,maxls=20,ftol=2e-9))
            x=opt.x
        row=dict(stage=stage,train=train.evaluate(x,deg,4.,rp,bp,True),
                 independent=hold.evaluate(x,[2,4,7],4.,rp,bp,True),
                 held_boundary=held_boundary_response(acts,x,rule+23))
        rows.append(row);print('STRICT_SHORT_RETURN_REPAIR',json.dumps(row),flush=True)
        Path('strict-short-world.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed('strict-short-world.npz',coeff=x)

if __name__=='__main__':
    main()
