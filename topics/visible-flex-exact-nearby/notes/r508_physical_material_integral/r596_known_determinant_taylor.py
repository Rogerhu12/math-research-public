"""Strong determinant remainder of the actual low quintics and radial shell."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from r596_known_center_taylor import design, actual_slopes_guard, endprice, jet, scaled, add, prod, chain, inv


def measured_cells(data, head):
    edges=np.asarray(head['grid'])
    nodes, slopes, curvature, parameters=design(data,edges,head['anchor'])
    slope_error, curvature_error=actual_slopes_guard(edges,nodes,head['anchor'])
    span=float('2.171e-7')
    weights=np.array([[1,1,1],[-span,0,span],[1,-.5,0],[0,2,0],[0,-.5,1]])
    n=3*np.arange(47)
    mass=np.where(n,.5,1.)
    # rows are v, p, a, v_tt, p_theta, v_thetatheta; final axis is L2/Linf.
    bound=np.zeros((len(edges)-1,6,2));end=np.zeros((2,5))
    for a in range(0,len(bound),192):
        b=min(a+192,len(bound));sel=slice(a,b)
        h=np.diff(edges)[sel,None,None]
        l=nodes[a:b];r=nodes[a+1:b+1]
        p=slopes[sel]*h[:,None]/5;q=curvature[sel]*h[:,None]**2/20
        ep=slope_error[sel]*h[:,None]/5;eq=curvature_error[sel]*h[:,None]**2/20
        B=np.stack([l,l+p[:,0],l+2*p[:,0]+q[:,0],r-2*p[:,1]+q[:,1],r-p[:,1],r],axis=1)
        rad=(np.maximum(abs(l),abs(r))+2*np.sum(abs(p),axis=1)+np.sum(abs(q),axis=1))*2e-14+1e-162
        eb=np.stack([rad,rad+ep[:,0],rad+2*ep[:,0]+eq[:,0],
                     rad+2*ep[:,1]+eq[:,1],rad+ep[:,1],rad],axis=1)
        m=B@weights
        e=(eb@abs(weights)+2e-14*(abs(B)@abs(weights))+1e-154)*(1+1e-12)
        v=abs(m)+e
        dt=(abs(np.diff(m,axis=1))+e[:,1:]+e[:,:-1]+3e-15*(v[:,1:]+v[:,:-1]))*5/h[:,None]
        second=(abs(np.diff(m,n=2,axis=1))+e[:,:-2]+2*e[:,1:-1]+e[:,2:]
                +6e-15*(v[:,:-2]+2*v[:,1:-1]+v[:,2:]))*20/(h[:,None]**2)
        for i,(array,order) in enumerate(((v,0),(dt,0),(v,1),(second,0),(dt,1),(v,2))):
            high=array*(n**order)[None,None,:,None]
            bound[sel,i,0]=np.max(np.sqrt(np.sum(mass[None,None,:,None]*high**2,axis=2)),axis=(1,2))
            bound[sel,i,1]=np.max(np.sum(high,axis=2),axis=(1,2))
        for side,idx in ((0,0),(1,-1)):
            if (side==0 and a==0) or (side==1 and b==len(bound)):
                for i,fac in enumerate((np.ones(47),n,n**2,1.01**np.arange(47)*n**2)):
                    end[side,i]=np.max(np.sum(v[idx,idx]*fac[:,None],axis=0))
                end[side,4]=np.max(np.sum(dt[idx,idx],axis=0))
    return edges,bound*(1+2e-10)+1e-138,end*(1+2e-10)+1e-138,np.max(abs(parameters.T@weights),axis=1)*(1+2e-12)


# base sup, first directional Linfty, first directional L2, half second directional L2
def plus(*args):
    return tuple(map(sum,zip(*args)))


def times(*args):
    a=(1,0,0,0)
    for b in args:
        a=(a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],
           a[0]*b[3]+a[3]*b[0]+np.minimum(a[1]*b[2],a[2]*b[1]))
    return a


def stretch(g,factor):
    t=abs(factor)*g;e=np.exp(t)*(1+5e-15)
    return e,t*e,t*e,.5*t*t*e


def field(base,v):
    return base+v[1],v[1],v[0],0


def hessian(base,one,h,slope,hp,s,g):
    # exp(-2s gamma)(Bbase + one + s Hess h +/- s gamma' (pbase+s hp)/w).
    aff=base+one+h[1]+s*(slope+hp[1])
    q=(aff,h[1]+s*(slope+2*hp[1]),h[0]+s*(slope+2*hp[0]),s*hp[0])
    x=times(stretch(g,2),q)
    val=base+(np.expm1(2*g)*(base+one)+np.exp(2*g)*(h[1]+s*(slope+hp[1])))*(1+2e-12)+1e-139
    return (val,*x[1:])


def density(raw,xi,eta,on,fitted,active,iw,wm,u):
    # The shell contribution uses the separate real angular L2 and sup rows of A3.
    z,pt,at,tt,ta,aa=[raw[:,k,:].T.copy() for k in range(6)]
    ell=7/2048;pair=lambda l,h: np.array([[l],[h]])
    gain=xi*on
    z+=gain*ell**2*pair(2.10,2.32);pt+=gain*ell*pair(2.10,2.32)
    at+=gain*ell**2*pair(.470,.789);tt+=gain*pair(2.10,2.32)
    ta+=gain*ell*pair(.470,.789);aa+=gain*ell**2*pair(1.490,3.132)
    g=1.235*eta*fitted+gain*ell**2
    s=np.minimum(24.2*iw,14)*eta*active+gain*ell*iw
    k=2499.092*eta*active+gain*iw**2
    hp,ha=pt*iw,at*iw
    rr,ra,hh=(tt+u*pt)*iw**2,(ta+u*at)*iw**2,(aa+u*pt)*iw**2
    X=hessian(8.207,1,rr,1.529,hp,s,g)
    C=hessian(12.252,1,hh,1.529,hp,s,g)
    M=hessian(1.476,0,ra,.707,ha,s,g)
    K=times(stretch(g,2),(5+k,k,k,0))
    p=times(stretch(g,1),field(1.529,hp));a=times(stretch(g,1),field(.707,ha))
    W=plus(field(10.1,2*z),times(p,p),times(a,a))
    lo=.61310-W[1]
    if np.min(lo)<.60:raise ValueError('strong path left real tube')
    # The zero row of W is needed only as an argument of K*W.
    W=(7.277+W[1],*W[1:])
    J=(lo**-1.5,1.5*lo**-2.5*W[1],1.5*lo**-2.5*W[2],
       1.5*lo**-2.5*W[3]+1.875*lo**-3.5*W[1]*W[2])
    F=plus(times(X,C),times(M,M),times(K,W))
    F=(1.885e-9+F[1],*F[1:])
    N=times(stretch(g,2),F,J)
    return wm**2*N[3]*(1+2e-9)+1e-129


def cut_remainder(row,g,side):
    # The Cartan volume integration adds the outer P(p) minus P(P_cap) in the raw primitive.
    w,iw=((.018316,54.61),(.009734,102.75))[side]
    v,a,t,weighted,rad=row
    cap,e=endprice(row[:4],g,side)
    R=jet(5,2*v);p=scaled(.10,rad,iw,g,1)
    A=scaled(.002,a,iw,g,1);C=scaled(16,t,iw,g,2);W=jet(w,w*g,w*g*g/2)
    S=add(R,prod(A,A));Wt=add(S,prod(p,p))
    b=chain(Wt,.5,1/(4*4.01),3/(16*4.01**2))
    P=prod(b,add(prod(W,p,add(jet(1),C),inv(S,4.01)),jet(1.001)))
    return (cap+P[2])*(1+3e-10)+1e-142


def run(root):
    H=json.loads(next(root.rglob('directional-head.json')).read_text())
    assert H['state']=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'
    grid,jets,ends,par=measured_cells(root,H)
    P=next(root.rglob('test-suprema.npz'))
    assert hashlib.sha256(P.read_bytes()).hexdigest()=='f67d2a3e6cb801c711f255aabfc5f17cb76dcb28b9d027e54ab23ca872c33f34'
    with np.load(P) as t:nodes,phi,cuts=t['nodes'],t['upper'],t['cuts']
    tb=json.loads((Path(__file__).resolve().parents[1]/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    group=np.asarray(tb['groups']);table=np.asarray(tb['upper'])
    table[56]=np.maximum(table[56],[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181])
    edges=np.unique(np.r_[nodes,grid,group,4.64,6.76,6.2157,6.23099])
    a,b=edges[:-1],edges[1:];h=(b-a)*(1+3e-14)
    i=np.searchsorted(grid,a,'right')-1;j=np.searchsorted(nodes,a,'right')-1
    k=np.clip(np.searchsorted(group,a,'right')-1,0,95)
    assert np.all(grid[i+1]>=b) and np.all(nodes[j+1]>=b)
    mid=(a>=group[0])&(b<=group[-1]);south=b<=group[0]
    dist=np.maximum(0,np.where(south,a-nodes[0],nodes[-1]-b))
    iw=np.where(mid,table[k,8]+1e-6,1.000001*np.exp(-.96*dist)/np.where(south,.01831562,.00973326))
    wm=np.where(mid,table[k,7]+1e-6,.209)
    u=np.where(mid,table[k,9]+1e-5,2.4)
    eta=par[0]/16;xi=1.84630601e-7
    q=density(jets[i],xi,eta,(b>6.2157)&(a<6.23099),b>4.64,(b>4.64)&(a<6.76),iw,wm,u)
    out=np.zeros(len(nodes)-1);np.add.at(out,j,h*q*q)
    out=out*(1+2e-9)+1e-147
    C=np.array([cut_remainder(ends[k],k*1.235*eta,k) for k in range(2)])
    data=root/'known-strong-value.npz';np.savez(data,nodes=nodes,q2=out,cut=C)
    waves=[((h*q)[:,None]*phi[j,s,0]).sum(axis=0)+np.sum(cuts[:,s]*C[:,None],axis=0) for s in range(2)]
    value=np.sqrt(np.sum(out))*(1+2e-10)
    print('KNOWN_DETERMINANT_TAYLOR',json.dumps(dict(valueL2=float(value),
        tail={str(k):float((value/np.sqrt(1+9*k*k)+1.000008*sum(C)/(1+9*k*k)**.25)*(1+1e-9)) for k in (0,47,129,257,355)},
        cuts=C.tolist(),particularJets=jets.max(axis=0).tolist(),measuredTests=(np.asarray(waves)*(1+3e-9)).tolist(),
        sha=hashlib.sha256(data.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':run(Path(sys.argv[1]))
