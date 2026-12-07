"""Actual nonaxisymmetric disks with complex radial Hopf data, with a single-disk gate first."""
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.distance import pdist, squareform


def amplitude(p,coefficient,kappa):
    w=1/np.sqrt(1-kappa*p*p)
    K=-abs(coefficient)**2*(w.real/abs(w))**2
    h=-coefficient*(w-1/w)/4
    plus=-coefficient*(w+1)**2/(4*w)
    minus=np.conj(-coefficient*(w-1)**2/(4*w))
    return w,K,h,plus,minus


def surface(kappa,pvals,angular,step,rtol):
    theta=2*np.pi*np.arange(angular)/angular
    unit=np.exp(2j*theta)
    T0=np.column_stack([np.cos(theta),np.sin(theta),np.zeros(angular)])
    E0=np.column_stack([-np.sin(theta),np.cos(theta),np.zeros(angular)])
    N0=np.broadcast_to([0.,0.,1.],T0.shape)
    ep=1e-6
    n0=-unit.real[:,None];m0=unit.imag[:,None]
    frame=np.stack([ep*T0+ep*ep*n0*N0/2,T0+ep*n0*N0,E0+ep*m0*N0,N0-ep*(n0*T0+m0*E0)],axis=1)
    b0=1+(kappa-1)*ep**2/2
    y0=np.r_[1+ep*ep/2,b0.real,b0.imag,ep,frame.ravel()]
    def rhs(p,y):
        ps=y[0];b=y[1]+1j*y[2]
        w,K,h,plus,minus=amplitude(p,b,kappa)
        H=2*(h*unit).real
        q=plus*unit+minus*unit.conj()
        n=(H+q.real)[:,None];m=-q.imag[:,None]
        a=y[4:].reshape(angular,4,3);T=a[:,1];E=a[:,2];N=a[:,3]
        bP=2*b*(w/ps-1)/p
        return np.r_[-K*p/ps,bP.real,bP.imag,1/ps,
                     (np.stack((T,n*N,m*N,-n*T-m*E),axis=1)/ps).ravel()]
    sol=solve_ivp(rhs,[ep,pvals[-1]],y0,method="DOP853",t_eval=pvals[1:],
                  rtol=rtol,atol=3e-14,max_step=step)
    if not sol.success:raise ArithmeticError(sol.message)
    center=np.r_[1.,1.,0.,0.,np.stack([np.zeros_like(T0),T0,E0,N0],axis=1).ravel()]
    y=np.column_stack([center,sol.y]).T.copy()
    a=y[:,4:].reshape(len(pvals),angular,4,3);X,T,E,N=[a[:,:,j] for j in range(4)]
    b=y[:,1]+1j*y[:,2];ps=y[:,0]
    w,K,h,plus,minus=amplitude(pvals,b,kappa)
    H=2*(h[:,None]*unit).real;q=plus[:,None]*unit+minus[:,None]*unit.conj()
    n=H+q.real;m=-q.imag;k=H-q.real
    p=pvals[:,None,None];ss=ps[:,None,None]
    six=np.stack([X,T,p*E,n[:,:,None]*N,ss*E+p*m[:,:,None]*N,-p*ss*T+p*p*k[:,:,None]*N],axis=2)
    maxH=2*abs(h)
    B=maxH+np.sqrt(maxH**2-K)
    mode=np.fft.fftfreq(angular,1/angular)
    def du(z):
        return np.fft.ifft(1j*mode[None,:,None]*np.fft.fft(z,axis=1),axis=1).real
    derivative_errors=[float(np.max(abs(du(six[:,:,i])-six[:,:,j]))) for i,j in ((0,2),(1,4),(2,5))]
    return dict(P=pvals,s=y[:,3],P_s=ps,b=b,K=K,B=B,six=six,N=N,H=H,n=n,m=m,k=k,
                derivative_errors=derivative_errors,gauss=float(np.max(abs(n*k-m*m-K[:,None]))))


