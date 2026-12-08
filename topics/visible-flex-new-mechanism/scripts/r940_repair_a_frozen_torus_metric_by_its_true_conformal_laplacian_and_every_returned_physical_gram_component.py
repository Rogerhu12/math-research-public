"""Fit a curvature-compatible common metric to the returned torus tensors.

The material torus has unit periods and all derivatives are with respect to
those material variables. Nothing in this program edits the world controls.
"""
from pathlib import Path
import json
import time
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse.linalg import splu
import r940_test_the_intrinsic_curvature_of_the_actual_frozen_spatial_metric_against_both_fixed_and_free_diameter_torus_thickness as frozen


def fourier(c, n, m, shift=(0., 0.)):
    a,b=frozen.freqs(c.shape[0]), frozen.freqs(c.shape[1])
    phase=np.exp(2j*np.pi*(a[:,None]*shift[0]/n+b[None,:]*shift[1]/m))
    mult=(1.,2j*np.pi*a[:,None],2j*np.pi*b[None,:],
          -(2*np.pi*a[:,None])**2,-(2*np.pi)**2*a[:,None]*b[None,:],-(2*np.pi*b[None,:])**2)
    out=[]
    # add.at handles aliasing when the output shape is smaller than the defining odd field.
    ij=np.broadcast_arrays((a%n)[:,None],(b%m)[None,:])
    for v in mult:
        buf=np.zeros((n,m,3),complex)
        np.add.at(buf,tuple(ij),c*(v*phase)[:,:,None])
        out.append(np.moveaxis(np.fft.ifft2(buf,axes=(0,1),norm='forward').real,-1,0))
    return out


def geometry(c,n,m,shift=(0.,0.)):
    d=fourier(c,n,m,shift);K=frozen.krange(d,np.exp)
    x,b,z=d[0];xu,bu,zu=d[1];xv,bv,zv=d[2];a=np.exp(x);v=np.exp(z);area=a*v
    ca=v/a+b*b/area;cb=-b/v;cc=a/v
    gu=(v/a*(zu-xu)+2*b*bu/area-b*b*(xu+zu)/area-bv/v+b*zv/v)/area
    gv=(-bu/v+b*zu/v+(a/v)*(xv-zv))/area
    return dict(K=K,area=area,g11=ca/area,g12=cb/area,g22=cc/area,drift1=gu,drift2=gv,
                L=np.stack([a,np.zeros_like(a),b,v],axis=-1).reshape(n,m,2,2))


def cardinal(k,vals):
    center=BSpline.basis_element(np.arange(7.),extrapolate=False)
    base=np.floor(vals*k).astype(int);j=base[:,None]+np.arange(-2,4)
    arg=vals[:,None]*k-j+3
    j=j%k
    rows=np.broadcast_to(np.arange(len(vals))[:,None],j.shape)
    out=[]
    for d in range(3):
        weights=np.nan_to_num(center(arg,nu=d),nan=0.)*k**d
        out.append(sparse.coo_matrix((weights.ravel(),(rows.ravel(),j.ravel())),shape=(len(vals),k)).tocsr())
    return out


def axes(knots,n,m,shift=(0.,0.)):
    return cardinal(knots[0],(np.arange(n)+shift[0])/n),cardinal(knots[1],(np.arange(m)+shift[1])/m)


def lap_rows(g,knots):
    n,m=knots;A,B=axes(knots,n,m)
    D=lambda f:sparse.diags(f.ravel(),format='csr')
    cross=2*D(g['g12'])@sparse.kron(A[1],B[1],format='csr')
    phys=cross+D(g['g11'])@sparse.kron(A[2],B[0],format='csr')+D(g['g22'])@sparse.kron(A[0],B[2],format='csr')
    phys+=D(g['drift1'])@sparse.kron(A[1],B[0],format='csr')+D(g['drift2'])@sparse.kron(A[0],B[1],format='csr')
    # The scalar unknown has an additive gauge. The second unknown is the
    # constant needed to put each source in the discrete range of Delta.
    count=n*m
    gauge=sparse.csr_matrix(([1.],([0],[0])),shape=(1,count))
    block=sparse.bmat([[phys,np.ones((count,1))],[gauge,None]],format='csc')
    return splu(block)


