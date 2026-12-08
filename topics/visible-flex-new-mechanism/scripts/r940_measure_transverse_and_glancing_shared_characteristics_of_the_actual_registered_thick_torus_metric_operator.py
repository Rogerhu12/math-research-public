"""Locate joint real characteristics and test the first two Hamilton brackets using true world spline derivatives."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import least_squares
from affine_prior import D
from density_mob import Family
from harmonic_world import grid
from true_density import hloads
from normal_characteristics import resultant
import geometry as E
import exact_periods as hp

ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]
def dot(a,b):return (a*b).sum(-1)
class Form:
    def __init__(self,fam,t,pars,target):
        sh=(97,109);c=fam.at(t);xx=grid(*sh).reshape(-1,2);T=E.Basis(xx,81,89,1).jets(c)[:,1:3]
        def build(L):return hp.Periods((T@L.T).reshape(*sh,2,3))
        def deriv(o,gs):return np.array([np.einsum('ij,kij->k',np.einsum('pki,pkj->ij',f.reshape(-1,2,3),T),gs) for f in hloads(o)])
        o=build(np.eye(3));j=deriv(o,D);directions=np.einsum('ka,kij->aij',j.T@np.linalg.inv(j@j.T),D)
        if target is None:target=o.H[0].copy()
        a=np.zeros(2)
        for _ in range(8):
            L=np.eye(3)+np.einsum('a,aij->ij',a,directions);o=build(L);r=o.H[0]-target
            if np.max(abs(r))<1e-12:break
            a-=np.linalg.solve(deriv(o,directions),r)
        assert np.max(abs(r))<1e-10
        self.H=target;self.w=c@L.T;self.b=pars[:3];self.shift=pars[3:]
    def values(self,z,need=False):
        if len(z)>4096:
            ans=[self.values(v,need) for v in np.array_split(z,(len(z)+4095)//4096)]
            return tuple(np.concatenate([v[i] for v in ans]) for i in range(2)) if need else np.concatenate(ans)
        xy=z+self.shift;iu,a=E.axis(xy[:,0],81,3 if need else 2);iv,b=E.axis(xy[:,1],89,3 if need else 2)
        raw=self.w[iu[:,:,None],iv[:,None,:]];V=[np.einsum('pi,pj,pijk->pk',a[i],b[j],raw) for i,j in ORD[:10 if need else 6]]
        X,u,v=V[:3];C=np.cross(u,v);bs=self.b@self.b;wd=2*(bs*X-self.b)
        D0=1-2*(X@self.b)+bs*dot(X,X);ell=dot(wd,C)
        h=np.stack([dot(C,w) for w in V[3:6]],axis=1);g=np.stack([dot(u,u),dot(u,v),dot(v,v)],axis=1)
        f=D0[:,None]*h+ell[:,None]*g;normal=np.linalg.norm(f,axis=1);f=f/normal[:,None]
        if not need:return f
        grad=[]
        for k,tk in enumerate((u,v)):
            uk,vk=V[3+k],V[4+k];ck=np.cross(uk,v)+np.cross(u,vk)
            dh=np.stack([dot(ck,V[3+j])+dot(C,V[6+j+k]) for j in range(3)],axis=1)
            dg=np.stack([2*dot(u,uk),dot(uk,v)+dot(u,vk),2*dot(v,vk)],axis=1)
            val=dot(wd,tk)[:,None]*h+D0[:,None]*dh+dot(wd,ck)[:,None]*g+ell[:,None]*dg
            val=(val-dot(val,f)[:,None]*f)/normal[:,None];grad.append(val)
        return f,np.stack(grad,axis=-1)

def symbol(pair,Y):
    vals=[];P=[]
    th=Y[:,2];x=np.cos(th);y=np.sin(th);t=np.c_[x,y]
    q=np.c_[x*x,2*x*y,y*y];qd=np.c_[-2*x*y,2*(x*x-y*y),2*x*y]
    for f in pair:
        B,Bx=f.values(Y[:,:2],True);dx=np.einsum('pi,pij->pj',q,Bx);dth=dot(qd,B)
        vals.append(dot(B,q));P.append(np.c_[-dth[:,None]*t,dot(t,dx)])
    # theta=arg(xi)-pi/2. The Hamilton field on homogeneous functions of degree zero is (-a_theta eta, eta.grad_x a).
    B,Bx=pair[1].values(Y[:,:2],True);db=np.c_[np.einsum('pi,pij->pj',q,Bx),dot(qd,B)]
    bracket=dot(P[0],db)
    return np.c_[vals[0],vals[1],bracket],np.stack(P,axis=1)

def crossings(pair,shape):
    z=grid(*shape,.317).reshape(-1,2);A,B=[v.values(z) for v in pair];r=resultant(A,B).reshape(shape);start=[];stop=[]
    for dim in (0,1):
        bb=(r*np.roll(r,-1,dim))<0;ii=np.flatnonzero(bb.ravel());st=z[ii];d=np.zeros(2);d[dim]=1/shape[dim]
        start.append(st);stop.append(st+d)
    lo=np.vstack(start);hi=np.vstack(stop)
    def res(x):return resultant(*[v.values(x) for v in pair])
    sign=np.sign(res(lo))
    for _ in range(29):
        mid=(lo+hi)/2;left=np.sign(res(mid))==sign;lo[left]=mid[left];hi[~left]=mid[~left]
    x=(lo+hi)/2;A,B=[v.values(x) for v in pair]
    cross=np.cross(A,B);M=np.empty((len(x),2,2));M[:,0,0]=cross[:,0];M[:,0,1]=M[:,1,0]=cross[:,1]/2;M[:,1,1]=cross[:,2]
    val,vec=np.linalg.eigh(M);axis=vec[np.arange(len(x)),:,np.argmax(abs(val),axis=1)]
    return np.c_[x%1,np.arctan2(axis[:,1],axis[:,0])%np.pi]

def main():
    p=Path('previous');w=Path('world');w.mkdir(exist_ok=True);fam=Family(p)
    pars=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')['coeff'];s0=Form(fam,0,pars[0],None);pair=[s0,Form(fam,1,pars[-1],s0.H)]
    Y=crossings(pair,(173,181));v,dirs=symbol(pair,Y)
    seeds=[]
    for k in np.argsort(abs(v[:,2])):
        a=Y[k]
        if any(np.linalg.norm((a[:2]-y[:2]+.5)%1.-.5)<.033 for y in seeds):continue
        seeds.append(a)
        if len(seeds)>=45:break
    roots=[]
    for a in seeds:
        def fun(v):
            q=symbol(pair,np.asarray(v)[None])[0][0];return q/np.array([1.,1.,15.])
        r=least_squares(fun,a,xtol=1e-11,ftol=1e-13,gtol=1e-11,max_nfev=60)
        if np.linalg.norm(fun(r.x))>1.e-6:continue
        x=np.r_[r.x[:2]%1,r.x[2]%np.pi]
        if any(np.linalg.norm((x[:2]-y[:2]+.5)%1.-.5)<2e-4 and abs((x[2]-y[2]+np.pi/2)%np.pi-np.pi/2)<.005 for y in roots):continue
        roots.append(x)
    R=np.array(roots).reshape(-1,3);vec=symbol(pair,R)[1] if len(R) else np.zeros((0,2,3))
    hh=[]
    for k in range(2):
        d=vec[:,k];m=np.linalg.norm(d,axis=1);unit=d/np.maximum(m[:,None],1e-12);rs=[]
        for delta in (2e-5,5e-6):
            b=(symbol(pair,R+delta*unit)[0][:,2]-symbol(pair,R-delta*unit)[0][:,2])/(2*delta)
            rs.append(b*m)
        hh.append(np.array(rs).T)
    hs=np.stack(hh,axis=1);report=dict(edge_crossings=len(Y),maximum_joint_root_error=float(np.abs(v[:,:2]).max()),
        bracket_absolute_range=[float(abs(v[:,2]).min()),float(abs(v[:,2]).max())],located_glancing=len(R),
        smallest_max_second_bracket=float(abs(hs[:,:,-1]).max(1).min()) if len(R) else None,
        largest_absolute_step_difference=float(abs(hs[:,:,0]-hs[:,:,1]).max()) if len(R) else None)
    np.savez_compressed(w/'physical-two-forms-common-rays-and-bracket-contacts.npz',edge_roots=Y,values=v,glancing=R,second_brackets=hs)
    (w/'shared-characteristic-finite-type-prices.json').write_text(json.dumps(report))
    print('actual characteristic transverse and glancing brackets',report,flush=True)
if __name__=='__main__':main()
