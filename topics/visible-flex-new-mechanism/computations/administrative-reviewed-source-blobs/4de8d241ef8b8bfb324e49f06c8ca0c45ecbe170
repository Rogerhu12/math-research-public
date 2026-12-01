"""Material and time matrix-free Newton products for one actual mixed octic trajectory on its own g."""
from math import comb
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr


def bern(degree,t):
    return np.array([comb(degree,i)*t**i*(1-t)**(degree-i) for i in range(3,degree+1)])


class State:
    def __init__(self,c,x):
        self.X=x;self.L=c.L;self.labels=c.labels;self.weights=c.weights
    def six(self,q):return self.X


def compact(row,old_width,new_width):
    y=np.zeros((len(row),1+3*new_width))
    y[:,0]=row[:,0]
    q=row[:,1+3*old_width:].reshape(len(row),old_width,3)
    dst=y[:,1:].reshape(len(row),new_width,3)
    dst[:,:old_width-3]=q[:,:-3]
    dst[:,-3:]=q[:,-3:]
    return y


class Path:
    def __init__(self,geo,base,control,old_count,alpha):
        self.geo=geo;self.width=len(geo.modes)+3;self.alpha=alpha
        self.base=compact(base,old_count+3,self.width);self.control=compact(control,old_count+3,self.width)
        if np.any(self.base[0]) or np.any(self.control[:3]):raise ValueError('the stored reference or two load jets differ')
    def chart(self,rule):
        C,B,R=self.geo.grid(rule)
        C.initial=True;B.initial=False
        # Only side one moves. Drop inactive padded directions after the geometry has formed the exact native rows.
        C.P=np.empty((len(C.labels),6,0))
        B.P=B.P[:,:,self.width:].copy()
        def apply(row):
            return row[0]*B.V+B.P@row[1:].reshape(-1,3)
        B.low=apply(self.base[1]);B.high=[apply(a)+apply(b) for a,b in zip(self.base[2:],self.control[2:],strict=True)]
        return C,B,R
    def at(self,c,t,fields):
        if c.initial:return State(c,c.X)
        x=c.X+t*c.low
        for j,v in enumerate(c.high,2):x=x+(t**j/(1+self.alpha*t*t))*v
        for f in fields:
            coeff=np.tensordot(bern(f['degree'],t),f['coeff'],axes=1)
            x=x+c.P[:,:,:coeff.shape[0]]@coeff
        return State(c,x)
    def piece(self,c,p,fields,spec,t,order,indices):
        if order is not None:raise ValueError('exact derivative is applied through the material-time operator')
        return self.at(c,t,fields)
    def ends(self,fields):
        # Separate binary arrays retain their exact sum in the directed endpoint evaluator.
        den=1+self.alpha
        if den&(den-1):raise ValueError('the terminal saturation must be an exact binary scale')
        full=[]
        for arr in (self.base,self.control):
            for i,row in enumerate(arr):
                v=row.copy()
                if i>=2:
                    v/=den
                    if np.any(v*den!=row):raise ArithmeticError("terminal coefficient is not exactly dyadically scaled")
                x=np.zeros(1+6*self.width);x[0]=v[0];x[1+3*self.width:]=v[1:];full.append(x)
        for f in fields:
            x=np.zeros(1+6*self.width);dst=x[1+3*self.width:].reshape(-1,3)
            dst[:f['coeff'].shape[1]]=f['coeff'][-1];full.append(x)
        return full


