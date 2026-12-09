"""Fixed-beta Darboux refinement in the exact radial basis V''=y^2 P, V'(0)=0."""
from pathlib import Path
import hashlib,json,time,sys
import numpy as np
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.legendre import leggauss
from scipy.linalg import solve
import r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist as original
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import Position,reconstruct
from r940_close_the_actual_developed_frozen_waist_by_a_half_turn_and_match_both_cartesian_radial_jets_to_its_cylinder import HalfTurn

def basis(y,N):
    # P has degree N-2. The weighted definite integrals below are exact polynomial Gauss rules.
    y=np.asarray(y);q,w=leggauss((N+4)//2);u=(q+1)/2;w=w/2
    B=np.zeros((len(y),N));D=np.zeros_like(B);D2=np.zeros_like(B);B[:,0]=1
    for group in np.array_split(np.arange(len(y)),max(1,(len(y)+27)//28)):
        yy=y[group];v=ch.chebvander(2*yy[:,None]*u[None,:]-1,N-2)
        B[group,1:]=yy[:,None]**4*np.einsum("rqk,q->rk",v,w*(1-u)*u**2,optimize=True)
        D[group,1:]=yy[:,None]**3*np.einsum("rqk,q->rk",v,w*u**2,optimize=True)
        D2[group,1:]=yy[:,None]**2*ch.chebvander(2*yy-1,N-2)
    return B,D,D2

def standard(parameters):
    rows=[]
    for row in parameters.astype(np.longdouble):
        p=ch.chebmul(row[1:],np.array([.375,.5,.125],np.longdouble))
        V=ch.chebint(p,m=2,lbnd=-1,scl=.5);V[0]+=row[0];rows.append(V)
    # NumPy removes trailing exact zero coefficients. Supply the theoretical common width even when an entire angular row is zero.
    width=parameters.shape[1]+3
    array=np.zeros((len(rows),width),dtype=float)
    for i,row in enumerate(rows):
        if len(row)>width:raise ArithmeticError("integrated polynomial exceeded its exact degree")
        array[i,:len(row)]=row
    return array

def encode(old,K,N):
    # Make a localized low-degree endpoint correction, then divide algebraically by y^2.
    rows=np.zeros((K+1,N));shape=np.array([1.],np.longdouble);factor=np.array([.5,-.5],np.longdouble)
    for _ in range(48):shape=ch.chebmul(shape,factor)
    y=np.array([.5,.5],np.longdouble);y2=ch.chebmul(y,y);y3=ch.chebmul(y2,y);m=48
    for j,row in enumerate(old.astype(np.longdouble)):
        a,b,c0=[ch.chebval(-1,2**i*ch.chebder(row,m=i)) for i in (1,2,3)]
        b1=b/2+m*a;c1=c0/6+m*b1-m*(m-1)*a/2
        poly=ch.chebadd(ch.chebadd(a*y,b1*y2),c1*y3)
        corrected=ch.chebsub(row,ch.chebmul(shape,poly))
        quotient,remainder=ch.chebdiv(4*ch.chebder(corrected,m=2),y2)
        if len(quotient)>N-1:raise ValueError("insufficient radial degree for saved polynomial")
        rows[j,0]=ch.chebval(-1,row);rows[j,1:1+len(quotient)]=quotient
    return rows

class Problem(original.FiniteProblem):
    def __init__(self,profile,K,N,y=None):
        super().__init__(profile,K,N,y);self.B,self.D,self.D2=basis(self.y,N)
        self.pole=basis(np.array([1.]),N)[0][0]
    def amplitude(self,z):
        return float(self.pole@z[self.N:2*self.N])
    def residual(self,state,q,all_channels=False):
        result=super().residual(state,q,all_channels)
        if not all_channels:result[-1]=self.pole@state[self.N:2*self.N]-1
        return result
    def jacobian(self,state,q):
        J=super().jacobian(state,q);J[-1,self.N:2*self.N]=self.pole
        return J

class IntegratedPosition(Position):
    exact_waist_derivatives=True
    def __init__(self,profile,state,K,N):
        self.N=N;self.parameters=state[:-1].reshape(K+1,N)
        co=standard(self.parameters);super().__init__(profile,np.r_[co.ravel(),state[-1]],K,co.shape[1])
    def radial_values(self,y):
        # At the waist and at small y the defining positive powers are explicit.
        # Away from it, use algebraically identical integrated polynomial coefficients.
        y=np.asarray(y);hot=y<.12
        out=[ch.chebval(2*y-1,a.T) for a in self.coefficients]
        if np.any(hot):
            for v,B in zip(out,basis(y[hot],self.N)):v[:,hot]=self.parameters@B.T
        return out

def price(problem,z):
    retained,tail=problem.residual(z,1.,all_channels=True);allr=np.concatenate((retained,tail))
    y,s=problem.y,problem.s;m,ms=problem.material(z[-1]);pref=m*y**3/(4*(y**6+m*m*s))
    weights=s[None,:]**np.arange(len(allr))[:,None]*pref
    # This is the numerator of the physical Gauss residual. The full independent geometry includes its projected-area denominator.
    phys=weights*allr
    return dict(raw=float(abs(retained).max()),raw_omitted=float(abs(tail).max()),weighted_retained=float(abs(phys[:problem.K+1]).max()),
               weighted_omitted=float(abs(phys[problem.K+1:]).max()),merit=float(np.linalg.norm(phys[:problem.K+1])),
               amplitude=problem.amplitude(z))

def newton(P,start):
    z=start.copy();check=[];hist=[];nonzero=P.amplitude(z)
    for step in range(11):
        val=price(P,z);res=P.residual(z,1.)[:-1];hist.append(dict(step=step,**val))
        if step>0 and val["weighted_retained"]<1.e-15:break
        jac=P.jacobian(z,1.)[:-1,:-1]
        if step==0:
            d=np.sin(.371*np.arange(len(z)-1));d/=np.linalg.norm(d);dz=np.r_[d,0.]
            exact=P.residual(z.astype(complex)+1e-25j*dz,1.)[:-1].imag/1e-25
            err=float(np.linalg.norm(jac@d-exact)/max(1.,np.linalg.norm(exact)));check.append(err)
            if err>3e-8:raise ArithmeticError(("integrated true Jacobian",err))
        # Both diagonal scalings are invertible and keep every collocation equation and every scalar coefficient.
        rs=np.maximum(np.max(abs(jac),axis=1),1e-285);A=jac/rs[:,None]
        cs=np.maximum(np.max(abs(A),axis=0),1e-285);A/=cs[None,:]
        try:dd=solve(A,-res/rs,assume_a="gen")/cs
        except Exception as error:hist[-1]["failure"]=str(error);break
        ok=False
        for k in range(18):
            a=2.**-k;t=z.copy();t[:-1]+=a*dd
            if P.amplitude(t)*nonzero<=0 or abs(P.amplitude(t))<.25*abs(nonzero):continue
            merit=price(P,t)["merit"]
            if np.isfinite(merit) and merit<val["merit"]*(1-2.e-5*a):
                z=t;hist[-1]["alpha"]=a;ok=True;break
        if not ok:
            hist[-1]["failure"]="no nonzero-branch decrease in the physical retained merit";break
    return z,hist,check
def write(dst,file,value):
    (dst/(file+".json")).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
    print("INTEGRATED FROZEN WAIST "+file,json.dumps(value,separators=(",",":"),allow_nan=False),flush=True)
def main():
    f=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True);profile=original.Profile();ts=time.perf_counter()
    if hashlib.sha256(f.read_bytes()).hexdigest()!="dae7b2fcc62c2c57de093a348361f73a7ddd1df74c34716b9d7f6e1b1311d078":raise ValueError("incorrect frozen starting bytes")
    with np.load(f) as a:
        beta=float(a["beta"]);old=a["state"][:-1].reshape(21,288)
        if beta!=.09176558865438002:raise ValueError("incorrect frozen beta")
    previous=None
    for K,N in ((20,288),(24,320)):
        P=Problem(profile,K,N)
        if previous is None:a=encode(old,K,N)
        else:
            a=np.zeros((K+1,N));nk,nn=previous.shape;a[:nk,:nn]=previous
        initial=np.r_[a.ravel(),beta];z,hist,check=newton(P,initial);previous=z[:-1].reshape(K+1,N);native=out/("fixed-integral-K"+str(K)+".npz")
        np.savez_compressed(native,integral_parameters=previous,beta=beta,K=K,N=N)
        co=standard(previous);standard_state=np.r_[co.ravel(),beta];stand=original.FiniteProblem(profile,K,co.shape[1]);geom=original.independently_audit(stand,standard_state,1.)
        probe=.5*(1-np.cos(np.pi*(np.arange(2*N+17)+.447)/(2*N+17)));ind=Problem(profile,K,N,probe)
        result=dict(K=K,N=N,beta=beta,initial=price(P,initial),final=price(P,z),held=price(ind,z),jacobian=check,history=hist,
               independently_converted_physical_geometry=geom,parameter_sha256=hashlib.sha256(native.read_bytes()).hexdigest())
        write(out,"solver-K"+str(K),result)
        if not geom["positive_horizontal_metric"]:break
        world=IntegratedPosition(profile,z,K,N);closed=HalfTurn(profile,z,K,N,position=world)
        for count,nt,order in ((N+119,320,4),(2*N+139,488,7)):
            y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(count)+.647)/count)),1.]
            _,uncon=reconstruct(profile,z,K,N,y,nt,14,position=world)
            exactly,vals=closed.evaluate(y,nt,order);wf=out/("integral-fixed-closed-world-K"+str(K)+"-"+str(nt)+".npz")
            np.savez_compressed(wf,**vals);write(out,"position-K"+str(K)+"-"+str(nt),dict(raw=uncon,
                literal_closed=exactly,explicit_waist_clamp=False,world_sha256=hashlib.sha256(wf.read_bytes()).hexdigest(),elapsed=time.perf_counter()-ts))
if __name__=="__main__":main()
