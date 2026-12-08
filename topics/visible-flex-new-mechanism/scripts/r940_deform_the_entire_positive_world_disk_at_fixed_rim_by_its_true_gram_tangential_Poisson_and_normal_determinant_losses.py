"""Descend the actual positive-disk world fields with the complete supported interior and fixed boundary traces."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from joined_material import member
from physical_cauchy_cap import field,values,radial


def basis(rho,f,fp,L,mmax,parts):
    x=rho*rho
    knots=np.r_[np.zeros(3),np.linspace(0,1,parts+1),np.ones(3)]
    count=len(knots)-4
    spl=BSpline(knots,np.eye(count),3)
    v,d,e=[spl(x,j)[:,:-3] for j in (0,1,2)]
    m=np.arange(mmax+1)[None,:,None];rn=rho[:,None,None]**m;x=x[:,None,None]
    v,d,e=[a[:,None,:] for a in (v,d,e)]
    b=rn*v;u=rn*(m*v+2*x*d);uu=rn*(m*(m-1)*v+(4*m+2)*x*d+4*x*x*e)
    a=(L*f)[:,None,None];fp=fp[:,None,None]
    B=np.stack([b,1j*m*b/a,u/a,(-m*m*b+fp*u)/a**2,1j*m*(u-fp*b)/a**2,
                (uu+(1-fp)*u)/a**2],axis=1)
    # Fix the Cartesian pole position, tangent frame and Hessian of the parent.
    B[:,:,0,:2]=0.;B[:,:,1,:1]=0.;B[:,:,2,:1]=0.
    return B


def setgrid(C,vals,ts,n,num,mmax,parts,scale=None):
    c,R,J,L,lam=vals;rho,f=radial(ts,c);fp=1-2*c*ts**2+c*ts**4
    B=basis(rho,f,fp,L,mmax,parts)
    if scale is None:
        scale=1/np.maximum(.05,np.sqrt((abs(B)**2).mean(axis=0).sum(axis=0)))
        scale=np.minimum(scale,2000)
    B*=scale[None,None,:,:];base=[]
    for q,r,d in zip(rho,L*f,fp):
        X,U,V,UU,UV,VV=field(C,q)
        base.append(np.stack([values(w,n)[::n//num] for w in (X,U/r,V/r,(UU+d*V)/r**2,(UV-d*U)/r**2,(VV+(1-d)*V)/r**2)]))
    base=np.asarray(base)
    kg=4*c*(1-ts**2)/(L**2*(1-2*c*ts**2/3+c*ts**4/5))
    return B,base,kg,scale


def spectral_matrix(weights,vectors):
    return (vectors*weights[...,None,:])@np.swapaxes(vectors,-2,-1)


def price(F,K,ori,weights,r,wgt,need,report=False):
    X,E,V,D11,D12,D22=np.moveaxis(F,1,0)
    c=np.cross(E,V);jac=np.linalg.norm(c,axis=-1)
    N=ori*c/np.maximum(jac,1e-15)[...,None]
    T=np.stack([E,V],axis=-1)
    G=np.swapaxes(T,-2,-1)@T
    II=-np.stack([np.sum(N*d,axis=-1) for d in (D11,D12,D12,D22)],axis=-1).reshape(G.shape)
    eig,vec=np.linalg.eigh(G)
    eig=np.maximum(eig,1e-13);logs=np.log(eig)
    scalar=np.sum(logs**2,axis=-1);gG=spectral_matrix(2*logs/eig,vec)
    Z=D11+D22;hn=np.sum(Z*N,axis=-1)
    tang=Z-hn[...,None]*N;tan2=np.sum(tang**2,axis=-1)
    kg=K[:,None]
    det=II[...,0,0]*II[...,1,1]-II[...,0,1]**2
    diff=det-kg
    adj=np.stack([II[...,1,1],-II[...,0,1],-II[...,1,0],II[...,0,0]],axis=-1).reshape(G.shape)
    gII=2*wgt[1]*r**4*diff[...,None,None]*adj
    loss=scalar+wgt[0]*r**2*tan2+wgt[1]*r**4*diff**2
    psd=0.
    for pencil,Gfac,Ifac in ((G-r*II,1.,-r),(r*II-r*r*kg[...,None,None]*G,-r*r*kg[...,None,None],r)):
        ev,vv=np.linalg.eigh(pencil);bad=np.minimum(ev,0.)
        psd+=np.sum(bad**2,axis=-1)
        diffcon=spectral_matrix(2*wgt[2]*bad,vv)
        gG+=Gfac*diffcon;gII+=Ifac*diffcon
    dist=np.linalg.norm(X,axis=-1);over=np.maximum(dist-4.81,0.)
    loss+=wgt[2]*psd+20*over**2
    stats=[float(np.max(abs(logs))),float(eig.min()),float(eig.max()),float(jac.min()),float(tan2.max()**.5),
           float(abs(diff).max()),float(2*dist.max()),float(np.sqrt(psd.max()))]
    if report:
        den=np.maximum(jac**2,1e-24)
        tr=(G[...,1,1]*II[...,0,0]+G[...,0,0]*II[...,1,1]-2*G[...,0,1]*II[...,0,1])/den
        detK=det/den
        km=.5*(abs(tr)+np.sqrt(np.maximum(tr*tr-4*detK,0)))
        stats+= [float(km.max()),float(detK.min())]
    if not need:return np.sum(weights*loss),None,stats
    gT=2*(T@gG)
    qn=-(gII[...,0,0,None]*D11+2*gII[...,0,1,None]*D12+gII[...,1,1,None]*D22)-2*wgt[0]*r*r*hn[...,None]*Z
    qn=ori*(qn-np.sum(qn*N,axis=-1)[...,None]*N)/np.maximum(jac,1e-15)[...,None]
    gE=gT[...,0]+np.cross(V,qn);gV=gT[...,1]+np.cross(qn,E)
    div=2*wgt[0]*r*r*tang
    grad=np.stack([40*(over/np.maximum(dist,1.e-18))[...,None]*X,gE,gV,
                   -gII[...,0,0,None]*N+div,-2*gII[...,0,1,None]*N,-gII[...,1,1,None]*N+div],axis=1)
    grad*=weights[:,None,:,None]
    return float(np.sum(weights*loss)),grad,stats


def unpack(z):
    return z[...,0]+1j*z[...,1]


def add(B,coeff,num):
    fft=np.einsum('rkmj,mjd->rkmd',B,coeff,optimize=True)
    return np.fft.irfft(fft,n=num,axis=2)*num


def solve(C,vals,n,W,N,tsfull,starter,out):
    r=.941;mm=16;parts=12;num=128
    ts=np.unique(np.r_[np.linspace(.001,1,61),1-np.geomspace(.00002,.14,15)])
    B,base,kg,scale=setgrid(C,vals,ts,n,num,mm,parts)
    orient=float(np.sign(np.median(np.sum(np.cross(W[:,1],-W[:,2])*N,axis=-1))))
    target=(.12,.18,2.)
    ww=np.gradient(ts)*np.maximum(.06,ts*(1-2*vals[0]*ts*ts/3+vals[0]*ts**4/5))
    ww=(ww/ww.sum()/num)[:,None]
    shape=(mm+1,parts,3,2)
    def work(flat,need=True):
        coeff=unpack(flat.reshape(shape))
        FF=base+add(B,coeff,num)
        J,load,report=price(FF,kg,orient,ww,r,target,need)
        if not need:return J,report
        freq=np.fft.rfft(load,axis=2)[:,:,:mm+1,:]
        g=np.einsum('rkmj,rkmd->mjd',np.conj(B),freq,optimize=True)
        g[1:]*=2
        return J,np.stack([g.real,g.imag],axis=-1).reshape(-1)
    z0=np.zeros(np.prod(shape))
    rng=np.random.default_rng(1729);direction=rng.standard_normal(len(z0));direction/=np.linalg.norm(direction)
    J,grad=work(z0);eps=3e-6
    diff=(work(z0+eps*direction,False)[0]-work(z0-eps*direction,False)[0])/(2*eps)
    if abs(diff-grad@direction)>3e-7*max(1.,abs(diff)):raise ArithmeticError(('whole PDE derivative',diff,grad@direction))
    print('PHYSICAL_ANISOTROPY_TANGENTIAL_POISSON_AND_CURVATURE_ADJOINT',n,diff,float(grad@direction),flush=True)
    current=z0;points=[];it=0;previous=None
    for limit in (20,35,45):
        res=minimize(work,current,jac=True,method='L-BFGS-B',options=dict(maxiter=limit,maxls=18,ftol=1e-13,gtol=1e-9,maxcor=12))
        current=res.x;it+=int(res.nit);co=unpack(current.reshape(shape))
        full=None;global_J=0.;minimums={1,3,9}
        fwt=np.gradient(tsfull)*np.maximum(.06,tsfull*(1-2*vals[0]*tsfull**2/3+vals[0]*tsfull**4/5))
        fwt/=fwt.sum()*n
        for j in range(0,len(tsfull),12):
            s=slice(j,j+12);Bf,init,Kf,_=setgrid(C,vals,tsfull[s],n,n,mm,parts,scale)
            F=init+add(Bf,co,n)
            fj,none,fr=price(F,Kf,orient,fwt[s,None],r,target,False,True)
            global_J+=fj
            if full is None:full=fr
            else:full=[min(x,y) if i in minimums else max(x,y) for i,(x,y) in enumerate(zip(full,fr))]
        q=dict(iterations=it,optimizer_message=str(res.message),working_energy=float(res.fun),full_energy=float(global_J),
               full_log=full[0],full_gram_min=full[1],full_gram_max=full[2],full_jac_min=full[3],
               full_tangent_poisson=full[4],full_normal_det_defect=full[5],full_twice_max_radius=full[6],
               full_curvature_pencil_violation=full[7],full_abs_kappa=full[8],full_K_min=full[9])
        points.append(q)
        np.savez_compressed(out/f'complete-supported-physical-cap-after-{it}-world-steps-{n}.npz',
                parent_fourier=C,added_bspline=co,scale=scale,parts=parts,mmax=mm,orientation=orient,arc_constants=vals,radial_nodes=tsfull)
        print('ACTUAL_COMPLETE_INTERIOR_WORLD_AND_TWO_CURVATURE_PENCILS',n,json.dumps(q),flush=True)
    (out/f'complete-supported-physical-world-cap-{n}.json').write_text(json.dumps(dict(data=points,source_grid=n)))
    return points


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for n in (4096,):
        path=member(root/str(cfg['world_parent']),f'complete-world-cap-from-both-material-boundary-jets-and-its-closed-pole-{n}.npz')
        with np.load(path) as f:
            solve(f['cartesian_fourier_polynomial'],f['true_cap_constants'],n,f['rim_six'],f['rim_normal'],f['radial_nodes'],None,out)


if __name__=='__main__':main()
