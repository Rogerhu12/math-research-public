"""Odd normal-sphere supports on the actual full-step torus, with both signed curvature windows."""
from pathlib import Path
import json
from itertools import product
from math import gcd
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent,H_and_area
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,digest,distances,period_record,report
from finite_cylindrical_world_cones import spectrum
from protect_tensor_peaks_and_move_actual_marked_periods import curve,DEN
from affine_conformal_rows import Periods


def modes():
    # The stored integer directions specify each unit vector without a rounded angular convention.
    dirs=[v for v in product(range(-2,3),repeat=3) if v!=(0,0,0) and next(a for a in v if a)>0
          and gcd(gcd(abs(v[0]),abs(v[1])),abs(v[2]))==1]
    out=[]
    for degree in (3,5,7):
        take=[v for v in dirs if max(map(abs,v))==1] if degree==3 else dirs[::(2 if degree==5 else 3)]
        out.extend((degree,*v) for v in take)
    return np.array(out,dtype=np.int64)


def data(Y,md):
    T=Y[:,1:3];G=T@T.swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(G))
    E=L@T;n=np.cross(E[:,0],E[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=np.einsum('pia,pa->pi',Y[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    W=L@B@L.swapaxes(-1,-2)
    k,V=np.linalg.eigh(W);principal=V.swapaxes(-1,-2)@E
    DN=-B@(L.swapaxes(-1,-2)@E)
    d=md[:,0];a=md[:,1:].astype(float);a/=np.linalg.norm(a,axis=1)[:,None]
    x=n@a.T
    # h=(a.n)^d/[d(d-1)]; grad h+h n is an even world vector.
    tangent=a[None]-x[:,:,None]*n[:,None]
    b=x[:,:,None]**(d[None,:,None]-1)*a[None]/(d-1)[None,:,None]-x[:,:,None]**d[None,:,None]*n[:,None]/d[None,:,None]
    scale=x**(d[None,:]-2)
    shift=-x**d[None,:]/d[None,:]
    dT=np.einsum('pm,pim,pma->piam',scale,DN@a.T,tangent)+np.einsum('pm,pia->piam',shift,DN)
    u=principal@a.T
    C=np.einsum('pm,pim,pjm->pijm',scale,u,u)+np.eye(2)[None,:,:,None]*shift[:,None,None]
    return T,n,b,dT,k,C


def curvature(k,C,c,r,cap=85):
    H=C@c;mat=[];roots=[]
    for sign in (1,-1):
        z=np.maximum(sign*k,0.);v=np.sqrt(z)
        U=sign*v[:,:,None]*H*v[:,None,:]+np.eye(2)[None]*r*z[:,None,:]
        val,w=np.linalg.eigh(U);mat.append(val[:,1]);roots.append(w[:,:,1]*v)
    values=np.stack(mat,axis=1)
    p,j=np.unravel_index(np.argsort(values.ravel())[-cap:],values.shape)
    w=np.stack(roots,axis=1)[p,j]
    rows=(1-2*j)[:,None]*np.einsum('pi,pijm,pj->pm',w,C[p],w)
    return values[p,j],rows


def gmeasure(T,H,d,c,cap=105):
    L=np.linalg.inv(np.linalg.cholesky(H));U=L@T
    V=np.einsum('pij,pjam->piam',L,d);Z=V@c
    linear=U@U.swapaxes(-1,-2)+U@Z.swapaxes(-1,-2)+Z@U.swapaxes(-1,-2)
    upper=linear+Z@Z.swapaxes(-1,-2)
    l,v=np.linalg.eigh(linear);u,w=np.linalg.eigh(upper)
    err=np.column_stack((1-l[:,0],u[:,1]-1));p,j=np.unravel_index(np.argsort(err.ravel())[-cap:],err.shape)
    a=np.where(j[:,None]==0,v[p,:,0],w[p,:,1])
    b=np.einsum('pi,pia->pa',a,U[p]+j[:,None,None]*Z[p])
    rows=2*(2*j-1)[:,None]*np.einsum('pi,piam,pa->pm',a,V[p],b)
    return err[p,j],rows


def first(B,t,q,md):
    return data(B.jets(t,q),md)



def affine_family(B,clock,q,grid,ref):
    vectors=np.asarray([(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)],dtype=float)
    vectors/=np.linalg.norm(vectors,axis=1)[:,None]
    M=np.einsum('mi,mj->mij',vectors,vectors)
    old=B.jets;L=np.linalg.inv(np.linalg.cholesky(ref.H));raw=[];audit=[]
    for t in clock:
        T=old(t,q)[:,1:3];P=Periods(T.reshape(*grid,2,3))
        lam,V=np.linalg.eigh(L@P.H@L.T);rays=(L.T@V).T
        h=np.log(lam);dir=np.einsum('pib,mba->piam',T,M)
        _,_,j=H_and_area(T,grid,rays,dir)
        limit=.0015 if t==1. else .038
        rows=np.r_[np.column_stack((np.vstack((j[:2],-j[:2])),-np.ones(4))),np.r_[np.ones(len(M)),0.][None]]
        lp=linprog(np.r_[np.full(len(M),.002),1.],A_ub=rows,b_ub=np.r_[-h,h,limit],
                   bounds=[(0.,limit)]*len(M)+[(0.,max(abs(h))+1e-6)],method='highs')
        c=lp.x[:-1] if lp.success and t!=0. else np.zeros(len(M))
        tk=np.maximum(0,np.rint(c*DEN)).astype(np.int64);raw.append(tk)
        audit.append([float(max(abs(h))),float(lp.fun) if lp.success else None])
    ticks=np.asarray(raw)
    def current(t):return np.eye(3)+np.einsum('m,mij->ij',curve(ticks,t,clock),M)
    B.raw_jets=old
    B.jets=lambda t,xy:old(t,xy)@current(t)
    return ticks,vectors,audit


def terminal_radius(B):
    from endpoint_conformal_proof import DEN as WORLD_DEN
    x=B.K[-1]
    raw=sum(arb(int(np.max(abs(x[...,i]))))**2 for i in range(3)).sqrt()/WORLD_DEN
    m=B.g['maps'];v=m['centers'][-1];den=int(m['denominator'])
    if not np.array_equal(v,np.rint(v)) or den<=0:raise ArithmeticError('terminal conformal vector')
    pole=sum((arb(int(k))/den)**2 for k in v).sqrt()
    if not pole*raw<1:raise ArithmeticError('finite terminal physical radius')
    return (raw/(1-pole*raw)*arb(B.proof['physical_s0'][1])*arb(B.proof['relative_scales'][1])).upper()


def positive_curvature(Y):
    T=Y[:,1:3];n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(n,axis=1);n/=area[:,None]
    b=np.einsum('pia,pa->pi',Y[:,3:],n)
    return float(np.mean(np.maximum(b[:,0]*b[:,2]-b[:,1]**2,0.)/area))

def solve(B,t,q,H,gq,hq,hg,ref,md,r,capH,trust):
    N=len(md)
    if t==0:return np.zeros(N),[0.]*4
    T,_,_,d,_,_=first(B,t,q,md)
    _,_,_,_,k,C=first(B,t,gq,md)
    ht,_,_,hd,_,_=first(B,t,hq,md)
    P=Periods(ht.reshape(*hg,2,3));L=np.linalg.inv(np.linalg.cholesky(ref.H))
    eig,V=np.linalg.eigh(L@P.H@L.T);u=(L.T@V).T
    _,rays,J=H_and_area(ht,hg,u,hd)
    hr=np.log(eig);jr=J[:2]
    # The harmonic derivative uses the actual minimizing one-forms and both current extreme classes.
    rows=[np.column_stack((np.vstack((jr,-jr)),np.zeros(4)))]
    capH=min(capH,max(abs(hr))*.996) if t==B.ts[328] else capH
    rhs=[np.r_[capH-hr,capH+hr]+2e-7]
    mass=np.exp(rays[-1])/ref.density.mean()
    ar=np.r_[mass*J[-1],0.]
    massrows=np.stack((ar,-ar));massrhs=np.r_[1.-mass,mass-1.]+.0003
    x=np.zeros(N);used=0;initial=float(gmeasure(T,H,d,x)[0].max());best=(np.inf,x.copy())
    for step in range(12):
        e,dr=gmeasure(T,H,d,x)
        z,dz=curvature(k,C,x,r)
        rows.extend([np.column_stack((dr,-np.ones(len(dr)))),np.column_stack((dz,np.zeros(len(dz))))])
        rhs.extend([dr@x-e,dz@x+1.-z])
        bounds=[(-trust,trust)]*N+[(0.,initial+.035)]
        lp=linprog(np.r_[np.zeros(N),1.],A_ub=np.vstack([*rows,massrows]),b_ub=np.concatenate([*rhs,massrhs]),bounds=bounds,method='highs')
        if not lp.success:
            lp=linprog(np.r_[np.zeros(N),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
        if not lp.success:break
        x=lp.x[:N];used=step+1
        cur=curvature(k,C,x,r)[0].max();score=gmeasure(T,H,d,x)[0].max()
        if cur<=.9999999 and score<best[0]:best=(score,x.copy())
        if cur<=1. and score<lp.x[-1]+1e-6:break
    return best[1],[initial,None if not np.isfinite(best[0]) else best[0],float(max(abs(hr))),used,float(mass)]


def fft_period(T,d,grid,c):
    s=T+d@c
    return Periods(s.reshape(*grid,2,3)).H


def verify_tangents(B,md):
    q=points((7,9),.437)[::3];t=.713
    c=.004*np.cos(.717*np.arange(len(md))+.193)
    def material(x):
        Y=B.jets(t,x%1.);T,n,b,d,_,_=data(Y,md)
        return Y[:,0]+np.einsum('pma,m->pa',b,c),T+d@c,n
    _,T,n=material(q);eps=2**-19
    fd=np.stack([(material(q+eps*v)[0]-material(q-eps*v)[0])/(2*eps) for v in np.eye(2)],axis=1)
    diff=float(np.max(abs(fd-T))/(1+np.max(abs(T))))
    orth=float(np.max(abs(np.einsum('pia,pa->pi',T,n))))
    if diff>8e-6 or orth>2e-10:raise ArithmeticError(('actual registered odd support derivative',diff,orth))
    return diff,orth


def endpoint_loss(tick,md):
    # |grad h+h n|^2 = x^(2d-2)(1-x²)/(d-1)^2+x^(2d)/[d(d-1)]².
    # maximization at x²=d(d-1)/(d²-1)=d/(d+1).
    val=arb(0)
    for c,row in zip(tick,md):
        d=int(row[0]);z=arb(d)/(d+1)
        b=(z**(d-1)*(1-z+z/d**2)).sqrt()/(d-1)
        val+=abs(arb(int(c))/DEN)*b
    return val.upper()


def measure(B,times,q,md,clock,ticks,gains):
    H=first(B,0.,q,md)[0];H=H@H.swapaxes(-1,-2)
    peaks=np.zeros((len(gains),2));where=np.zeros((len(gains),2,3))
    for t in times:
        if t==0:continue
        T,_,_,d,_,_=first(B,t,q,md);c=curve(ticks,t,clock)
        for j,h in enumerate(gains):
            actual=B.raw_jets(t,q)[:,1:3] if h<0 else T+h*(d@c)
            vals=spectrum(actual,H)[0]
            for k in range(2):
                p=int(vals[:,k].argmax())
                if vals[p,k]>peaks[j,k]:peaks[j,k]=vals[p,k];where[j,k]=[t,*q[p]]
    return peaks,where


def main():
    ctx.prec=164;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B=PhysicalParent(p)
    if digest(B.K)!='eb7f7b728a8820b0d16ac7a28a8aa47087b05d47356af06d8b4ea6f0e2d7e600':
        raise ArithmeticError('requires the certified 332-slab full step')
    B.index=None
    if not B.proof.get('signed') or len(B.layers)<2:raise ArithmeticError('certified material marking')
    # Published absolute bounds of the verified full-step world, with its digest checked above.
    D=arb('2.586651419').upper()
    DL=(arb('2.57145136283960')*arb(B.proof['physical_s0'][0]).lower()).lower()
    if not arb('2.58')<DL<D:raise ArithmeticError('certified full-step diameter scale')
    r=float(np.nextafter(float((D/10).upper()),np.inf))
    md=modes();q=unique_rows(np.vstack((points((35,41),.339),B.qh[::9])))
    gq=unique_rows(np.vstack((points((49,55),.741),B.g['BG'].x[::3],[[.22961830252913165,.5311241889233471]])))
    hg=(31,35);hq=points(hg)
    H=first(B,0.,q,md)[0];H=H@H.swapaxes(-1,-2)
    ref=Periods(first(B,0.,hq,md)[0].reshape(*hg,2,3))
    clock=np.unique(np.r_[B.ts[::10],B.ts[[0,1,2,3,24,139,140,144,164,191,193,195,227,229,230,327,328,-1]],(np.arange(23)+.593)/23])
    L0=np.linalg.inv(np.linalg.cholesky(ref.H));capH=0.
    for t in clock:
        actual=Periods(B.jets(t,hq)[:,1:3].reshape(*hg,2,3)).H
        capH=max(capH,float(np.max(abs(np.log(np.linalg.eigvalsh(L0@actual@L0.T))))))
    aticks,axes,affine_report=affine_family(B,clock,hq,hg,ref)
    derivative_check=verify_tangents(B,md)
    rows=[];ticks=[]
    for t in clock:
        c,stat=solve(B,t,q,H,gq,hq,hg,ref,md,r,capH,.015 if t==1. else .044)
        rows.append(stat);ticks.append(np.rint(c*DEN).astype(np.int64))
    ticks=np.asarray(ticks);gains=[-1.,0.,1.,.5,.25,.125,.0625,.03125]
    np.savez_compressed(o/'odd_normal_sphere_polynomial_coefficients_on_the_verified_full_step_torus.npz',modes=md,clock=clock,ticks=ticks,affine_ticks=aticks,direction_vectors=axes,denominator=DEN)
    if np.any(ticks[0]):raise ArithmeticError('initial static metric moved')
    loss=endpoint_loss(ticks[-1],md)
    affine_loss=arb(int(aticks[-1].sum()))/DEN*terminal_radius(B)
    line_loss=[arb(0) if h<0 else affine_loss+h*loss for h in gains]
    signed=[[str(((DL*arb(a).lower()-ell)/D).lower()) for a in ('0.30809700','0.57660893')] for ell in line_loss]
    # At any verified immersed, still embedded set the original doubly normal chords including diameter survive.
    # Even before a continuous certificate, the frozen initial and terminal vector bound give this independent witness.
    image=[str((arb('0.19542835949').lower()-ell).lower()) for ell in line_loss]
    wt=np.unique(np.r_[clock,B.ts[::4],(np.arange(53)+.529)/53])
    work,wa=measure(B,wt,q,md,clock,ticks,gains)
    candidates=[0]+[j for j in range(1,len(gains)) if work[j].max()<work[0].max()-1e-8 and min(map(arb,signed[j]))>arb(3)/10 and arb(image[j])>0]
    hh=(43,49);pointsH=points(hh);ht=np.unique(np.r_[B.ts[::2],clock,(np.arange(39)+.377)/39])
    Hs=[];physical_area=[];positive=[]
    for t in ht:
        T,_,_,d,_,_=first(B,t,pointsH,md);w=curve(ticks,t,clock)
        raw=B.raw_jets(t,pointsH);new=B.jets(t,pointsH)
        stack=[raw[:,1:3] if gains[i]<0 else T+gains[i]*(d@w) for i in candidates]
        Hs.append([Periods(Z.reshape(*hh,2,3)).H for Z in stack])
        physical_area.append([float(np.mean(np.linalg.norm(np.cross(Z[:,0],Z[:,1]),axis=1))) for Z in stack])
        positive.append([positive_curvature(raw),positive_curvature(new)])
    Hs=np.asarray(Hs);harm={}
    for j,i in enumerate(candidates):
        mat=Hs[:,j];where=int(np.flatnonzero(ht==B.ts[328])[0])
        harm[i]=[float(distances(mat,mat[0]).max()),*period_record(mat,ht,B.ts),float(distances(mat[where:where+1],mat[0])[0])]
    ids=[0,*sorted([i for i in candidates[1:] if harm[i][0]<=harm[0][0]+1e-7],key=lambda i:work[i].max())[:2]]
    qh=unique_rows(np.vstack((B.qh,points((55,61),.313),wa.reshape(-1,3)[:,1:])))
    tt=np.unique(np.r_[B.ts,(np.arange(83)+.697)/83,clock])
    held,extreme=measure(B,tt,qh,md,clock,ticks,[gains[i] for i in ids])
    final=[k for k,j in enumerate(ids) if j and held[k].max()<held[0].max()-1e-8]
    allgeo=unique_rows(np.vstack((gq,points((61,67),.713),B.qh[::3])))
    gt=np.unique(np.r_[B.ts,clock,(np.arange(71)+.367)/71, [.0004380943670345601]])
    good=[];geom={}
    for k in final:
        j=ids[k];maximum=0.
        for t in gt:
            _,_,_,_,wc,C=first(B,t,allgeo,md)
            v=float(curvature(wc,C,gains[j]*curve(ticks,t,clock),r)[0].max())
            maximum=max(maximum,v)
            if v>=1:break
        geom[j]=[maximum,float(t)]
        if maximum<1:good.append(k)
    selected=ids[min(good,key=lambda k:held[k].max())] if good else 0
    rec=dict(source_world=digest(B.K),target='unchanged first induced metric of the fully covered 332-slab family',
             diameter_upper=str(D),tangent_audit=derivative_check,controls=len(md),support_coefficients_at_knots=rows,terminal_support=str(loss),terminal_affine=str(affine_loss),affine_controls=affine_report,positive_curvature_extrema=[np.min(positive,axis=0).tolist(),np.max(positive,axis=0).tolist()],area_extrema=[np.min(physical_area,axis=0).tolist(),np.max(physical_area,axis=0).tolist()],area_phase_ids=candidates,signed=signed,image=image,
             time_material_work=[len(wt),len(q)],gain=gains,work=work.tolist(),held_ids=ids,held=held.tolist(),
             contacts=extreme.tolist(),held_grid=[len(tt),len(qh)],harmonic=harm,principal_radius_tests=geom,test_grid=[len(gt),len(allgeo)],selected=selected)
    report(o,'odd_normal_supports_on_the_certified_torus_with_one_fixed_induced_metric_and_two_affine_curvature_windows.json',rec)
    print('odd support finite world and full first-metric verdict',selected,work.tolist(),held.tolist(),harm,geom,signed,image,flush=True)

if __name__=='__main__':main()
