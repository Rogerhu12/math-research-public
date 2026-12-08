"""A single C2 numerical world for the genuine quartic Cauchy shoulder.

The exact inner field is defined by the fixed Gauss-Codazzi Cauchy problem.
This module gives one position interpolant and its actual derivatives for
numerical proposals. Its error relative to that exact field remains an
explicit separate quantity. Independent Cauchy traces are not substituted
for derivatives of this position function.
"""
import json,math
import numpy as np
from scipy import sparse
from scipy.interpolate import BPoly,CubicSpline
from scipy.sparse.linalg import lsqr
from scipy.special import hyp2f1
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from negative_shoulder_material_coordinates import compose_six,flat_switch_six

def radial_length(z,lam):
    z=np.asarray(z,float);positive=np.maximum(z,0.)
    c=lam*lam/6;J=np.sqrt(1+c*positive**4)
    Jz=2*c*positive**3/J
    value=z.copy();take=z>0
    value[take]=z[take]*hyp2f1(.25,.5,1.25,-c*z[take]**4)
    return value,1/J,-Jz/J**2

def angular_hermite(u,value,first,second):
    at=np.r_[u,2*np.pi]
    triples=[[value[:,i,:],first[:,i,:],second[:,i,:]] for i in range(len(u))]
    triples.append(triples[0])
    return BPoly.from_derivatives(at,triples).c

def angular_spline(u,value):
    return CubicSpline(np.r_[u,2*np.pi],np.concatenate((value,value[:,:1]),axis=1),
                       axis=1,bc_type="periodic")

def bernstein5(t,length):
    t=np.asarray(t,float);one=1-t
    def degree(n):return np.column_stack([math.comb(n,i)*t**i*one**(n-i) for i in range(n+1)])
    b=degree(5);four=degree(4);three=degree(3)
    a=np.pad(four,((0,0),(1,0)))-np.pad(four,((0,0),(0,1)))
    d=np.pad(three,((0,0),(2,0)))-2*np.pad(three,((0,0),(1,1)))+np.pad(three,((0,0),(0,2)))
    L=np.asarray(length,float)
    if L.ndim==0:return b,5*a/L,20*d/L**2
    return b,5*a/L[:,None],20*d/L[:,None]**2

