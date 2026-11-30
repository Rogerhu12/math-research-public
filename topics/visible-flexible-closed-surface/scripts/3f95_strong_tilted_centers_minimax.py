"""Same-target minimax directions in material coordinates and the three true centerline parameters."""
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import linprog

p=Path(__file__).with_name('3f95_strong_tilted_centers.py')
spec=importlib.util.spec_from_file_location('centers',p)
S=importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
KEYS=('beta','center','frequency')


def quadrature_geometry(params):
    b,amp,f=params
    r=np.linspace(0,1,401); x=r*r
    q=1-x
    beta=b*q**3;bp=-6*b*r*q**2;bpp=-6*b*q*(1-5*x)
    w=r*bp;w0=-3*x*q*q
    cs=np.cos(2*np.pi*f*x);ss=np.sin(2*np.pi*f*x)
    a=amp*w0*cs;ap=amp*(-6*r*q*(1-3*x)*cs-w0*4*np.pi*f*r*ss)
    rb=-3*amp*r*q*q*cs
    def integral(z):
        v=cumulative_trapezoid(z,r,initial=0.)
        return v-v[-1]
    cy=integral(-a*np.sin(beta));cz=.66437213550388+integral(a*np.cos(beta))
    j=150
    held=0.
    for sign in (-1,1):
        yy=cy[j]+sign*r[j]*np.cos(beta[j])
        zz=cz[j]+sign*r[j]*np.sin(beta[j])
        dy,dz=yy+cy,zz-cz
        held=max(held,np.hypot(r-abs(dy*np.cos(beta)-dz*np.sin(beta)),dy*np.sin(beta)+dz*np.cos(beta)).min())
    v=np.linspace(-1,1,65)[None,:]
    rr,bp,bpp,aa,ap,ww,rb,cy,cz,beta=[s[:,None] for s in (r,bp,bpp,a,ap,w,rb,cy,cz,beta)]
    t=aa+ww*v
    n=np.sqrt(1+t*t)
    m=(ap+(2*bp+rr*bpp)*v+bp*t*t*v)/n**3
    p=bp*np.sqrt(1-v*v)/n**2
    q=(rb+bp*v)/n
    k=(abs(m+q)+np.hypot(m-q,2*p))/2
    cn=-cy*np.sin(beta)+(cz+.12)*np.cos(beta);ct=cy*np.cos(beta)+(cz+.12)*np.sin(beta)
    support=(cn-t*(rr+ct*v))/n
    return float(held),float(np.max(k)),float(np.min(support))


def elevate(mat,degree,modes):
    n,m=np.array(mat).shape
    src=np.zeros((n,modes));src[:,:m]=mat
    while len(src)<degree+1:
        k=len(src)
        out=np.zeros((k+1,modes))
        t=np.arange(k+1)[:,None]/k
        out[1:]+=t[1:]*src
        out[:-1]+=(1-t[:-1])*src
        src=out
    return src


def unpack(data,n,m,keys=KEYS):
    c=np.array(data['coefficients']);n0,m0=data['n'],data['m']
    s=(n0+1)*(m0+1)
    u=elevate(c[:s].reshape(n0+1,m0+1),n,m+1)
    v=elevate(c[s:].reshape(n0+1,m0),n,m)
    return np.r_[u.ravel(),v.ravel(),[float(Fraction(data['physical'].get(k,'0'))) for k in keys]]


def current_spec(z):
    return {**{k:str(Fraction(float(v))) for k,v in zip(KEYS,z[-3:])},'target':'1/2'}


def values(mesh,z,with_jac):
    p=current_spec(z)
    if not with_jac:
        return S.evaluate(mesh,z[:-3],p)
    q,j=S.evaluate(mesh,z[:-3],p,True)
    x,u,e,aa,hh=mesh
    split=aa[0].shape[1]
    c=z[:-3]
    d=1+aa[0]@c[:split]
    v=u+hh[0]@c[split:]
    y=x*d*d
    w=-3*y*(1-y)**2
    b,amp,f=z[-3:]
    t=w*(amp*np.cos(2*np.pi*f*y)+2*b*np.cos(v))
    dt=np.column_stack([2*w*np.cos(v),w*np.cos(2*np.pi*f*y),-amp*w*2*np.pi*y*np.sin(2*np.pi*f*y)])
    dm=2*t[:,None]*dt
    p1=(1+aa[1]@c[:split])/np.sqrt(e)
    k=aa[2]@c[:split]
    return q,np.concatenate([j,np.stack([v[:,None]*dm for v in (p1*p1,p1*k,k*k)])],axis=2)


