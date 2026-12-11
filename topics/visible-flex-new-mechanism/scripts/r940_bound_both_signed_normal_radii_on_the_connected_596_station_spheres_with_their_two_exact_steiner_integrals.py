"""Certify the two exact Steiner integrals and the normal interval on a newly explicit 595-edge physical path."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_validate_both_steiner_moments_over_the_continuous_positive_mass_root_of_the_192_step_sphere as moments
import r940_complete_the_signed_parallel_regularity_on_every_box_of_the_continuous_three_integral_sphere as shear
mass=moments.cert
dy=mass.dy

def coefficients(root):
    get=lambda s:np.load(next(root.rglob(s)))
    data=get('actual-time-dependent-physical-coefficient-bridge.npz')
    route=get('whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz')['records']
    def mix(t,arr):
        h=t*(len(arr)-1);j=min(int(h),len(arr)-2);return (1-h+j)*arr[j]+(h-j)*arr[j+1]
    v=data['donor'];rows=[]
    for rec in route:
        s,t,a=rec[:3];u=max(0.,min(1.,4*t-3));late=u*u*(3-2*u)
        z=(1-a)*mix(t,data['base'])+a*(mix(t,data['old'])+late*data['end_correction'])+rec[6]*v
        rows.append(z)
    return np.array(rows),route,data['reference'],float(data['delta'])

def numerics(l,W,A,T):
    # Real intervals can be extended to one complex variable at a time.
    def price(p,q,a):
        R=l-p;v=R*R-q*q
        if R<=0 or v<.0001:return np.inf
        V=W+p+q;return max(V/R**3,a*(2+V*V/v)/(2*R*R))*(1+1e-8)+1e-8
    best=None
    for h in np.arange(.5,7.,.125):
        v=price(T[1]*(np.cosh(h)-1)/2,T[1]*np.sinh(h)/2,A+T[2]*(np.exp(h)-1)/2)
        if np.isfinite(v):
            k=max(5,int(np.ceil(np.log(4*np.pi*4*v/(1-np.exp(-h))/1e-7)/h)))
            if best is None or k<best[0]:best=(k,h,v)
    k,h,v=best;p_error=4*np.pi*4*v*np.exp(-k*h)/(1-np.exp(-h))+1e-8
    best=None
    for rr in np.arange(.005,.090,.0005):
        w=price(W*(np.cosh(6*rr)-1),W*np.sinh(6*rr),A*np.exp(6*rr))
        if np.isfinite(w):
            n=16*int(np.ceil(np.log(4*np.pi*8*w/(1-np.exp(-rr))*2*k/.00015)/rr/16))
            if best is None or n<best[0]:best=(n,rr,w)
    n,rr,w=best
    L=max(np.sqrt(3)/l**3+3*W/l**4,(2+W**2/l**2)/l**2+(2+W**2/l**2)*A/l**3+2*np.sqrt(3)*A*(W/l**4+W**3/l**6))
    e=4*np.pi*8*w*np.exp(-n*rr)/(1-np.exp(-rr))+4*np.pi*(3e-12*L+(5e-15*n+1e-12)*price(0,0,A))+1e-8
    return k,n,p_error+2*k*e+1e-8

def projection(points):
    k=len(points);result=[];loss=arb(0);table=[(arb.pi()*i/(2*k)).cos() for i in range(4*k)]
    for i in range(k):
        c=sum(table[i*(2*j+1)%(4*k)]*dy(x) for j,x in enumerate(points))*((1 if i==0 else 2)/arb(k))
        val=float(c.mid());loss+=abs(c-dy(val));result.append(val)
    assert loss<dy(1e-8) and sum(abs(z) for z in result)<2000
    return result

def ceval(p,x):
    a=b=arb(0)
    for v in reversed(p[1:]):a,b=dy(v)+2*x*a-b,a
    return dy(p[0])+x*a-b

def bounds(ps,e,ref,d,R,l,h):
    x=dy(l+h-1);dt=dy(h-l+2e-12);pp=4*arb.pi()
    def scalar(p):
        der=sum(i*i*abs(dy(c)) for i,c in enumerate(p))
        return ceval(p,x)+arb(0,1)*(der*dt+dy(e))
    A,M=[scalar(p) for p in ps];E=M*M-pp*A;assert E>0
    s=(ref[1]/E).sqrt();d0=dy(d)+(ref[0]-s*M)/pp
    tlo=(d0-dy(R))/s;thi=(d0+dy(R))/s
    return float(tlo.lower())-1e-8,float(thi.upper())+1e-8,float(s.lower()),float(s.upper()),float(d0.lower()),float(d0.upper())

def sparse_grid(I,code,C,n):
    ids=np.asarray(code,int);x=ids//(2*n);y=ids%(2*n);vals=[]
    for a in np.array_split(np.arange(len(ids)),max(1,(len(ids)+7999)//8000)):
        vals.append(np.einsum('ai,ijl,aj->al',I[x[a]],C,I[y[a]],optimize=True))
    return np.vstack(vals)

@njit
def cells(x,T,index,t,tt,mm,h,L,H):
    failures=[];valmin=1e9
    for i in range(len(index)):
        u=np.empty((6,2))
        for k in range(6):
            low=1e6;high=-1e6
            for corner in index[i]:
                p=x[corner,k]+t*T[corner,k];v=tt*abs(T[corner,k]);low=min(low,p-v);high=max(high,p+v)
            loss=9*h*h*mm[k]+2e-9;u[k,0]=low-loss;u[k,1]=high+loss
        pos,neg,star=shear.signed_curv(u);z=min(1/max(1e-16,-L)-max(pos,star),1/max(1e-16,H)-neg)-1e-8
        if z<=0:failures.append(i)
        valmin=min(valmin,z)
    return np.array(failures,dtype=np.int64),valmin

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=144
    coeff,route,ref,d=coefficients(root);ref=[dy(x) for x in ref];axis=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')))['axes']
    R=float(cfg['radius']);inp=mass.build_samples(axis,coeff);ab={};hist=[];window=[];openrows=[]
    np.savez_compressed(out/'explicit-596-physical-rows-for-the-new-affine-segments.npz',coeff=coeff,clock=route[:,0],old_positive_mass_levels=route[:,6],reference=[float(z.mid()) for z in ref],offset=d)
    small=mass.WorldGrid.axes(None,192,False,False);rules={};basis={};state={}
    for j in range(len(coeff)-1):
        X=inp[:,:,j];T=inp[:,:,j+1]-X
        if j==0:last=moments.limits(X,96)
        nex=moments.limits(X+T,96);l=min(last[0],nex[0]);W=max(last[1],nex[1]);A=max(last[2],nex[2]);last=nex
        k,n,er=numerics(l,W,A,moments.limits(T,96));assert n<=4800 and k<=64
        if n not in rules:rules[n]=moments.fejer(n)
        G=moments.fields(X,n);V=moments.fields(T,n)
        ts=np.array([float(((1+(arb.pi()*(2*i+1)/(2*k)).cos())/2).mid()) for i in range(k)])
        samples=moments.integrate(G,V,V,ts,np.array([0.]),rules[n])[:,0];del G,V
        P=[projection(p) for p in samples.T];state['A'+str(j)]=P[0];state['M'+str(j)]=P[1];state['errors'+str(j)]=[er,n,k]
        M0=mass.bounds(mass.grid(X,small),96);Mt=mass.bounds(mass.grid(T,small),96)
        for sub in range(cfg['subcells']):
            a=sub/cfg['subcells'];b=(sub+1)/cfg['subcells'];t=(a+b)/2;tt=(b-a)/2+2e-12
            L,H,*rest=bounds(P,er,ref,d,R,a,b);window.append([j,a,b,L,H,*rest]);codes=None
            for n in cfg['angular']:
                if codes is None:codes=np.arange(2*n*n)
                else:
                    i=2*(codes//n);h=2*(codes%n);codes=np.stack([((i+di)*2*n+h+dj) for di in (0,1) for dj in (0,1)],axis=1).ravel()
                if not len(codes):break
                i=codes//(2*n);h=codes%(2*n);vertex=np.stack([((i+di)*2*n+(h+dj)%(2*n)) for di in (0,1) for dj in (0,1)],axis=1)
                u,inv=np.unique(vertex.ravel(),return_inverse=True);inv=inv.reshape(-1,4)
                if n not in basis:basis[n]=mass.WorldGrid.axes(None,2*n,False,False)
                xx=sparse_grid(basis[n],u,X,n);vv=sparse_grid(basis[n],u,T,n)
                ids,marg=cells(xx,vv,inv,t,tt,M0+b*Mt+1e-8,np.pi/n,L,H)
                hist.append([j,sub,n,len(codes),len(ids),marg]);codes=codes[ids]
            if len(codes):
                ss=np.sort(codes);beg=np.r_[0,np.flatnonzero(np.diff(ss)!=1)+1];ed=np.r_[beg[1:],len(ss)]
                openrows.extend((j,sub,n,int(ss[g]),int(h-g)) for g,h in zip(beg,ed))
        if j%20==0 or j==len(coeff)-2:
            print('REAL CONNECTED SPHERES WITH EXACTLY TWO FIXED INTEGRALS',j+1,'of',len(coeff)-1,'unresolved cells',sum(v[-1] for v in openrows),'last moment guard',er,'angular quad',state['errors'+str(j)][1],flush=True)
            np.savez_compressed(out/'continuous-normal-radius-with-exact-two-steiner-integrals-on-the-connected-physical-spheres.npz',history=hist,unresolved_runs=openrows,windows=window,**state)
    print('WHOLE EXACT TWO-INTEGRAL SPHERICAL NORMAL TUBE',R,len(window),sum(v[-1] for v in openrows),flush=True)
if __name__=='__main__':main()
