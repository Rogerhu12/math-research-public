"""Verified nonnegative Green enclosures on the physical positive polar collars."""
import json, math, sys
from decimal import Decimal as D,localcontext
import numpy as np
def pu(x): return np.nextafter(np.maximum(0.,x)*(1+1e-10)+1e-120,np.inf)
def dn(x):return np.maximum(0.,np.nextafter(x*(1-1e-10)-1e-120,-np.inf))
def rates(N,n,u,dt):
    # All rates and partition endpoints below are exact rationals in Decimal.
    with localcontext() as c:
        c.prec=55
        w=D(str(dt));up=D(str(u));a=D(n)+2*up;b=D(n-2)
        def ex(x):return float(x.exp().next_plus())
        def price(k,g):return float((D(n)/k*(1-(-k*w).exp())*(-k*w*D(g)).exp()).next_plus())
        fi=np.zeros((N,N));ba=fi.copy()
        for i in range(N):
            for j in range(N):
                if j<=i:fi[i,j]=price(a,max(0,i-j-1))
                if j>=i:ba[i,j]=price(b,max(0,j-i-1))
        end=np.asarray([price(a,N-j-1) for j in range(N)])
        f0=np.asarray([ex(-a*w*D(i)) for i in range(N)])
        back=np.asarray([ex(-b*w*D(N-1-i)) for i in range(N)])
        end0=ex(-a*w*D(N))
        return tuple(pu(x) for x in [fi,ba,end,f0,back,end0])
