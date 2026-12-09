"""Joint tangent of the physical period return, area normalization and harmonic pullback on the returned torus. Compare with the same physically corrected nonlinear paths."""
from pathlib import Path
import numpy as np
from scipy.linalg import solve_sylvester
from scipy.sparse.linalg import LinearOperator,cg
from exact_periods import Periods
from affine_seven_step import sqrtp,ACTIONS
from period_return_before_conformal_area import ReturnedWorld
from registered_period_return import chart_coefficients,coefficient,patches,spline,chart,lift_inverse,grid,mix
from conformal_equal_area_physical_family import qval
from geometry import Basis
from canonical_joint_normal import report


def field(X,n,b,h):
    z=(X@n-b)/h;v=np.tanh(z);return v[:,None]*n*h,(1-v*v)[:,None,None]*n[None,:,None]*n[None,None,:]

def tensor_data(T,c):
    A=sqrtp(c);W=T@A;g=W@np.swapaxes(W,-1,-2);iv=np.linalg.inv(g);rho=np.sqrt(np.linalg.det(g))
    return A,W,g,iv,rho,rho[:,:,None,None]*iv

def coefficient_derivative(iv,rho,dg):
    return rho[:,:,None,None]*(.5*np.einsum('...ij,...ji->...',iv,dg)[:,:,None,None]*iv-iv@dg@iv)

def periods(H):
    return np.array([np.log(H[0,0]),H[0,1]])

def pdot(h,D,dC):
    return np.einsum('nxij,nxik,nxkl->jl',D,dC,D,optimize=True)/np.prod(D.shape[:2])

def lift_variation(C,D,dC):
    n,m=C.shape[:2]
    k=np.stack(np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(m)*m,indexing='ij'),axis=-1)*2j*np.pi
    def grad(p):
        return np.fft.ifft2(np.fft.fft2(p)[:,:,None]*k,axes=(0,1)).real
    def div(v):
        return np.fft.ifft2(np.sum(np.fft.fft2(v,axes=(0,1))*k,axis=2)).real
    def op(z):
        y=z.reshape(n,m)
        return (-div(np.einsum('...ij,...j->...i',C,grad(y)))+y.mean()).ravel()
    metric=C.mean(axis=(0,1));symbol=-np.einsum('...i,ij,...j->...',k,metric,k).real;symbol[0,0]=1.
    def pc(z):
        return np.fft.ifft2(np.fft.fft2(z.reshape(n,m))/symbol).real.ravel()
    state=(n*m,n*m);v=LinearOperator(state,matvec=op);M=LinearOperator(state,matvec=pc)
    out=[];res=[]
    for j in (0,1):
        rhs=div(np.einsum('...ij,...j->...i',dC,D[:,:,:,j])).ravel()
        z,code=cg(v,rhs,M=M,rtol=2e-12,atol=3e-13,maxiter=4000)
        if code:raise ArithmeticError(('linearized harmonic equation',code))
        out.append(z.reshape(n,m)-z.mean());res.append(np.max(abs(op(z)-rhs)))
    return np.stack(out,axis=-1),max(res)