def supports(q,j,step,scale,keep):
    e,f,g=q
    if step is None:
        tt=q
    else:
        tt=q+np.einsum('csp,p->cs',j,step)
    theta=.5*np.arctan2(2*tt[1],tt[0]-tt[2])
    cs,sn=np.cos(theta),np.sin(theta)
    out=[]
    for sign,v,w in ((1,cs,sn),(-1,-sn,cs)):
        trial=sign*(v*v*tt[0]+2*v*w*tt[1]+w*w*tt[2])
        idx=np.argpartition(trial,-min(keep,len(trial)))[-keep:]
        a=np.stack([v[idx]**2,2*v[idx]*w[idx],w[idx]**2])*sign
        residual=np.sum(a*q[:,idx],axis=0)/scale
        rows=np.einsum('ck,ckp->kp',a,j[:,idx,:])/scale
        out.append((rows,residual))
    return out


def run(parent,out,n,m,steps,model=None):
    d=json.loads(parent.read_text())
    keys,real_values,physical_geometry,specification,phylim=(
        (KEYS,values,quadrature_geometry,current_spec,np.array([[.317,.46],[.35,.98],[.42,1.15]]))
        if model is None else model[:5])
    retract=None if model is None or len(model)<6 else model[5]
    ns=len(keys)
    z=unpack(d,n,m,keys)
    meshes=[S.polynomial_basis(n,m,55,25,0.),S.polynomial_basis(n,m,77,32,.44)]
    observer=S.polynomial_basis(n,m,121,55,.26)
    def score(c):return np.array([real_values(mesh,c,False).max() for mesh in meshes+[observer]])
    before=score(z)
    history=[]
    for it in range(steps):
        sites=[real_values(mesh,z,True) for mesh in meshes]
        base=before.max()
        selected=None
        current_geometry=np.array(physical_geometry(z[-ns:]))
        gradients=np.zeros((3,ns))
        for k in range(ns):
            delta=np.zeros(ns)
            delta[k]=2e-5
            gradients[:,k]=(np.array(physical_geometry(z[-ns:]+delta))-np.array(physical_geometry(z[-ns:]-delta)))/(4e-5)
        lower=np.array([.15700,-2.97,.338])
        signs=np.array([1.,-1.,1.])
        bundle=[]
        for q,j in sites:bundle+=supports(q,j,None,base,72)
        for level in range(5):
            a=np.vstack([r[0] for r in bundle])
            v=np.hstack([r[1] for r in bundle])
            col=np.maximum(np.max(np.abs(a),axis=0),.025)
            # Trust is measured after normalizing the variation in units of the current maximum.
            tau=.55
            bounds=[(-tau,tau) for _ in z]
            for j,(low,high) in enumerate(phylim):
                i=len(z)-ns+j
                bounds[i]=(max(-tau,(low-z[i])*col[i]),min(tau,(high-z[i])*col[i]))
            guards=np.zeros((3,len(z)+1))
            guards[:,-ns-1:-1]=-(signs[:,None]*gradients)/col[-ns:]
            limits=signs*current_geometry-lower
            inequalities=np.vstack([np.column_stack([a/col,-np.ones(len(v))]),guards])
            lm=linprog(np.r_[np.zeros(len(z)),1.],A_ub=inequalities,
                       b_ub=np.r_[-v,limits],bounds=bounds+[(0,2)],method='highs')
            if not lm.success:break
            direction=lm.x[:-1]/col
            for scale in (1,.65,.4,.25,.15,.08,.04,.02):
                cand=z+scale*direction
                if retract is not None:
                    cand=retract(cand)
                    if cand is None:
                        continue
                scored=score(cand)
                if scored.max() >= (base if selected is None else selected[0])-2e-8:continue
                held,k,sup=physical_geometry(cand[-ns:])
                if held<.1570 or k>2.97 or sup<.338:continue
                selected=(scored.max(),cand,scored,held,k,sup)
            for q,j in sites:bundle+=supports(q,j,direction,base,24)
        if selected is None:break
        _,z,before,held,k,sup=selected
        msg=dict(step=it+1,n=n,m=m,peaks=before.tolist(),parameters=z[-ns:].tolist(),held=held,k=k,support=sup)
        history.append(msg)
        print(json.dumps(msg),flush=True)
    output=dict(n=n,m=m,coefficients=z[:-ns].tolist(),physical=specification(z))
    out.write_text(json.dumps(output,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(dict(field=hashlib.sha256(out.read_bytes()).hexdigest(),steps=len(history),peaks=before.tolist(),physical=output['physical'])))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('parent',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--degree',type=int,default=5);ap.add_argument('--modes',type=int,default=4)
    ap.add_argument('--steps',type=int,default=8)
    o=ap.parse_args()
    run(o.parent,o.out,o.degree,o.modes,o.steps)