def collar(data,side,m):
    bins=data['sideBins'][side];N=len(bins);d=data['sides'][side];dt=data['delta'];u=.75 if side else .9
    nn=np.arange(m+1)*3;n=nn[1:];om=np.sqrt(1+nn*nn)
    K=[rates(N,int(j),u,dt) for j in n]
    block=np.asarray([b['blocks'] for b in bins])[:,:,:m+1,:m+1]
    wi=np.asarray([b['wi'] for b in bins]);w2=np.asarray([b['w2'] for b in bins]);V=block[:,4]
    # The projected source is represented with its constant and external
    # amplitude pulled out, as in the R528 jumped tests.
    hn=pu(([3.264217e-8,3.908859e-8][m==7])+([7.525166e-6,8.678192e-6][m==7])*([.000781874,.000615376][m==7]))
    eta=[1.941667e-9,2.115303e-9][m==7];h0=pu(hn*1.000001);kap=hn
    capmove=1.63e-8;cap=(.000083153 if side else .000948545)+capmove
    wm=10600. if side else 2982.
    raw=4.8289e-14 if side else 8.46263e-13
    capmean=4.124e-6 if side else 3.6073e-5;capleak=1.0362e-9 if side else 4.7624e-8
    capdata=pu(2e-14+(.000020*eta if side else 0.))
    br0=pu(wm/d*((capmean+capmove)*h0+raw+capdata))
    br=pu(wm*n/d*((capleak+1.415*capmove)*h0+raw+np.sqrt(2*om[1:])*capdata))
    trace=pu(np.sqrt(om[1:]/2)/n**2)
    caplin=pu(cap*n*np.sqrt(2*om[1:])/d);caplin0=pu(cap/d)
    edge=pu(wi[-1]*hn*n*n*np.sqrt(2.00001/om[1:]))
    # q excludes the first-order principal fluxes. Its mean-input potential
    # uses the true scalar H1 norm. Each retained nonmean potential stays in
    # the matrix feedback with the time-local w^2.
    known0=pu((3.771e-9+7.06e-14*wi)/d)
    kw=np.asarray([b['kw'] for b in bins]);kwd=np.asarray([b['kwder'] for b in bins])
    et=np.asarray([b['eta'] for b in bins])[:,:m+1]
    known=np.empty((N,m+1));known[:,0]=known0+kw/d*kap+et[:,0]*eta+V[:,0,0]*h0
    known[:,1:]=1.415*known0[:,None]+(2*kwd[:,None]/(d*n[None,:]))*kap+et[:,1:]*eta+V[:,1:,0]*h0
    den=2*u
    # Contributions from a source bin to the mean forward integral contain
    # no factor n. The full partial last interval is a safe upper bound.
    meanK=np.zeros((N,N))
    for i in range(N):
        for j in range(i+1):
            g=max(0,i-j-1);meanK[i,j]=pu(math.exp(-den*dt*g)*(-math.expm1(-den*dt))/den)
    baf=pu(np.exp(-2*u*dt*np.arange(N)))
    def bounds(X):
        Z=X[:,1:];Mu=X[:,0];non=Z/n[None,:]
        e=pu(n[None,:]*(np.einsum('tij,tj->ti',block[:,0,1:,1:]+block[:,1,1:,1:],non)+block[:,0,1:,0]*Mu[:,None]))
        g=pu(n[None,:]*(np.einsum('tij,tj->ti',block[:,2,1:,1:]+block[:,3,1:,1:],non)+block[:,2,1:,0]*Mu[:,None]))
        q=pu(known+w2[:,None]*np.einsum('tij,tj->ti',V[:,:,1:],Z/n[None,:]**2))
        qeg=pu(q[:,1:]+e+g);zp=np.zeros_like(Z);capnorm=pu(trace@Z[0])
        b=pu(br+caplin*capnorm)
        for j,(fi,ba,end,f0,back,end0) in enumerate(K):
            minus=pu((b[j]*f0+fi@qeg[:,j])*.5)
            minusend=pu((end0*b[j]+end@qeg[:,j])*.5)
            plus=pu(back*(edge[j]+minusend)+.5*(ba@qeg[:,j]))
            zp[:,j]=pu(minus+plus)
        em=pu(block[:,0,0,0]*Mu+np.einsum('tj,tj->t',block[:,0,0,1:]+block[:,1,0,1:],non))
        mean=pu(baf*(br0+caplin0*capnorm)+meanK@q[:,0]+em)
        return np.column_stack((mean,pu(zp+e))),zp
    X=np.zeros((N,m+1))
    for it in range(900):
        new,_=bounds(X)
        if np.any(new>1e5):return {'side':side,'m':m,'status':'comparison did not close'}
        if it>10 and np.max(new-X)<1e-18:break
        X=new
    witness=pu(X*1.00001+1.e-18);check,rawx=bounds(witness)
    if np.any(check>=witness):return {'side':side,'m':m,'status':'supersolution failed','remaining':float(np.max(check-witness))}
    # All strict cut lives inside the stated R484 chart. Exact nonlinear
    # scalar mean output enters separately and the original Dirichlet chart
    # is priced via only the nonconstant trace.
    # Project the Codazzi-reduced strong radial Hessian at every meridian.
    # T-uD has multiplier ufX+pV/w^2 and mixed part -2Mf d_theta.
    # The u in this formula is the original physical log slope.
    # Complete angular projection constants use normalized real cosine rows.
    rr=np.zeros((N,m+1))
    Z=witness[:,1:];ys=np.column_stack((witness[:,0],Z/n[None,:]));Zq=rawx
    q=pu(known+w2[:,None]*np.einsum('tij,tj->ti',V[:,:,1:],Z/n[None,:]**2))
    q=pu(q+np.einsum('tij,tj->ti',block[:,5],ys)+2*np.einsum('tij,tj->ti',block[:,1,:,1:],Z)+np.einsum('tij,tj->ti',block[:,6,:,1:],Zq)+np.einsum('tij,tj->ti',block[:,7,:,1:],Zq/n[None,:]))
    q=pu(q+(2*1.31e-8/d)*nn[None,:]*np.sum(Zq/n[None,:],axis=1)[:,None])
    for i in range(N):
        # (D/d)^{-1} componentwise via the strictly positive supersolution,
        # on the finite material basis with the true entire coefficient rows.
        E=block[i,0];t=q[i]
        if np.max(E.sum(axis=1))>.90:return {'side':side,'m':m,'status':'radial inversion not certified'}
        for rep in range(100):t=pu(q[i]+E@t)
        R=pu(t*1.00001+1e-19)
        if np.any(pu(q[i]+E@R)>=R):raise ArithmeticError('local positive radial comparison failed')
        rr[i]=R
    rv=[]
    for t in [0,.0625,.25,.50,.75,1.,1.5,2.,N*dt]:
        i=max(1,min(N,round(t/dt)))
        rv.append(dict(depth=t,angular=pu(np.sum(np.max(rawx[:i],axis=0))),mixed=pu(np.sum(np.max(witness[:i,1:],axis=0))),mean=pu(np.max(witness[:i,0])),radialHessian=pu(np.max(np.sum(rr[:i],axis=1))),mixedHessian=pu(np.max(np.sum(witness[:i,1:]+rawx[:i]/n[None,:],axis=1))),tangentialHessian=pu(np.max(np.sum(rawx[:i]+witness[:i,1:]/n[None,:],axis=1)+witness[:i,0]))))
    return dict(side=side,m=m,status='verified',supersolutionMargin=float(np.min(witness-check)),outerBoundary=edge.tolist(),rows=rv)
if __name__=='__main__':
    data=json.load(open(sys.argv[1]));results=[collar(data,side,m) for side in [0,1] for m in [3,7]]
    print('PHASE_STEP_POSITIVE_STRONG_COLLARS '+json.dumps(dict(state=data['state'],clock=data['clock'],results=results)),flush=True)
