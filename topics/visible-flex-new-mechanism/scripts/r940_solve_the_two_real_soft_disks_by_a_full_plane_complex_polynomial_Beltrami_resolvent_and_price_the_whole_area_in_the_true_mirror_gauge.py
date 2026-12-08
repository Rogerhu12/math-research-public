"""Two-disk free-space Cauchy and Beurling operators on disk-polynomial inputs."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import Delaunay
from refined_whole_parent import harmonics


def rec(key,**values):
    print(key,json.dumps(values,allow_nan=False),flush=True)


def grid(nr,na,rad,center):
    s,g=np.polynomial.legendre.leggauss(nr)
    z=(np.sqrt((s+1)/2)[:,None]*np.exp(2j*np.pi*(np.arange(na)+.5)/na)).ravel()
    return np.vstack([1j*center+rad*z,-1j*center+rad*z]),np.repeat(g/(2*na),na)


def modes(nmax):
    out=[]
    for n in range(nmax+1):
        for m in range(-n,n+1,2):
            terms=[]
            for j in range((n-abs(m))//2+1):
                den=math.factorial(j)*math.factorial((n+abs(m))//2-j)*math.factorial((n-abs(m))//2-j)
                ck=(-1)**j*(math.factorial(n-j)//den)*math.sqrt(n+1)
                terms.append(((n-2*j+m)//2,(n-2*j-m)//2,ck))
            out.append((n,m,terms))
    return out


def matrices(z,terms,inside,op):
    nmax=max(t[0] for t in terms)
    if op=='source' and not inside:
        return np.zeros((len(z),len(terms)),complex)
    if inside:
        u=np.ones((nmax+3,len(z)),complex)
        for j in range(1,len(u)):u[j]=u[j-1]*z
    else:
        u=np.ones((nmax+3,len(z)),complex)
        for j in range(1,len(u)):u[j]=u[j-1]/z
    a=np.zeros((len(z),len(terms)),complex)
    for k,(_,_,expansion) in enumerate(terms):
        v=a[:,k]
        for m,n,c in expansion:
            if op=='source':
                v+=c*u[m]*u[n].conj()
            elif inside:
                if op=='C':
                    v+=c/(n+1)*u[m]*u[n+1].conj()
                    if m>=n+1:v-=c/(n+1)*u[m-n-1]
                else:
                    if m:v+=c*m/(n+1)*u[m-1]*u[n+1].conj()
                    if m>=n+2:v-=c*(m-n-1)/(n+1)*u[m-n-2]
            elif m<=n:
                if op=='C':v+=c/(n+1)*u[n+1-m]
                else:v+=c*(m-n-1)/(n+1)*u[n+2-m]
    return a


def apply_block(points, center, rad, modeset, coefficients, op, forced=None):
    ans=np.zeros(len(points),complex)
    for d,cc in enumerate((1j*center,-1j*center)):
        zz=(points-cc)/rad
        inside=(abs(zz)<=1) if forced is None else np.full(len(points),d==forced)
        for where,interior in ((inside,True),(~inside,False)):
            if np.any(where):
                block=matrices(zz[where],modeset,interior,op)
                ans[where]+=block@coefficients[d]*(rad if op=='C' else 1.)
    return ans


def solve(mu,nr,na,rad,c,L):
    modeset=modes(L);wp,wt=grid(nr,na,rad,c);m=len(modeset)
    h=np.empty((2,m),complex);T=np.empty((2*m,2*m),complex)
    for k,cc in enumerate((1j*c,-1j*c)):
        zz=(wp[k]-cc)/rad;Z=matrices(zz,modeset,True,'source')
        Gram=Z.conj().T@(wt[:,None]*Z)
        if np.max(abs(Gram-np.eye(m)))>2e-8:raise ArithmeticError(('orthonormality',float(abs(Gram-np.eye(m)).max())))
        adj=Z.conj().T*(wt*mu[k])[None,:];h[k]=adj.sum(axis=1)
        for j,cc2 in enumerate((1j*c,-1j*c)):
            B=matrices((wp[k]-cc2)/rad,modeset,k==j,'B')
            T[k*m:(k+1)*m,j*m:(j+1)*m]=adj@B
    coef=np.linalg.solve(np.eye(2*m)-T,h.ravel()).reshape(2,m)
    p=np.zeros(2*m,complex)
    for _ in range(11):p=h.ravel()+T@p
    return modeset,coef,dict(galerkin_error=float(np.linalg.norm(coef.ravel()-h.ravel()-T@coef.ravel())),
                             finite_neumann_11_difference=float(np.linalg.norm(p-coef.ravel())),
                             finite_contraction=float(np.linalg.norm(T,2)))


def residual(mu,nr,na,rad,c,modeset,coef):
    wp,wt=grid(nr,na,rad,c);err=0.;mx=0.
    for j in range(2):
        for st in range(0,len(wt),2304):
            sl=slice(st,st+2304);v=wp[j,sl]
            nu=apply_block(v,c,rad,modeset,coef,'source',j)
            bn=apply_block(v,c,rad,modeset,coef,'B',j)
            diff=nu-mu[j,sl]*(1+bn);err+=np.dot(wt[sl],abs(diff)**2);mx=max(mx,float(abs(diff).max()))
    return float(np.sqrt(np.pi*rad**2*err)),mx


def interpolate_density(w,density,targets,cc,r,t):
    take=abs(w-cc)<abs(w+cc)
    boundary=cc+r*np.exp(2j*np.pi*np.arange(2048)/2048)
    pts=np.r_[w[take],boundary];val=np.r_[density[take],1./abs(boundary**2+t**2)**2]
    xy=np.c_[pts.real,pts.imag];z=np.c_[targets.real,targets.imag]
    tri=Delaunay(xy);simp=tri.find_simplex(z,tol=3e-10)
    if np.any(simp<0):raise ArithmeticError('density target')
    trans=tri.transform[simp];uv=np.einsum('nij,nj->ni',trans[:,:2],z-trans[:,2]);bc=np.c_[uv,1-uv.sum(axis=1)]
    return np.sum(bc*val[tri.simplices[simp]],axis=1)


def values(w,c,r,mod,coef):
    out=np.empty(len(w),complex)
    for a in range(0,len(w),2500):
        sl=slice(a,a+2500);out[sl]=w[sl]+apply_block(w[sl],c,r,mod,coef,'C')
    return out


def moment_price(w,weights,c,r,t,mod,coef):
    A,B,E=values(np.array([0.,t,-t],complex),c,r,mod,coef)
    B-=A;four=abs((E-A)/B+1)
    value=values(w,c,r,mod,coef);n=value-A;d=B
    x=n-1j*d;y=d-1j*n;den=abs(x)**2+abs(y)**2;xy=x*np.conj(y)
    U=np.stack([2*xy.real,2*xy.imag,abs(x)**2-abs(y)**2],axis=1)/den[:,None]
    result=np.zeros(49)
    for i,Y,_ in harmonics(U,6,False):result[i]=np.dot(weights,Y)
    W=np.array([np.exp(-.09*l*l)/(1+l)**2*(m!=0) for l in range(7) for m in range(-l,l+1)])
    return result,dict(J=float(.5*result@(W*result)),total_area=float(weights.sum()),b_real=float(B.real),
                       b_imag=float(B.imag),fourth_anchor_error=float(four))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        r=float(z['disk_radius']);c=float(z['center_abs']);P=float(z['waist_period'])
        mu32=np.stack([z[f'mu_aff_{k}-32-128'].ravel() for k in range(2)])
        mu64=np.stack([z[f'mu_aff_{k}-64-256'].ravel() for k in range(2)])
        mu96=np.stack([z[f'mu_aff_{k}-96-384'].ravel() for k in range(2)])
    with np.load(next(root.rglob('true-material-stations-two-disk-world-Beltrami-and-six-jet-plane-derivatives.npz'))) as z:
        cloud=z['w'];den=z['physical_area_density']
    t=np.pi/P;h=1.08;v,wt=grid(64,256,r,c)
    soft=np.r_[v[0],v[1]]
    sw=np.r_[wt*interpolate_density(cloud,den,v[0],1j*c,r,t),wt*interpolate_density(cloud,den,v[1],-1j*c,r,t)]*np.pi*r**2
    yy,yw=np.polynomial.legendre.leggauss(48);ds=P/384
    coord=(np.arange(384)[None,:]+.5)*ds+1j*h*yy[:,None]
    hard=(t/np.tan(t*coord)).ravel();hw=np.repeat(yw*h*ds,384)
    w=np.r_[soft,hard];weight=np.r_[sw,hw];res=[]
    for L in cfg['total_orders']:
        data=mu32 if L<=8 else mu64;nr,na=(32,128) if L<=8 else (64,256)
        mod,coef,rpt=solve(data,nr,na,r,c,L)
        gap,mx=residual(mu96,96,384,r,c,mod,coef)
        moment,score=moment_price(w,weight,c,r,t,mod,coef)
        receipt=dict(degree=L,mode_count=2*len(mod),input='physical_affine_reconstruction',
                     sampled_L2_global_residual=gap,sampled_max_global_residual=mx,
                     conditional_solve_L2_error_if_residual_certified=gap/(1-.121692),**rpt,**score)
        rec('NONPERIODIC_TWO_DISK_BELTRAMI_CORRECTION',**receipt);res.append(receipt)
        np.savez_compressed(out/f'two-true-disk-polynomial-and-registered-moments-degree-{L}.npz',coef=coef,moments=moment,
                            disk_radius=r,center_abs=c,waist_period=P,mode_ids=np.array([(n,m) for n,m,_ in mod]))
        (out/'all-global-two-disk-Beurling-prices.json').write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':main()
