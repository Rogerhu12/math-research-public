"""A direct dyadic world torus after the harmonic registration.

The new world controls, rather than the preceding implicit physical model,
define this movie. Rigid translation is removed before time interpolation.
The material phase translation remains outside the world interpolation.
One coarse and one finer inverse-gradient length scale are tested on this
same initial family, with fresh endpoint metrics, curvature and ordered balls.
"""
from pathlib import Path
from math import isqrt
from fractions import Fraction
import numpy as np
from scipy.ndimage import spline_filter
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,distance
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import PhysicalWorld,inverse,points,coeff,mix,motion,WORK,Q
from joint_after_post_parallel import compiled
from certify_complete_areas_and_material_motion import at,quadratic
from constant_area_parallel_repair import report

DEN=2**34
SH=(77,87)

def direct_diameter(K):
    # Round each original integer control to denominator 2^22. Each point
    # moves <=sqrt(3)/2 units there, so two units enclose the diameter error.
    a=((K.reshape(-1,3)+(2**11))//(2**12)).astype(np.int64)
    if np.max(abs(a))>2**27:raise ArithmeticError('diameter integer range')
    cap=0
    for j in range(0,len(a),48):
        d=a[j:j+48,None]-a[None]
        cap=max(cap,int(np.einsum('ijk,ijk->ij',d,d).max()))
    n=isqrt(cap);return n+int(n*n<cap)+2,2**22

def sparse_weights(X,Y,w):
    a=np.c_[np.ones(len(w)),X,Y,(X*X).sum(axis=1),(Y*Y).sum(axis=1),(X[:,:,None]*Y[:,None,:]).reshape(-1,9)]
    r=linprog(np.zeros(len(w)),A_eq=a.T,b_eq=w@a,bounds=(0,None),method='highs')
    return np.maximum(0.,r.x) if r.success else w

def terminal(P,weights,shift,D):
    z=points(WORK)
    Y=[Basis(q,*SH,0).jets(k.astype(float)/DEN)[:,0] for k,q in ((P[0],z),(P[-1],z+shift))]
    out=[]
    for sign,w in zip((1,-1),weights):
        wt=sparse_weights(*Y,w);ids=np.flatnonzero(wt>1e-13)
        # Binary64 z and binary64 z+shift are first used as an exactly
        # specified rational pair below. Tiny difference from z+shift as
        # exact addition is enclosed using a derivative bound.
        q0=z[ids];q1=q0+shift
        a=[at(P[0],q,DEN) for q in q0];b=[at(P[-1],q,DEN) for q in q1]
        ix=list(range(len(ids)));w2=wt[ids].tolist()
        A,B,C=quadratic(a,b,dict(labels=ix,weights=w2,sign=sign))
        err=max(sum(abs(Fraction(float(q1[i,j]))-Fraction(float(q0[i,j]))-Fraction(float(shift[j]))) for j in range(2)) for i in ix)
        K=P[-1];L=sum(SH[i]*int(np.max(abs(np.roll(K,-1,axis=i)-K))) for i in range(2))*3
        out.append(float((((A+B-2*C).sqrt()-arb(err.numerator)*L/(err.denominator*DEN))/D).lower()))
    site=points((57,67),.213);x=Basis(site,*SH,0).jets(P[-1].astype(float)/DEN)[:,0]
    ids=ConvexHull(x).vertices;e=distance.cdist(x[ids],x[ids]);i,j=np.unravel_index(e.argmax(),e.shape)
    x0=at(P[-1],site[ids[i]],DEN);x1=at(P[-1],site[ids[j]],DEN)
    gap=(sum((a-b)**2 for a,b in zip(x0,x1)).sqrt()-D)/2
    return [*out,float(gap.lower())]

def periodic_correction(T,reference,lens):
    # Optimize the Frobenius distance between the desired tangent frame
    # and a periodic gradient, penalizing the physical derivative change.
    L=np.linalg.cholesky(reference);Z=np.linalg.solve(L,T);h=Z@Z.swapaxes(-1,-2)
    eig,V=np.linalg.eigh(h)
    U=(V*(1/np.sqrt(eig))[...,None,:])@V.swapaxes(-1,-2)
    dT=(L@(U@Z-Z)).reshape(*SH,2,3)
    kx=2*np.pi*np.fft.fftfreq(SH[0],1/SH[0])[:,None]
    ky=2*np.pi*np.fft.fftfreq(SH[1],1/SH[1])[None,:];kk=kx*kx+ky*ky
    rhs=-1j*(kx[:,:,None]*np.fft.fft2(dT[:,:,0],axes=(0,1))+ky[:,:,None]*np.fft.fft2(dT[:,:,1],axes=(0,1)))
    den=kk+8.+lens*lens*kk*kk
    sol=np.fft.ifft2(rhs/den[:,:,None],axes=(0,1)).real
    return coeff(sol)

def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    w=PhysicalWorld(p);data=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    cchart=data['control'].astype(float)/Q;times=data['time'];trans=data['shift']
    # Midpoint sections are independent real source evaluations before
    # forming new nonnegative time interpolation. This reduces chord shrinkage.
    ts=np.unique(np.r_[times,(times[:-1]+times[1:])/2]);z=points(SH)
    control=[];dirs=[[],[]];lens=[.022,.045];err=[]
    qtest=points((23,27),.411)
    bound=np.linalg.inv(data['H0']);rho=data['target_log'];bb=Basis(z,*SH,1)
    for t in ts:
        w.at(t);C=mix(times,t,cchart);b=mix(times,t,trans)
        q,J,res=inverse(C,z);X=[];T=[]
        for k in range(0,len(q),1400):
            y,v=w.world(q[k:k+1400]);X.append(y);T.append(v)
        X=np.concatenate(X);T=np.concatenate(T)
        X-=X.mean(0)
        K=np.rint(coeff(X.reshape(*SH,3))*DEN).astype(np.int64)
        control.append(K)
        W=bb.jets(K.astype(float)/DEN)
        tr=np.linalg.solve(J.swapaxes(1,2),T);old=tr@tr.swapaxes(1,2)
        real=W[:,1:3]@W[:,1:3].swapaxes(1,2)
        err.append([abs(W[:,0]-X).max(),abs(real-old).max(),res])
        g=bound*np.exp(Basis((z-b)%1,*WORK,0).jets(rho)[:,0,0])[:,None,None]
        for j,h in enumerate(lens):
            dirs[j].append(np.rint(periodic_correction(W[:,1:3],g,h)*DEN).astype(np.int64))
    K=np.array(control);V=np.array(dirs)
    # Each candidate is defined exactly by rounding after one dyadic trial.
    # Its own initial hull determines the radius; no old diameter transfers.
    trials=[(0,0),(0,8),(0,24),(0,48),(1,12),(1,40),(1,72)]
    keep=[];hs=(37,45);q=points(hs,.538);B=Basis(q,*SH,2);fun=compiled()
    tprobe=np.unique(np.r_[ts[::3],(ts[:-1:3]+ts[1::3])/2 if len(ts[:-1:3])==len(ts[1::3]) else [],
                           (np.arange(83)+.463)/83,1.])
    # Keep the defining corners and translations double precision in the
    # checkpoint, while the world and trial coefficients are exactly dyadic.
    allM=[];dnums=[];gg=[];foot=[];mn=[]
    for j,num in trials:
        P=K+(num*V[j]+128)//256
        d0,dd=direct_diameter(P[0]);rr=d0/(10*dd);D=arb(d0)/dd
        macro=terminal(P,data['motion_weights'],trans[-1],D)
        prices=[];feet=[]
        for t in tprobe:
            W=B.jets(mix(ts,t,P)/DEN)
            x=W[:,0];T=W[:,1:3];G=T@T.swapaxes(1,2)
            no=np.cross(T[:,0],T[:,1]);A=np.linalg.norm(no,axis=1);no/=A[:,None]
            h=(W[:,3:]@no[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
            U=np.linalg.inv(np.linalg.cholesky(G));c=np.linalg.eigvalsh(U@h@U.swapaxes(1,2))
            b=mix(times,t,trans);g=np.exp(Basis((q-b)%1,*WORK,0).jets(rho)[:,0,0])[:,None,None]*bound
            W0=np.linalg.inv(np.linalg.cholesky(g));ev=np.linalg.eigvalsh(W0@G@W0.swapaxes(1,2))
            e=np.empty_like(c);pairs=np.empty(c.shape,np.int32)
            fun(len(x),np.ascontiguousarray(x),np.ascontiguousarray(no),e,pairs)
            i=np.argmax(abs(e))//2;idx=np.argmax(abs(e[i]));jj=pairs[i,idx]
            prices.append([ev[:,0].min(),ev[:,1].max(),rr*abs(c).max(),rr*abs(e).max(),A.mean(),A.min()])
            feet.append(q[[ev[:,0].argmin(),ev[:,1].argmax(),np.argmax(abs(c))//2,i,jj]])
        m=np.array(prices);row=[m[:,0].min(),m[:,1].max(),m[:,2].max(),m[:,3].max(),m[:,4].min(),m[:,4].max()]
        print('direct harmonic physical torus branch',j,num,[d0,dd],macro,row,flush=True)
        allM.append(m);gg.append(row);foot.append(feet);dnums.append(d0);mn.append(macro)
    np.savez_compressed(o/'direct_periodic_harmonic_material_cartesian_torus_with_two_integrable_world_corrections.npz',
                       time=ts,controls=K,denominator=DEN,tau=times,shift=trans,raw_direction=V,
                       lambdas=np.array(trials),D_numerators=dnums,D_denominator=2**22,endpoint_bounds=mn,
                       held=tprobe,prices=allM,feet=foot,target_log=rho,H0=data['H0'],fit_check=err)
    summary=dict(knots=len(ts),physical_grid=SH,held_times=len(tprobe),held_sites=len(q),trial=trials,
                 diameter_upper_numerators=dnums,diameter_denominator=2**22,dual_motion_and_image=mn,
                 held_values=gg,maximum_fit_errors=np.max(err,axis=0).tolist())
    report(o,'seven_rebuilt_harmonic_tori_with_independent_endpoint_witnesses_and_actual_world_displacements.json',summary)
if __name__=='__main__':main()