def sample(knots,controls,n,m,shift=(0.,0.)):
    A,B=axes(knots,n,m,shift)
    def jet(i,j):
        return np.stack([(B[j]@(A[i]@c).T).T for c in controls],axis=-1)
    return tuple(jet(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))


def data(g,knots,controls,shift=(0.,0.)):
    n,m=g['K'].shape
    u,ux,uy,uxx,uxy,uyy=sample(knots,controls,n,m,shift)
    lap=(g['drift1'][:,:,None]*ux+g['drift2'][:,:,None]*uy+g['g11'][:,:,None]*uxx+
         2*g['g12'][:,:,None]*uxy+g['g22'][:,:,None]*uyy)
    return u.reshape(n*m,-1),lap.reshape(n*m,-1)


def loads(g):
    K=g['K'];n,m=K.shape;X,Y=np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij')
    # Retain low material modes and independent local corrections where the original
    # target exceeds the physical bound. Both signs of Gaussian curvature are free.
    out=[K.copy()]
    for k in (.35,.75,1.05):
        out+=[np.maximum(K-k,0.),np.minimum(K+k,0.)]
    cuts=[np.maximum(K-.70,0.),np.minimum(K+.70,0.)]
    for i,j in ((1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)):
        for w in (np.cos(2*np.pi*(i*X+j*Y)),np.sin(2*np.pi*(i*X+j*Y))):
            out.extend([w*cuts[0],w*cuts[1]])
    return np.column_stack([v.ravel() for v in out])


def world_spectrum(W,g):
    T=W[:,:,:,1:3,:]
    T=np.linalg.solve(g['L'][None],T)
    vals=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
    if np.any(vals<=0):raise ArithmeticError('returned world loses rank')
    return np.log(vals)


