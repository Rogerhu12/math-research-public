"""A fifth-degree signed correction to the retained compact d1 source."""
import hashlib
import json
import math
import sys
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np

from material_terminal_moments import Bank
from r508_material_scalar import Ball
from r596_selected_meridian_adjoint import gauss10


def density(x, precision=56):
    if min(x, 1-x) < Decimal('.001'):
        return (0., 0., 0.)
    with localcontext() as ctx:
        ctx.prec=precision
        u, v=1/x, 1/(1-x)
        f=(4-u-v).exp()
        a=u*u-v*v
        return float(f), float(f*a), float(f*(a*a-2*(u**3+v**3)))


class DensityMoments:
    def __init__(self):
        n=self.n=65536
        if np.finfo(np.longdouble).nmant<63:
            raise ValueError("extended precision")
        half=np.array([density(Decimal(i)/n)[:2] for i in range(n//2+1)],dtype=np.longdouble)
        v=np.r_[half[:,0],half[-2::-1,0]]
        d=np.r_[half[:,1],-half[-2::-1,1]]/n
        inc=v[1:]-v[:-1]
        self.c=np.stack((v[:-1],d[:-1],3*inc-2*d[:-1]-d[1:],-2*inc+d[:-1]+d[1:]))
        full=self.partial(np.arange(n),np.ones(n,dtype=np.longdouble))
        rows=full.reshape((256,256,3))
        local=np.cumsum(rows,axis=1,dtype=np.longdouble)
        outer=np.cumsum(np.vstack((np.zeros(3),local[:-1,-1])),axis=0,dtype=np.longdouble)
        self.prefix=np.vstack((np.zeros(3),(outer[:,None,:]+local).reshape((n,3))))
        self.mass=self.prefix[-1,0]
        if not .21<self.mass<.99:
            raise ValueError("kernel mass")

    def partial(self, idx, q):
        s=idx.astype(np.longdouble)/self.n
        integrals=[]
        for j in range(3):
            v=sum(self.c[k,idx]*q**(k+1+j)/(k+1+j) for k in range(4))/self.n
            integrals.append(v)
        a,b,c=integrals
        return np.stack((a,s*a+b/self.n,s*s*a+2*s*b/self.n+c/self.n**2),axis=1)

    def evaluate(self,q):
        idx=np.minimum(np.asarray(self.n*q,dtype=int),self.n-1)
        out=(self.prefix[idx]+self.partial(idx,self.n*q-idx))/self.mass
        out[q==1,0]=1
        out[q==1,1]=.5
        return out


def shape_models(env,L,R):
    K=DensityMoments()
    north,h,e,l,a=[np.longdouble(env[x]) for x in ('north','height','width','length','start')]
    t=(L.astype(np.longdouble)+R.astype(np.longdouble))/2
    u=(north-t)/h
    jets=np.zeros((6,len(t)),dtype=np.longdouble)
    in_transition=np.zeros(len(t),dtype=bool)
    for corner, jump in zip([a,a+l,a+3*l,a+4*l],[1,-2,2,-1]):
        v=u-corner
        q=np.clip(v/e,0,1)
        m=K.evaluate(q)
        jets[0]+=jump*h*h*(m[:,0]*v*v-2*e*v*m[:,1]+e*e*m[:,2])/2
        jets[1]-=jump*h*(v*m[:,0]-e*m[:,1])
        jets[2]+=jump*m[:,0]
        idx=np.flatnonzero((q>0)&(q<1))
        if len(idx):
            fd=np.array([density(Decimal(str(float(q[k])))) for k in idx]).T
            for j in range(3):
                jets[3+j,idx]+=jump*(-1)**(j+1)*fd[j]/(K.mass*(h*e)**(1+j))
        in_transition|=(L<north-h*corner+3e-14)&(R>north-h*(corner+e)-3e-14)
    r=(R.astype(np.longdouble)-L)/2
    errors=np.array([1.2e-16,3.7e-14,6e-10,8e-5,2.,1e6])
    def model(k):
        weights=np.stack([r**j/math.factorial(j) for j in range(6-k)])
        coefficients=np.asarray(jets[k:]*weights,dtype=float)
        mag=np.abs(coefficients).sum(axis=0)
        radius=errors[k:]@weights+3e18*in_transition*r**(6-k)/math.factorial(6-k)
        return coefficients,(np.asarray(radius+8e-16*mag,dtype=float)*(1+1e-12)+1e-145)
    return model(0),model(1)


def solve(root):
    notes=Path(__file__).resolve().parents[1]
    ref=notes/'2026-12-07-e68bc6c3-R577-interior-shell-response.py'
    env=dict(__file__=str(ref))
    argv=sys.argv[:];sys.argv=[str(ref),str(root),'models']
    try:
        exec(compile(ref.read_text().split('def prepare():')[0],str(ref),'exec'),env)
    finally:
        sys.argv=argv
    mesh=next(root.rglob('nodes.npy'))
    if hashlib.sha256(mesh.read_bytes()).hexdigest()!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff':
        raise ValueError("physical mesh")
    nodes=np.load(mesh);lo,hi=env['lower'],env['upper']
    bank=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    first=np.searchsorted(nodes,lo,'right')-1;end=np.searchsorted(nodes,hi)
    edges=np.unique(np.r_[lo,hi,nodes[(nodes>lo)&(nodes<hi)],bank.starts[(bank.starts>lo)&(bank.starts<hi)],
                         np.linspace(lo,hi,1+int(np.ceil((hi-lo)*2**19)))])
    L,R=edges[:-1],edges[1:]
    old=env['Bump']().models(L,R)
    (new0,err0),(new1,err1)=shape_models(env,L,R)
    def subtract(new,original):
        z=np.zeros_like(new);z[:len(original.c)]=np.stack(original.c)[:,:,0,0]
        return Ball(new)-Ball(z)
    delta0,delta1=subtract(new0,old[0]),subtract(new1,old[1])
    g,w=gauss10();g=g.at((slice(None),0,0));w=w.at((slice(None),0,0))
    order=np.arange(355);ii=np.arange(4)
    A=env['held'][:4];T=-A*3*ii;mass=np.where(order,.5,1.)
    am=np.sqrt(A[0]**2+np.sum(A[1:]**2)/2)*(1+1e-13);tm=np.sqrt(np.sum(T*T)/2)*(1+1e-13)
    plus=order[:,None]+ii;minus=abs(order[:,None]-ii);sg=np.sign(ii-order[:,None])
    cell=np.searchsorted(nodes,L,'right')-1
    piece=np.searchsorted(bank.starts,L,'right')-1
    data=np.zeros((end-first,7,355));numeric=np.zeros_like(data)
    profile2=np.zeros((end-first,3,355));bank2=np.zeros((end-first,3))
    for k in np.unique(piece):
        I=np.flatnonzero(piece==k);bk=bank.data(k);la,ra,*er=bank.rows[k][0]
        if max(R[I])>ra or np.any(R[I]>nodes[cell[I]+1]):
            raise ValueError("crossing clocks")
        def mix(c,p,odd=False,diff=False):
            u=Ball(bk[:,c,plus]);v=Ball(bk[:,c,minus])
            if odd:v=v*sg
            return (((u-v if diff else u+v)*p)/2).sum(axis=2)
        p1=Ball(bk[:,4,:355])-mix(0,A);p0=-mix(1,T,True)
        a1=mix(1,A,True,True);a0=-mix(2,T,False,True)
        v1=Ball(bk[:,6,:355]);v0=Ball(bk[:,5,:355])-mix(3,A)
        m1=np.stack([s.mag().sum(axis=0) for s in (p1,a1,v1)])*(1+1e-13)
        m0=np.stack([s.mag().sum(axis=0) for s in (p0,a0,v0)])*(1+1e-13)
        e1=np.array([er[4]+am*er[0],am*er[1],er[6]])
        e0=np.array([tm*er[1],tm*er[2],er[5]+am*er[3]])
        q1=v1+a1*(3*order);q0=v0+a0*(3*order)
        for start in range(0,len(I),16):
            ix=I[start:start+16];ic=cell[ix];dh=(Ball(R[ix])-Ball(L[ix])).at((slice(None),None))
            z=g.at((None,slice(None)))
            def loc(a,b):
                return ((Ball(L[ix,None])-a)+(Ball(R[ix,None])-b)+dh*z)/(Ball(b)-a)
            x=loc(nodes[ic,None],nodes[ic+1,None]);s=loc(la,ra)
            def shape(delta):
                v=Ball(0.)
                for j in reversed(range(len(delta.c))):
                    v=v*z+delta.at((j,ix,None))
                return v.at((slice(None),slice(None),None))
            D0,D1=shape(delta0),shape(delta1)
            def cubic(v):
                u=Ball(0.)
                for j in reversed(range(4)):
                    u=u*s.at((slice(None),slice(None),None))+v.at(j)
                return u
            P=cubic(p1)*D1+cubic(p0)*D0;Q=cubic(q1)*D1+cubic(q0)*D0
            leg=[Ball(1.),x]
            for j in range(2,7):
                leg.append(((2*j-1)*x*leg[-1]-(j-1)*leg[-2])/j)
            h=Ball(nodes[ic+1,None])-nodes[ic,None]
            vs=[(1-x)/2,(1+x)/2]+[(leg[j]-leg[j-2])/(2*j-1) for j in range(2,7)]
            ds=[-Ball(1.)/h,Ball(1.)/h]+[2*leg[j]/h for j in range(1,6)]
            shape3=(slice(None),slice(None),None)
            for j,(v,d) in enumerate(zip(vs,ds)):
                integral=((P*d.at(shape3)+Q*v.at(shape3))*w.at((None,slice(None),None))).sum(axis=1)*dh/2
                np.add.at(data[:,j],ic-first,integral.c)
                np.add.at(numeric[:,j],ic-first,integral.r+3e-12*abs(integral.c))
            erp=err1[ix,None,None]*m1+err0[ix,None,None]*m0
            floor=(abs(new1[:,ix]).sum(axis=0)+err1[ix])[:,None]*e1+(abs(new0[:,ix]).sum(axis=0)+err0[ix])[:,None]*e0
            length=(R[ix]-L[ix])*(1+1e-12)
            np.add.at(profile2,ic-first,length[:,None,None]*erp**2)
            np.add.at(bank2,ic-first,length[:,None]*floor**2)
    r=nodes[first+1:end+1]-nodes[first:end]
    energy=np.stack([r[:,None]*mass*(1+9*order**2)/56]*2+
                    [4*mass/(r[:,None]*(2*j-1)) for j in range(2,7)],axis=1)
    num=float(np.sqrt(np.sum(numeric**2/energy)))*(1+1e-8)+1e-145
    profile2=profile2*(1+1e-9)+1e-145;bank2=bank2*(1+1e-9)+1e-145
    dst=root/'refined-d1-control.npz'
    np.savez(dst,nodes=nodes[first:end+1],first=first,end=end,order=order,delta=data,numeric=numeric*(1+1e-9)+1e-145,
             profile2=profile2,coefficient2=bank2)
    proof=dict(first=int(first),end=int(end),slices=len(L),numeric=num,
               profileL2=(np.sqrt(np.sum(profile2/mass,axis=(0,2)))*(1+1e-9)).tolist(),
               coefficientL2=(np.sqrt(np.sum(bank2,axis=0))*(1+1e-9)).tolist(),
               sha=hashlib.sha256(dst.read_bytes()).hexdigest())
    print('REFINED_D1_SIGNED',json.dumps(proof),flush=True)


if __name__=='__main__':
    solve(Path(sys.argv[1]))
