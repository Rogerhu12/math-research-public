"""Fit a shared scalar density in one actual marked flat conformal class.
Use entire quintic patch curvature inequalities, a signed curvature integral,
and an independent directed certificate of the final normalized target."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,block_diag,kron,eye
from scipy.optimize import linprog
from scipy.ndimage import map_coordinates
from flint import arb,ctx
from registered_period_return import extraction
from canonical_joint_normal import report


def exact(x):return F(float(x))
def ar(x):
    v=x if isinstance(x,F) else exact(x)
    return arb(v.numerator)/v.denominator
def elevate(a,b):
    return np.array([[F(comb(a,j)*comb(b-a,i-j),comb(b,i)) if 0<=j<=a and 0<=i-j<=b-a else F(0)
        for j in range(a+1)] for i in range(b+1)],object)
def operators(shape,B):
    n,m=shape
    det=B[0,0]*B[1,1]-B[0,1]**2
    I=np.array([[B[1,1],-B[0,1]],[-B[0,1],B[0,0]]],object)/det
    E=np.array([[F(int(v),120) for v in row] for row in extraction()],object)
    Id=np.array([[F(int(i==j)) for j in range(6)] for i in range(6)],object)
    D1=5*elevate(4,5)@np.diff(Id,axis=0);D2=20*elevate(3,5)@np.diff(Id,n=2,axis=0)
    P=np.kron(E,E)
    T=(I[0,0]*n*n*np.kron(D2,Id)+2*I[0,1]*n*m*np.kron(D1,D1)+I[1,1]*m*m*np.kron(Id,D2))@P
    # Check the complete elevated Laplace operator at one rational point on
    # all 36 independent control columns before using its coefficient hull.
    x,y=F(2,5),F(3,7)
    bern=lambda q:np.array([comb(5,i)*q**i*(1-q)**(5-i) for i in range(6)],object)
    def basis(q,order):
        factor=(1,5,20)[order]
        return np.array([sum(F((-1)**k*comb(6,k)*factor,120)*max(F(0),q+5-j-k)**(5-order) for k in range(7)) for j in range(6)],object)
    weight=np.outer(bern(x),bern(y)).ravel()
    want=(I[0,0]*n*n*np.outer(basis(x,2),basis(y,0))+2*I[0,1]*n*m*np.outer(basis(x,1),basis(y,1))+I[1,1]*m*m*np.outer(basis(x,0),basis(y,2))).ravel()
    if not np.array_equal(weight@T,want) or not np.array_equal(weight@P,np.outer(basis(x,0),basis(y,0)).ravel()):
        raise ArithmeticError('exact value or Laplacian extraction')
    A=[sum(F((-1)**j*comb(5,i)*comb(5-i,j),2**(i+j+1)*(i+j+1)) for j in range(6-i)) for i in range(6)]
    half=[np.array(A,object),np.array([F(1,6)-a for a in A],object)]
    integrate=np.array([np.outer(l,r).ravel() for l in half for r in half],object)
    idx=np.array([[((i+a-2)%n)*m+(j+b-2)%m for a in range(6) for b in range(6)] for i in range(n) for j in range(m)])
    return P,T,integrate,idx,det
def sparse(M,idx,scale=1.):
    cells=len(idx);b,d=M.shape
    i=np.broadcast_to(np.arange(cells*b).reshape(-1,b,1),(cells,b,d))
    j=np.broadcast_to(idx[:,None,:],(cells,b,d))
    v=np.broadcast_to(np.asarray(M,float)[None,:,:],(cells,b,d)).copy()*scale
    return csr_matrix((v.ravel(),(i.ravel(),j.ravel())),shape=(cells*b,cells))
def values(x,shape):
    n,m=shape
    def weights(q,n):
        y=q*n;i=np.floor(y).astype(int);z=y-i;i2=(i[:,None]+np.arange(-2,4))%n
        w=np.zeros((len(z),6))
        for j in range(6):
            a=z+5-j
            w[:,j]=sum((-1)**k*comb(6,k)*np.maximum(0,a-k)**5 for k in range(7))/120
        return i2,w
    i,a=weights(x[:,0]%1,n);j,b=weights(x[:,1]%1,m)
    col=(i[:,:,None]*m+j[:,None,:]).reshape(-1,36)
    return csr_matrix(((a[:,:,None]*b[:,None,:]).ravel(),(np.repeat(np.arange(len(x)),36),col.ravel())),shape=(len(x),n*m))
def evaluate(c,p,sh):
    return map_coordinates(c.reshape(sh),np.array(p).T*np.array(sh)[:,None],order=5,mode='grid-wrap',prefilter=False)
def grouped_argmax(score,cell,ncells):
    perm=np.lexsort((-score,cell));k=cell[perm];return perm[np.r_[True,k[1:]!=k[:-1]]]
def fit(data,shape,old_center,defect,K):
    n,m=shape;nc=n*m;x=data[:,:2];cell=(np.floor((x%1)*shape).astype(int)@np.array([m,1]))%nc
    lo=np.log(data[:,2]);hi=np.log(data[:,3]);P,T,R,E,det=defect
    p,t=sparse(P,E),sparse(T,E);r=sparse(R@T,E,1/nc)
    a=old_center.copy();seed=old_center.copy();domain=(r@seed)<0
    signrow=-np.asarray(r[domain].sum(axis=0)).ravel()
    exp=np.repeat(2*K*np.exp(a),36);lc=p.multiply(exp[:,None]);right=exp*(1-np.repeat(a,36))
    phys=vstack((t-lc,-t-lc,csr_matrix(-signrow[None,:])),format='csr')
    b0=np.r_[right,right,-(8*np.pi+.055)/np.sqrt(float(det))]
    s0=evaluate(seed,x,shape);idx=np.unique(np.r_[grouped_argmax(hi-s0,cell,nc),grouped_argmax(s0-lo,cell,nc)])
    history=[];best=None
    for it in range(13):
        M=values(x[idx],shape);cap=hstack((phys,np.zeros((phys.shape[0],1))))
        A=vstack((cap,hstack((-M,-np.ones((len(idx),1)))),hstack((M,-np.ones((len(idx),1))))),format='csr')
        sol=linprog(np.r_[np.full(nc,1e-11),1.],A_ub=A,b_ub=np.r_[b0,-hi[idx],lo[idx]],
            bounds=[(-1,6)]*nc+[(0,2.5)],method='highs')
        if not sol.success:return None,history+[dict(infeasible=sol.message)]
        c=sol.x[:nc];ss=evaluate(c,x,shape);dh=hi-ss;dl=ss-lo;worst=max(dh.max(),dl.max())
        history.append([it,len(idx),float(sol.x[-1]),float(worst)])
        cand=np.unique(np.r_[grouped_argmax(dh,cell,nc),grouped_argmax(dl,cell,nc)])
        best=(c,worst)
        keep=cand[np.maximum(dh[cand],dl[cand])>sol.x[-1]+4e-7]
        if not len(keep):break
        idx=np.unique(np.r_[idx,keep])
    return best,history
def halves(P,axis):
    v=np.moveaxis(P,axis,0);a=[];b=[]
    for i in range(6):
        a.append(v[0]);b.append(v[-1]);v=(v[:-1]+v[1:])/2
    return (np.moveaxis(np.stack(a),0,axis),np.moveaxis(np.stack(b[::-1]),0,axis))
def enclosure(c,depth,a0,defect,shape,K,refs):
    ctx.prec=128
    P,T,R,idx,det=defect;ncell=len(idx);area=arb(0);ceiling=arb(0);gain=arb(0);root=ar(det).sqrt()
    cq=np.array([exact(v) for v in c],object)
    for k,index in enumerate(idx):
        G=P@cq[index];D=T@cq[index];a=ar(refs[k]);ee=2*ar(K)*a.exp()
        for val,dev in zip(G,D):
            z=ee*(1+ar(val)-a)-abs(ar(dev))
            if not z>0:return dict(success=False,reason='unresolved tangent-exponential curvature certificate',cell=k)
        gain+=ar(sum(max(F(0),-d) for d in R@D))*root/(2*ncell)
        # Jensen for the lower integral, convexity with positive Bernstein
        # weights for the upper integral. Subdivision improves both bounds.
        GG=np.array([ar(g) for g in G],object).reshape(6,6);leaves=[GG]
        for level in range(depth):
            leaves=[q for z in leaves for h in halves(z,0) for q in halves(h,1)]
        l=arb(0);h=arb(0)
        for z in leaves:
            l+=(sum(z.flat)/36).exp()
            h+=sum(v.exp() for v in z.flat)/36
        area+=l*root/(ncell*len(leaves));ceiling+=h*root/(ncell*len(leaves))
    scale_lo=ar(a0)/ceiling;scale_hi=ar(a0)/area
    Kmax=ar(K)/scale_lo;return dict(success=True,
        lower_scaling=str(scale_lo.lower()),upper_scaling=str(scale_hi.upper()),true_gauss_magnitude_upper=str(Kmax.upper()),
        positive_gauss_integral_lower=str(gain.lower()),necessary_positive_integral_pass=bool(gain>4*arb.pi()),
        chosen_radius_curvature_pass=bool(Kmax<(10/(arb(2634433801231)/10**12))**2),
        original_density_area_bounds=[str(area.lower()),str(ceiling.upper())],binary_normalized_area=float(a0))
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    z=np.load(p/'saved_positive_flat_comparison_spectrum_at_every_new_material_site_for_curvature_constrained_density_design.npz')
    raw=z['data'];data=raw.reshape(-1,4);a0=float(z['parent_area'])
    B=np.array([[exact(q) for q in row] for row in z['base_tensor']],object);B[0,1]=B[1,0]=(B[0,1]+B[1,0])/2
    cases=[];saved={}
    for shape,limit in (((13,17),12.5),((17,21),13.35)):
        n,m=shape;nc=n*m;cell=(np.floor((data[:,:2]%1)*shape).astype(int)@np.array([m,1]))%nc
        h=np.full(nc,-np.inf);l=np.full(nc,np.inf);np.maximum.at(h,cell,data[:,3]);np.minimum.at(l,cell,data[:,2])
        if not np.all(np.isfinite(h+l)):raise ArithmeticError('insufficient registered material coverage')
        reference=np.log(.5*(h+l));defect=operators(shape,B)
        sol,history=fit(data,shape,reference,defect,limit)
        record=dict(shape=shape,curvature_limit=limit,exchange=history)
        if sol is None:cases.append(record);continue
        c=np.rint(sol[0]*2**36)/2**36
        proof=enclosure(c,2,a0,defect,shape,limit+.004,reference)
        record['entire_intrinsic_certificate']=proof;saved[str(n)+'x'+str(m)]=c.reshape(shape)
        if proof['success']:
            grid=(np.indices((157,179)).reshape(2,-1).T+[.341,.630])/[157,179]
            alpha=a0/(float(ar(defect[-1]).sqrt().mid())*np.exp(evaluate(c,grid,shape)).mean())
            scale=alpha*np.exp(evaluate(c,data[:,:2],shape))
            e=np.array([data[:,2]/scale,data[:,3]/scale]);record['measured_registered_spectrum']=[float(e[0].min()),float(e[1].max())]
            record['ordinary_error']=float(np.max(abs(e-1)));record['quadrature_normalization']=float(alpha)
        cases.append(record)
    np.savez_compressed(o/'curvature_and_signed_gauss_compatible_registered_harmonic_targets.npz',base_tensor=z['base_tensor'],normalized_area=a0,**saved)
    result=dict(cases=cases,registered_spectral_sites=len(data),spacetime_slices=len(z['times']),
        interpretation='global curvature and integral-curvature bounds for the explicitly normalized intrinsic targets; physical metric comparisons are finite')
    report(o,'full-positive-harmonic-targets-with-directed-gauss-and-positive-curvature-tests.json',result)
    print('curvature compatible positive harmonic targets',result,flush=True)
if __name__=='__main__':main()
