"""Bound the Steiner inverse on every parameter box containing the proved positive Gauss mass root."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
from numpy.polynomial.chebyshev import chebval2d
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as cert
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import fejer,WorldGrid,sm,dy

def fields(q,n):
    a=WorldGrid.axes(None,n,True,True);b=WorldGrid.axes(None,n,False,False)
    y=np.einsum('vi,ijd->vjd',a,q)
    z=np.einsum('wj,vjd->dvw',b,y,optimize=True)
    assert np.max(abs(z))<5
    return np.ascontiguousarray(z)

def limits(q,n):
    I=WorldGrid.axes(None,2*n,False,False);z=cert.grid(q,I)
    # Real tensor product interpolation, followed by the genuine second Bernstein bound.
    M=cert.bounds(z,n);er=36*M*(np.pi/n)**2/4+1e-10
    u=min(z[0].ravel())-er[0]
    W=np.sqrt(np.sum(z[:3]**2,axis=0)).max()+np.linalg.norm(er[:3])
    A=np.sqrt(z[3]**2+2*z[4]**2+z[5]**2).max()+np.linalg.norm(er[[3,4,4,5]])
    return np.array([u-1e-8,W+1e-8,A+1e-8])

def complex_bound(l,W,A,R,I,G):
    m=l-R;v=m*m-I*I
    if min(m,v)<.001:return np.inf
    q=W+R+I
    return max(q/m**3,G*(2+q*q/v)/(2*m*m))*(1+1e-8)+1e-8

@njit
def integrate(X,T,V,tx,by,wt):
    n=X.shape[1];out=np.zeros((len(tx),len(by),2))
    for it,t in enumerate(tx):
        for ib,beta in enumerate(by):
            area=0.;mean=0.
            for i in range(n):
                aa=0.;mm=0.
                for j in range(n):
                    u=X[0,i,j]+t*T[0,i,j]+beta*V[0,i,j]
                    g=X[1,i,j]+t*T[1,i,j]+beta*V[1,i,j];h=X[2,i,j]+t*T[2,i,j]+beta*V[2,i,j]
                    a=X[3,i,j]+t*T[3,i,j]+beta*V[3,i,j];b=X[4,i,j]+t*T[4,i,j]+beta*V[4,i,j];c=X[5,i,j]+t*T[5,i,j]+beta*V[5,i,j]
                    v=u*u;q=v+g*g+h*h
                    aa+=np.sqrt(q)/(v*u);mm+=(v*(a+c)+c*g*g-2*b*g*h+a*h*h)/(2*v*q)
                area+=wt[i]*(aa/n);mean+=wt[i]*(mm/n)
            out[it,ib,0]=4*np.pi*area;out[it,ib,1]=4*np.pi*mean
    return out

def fit_params(l,W,A,D,H,B):
    # Only one parameter is complex at a time; the other stays in its real interval.
    def select(d,h):
        best=None
        for eta in np.arange(.20,4.01,.10):
            m=complex_bound(l,W,A,d*(np.cosh(eta)-1),d*np.sinh(eta),A+h*(np.exp(eta)-1))
            if not np.isfinite(m):continue
            N=max(7,int(np.ceil(np.log(1e8*4*np.pi*m/(1-np.exp(-eta)))/eta)))
            if best is None or N<best[0]:best=(N,eta,m)
        assert best is not None
        N,eta,m=best;return N,4*np.pi*4*m*np.exp(-N*eta)/(1-np.exp(-eta))+1e-8
    nt,et=select(D[1]/2,D[2]/2);nb,eb=select(B*H[1],B*H[2])
    rho=None
    for rr in np.arange(.004,.090,.0005):
        m=complex_bound(l,W,A,W*(np.cosh(6*rr)-1),W*np.sinh(6*rr),A*np.exp(6*rr))
        if not np.isfinite(m):continue
        n=max(144,int(np.ceil(np.log(4*np.pi*8*m/(1-np.exp(-rr))*4*nt*nb/0.0008)/rr)))
        n=16*((n+15)//16)
        if rho is None or n<rho[0]:rho=(n,rr,m)
    assert rho and max(nt,nb)<=100 and rho[0]<=4000
    n,rr,mm=rho
    # A conservative uniform bound from 3e-12 in all six real inputs, two length-n summations and rounded Fejer weights.
    f0=complex_bound(l,W,A,0,0,A)
    L=max(np.sqrt(3)/l**3+3*W/l**4, (2+W**2/l**2)/l**2+
          (2+W**2/l**2)*A/l**3+2*np.sqrt(3)*A*(W/l**4+W**3/l**6))
    angular=4*np.pi*8*mm*np.exp(-n*rr)/(1-np.exp(-rr))+4*np.pi*(3e-12*L+(5e-15*n+1e-12)*f0)+1e-8
    return nt,nb,n,et+2*nt*eb+4*nt*nb*angular,l,W,A

def fit(data,nt,nb,roundoff):
    mats=[]
    for n in (nt,nb):
        vals=[(arb.pi()*k/(2*n)).cos() for k in range(4*n)]
        tab=[[vals[i*(2*j+1)%(4*n)]*(1 if i==0 else 2)/n for j in range(n)] for i in range(n)]
        mats.append(tab)
    mid=[];M,N=mats
    for a in range(nt):
        mid.append([sum(M[a][k]*dy(data[k,b]) for k in range(nt)) for b in range(nb)])
    co=np.empty((nt,nb));er=arb(0)
    for i in range(nt):
        for j in range(nb):
            v=sum(N[j][k]*mid[i][k] for k in range(nb));co[i,j]=float(v.mid());er+=abs(v-dy(co[i,j]))
    assert er<dy(roundoff) and 0<roundoff<=1e-8 and abs(co).sum()<2000
    return co

def bound(p,err,t,z,th,bh,B):
    x=2*t-1;y=z/B;dx=abs(p).T@(np.arange(len(p))**2);dy_=abs(p)@(np.arange(p.shape[1])**2)
    v=chebval2d(x,y,p);dr=2*th*sum(dx)+bh/B*sum(dy_)+err+1e-7
    return (v-dr,v+dr)

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text())
    add=json.loads(next(root.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    src=np.load(next(root.rglob('complete-three-integral-contact-corrected-spherical-motion.npz')))
    fine=np.load(next(root.rglob('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')))
    delta=float(fine['offset']);dat=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')))
    z=cert.build_samples(dat['axes'],np.vstack((src['coeff'],src['donor'])));V=z[:,:,-1];coefBH=limits(V,96)
    cov=[(int(a[0]),a[1],a[2],-old['halfwidth'],old['halfwidth']) for a in old['proved']]
    for a in add['proved']:
        j,l,h,mid,dz=a[:5];b=add['new_halfwidth']+abs(dz)*(h-l)/2+2e-10
        cov.append((int(j),l,h,mid-b,mid+b))
    assert len(cov)==130 and not add['open']
    assert q['local_scalar_pad']>0
    state={};small=[];model={};glob=[100.,0.,0.]
    for j in range(16):
        lo=min(x[3] for x in cov if x[0]==j);hi=max(x[4] for x in cov if x[0]==j)
        center=(lo+hi)/2;B=(hi-lo)/2+q['local_scalar_pad'];X=z[:,:,j]+center*V;T=z[:,:,j+1]-z[:,:,j]
        lv=np.array([limits(x+b*V,96) for x in (X,X+T) for b in (-B,B)])
        l,W,A=lv[:,0].min(),lv[:,1].max(),lv[:,2].max()
        nt,nb,n,er,l,W,A=fit_params(l,W,A,limits(T,96),coefBH,B)
        print('ACTUAL PARAMETER RECTANGLE',j,lo,hi,l,W,A,nt,nb,n,er,flush=True)
        G=fields(X,n);D=fields(T,n);H=fields(V,n);wt=fejer(n)
        tx=np.array([sm((1+(arb.pi()*(2*k+1)/(2*nt)).cos())/2) for k in range(nt)])
        by=np.array([sm(dy(B)*(arb.pi()*(2*k+1)/(2*nb)).cos()) for k in range(nb)])
        val=integrate(G,D,H,tx,by,wt);del G,D,H
        co=[fit(val[:,:,k],nt,nb,q['coefficient_roundoff_limit']) for k in (0,1)];model[j]=(co,er,W,A,center,B);state['scalar_axis'+str(j)]=[center,B];state['A'+str(j)],state['M'+str(j)]=co;state['err'+str(j)]=er
        glob=[min(glob[0],l),max(glob[1],W),max(glob[2],A)]
        print('TRUE TWO-PARAMETER MOMENT EXTENSION',j,n,nt,nb,er,l,W,A,flush=True)
        np.savez_compressed(out/'area-and-total-mean-polynomials-on-the-whole-positive-mass-corridor.npz',scalar_box=B,**state)
    co,err,_,_,center,B=model[0];Aref,Mref=[bound(p,err,0.,-center,0.,0.,B) for p in co]
    ref=(Mref[0]**2-4*np.pi*Aref[1]-1e-7,Mref[1]**2-4*np.pi*Aref[0]+1e-7);assert ref[0]>0
    for j,l,h,lo,hi in cov:
        co,er,W,C,center,B=model[j];xx=np.linspace(l,h,1+max(1,int(np.ceil((h-l)/q['time_width']))))
        yy=np.linspace(lo,hi,1+max(1,int(np.ceil((hi-lo)/q['beta_width']))))
        for a,b in zip(xx,xx[1:]):
            for c,d in zip(yy,yy[1:]):
                A,M=[bound(p,er,(a+b)/2,(c+d)/2-center,(b-a)/2+1e-12,(d-c)/2+1e-12,B) for p in co]
                excess=(M[0]**2-4*np.pi*A[1]-1e-7,M[1]**2-4*np.pi*A[0]+1e-7);assert M[0]>0
                if excess[0]<=0:
                    small.append([j,a,b,c,d,*excess,0.,0.,0.,0.,-1e5]);continue
                sl=np.sqrt(ref[0]/excess[1])-1e-8;sh=np.sqrt(ref[1]/excess[0])+1e-8
                dl=(Mref[0]-sh*M[1])/(4*np.pi)+delta-1e-7;dh=(Mref[1]-sl*M[0])/(4*np.pi)+delta+1e-7
                # Raw |S|<=||A||_F, positive even after every signed shift of size < rr.
                rr=min(sl/C-max(dh,-dl),sl/W+dl)-1e-8
                small.append([j,a,b,c,d,*excess,sl,sh,dl,dh,rr])
    good=np.asarray(small);np.savez_compressed(out/'global-two-moment-inverse-and-regular-parallel-boxes.npz',records=good,reference=np.array([Aref,Mref,ref]),global_fields=glob,delta=delta)
    print('CONTINUUM TRUE CONDITIONAL STEINER AND NORMAL BUDGET',len(small),glob,ref,good[:,5].min(),good[:,7].min(),good[:,8].max(),good[:,9].min(),good[:,10].max(),good[:,-1].min(),int(sum(good[:,5]<=0)),int(sum(good[:,-1]<=0)),flush=True)
if __name__=='__main__':main()
