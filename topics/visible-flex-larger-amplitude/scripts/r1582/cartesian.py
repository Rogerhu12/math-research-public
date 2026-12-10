"""Cartesian development of the two already fitted mirror words, with a
regular polar projection, a fixed interpolation clock, and independent Gram
audits. The frozen scalar coefficients and each parent's metric are read only.
"""
import os,json,zipfile
import numpy as np
from pathlib import Path
from scipy.linalg import lstsq
from scipy.spatial.transform import Rotation
from changed import word
from mirror import radial,PI

def getparent(seed):
    with zipfile.ZipFile(seed+".zip") as f:
        raw=f.read(next(z for z in f.namelist() if z.endswith("changed-return.json")))
    obj=json.loads(raw);selected=obj["selected"]
    return np.r_[selected["coeff"],selected["H"]],obj["stages"]

def basis(u,k,j,constrained=False):
    f,df,ddf=radial(u,k,j)
    if constrained and k==2:
        x=np.sin(u);t=np.cos(u)
        return f*x*x,df*x*x+2*x*t*f,ddf*x*x+4*x*t*df+2*(t*t-x*x)*f
    return f,df,ddf
def data(curves,u,q,t,w,positive_extension=False):
    r,z,h=curves
    R=r(u);Z=z(u);ru=r(u,1);zu=z(u,1)
    ruu=r(u,2);zuu=z(u,2)
    ht=np.cos(2*q)[None,:];st=np.sin(2*q)[None,:]
    hs=[t*h(u)[:,None]*ht,t*h(u,1)[:,None]*ht,-2*t*h(u)[:,None]*st,
        t*h(u,2)[:,None]*ht,-2*t*h(u,1)[:,None]*st]
    for idx,c in enumerate(w):
        k=2*(idx//16);j=idx%16
        a,b,d=basis(u,k,j,True)
        co=np.cos(k*q)[None,:];sn=np.sin(k*q)[None,:]
        vals=[a[:,None]*co,b[:,None]*co,-k*a[:,None]*sn,d[:,None]*co,-k*b[:,None]*sn]
        for n,v in enumerate(vals):hs[n]+=c*v
    phi=(R*R+Z*Z)[:,None]/2+hs[0]
    squared=2*phi
    if np.min(squared)<=0 and not positive_extension:raise ValueError("nonpositive radius")
    pu=(R*ru+Z*zu)[:,None]+hs[1];pq=hs[2]
    if positive_extension:
        low=squared<.01
        k=squared[low]/.01-1
        den=1-k+k*k
        mult=(1-2*k)/den**2
        squared[low]=.01/den
        pu[low]*=mult;pq[low]*=mult
    rho=np.sqrt(squared)
    puu=(ru**2+zu**2+R*ruu+Z*zuu)[:,None]+hs[3]
    U=pu/rho;Q=pq/rho;UU=(puu-U*U)/rho;UQ=(hs[4]-U*Q)/rho
    return R,Z,ru,zu,ruu,zuu,rho,U,Q,UU,UQ

def connection(curves,u,q,t,w):
    R,Z,ru,zu,ruu,zuu,r,U,Q,UU,UQ=data(curves,u,q,t,w)
    v2=(ru**2+zu**2)[:,None];V=v2/r**2
    a=(v2-U**2)/r**2;b=-U*Q/r**2;c=(R[:,None]**2-Q**2)/r**2
    det=a*c-b**2
    if min(np.min(a),np.min(c),np.min(det))<=0:raise ValueError("nonpositive developed metric")
    a_u=(2*(ru*ruu+zu*zuu)[:,None]-2*U*UU)/r**2-2*a*U/r
    a_q=-2*U*UQ/r**2-2*a*Q/r
    b_u=-(UU*Q+U*UQ)/r**2-2*b*U/r
    aa=np.sqrt(a);cc=np.sqrt(det/a)
    omega=(a*(2*b_u-a_q)-b*a_u)*cc/(2*det*aa)
    return aa,omega,np.sqrt(c)

def develop(curves,t,w,nr,nq):
    u=np.linspace(0,PI/2,nr+1);q=2*PI*np.arange(nq)/nq
    center=(u[1:]+u[:-1])/2
    a,om,_=connection(curves,center,q,t,w)
    _,_,L=connection(curves,u[:1],q,t,w)
    speed=L[0];mean=np.mean(speed)
    coeff=np.fft.rfft(speed-mean);freq=np.arange(len(coeff))
    coeff[1:]/=1j*freq[1:];coeff[0]=0
    integ=np.fft.irfft(coeff,n=nq)
    phase=q+(integ-integ[0])/mean
    co=np.cos(phase);si=np.sin(phase);z=np.zeros(nq)
    mat=np.stack((np.stack((co,si,z),axis=-1),np.stack((z,z,z+1),axis=-1),
                  np.stack((-si,co,z),axis=-1)),axis=-1)
    cluster=[mat[:,:,0].copy()]
    step=(PI/2)/nr
    for aa,o in zip(a,om):
        rot=Rotation.from_rotvec(step*np.column_stack((o,z,aa))).as_matrix()
        mat=mat@rot;cluster.append(mat[:,:,0].copy())
    return u,q,np.stack(cluster),float(mean-1)

def reference(curves,u,q):
    r,z=curves[:2]
    co=np.cos(q)[None,:];si=np.sin(q)[None,:]
    def cart(R,Z):
        return np.stack((R[:,None]*co,R[:,None]*si,np.broadcast_to(Z[:,None],(len(u),len(q)))),axis=-1)
    x=cart(r(u),z(u));xu=cart(r(u,1),z(u,1));xq=cart(r(u),0*z(u))
    xq=np.stack((-xq[:,:,1],xq[:,:,0],0*xq[:,:,2]),axis=-1)
    rho=np.linalg.norm(x,axis=-1)
    n=x/rho[:,:,None]
    def deriv(d):return (d-n*np.sum(d*n,axis=-1)[:,:,None])/rho[:,:,None]
    return x,n,deriv(xu),deriv(xq)

def radial_rows(u,k,vertical,degree):
    b=np.array([basis(u,k,j)[:2] for j in range(degree+1)])
    a,da=b[:,0,:].T,b[:,1,:].T
    if vertical:
        return a*np.sin(u)[:,None],da*np.sin(u)[:,None]+a*np.cos(u)[:,None]
    return a,da

def project(u,q,delta,K,deg):
    spec=np.fft.rfft(delta,axis=1)/len(q)
    sol=[]
    for d in range(3):
        for k in range(0 if d==2 else 1,K+1,2):
            a,_=radial_rows(u,k,d==2,deg)
            amp=(1 if k==0 else 2)*(-1 if d==1 else 1)
            # rfft of the sine row has negative imaginary part.
            row=(spec[:,k,d].imag if d==1 else spec[:,k,d].real)*amp
            sol.append((d,k,lstsq(a,row,cond=1e-12)[0]))
    return sol

def position(curves,u,q,t,w,sol):
    x,n,nu,nq=reference(curves,u,q)
    delta=np.zeros_like(n);du=delta.copy();dq=delta.copy()
    for d,k,v in sol:
        a,da=radial_rows(u,k,d==2,len(v)-1)
        if d==1:trig=np.sin(k*q);trigd=k*np.cos(k*q)
        else:trig=np.cos(k*q);trigd=-k*np.sin(k*q)
        delta[:,:,d]+=(a@v)[:,None]*trig
        du[:,:,d]+=(da@v)[:,None]*trig
        dq[:,:,d]+=(a@v)[:,None]*trigd
    # Inverse stereographic coordinates on each original unit tangent plane.
    # The published position has no possible normalization zero.
    sig=np.sum(delta*n,axis=-1)[:,:,None]
    V=delta-sig*n
    norm=1+np.sum(V*V,axis=-1)
    num=(2-norm)[:,:,None]*n+2*V
    N=num/norm[:,:,None]
    def unitd(nd,dd):
        ds=np.sum(dd*n+delta*nd,axis=-1)[:,:,None]
        vd=dd-ds*n-sig*nd
        kd=2*np.sum(V*vd,axis=-1)[:,:,None]
        return ((2-norm)[:,:,None]*nd+2*vd-kd*(n+N))/norm[:,:,None]
    R,Z,ru,zu,ruu,zuu,r,U,Q,UU,UQ=data(curves,u,q,t,w,True)
    F=r[:,:,None]*N
    Fu=U[:,:,None]*N+r[:,:,None]*unitd(nu,du)
    Fq=Q[:,:,None]*N+r[:,:,None]*unitd(nq,dq)
    v=np.hypot(ru,zu)[:,None]
    err=[np.sum(Fu**2,axis=-1)/v**2-1,np.sum(Fu*Fq,axis=-1)/(v*R[:,None]),
         np.sum(Fq**2,axis=-1)/R[:,None]**2-1]
    physical=[float(np.max(abs(E))) for E in err]
    # Mirroring and the half-turn make each point orbit centered, hence this
    # is a lower bound from actual marked positions alone on the sampled body.
    material=float(np.max(abs(r-np.linalg.norm(x,axis=-1))))
    volume=(4*PI/3)*np.trapezoid(np.mean(np.sum(F*np.cross(Fq,Fu),axis=-1),axis=1),u)
    return dict(gram=physical,minStereoDenominator=float(norm.min()),
                materialOrbitLower=material,volumeIntegral=float(volume),minSquaredRadius=float((r*r).min()),
                maxAngularCorrection=float(np.max(np.linalg.norm(delta,axis=-1))))

def main():
    seed=os.environ["SCIENCE_INPUT"]
    params,stages=getparent(seed)
    curves,geom=word(params,16385)
    nr,nq,K,deg=160,96,19,19
    nz=len(stages[0]["coeff"]);zero=np.zeros(nz)
    u,q,base,_=develop(curves,0.,zero,nr,nq)
    states=[(0.,zero,project(u,q,0*base,K,deg))]
    record=dict(seed=seed,geometry=geom,angular=K,radial=deg,stages=[],clock=[])
    def save():Path("cartesian.json").write_text(json.dumps(record,allow_nan=False)+"\n")
    for e in stages:
        t=e["t"];w=np.array(e["coeff"])
        try:uu,qq,n,hol=develop(curves,t,w,nr,nq)
        except ValueError as error:
            record["stages"].append(dict(t=t,guard=str(error)));save();continue
        ref=reference(curves,u,q)[1]
        target=ref+n-base
        target/=np.linalg.norm(target,axis=-1)[:,:,None]
        dot=np.sum(target*ref,axis=-1)[:,:,None]
        if np.min(1+dot)<1e-6:
            record["stages"].append(dict(t=t,guard="stereographic antipode"));save();continue
        sol=project(u,q,(target-dot*ref)/(1+dot),K,deg)
        pole=n[-1]
        record["stages"].append(dict(t=t,waistRelativeHolonomy=hol,
          developedPoleSpread=float(np.max(np.linalg.norm(pole-np.mean(pole,axis=0),axis=-1))),
          coeff=[v.tolist() for d,k,v in sol]))
        states.append((t,w,sol));save()
    for i,(left,right) in enumerate(zip(states,states[1:])):
        t0,w0,v0=left;t1,w1,v1=right
        for lam in (0.,.15,.4,.67,.88,1.):
            blend=lam**3*(10-15*lam+6*lam**2)
            t=(1-blend)*t0+blend*t1
            w=(1-blend)*w0+blend*w1
            sol=[(d,k,(1-blend)*va+blend*vb) for (d,k,va),(_,_,vb) in zip(v0,v1)]
            aud=[]
            for nn,mm,shift in [(56,73,.33),(103,121,.71)]:
                uu=np.sort(np.r_[1e-6,PI/2-1.5e-5,(np.arange(nn)+shift)*PI/(2*nn)])
                qq=2*PI*(np.arange(mm)+shift)/mm
                try:aud.append(position(curves,uu,qq,t,w,sol))
                except ValueError as error:aud.append(dict(guard=str(error)))
            row=dict(interval=[t0,t1],clock=lam,amp=t,audits=aud)
            record["clock"].append(row);save()
            if lam in (.4,1.):print("CARTESIAN_CLOCK",seed,json.dumps(row),flush=True)
if __name__=="__main__":main()