class PositionShoulder:
    def __init__(self,path,gamma,height):
        with np.load(path,allow_pickle=False) as f:
            self.z=np.asarray(f["z"]);self.u=np.asarray(f["material_angle"])
            self.R=float(f["R"]);self.lam=float(f["lambda_area"]);self.saved=np.asarray(f["six_u_z"])
        self.gamma=gamma;self.height=float(height)
        if len(self.z)<3 or self.z[0]!=0 or abs(self.z[-1]-.45)>1e-12:
            raise ArithmeticError("The restored actual shoulder interval changed")
        if not np.allclose(self.u,2*np.pi*np.arange(len(self.u))/len(self.u),rtol=0,atol=2e-13):
            raise ArithmeticError("The actual physical-angle grid is not the retained uniform grid")
        G,T,TT=gamma(self.R*self.u)
        ell,ellz,ellzz=radial_length(self.z,self.lam)
        delta=self.saved.copy()
        delta[:,0]-=G[None];delta[:,0,:,1]-=self.height+ell[:,None]
        delta[:,1]-=self.R*T[None];delta[:,3]-=self.R**2*TT[None]
        delta[:,2,:,1]-=ellz[:,None];delta[:,5,:,1]-=ellzz[:,None]
        self.initial_six_slot_difference=np.max(abs(delta[0]),axis=(1,2))
        self.initial_six_difference=float(np.max(self.initial_six_slot_difference))
        # The saved Cauchy frame uses a numerical initial inverse-curvature field.
        # Its already measured initial second-jet residual is 4.96e-7 on the
        # coarser input and 1.99e-8 on the finer input after the R^2 conversion.
        # The mathematical boundary is the exact prescribed cylinder; project
        # that initial row explicitly and retain its full correction in the audit.
        if np.max(self.initial_six_slot_difference[:3])>1e-10 or np.max(self.initial_six_slot_difference[3:])>1e-6:
            raise ArithmeticError(("The saved initial residual differs from the measured Cauchy input",self.initial_six_slot_difference.tolist()))
        # The exact initial value and first two jets are the specified cylinder.
        # The measured floating residue is retained above; no nonzero initial datum is fitted.
        delta[0]=0.
        second_z_u=angular_spline(self.u,delta[:,4])(self.u,1)
        zzs=angular_spline(self.u,delta[:,5])
        angular=[
            angular_hermite(self.u,delta[:,0],delta[:,1],delta[:,3]),
            angular_hermite(self.u,delta[:,2],delta[:,4],second_z_u),
            angular_hermite(self.u,delta[:,5],zzs(self.u,1),zzs(self.u,2))]
        jets=[[angular[0][:,:,i,:],angular[1][:,:,i,:],angular[2][:,:,i,:]] for i in range(len(self.z))]
        tensor=BPoly.from_derivatives(self.z,jets).c
        self.coeff=tensor.transpose(1,3,0,2,4)
        self.du=2*np.pi/len(self.u)
    def six(self,u,z,chunk=12000):
        u=np.mod(np.asarray(u,float),2*np.pi);z=np.asarray(z,float)
        if u.shape!=z.shape:raise ArithmeticError("Unpaired Cauchy coordinates")
        if np.max(z,initial=0)>self.z[-1]+2e-12:
            raise ArithmeticError("Cauchy interpolant queried beyond its actual developed interval")
        z=np.minimum(z,self.z[-1]);answer=np.zeros((len(z),6,3))
        for begin in range(0,len(z),chunk):
            end=min(len(z),begin+chunk);uu=u[begin:end];zz=z[begin:end];n=end-begin
            G,T,TT=self.gamma(self.R*uu);ell,ellz,ellzz=radial_length(zz,self.lam)
            value=np.zeros((n,6,3));value[:,0]=G;value[:,0,1]+=self.height+ell
            value[:,1]=self.R*T;value[:,3]=self.R**2*TT
            value[:,2,1]=ellz;value[:,5,1]=ellzz
            active=zz>0
            if np.any(active):
                U=uu[active];Z=zz[active]
                iz=np.minimum(np.searchsorted(self.z,Z,side="right")-1,len(self.z)-2)
                iu=np.minimum((U/self.du).astype(int),len(self.u)-1)
                hz=self.z[iz+1]-self.z[iz]
                bz=bernstein5((Z-self.z[iz])/hz,hz);bu=bernstein5((U-iu*self.du)/self.du,self.du)
                coeff=self.coeff[iz,iu]
                for slot,(az,au) in enumerate(((0,0),(0,1),(1,0),(0,2),(1,1),(2,0))):
                    value[active,slot]+=np.einsum("ni,nijk,nj->nk",bz[az],coeff,bu[au])
            answer[begin:end]=value
        return answer
    def node_audit(self):
        iz=np.unique(np.r_[0,np.arange(1,len(self.z),max(1,len(self.z)//24)),len(self.z)-1])
        iu=np.unique(np.r_[np.arange(0,len(self.u),7),len(self.u)-1])
        zz,uu=np.meshgrid(self.z[iz],self.u[iu],indexing="ij")
        actual=self.six(uu.ravel(),zz.ravel()).reshape(len(iz),len(iu),6,3).transpose(0,2,1,3)
        return np.max(abs(actual-self.saved[iz][:,:,iu]),axis=(0,2,3)).tolist()

class AdditiveCartesianField:
    def __init__(self,base_cells,base_coefficients,free_cells=32,free_coefficients=None):
        self.base=CardinalDiskField(base_cells,np.asarray(base_coefficients).copy())
        self.free=CardinalDiskField(free_cells,np.zeros(((free_cells+3)**2,3)) if free_coefficients is None else np.asarray(free_coefficients).copy())
        self.cells=free_cells;self.side=free_cells+3
    @property
    def coefficients(self):return self.free.coefficients
    @coefficients.setter
    def coefficients(self,value):self.free.coefficients=np.asarray(value).copy()
    def evaluate(self,z):return self.base.evaluate(z)+self.free.evaluate(z)
    def rows(self,z):return self.free.rows(z)

class GenuineShoulderCarrier:
    def __init__(self,field,chart,coordinates,shoulder,begin,end):
        self.field=field;self.chart=chart;self.coordinates=coordinates;self.shoulder=shoulder
        self.begin=float(begin);self.end=float(end)
        self.cached_z=None;self.cached=None
    def prepare(self,z):
        z=np.asarray(z,complex).reshape(-1)
        if self.cached_z is not None and np.array_equal(z,self.cached_z):return self.cached
        Q=self.chart.six(z)
        depth=self.coordinates.depth(np.sum(Q[:,0]**2,axis=1))
        active=depth<self.end
        B=np.zeros((len(z),6,3));H=np.zeros((len(z),6));H[:,0]=1.
        if np.any(active):
            C=self.coordinates.pullback_six(Q[active])
            raw=self.shoulder.six(C[:,0,0],C[:,0,1])
            B[active]=compose_six(raw,C[:,1:3],C[:,3:])
            H[active]=flat_switch_six(C,self.begin,self.end)
        self.cached_z=z.copy();self.cached=(B,H,Q,depth)
        return self.cached
    def evaluate(self,z):
        B,H,_,_=self.prepare(z);gap=self.field.evaluate(z)-B
        out=B+H[:,:1,None]*gap
        for a in range(2):out[:,1+a]+=H[:,1+a,None]*gap[:,0]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            out[:,3+k]+=H[:,3+k,None]*gap[:,0]+H[:,1+a,None]*gap[:,1+b]+H[:,1+b,None]*gap[:,1+a]
        return out
    def affine_basis(self,z):
        _,H,_,_=self.prepare(z);cols,raw=self.field.rows(z);v=np.stack(raw,axis=1)
        out=H[:,:1,None]*v
        for a in range(2):out[:,1+a]+=H[:,1+a,None]*v[:,0]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            out[:,3+k]+=H[:,3+k,None]*v[:,0]+H[:,1+a,None]*v[:,1+b]+H[:,1+b,None]*v[:,1+a]
        return cols,out
    def clear_cache(self):self.cached_z=None;self.cached=None

def outer_fit(old,central,derivative_length,curvature_length,fairness):
    """Fit the old actual physical function, leaving its complete central polynomial untouched."""
    field=old.field;n=field.cells;side=field.side
    def dist(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    active=[]
    for i in range(side):
        x0=-1+2*max(0,i-3)/n;x1=-1+2*(min(n-1,i)+1)/n
        for j in range(side):
            y0=-1+2*max(0,j-3)/n;y1=-1+2*(min(n-1,j)+1)/n
            ds=dist(x0,x1)**2+dist(y0,y1)**2
            if central**2<=ds<1:active.append(i*side+j)
    active=np.asarray(active,int)
    radii=np.linspace(central,1.,81);angles=2*np.pi*(np.arange(512)+.173)/512
    z=(radii[:,None]*np.exp(1j*angles)).ravel()
    target=old.evaluate(z)-field.evaluate(z);cols,rows=field.rows(z);ptr=np.arange(0,cols.size+1,16)
    weights=[1.,derivative_length,derivative_length,curvature_length**2,curvature_length**2,curvature_length**2]
    matrices=[sparse.csr_matrix((v.ravel(),cols.ravel(),ptr),shape=(len(z),side**2))[:,active]*w for v,w in zip(rows,weights)]
    D=field.difference()[:,active]*math.sqrt(fairness)
    A=sparse.vstack(matrices+[D,sparse.eye(len(active))*1e-9],format="csr")
    answer=np.zeros((len(active),3));reports=[]
    for axis in range(3):
        rhs=np.r_[np.concatenate([target[:,slot,axis]*w for slot,w in enumerate(weights)]),np.zeros(D.shape[0]+len(active))]
        fit=lsqr(A,rhs,atol=2e-11,btol=2e-11,iter_lim=1000)
        answer[:,axis]=fit[0];reports.append(dict(axis=axis,stop=int(fit[1]),iterations=int(fit[2]),residual=float(fit[3])))
    coeff=field.coefficients.copy();coeff[active]+=answer
    fitted=CardinalDiskField(n,coeff);error=fitted.evaluate(z)-old.evaluate(z)
    return coeff,dict(changed_control_nodes=len(active),strictly_unchanged_central_radius=central,
                       weighted_fit_reports=reports,six_slot_max_error=np.max(abs(error),axis=(0,2)).tolist())