class Tape:
    def __init__(self,w,t,b,shape,source):
        self.world=w;self.t=t;self.c=w.correction(t);self.b=b;self.sh=shape;self.z=grid(shape)
        cache=w.chart(self.z),[v.toarray() for v in Basis(self.z,*w.shape,2).b]
        W=w.raw(t,self.z,cache);self.X=W[:,0];self.T=W[:,1:3].reshape(*shape,2,3)
        self.A,self.W,self.g,self.iv,self.rho,self.C=tensor_data(self.T,self.c)
        self.Xa=self.X@self.A;self.H=Periods(self.W);self.D=self.H.D
        self.base_H=periods(self.H.H);self.harm=patches(chart_coefficients(self.D)[0])/14400
        self.area=self.total_area(self.Xa,self.rho,b)
        # Differentiate P(c)=I+sum c_j S_j using its fixed six real
        # parameters. sqrtp is used only on positive matrices.
        self.S=ACTIONS
        self.L=np.column_stack([self.period_row(self.T@j@self.T.swapaxes(-1,-2)) for j in self.S])
        gauge=np.eye(6);gauge[:3,:3]-=1/3
        self.columns=gauge@self.L.T;self.columns=self.columns@np.linalg.inv(self.L@self.columns)
        self.source=source;self.common_rate=np.array([.013,-.009])
    def period_row(self,dg):
        h=pdot(self.H,self.D,coefficient_derivative(self.iv,self.rho,dg))
        return np.array([h[0,0]/self.H.H[0,0],h[0,1]])
    def total_area(self,X,rho,b):
        return np.mean(rho.ravel()/qval(X,b)[0]**2)
    def raw_direction(self):
        t=self.t;n,b,h=self.source
        v,D=field(self.X,n,b,h);tau=.27+.73*t
        dT=(self.T.reshape(-1,2,3)@D).reshape(self.T.shape)
        return tau*v,tau*dT
    def tangent(self):
        V,dT=self.raw_direction();A=self.A
        q=dT@A@self.W.swapaxes(-1,-2);phys=q+q.swapaxes(-1,-2)
        dc=self.columns@(self.common_rate-self.period_row(phys));dP=np.einsum('i,ijk->jk',dc,self.S)
        dg=phys+self.T@dP@self.T.swapaxes(-1,-2)
        dA=solve_sylvester(A,A,dP);dX=V@A+self.X@dA
        dC=coefficient_derivative(self.iv,self.rho,dg);pot,res=lift_variation(self.C,self.D,dC)
        den=qval(self.Xa,self.b)[0];dq=-2*(dX@self.b)+2*np.sum(self.Xa*dX,axis=1)*(self.b@self.b)
        dl=.5*np.einsum('...ij,...ji->...',self.iv,dg).ravel()-2*dq/den
        dArea=np.mean(self.rho.ravel()/den**2*dl)
        return dc,dg,dq/den,patches(coefficient(pot))/14400,dArea,res
    def actual_material_gram(self,q,c,harm,ratio,h):
        y,J=lift_inverse(q,harm)
        W=self.world.raw(self.t,y);n,b,width=self.source
        V,D=field(W[:,0],n,b,width);step=h*(.27+.73*self.t)
        S=sqrtp(c);X=(W[:,0]+step*V)@S
        T=(W[:,1:3]+step*W[:,1:3]@D)@S
        T=np.linalg.solve(J.transpose(0,2,1),T)
        d=qval(X,self.b)[0];return (T@T.transpose(0,2,1))*(ratio/d**2)[:,None,None]
    def realized(self,h):
        v,dt=self.raw_direction();X=self.X+h*v;T=self.T+h*dt;c=self.c.copy()
        for _ in range(4):
            a,W,g,iv,rho,C=tensor_data(T,c);hh=Periods(W)
            e=periods(hh.H)-self.base_H-h*self.common_rate
            c-=self.columns@e
        a,W,g,iv,rho,C=tensor_data(T,c);hh=Periods(W);X=X@a;b=self.b;den=qval(X,b)[0]
        hc=patches(chart_coefficients(hh.D)[0])/14400;ar=self.total_area(X,rho,b)
        return c,hc,g,den,ar,periods(hh.H)-self.base_H-h*self.common_rate

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    w=ReturnedWorld(p);z=np.load(p/'physically_returned_five_step_torus_with_independent_conformal_area_and_contact_response.npz')
    w.saved.update({float(t):c for t,c in zip(z['tref'],z['affine'])})
    n=np.array([.75,-.24,.56]);n/=np.linalg.norm(n);sh=(35,43)
    tape=[Tape(w,t,mix(t,z['knots'],z['mob']),sh,(n,.21,.58)) for t in (0.,.375,1.)]
    ds=[s.tangent() for s in tape];qdata=grid((13,17))+[.0123,.0171];events=[]
    for k,s in enumerate(tape):
        dc,dg,dl,dchart,darea,res=ds[k]
        # Only the nonlinear evaluation of the known material spline and
        # the true raw spatial jets is polarized. The affine and harmonic
        # responses and the two area responses come from the tangent solve.
        ht=2**-14
        one=lambda h:s.actual_material_gram(qdata,s.c+h*dc,s.harm+h*dchart,(tape[0].area+h*ds[0][4])/(s.area+h*darea),h)
        predictor=(one(ht)-one(-ht))/(2*ht)
        for step in (2**-11,2**-13,2**-15):
            runs=[]
            for sig in (-1,1):
                h=sig*step
                _,_,_,_,a0,_=tape[0].realized(h)
                c,harm,g,dd,ar,err=s.realized(h)
                value=s.actual_material_gram(qdata,c,harm,a0/ar,h)
                runs.append((value,c,harm,ar,max(abs(err))))
            a,b=runs
            events.append(dict(t=s.t,h=step,full_three_gram_max_error=float(np.max(abs((b[0]-a[0])/(2*step)-predictor))),
                derivative_peak=float(np.max(abs(predictor))),affine_tangent_error=float(np.max(abs((b[1]-a[1])/(2*step)-dc))),
                harmonic_tangent_error=float(np.max(abs((b[2]-a[2])/(2*step)-dchart))),
                area_tangent_error=float(abs((b[3]-a[3])/(2*step)-darea)),maximum_period_error=max(a[4],b[4]),
                poisson_residual=float(res),physical_period_response_singular=np.linalg.svd(s.L,compute_uv=False).tolist()))
        print('physical harmonic tangent checks through phase',s.t,events[-1],flush=True)
    report(o,'full-harmonic-material-period-area-normalized-world-three-gram-differential.json',dict(events=events,time_states=len(tape),sites=len(qdata),common_period_target_tangent=tape[0].common_rate.tolist(),period_tangent_chart='log H00 and H01',area_measure='same uniform periodic quadrature in every finite difference'))
if __name__=='__main__':main()