def direction(path,chart,fields,degree,loads,cfg):
    # Derivatives of scalar Cartesian basis functions in the g-normalized tangent frame.
    D=chart.L@chart.P[:,1:3,:-3]
    count,_,width=D.shape
    times=np.array([bern(degree,t) for t in loads])
    B=np.array([chart.L@path.at(chart,t,fields).X[:,1:3] for t in loads])
    G=B@B.swapaxes(2,3);err=G-np.eye(2)
    loadweights=np.maximum(.02,np.sqrt(np.mean(times**2,axis=0)))
    spaceweights=np.maximum(cfg['scale_floor'],np.sqrt(np.mean(D**2,axis=(0,1))))
    scale=loadweights[:,None,None]*spaceweights[None,:,None]
    w=np.sqrt(np.maximum(0.,chart.weights)+1/(4*count))
    peak=np.max(abs(err),axis=(2,3));rowweights=w[None,:]*(.6+.8*peak/max(1.e-12,peak.max()))
    rowweights/=max(1.e-12,np.linalg.norm(rowweights))
    weighted=err*rowweights[:,:,None,None]
    dims=(degree-2,width,3);dim=np.prod(dims);m=len(loads)*count*3
    def pack(M):
        return np.stack((M[:,:,0,0],np.sqrt(2.)*M[:,:,0,1],M[:,:,1,1]),axis=2).ravel()
    def forward(v):
        h=v.reshape(dims)/scale
        controls=(times@h.reshape(degree-2,-1)).reshape(len(loads),width,3)
        z=np.stack([(D.reshape(-1,width)@c).reshape(count,2,3) for c in controls])
        half=z@B.swapaxes(2,3)
        return pack((half+half.swapaxes(2,3))*rowweights[:,:,None,None])
    def transpose(v):
        v=v.reshape(len(loads),count,3)*rowweights[:,:,None]
        S=np.empty((len(loads),count,2,2))
        S[:,:,0,0]=v[:,:,0];S[:,:,1,1]=v[:,:,2];S[:,:,0,1]=S[:,:,1,0]=v[:,:,1]/np.sqrt(2.)
        y=2*(S@B)
        cols=np.stack([D.reshape(-1,width).T@u.reshape(-1,3) for u in y])
        out=(times.T@cols.reshape(len(loads),-1)).reshape(dims)
        return (out/scale).ravel()
    op=LinearOperator((m,dim),matvec=forward,rmatvec=transpose,dtype=float)
    before=pack(weighted)
    test_r=np.cos(np.arange(m)*.019);test_x=np.sin(np.arange(dim)*.017)
    jx=forward(test_x);jtr=transpose(test_r)
    discrepancy=abs(jx@test_r-test_x@jtr)
    scale_test=max(1.,np.linalg.norm(jx)*np.linalg.norm(test_r),np.linalg.norm(test_x)*np.linalg.norm(jtr))
    if discrepancy>2.e-10*scale_test:raise ArithmeticError('material-time Jacobian transpose mismatch')
    result=lsmr(op,-before,damp=cfg['damping'],atol=cfg['lsmr_tol'],btol=cfg['lsmr_tol'],maxiter=cfg['iterations'])
    step=result[0]
    rec=dict(rows=int(m),variables=int(dim),iterations=int(result[2]),stop=int(result[1]),
             adjoint_relative_discrepancy=float(discrepancy/scale_test),weighted_residual=float(np.linalg.norm(before)),predicted_residual=float(np.linalg.norm(before+forward(step))),
             operator_norm=float(result[5]),condition_estimate=float(result[6]))
    return step.reshape(dims)/scale,rec


def gram_time_hull(path,c,fields,subdivisions):
    # Common exact scalar denominator d=1+alpha*t^2. Compute numerator of relative G-I and bound
    # its symmetric eigenvalues with de Casteljau cells on the entire native time at these finite labels.
    K=max(4,max([0]+[f['degree']+2 for f in fields]));c0=c.L@c.X[:,1:3];low=c.L@c.low[:,1:3]
    p=[np.zeros_like(c0) for _ in range(K+1)]
    p[0]+=c0;p[1]+=low;p[2]+=path.alpha*c0;p[3]+=path.alpha*low
    for j,v in enumerate(c.high,2):p[j]+=c.L@v[:,1:3]
    for f in fields:
        n=f['degree'];D=c.L@c.P[:,1:3,:f['coeff'].shape[1]]
        for i,coef in enumerate(f['coeff'],3):
            row=D@coef
            for j in range(i,n+1):
                z=comb(n,i)*comb(n-i,j-i)*((-1)**(j-i))*row;p[j]+=z;p[j+2]+=path.alpha*z
    power=[]
    for k in range(2*K+1):
        v=sum(p[i]@p[k-i].swapaxes(1,2) for i in range(max(0,k-K),min(k,K)+1))
        if k in (0,2,4):v-=({0:1,2:2*path.alpha,4:path.alpha**2}[k])*np.eye(2)
        power.append((v+v.swapaxes(1,2))/2)
    bb=np.stack([sum(comb(i,j)/comb(2*K,j)*power[j] for j in range(i+1)) for i in range(2*K+1)])
    cells=[bb]
    for _ in range(subdivisions):
        nxt=[]
        for arr in cells:
            l=[arr[0]];r=[arr[-1]]
            while len(arr)>1:
                arr=(arr[1:]+arr[:-1])/2;l.append(arr[0]);r.append(arr[-1])
            nxt+= [np.array(l),np.array(r[::-1])]
        cells=nxt
    upper=0.
    for i,arr in enumerate(cells):
        upper=max(upper,float(np.max(abs(np.linalg.eigvalsh(arr))))/(1+path.alpha*(i/len(cells))**2)**2)
    return dict(absolute_relative_eigenvalue_upper=upper,cells=len(cells),degree=2*K,
                checked_material_labels=len(c.labels),directed_rounding=False,spatial_continuum=False)