def macro(x):
    # The closed rim itself, with its fixed material indexing; O(3) and translations are free.
    nr,n,_=x.shape
    candidates=[]
    for i in np.unique([max(0,nr-3),nr-2,nr-1]):
        t=x[i]-x[i].mean(axis=0)
        chord=squareform(pdist(t))
        for j in range(1,n//4+1):
            y=np.roll(t,-j,axis=0)
            sv=np.linalg.svd(t.T@y/n,compute_uv=False)
            rms=math.sqrt(max(0,2*np.mean(np.sum(t*t,axis=1))-2*sv.sum()))
            chord_diff=np.abs(np.roll(chord,(-j,-j),axis=(0,1))-chord)
            pair=np.unravel_index(np.argmax(chord_diff),chord_diff.shape)
            candidates.append((max(rms,chord_diff[pair]/2),j,i,rms,chord_diff[pair]/2,list(map(int,pair))))
    return max(candidates,key=lambda z:z[0])


def gate(z,idx,radial_count,angular_count):
    ir=np.unique(np.round(np.linspace(0,idx,radial_count)).astype(int))
    stride=z["six"].shape[1]//angular_count
    X=z["six"][ir,::stride,0]
    N=z["N"][ir,::stride]
    gmin=[];gmax=[];labels=[]
    for i,j in itertools_pairs(len(ir)):
        d=np.linalg.norm(X[i,:,None]-X[j,None,:],axis=-1)
        dd=np.stack([d[np.arange(angular_count),(np.arange(angular_count)+s)%angular_count]
                     for s in range(angular_count)],axis=0)
        gmin.extend(dd.min(axis=1));gmax.extend(dd.max(axis=1))
        labels.extend((int(ir[i]),int(ir[j]),s) for s in range(angular_count))
    dmin=np.array(gmin);dmax=np.array(gmax)
    ratio=math.sqrt((1-1e-6)/(1+1e-6))
    def orbit(r):
        far=ratio*dmax
        req=2*r*np.sin(np.minimum(far,np.pi*r)/(2*r))
        gap=req-dmin
        i=int(np.argmax(gap))
        return float(gap[i]),labels[i]+(float(dmin[i]),float(dmax[i]))
    B=float(np.max(z["B"][:idx+1])); hi=1/B
    if orbit(hi)[0]<=2e-11:
        orb=hi
    else:
        lo=0.;upper=hi
        for _ in range(40):
            mid=(lo+upper)/2
            if orbit(mid)[0]>2e-11:upper=mid
            else:lo=mid
        orb=lo
    mark=macro(X)
    xx=X.reshape(-1,3);nn=N.reshape(-1,3);i,j=np.triu_indices(len(xx),1)
    delta=xx[i]-xx[j];nd=nn[i]-nn[j];ns=nn[i]+nn[j]
    d2=np.einsum("ij,ij->i",delta,delta);dn2=np.einsum("ij,ij->i",nd,nd)
    good=d2>1e-19
    d2=d2[good];dn2=dn2[good];dn=np.einsum("ij,ij->i",delta,nd)[good]
    ds=np.abs(np.einsum("ij,ij->i",delta,ns)[good])
    both=float(np.min(d2/np.maximum(1e-100,ds+np.sqrt(ds*ds+d2*dn2))))
    orient=[]
    for eta in (-1,1):
        rlo=float(np.max((np.sqrt(dn*dn+(64-dn2)*d2)-eta*dn)/(64-dn2)))
        upper=min(orb,both,hi,mark[0]/3)
        gap,lab=orbit(rlo)
        orient.append(dict(eta=eta,r_inward_lower=rlo,r_upper_by_witness=upper,margin=upper-rlo,
                           orbit_deficit_at_lower=gap,orbit_pair=lab))
    return dict(P=float(z["P"][idx]),s=float(z["s"][idx]),K=float(z["K"][idx]),
                max_B=B,r_focal=hi,r_orbit=orb,r_opposite_balls=both,macro_witness=float(mark[0]),
                macro_phase=float(2*np.pi*mark[1]/angular_count),macro_ring=int(ir[mark[2]]),
                macro_rms=float(mark[3]),macro_from_pair=float(mark[4]),fixed_pair=mark[5],
                orientation=orient,best=max(o["margin"] for o in orient))


def itertools_pairs(n):
    for i in range(n):
        for j in range(i,n):
            yield i,j


def main(cfg,out):
    start=time.perf_counter()
    pvals=np.round(np.arange(0,cfg["pmax"]+.0001,cfg["dp"]),9)
    rows=[]
    for ii,(re,im) in enumerate(cfg["kappas"]):
        kappa=complex(re,im)
        z=surface(kappa,pvals,cfg["angles"],cfg["max_step"],3e-11)
        np.savez_compressed(out/(f"true-twisted-donor-{ii:02d}.npz"),**z,kappa=np.array([re,im]))
        for cut in cfg["cutoffs"]:
            i=int(np.argmin(abs(pvals-cut)))
            assert abs(pvals[i]-cut)<1e-7
            v=gate(z,i,cfg["work_radii"],cfg["work_angles"])
            v.update(kappa=[re,im],gauss=z["gauss"],angular_errors=z["derivative_errors"])
            rows.append(v)
    rows.sort(key=lambda x:-x["best"])
    np.savez_compressed(out/"native-parameters.npz",P=pvals,kappas=cfg["kappas"])
    (out/"all-finite-screens.json").write_text(json.dumps(rows,indent=2))
    used=[];fine=[]
    for row in rows:
        key=row["kappa"]
        if key in used:continue
        used.append(key);cut=row["P"];pp=np.linspace(0,cut,65)
        zz=surface(complex(*key),pp,cfg["fine_angles"],min(.035,cut/100),2e-12)
        rec=gate(zz,len(pp)-1,cfg["fine_radii"],cfg["fine_work_angles"])
        rec.update(kappa=key,gauss=zz["gauss"],angular_errors=zz["derivative_errors"])
        fine.append(rec)
        np.savez_compressed(out/(f"held-complete-twisted-donor-{len(fine)}.npz"),**zz,kappa=key)
        if len(used)==cfg["held_profiles"]:break
    info=dict(finite_cells=len(rows),refined=fine,top=rows[:4],seconds=time.perf_counter()-start,
              scope="Physical fields and real finite screens, without a receiver or a closed-surface metric.")
    (out/"summary.json").write_text(json.dumps(info,indent=2))
    print("TWISTED_POSITIVE_NEGATIVE_DONOR",json.dumps(info),flush=True)


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    main(cfg,Path(sys.argv[3]))