def fit(c,world,knots):
    ng,mg=knots;gg=geometry(c,ng,mg);rhs=loads(gg);M=lap_rows(gg,knots)
    sol=M.solve(np.vstack([rhs,np.zeros((1,rhs.shape[1]))]))
    shapes=sol[:-1].T.reshape(-1,ng,mg);gauges=sol[-1]
    U=sample(knots,shapes,ng,mg)[0]
    shifts=(U*gg['area'][:,:,None]).mean(axis=(0,1))/gg['area'].mean()
    shapes=shapes-shifts[:,None,None]
    # Smooth spatially constant gauge is optimized with the other scalar directions.
    shapes=np.concatenate([shapes,np.ones((1,ng,mg))],axis=0)
    nvar=len(shapes);logval=world_spectrum(world,geometry(c,96,32));phys_u,_=data(geometry(c,96,32),knots,shapes)
    low=logval.min(axis=(0,3)).ravel();high=logval.max(axis=(0,3)).ravel()
    Bs=[];vs=[];domains=[];S=1/.948**2
    for n,m,shift in [(ng,mg,(0.,0.)),(ng+7,mg+5,(.332,.489)),(ng+27,mg+13,(.733,.191))]:
        G=geometry(c,n,m,shift);u,l=data(G,knots,shapes,shift)
        domains.append((G,u,l));K=G['K'].ravel();ar=G['area'].ravel()/(n*m)
        for sign in (1.,-1.):
            # sign (K-Delta u) <= S (1+2u) <= S exp(2u).
            Bs.append(-sign*l-2*S*u)
            vs.append(S-sign*K)
        # On a chosen set E, integral_E (K-Delta u) dA gives a lower bound
        # for total positive curvature of the changed g. Keep its necessary budget.
        pos=(K>0)*ar
        Bs.append((pos@l)[None]);vs.append(np.array([pos@K-4*np.pi-.1]))
    def addlp(block,rhs):
        return np.column_stack([block,np.zeros(len(rhs))]),rhs
    parts=[addlp(b,v) for b,v in zip(Bs,vs)]
    parts.extend([(np.column_stack([-2*phys_u,-np.ones(len(high))]),-high),
                  (np.column_stack([2*phys_u,-np.ones(len(low))]),low)])
    A=np.vstack([a for a,b in parts]);b=np.concatenate([b for a,b in parts])
    # Exchange rare violated material rows; check every generated row before acceptance.
    keep=np.zeros(len(b),bool)
    nr=sum(len(v) for v in vs)
    keep[nr:]=True
    offsets=0
    for v in vs:
        keep[offsets+np.arange(0,len(v),max(1,len(v)//380))]=True
        keep[offsets+int(np.argmin(v))]=True
        offsets+=len(v)
    history=[];x=None
    for it in range(22):
        res=linprog(np.r_[np.zeros(nvar),1.],A_ub=A[keep],b_ub=b[keep],bounds=[(-3.,3.)]*(nvar-1)+[(-.35,.35),(0.,1.)],method='highs')
        if not res.success:
            history.append(dict(exchange=it,feasible=False,status=res.status,message=res.message))
            break
        x=res.x;viol=A@x-b;sites=np.flatnonzero(viol>1e-9)
        history.append(dict(exchange=it,objective=float(x[-1]),active=int(keep.sum()),remaining=len(sites),worst=float(viol.max())))
        if not len(sites):break
        order=sites[np.argsort(viol[sites])[-240:]];keep[order]=True
    results=[]
    def inspect(coeff,label):
        uu=phys_u@coeff;vals=logval-2*uu.reshape(1,96,32,1)
        obs=[]
        for nn,mm,shift in ((ng+89,mg+53,(.463,.812)),(2*ng+17,2*mg+13,(.19,.68))):
            G=geometry(c,nn,mm,shift)
            # Avoid the large dense evaluation of every basis at held-out sites.
            single=(np.einsum('k,kij->ij',coeff,shapes))[None]
            u,du=data(G,knots,single,shift);u=u.ravel();du=du.ravel();k=G['K'].ravel()-du
            area=G['area'].ravel();Knew=k*np.exp(-2*u)
            obs.append(dict(shape=[nn,mm],curvature=[float(Knew.min()),float(Knew.max())],positive=float(np.mean(area*np.maximum(k,0))),
                negative=float(np.mean(area*np.maximum(-k,0))),area=float(np.mean(area*np.exp(2*u)))))
        row=dict(input=label,log=float(abs(vals).max()),relative=float(abs(np.expm1(vals)).max()),
                 rms=float(np.sqrt(np.mean(vals**2))),u=[float(uu.min()),float(uu.max())],held=obs)
        results.append(row)
    inspect(np.zeros(nvar),'parent')
    if x is not None:inspect(x[:-1],'minimax')
    if x is None or max(max(abs(k) for k in a['curvature']) for a in results[-1]['held'])>S:
        # Keep a direct Poisson candidate as an independent diagnostic on this input.
        z=np.zeros(nvar);z[0]=.9;inspect(z,'ninety_percent_flattening')
    chosen=x[:-1] if x is not None else np.r_[.9,np.zeros(nvar-1)]
    ctrl=np.einsum('k,kij->ij',chosen,shapes)
    return ctrl,dict(knots=list(knots),poisson_constant=float(abs(gauges).max()),history=history,measured=results)


def main():
    path=next(Path('saved-frozen').rglob('complete-torus-directional-contraction-with-both-initial-and-terminal-shapes-free.npz'))
    q=np.load(path);W=q['six'];c=q['common_log_cholesky'];tic=time.monotonic()
    if W.shape!=(48,96,32,6,3):raise ValueError(W.shape)
    history=[]
    for kn in ((116,62),(183,93)):
        control,p=fit(c,W,kn);history.append(p)
        np.savez_compressed('conformal-scalar-and-complete-frozen-base-on-the-actual-six-exchange-torus.npz',controls=control,base=c,knots=kn)
        Path('complete-intrinsic-curvature-and-physical-grading.json').write_text(json.dumps(history))
        print('COMPLETED LAYER '+json.dumps(p,separators=(',',':')),flush=True)
        ss=p['measured'];w=next((v for v in ss if v['input']=='minimax'),None)
        if w is not None and all(max(map(abs,v['curvature']))<1/.948**2 and v['positive']>4*np.pi for v in w['held']):break
    print('RESULT '+json.dumps(dict(history=history,seconds=time.monotonic()-tic),separators=(',',':')),flush=True)
if __name__=='__main__':main()
