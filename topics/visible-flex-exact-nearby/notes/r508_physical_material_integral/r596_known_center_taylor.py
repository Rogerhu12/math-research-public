"""Measured quadratic physical load of the known three-coefficient meridian center."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from r596_full_physical_trial_load import design,actual_slopes_guard


def trial_bounds(root,head):
    grid=np.asarray(head['grid']);h=np.diff(grid)
    y,p,q,par=design(root,grid,head['anchor'])
    ep,eq=actual_slopes_guard(grid,y,head['anchor'])
    s=float('2.171e-7')
    weights=np.array([[1,1,1],[-s,0,s],[1,-.5,0],[0,2,0],[0,-.5,1]])
    freq=3*np.arange(47);mass=np.where(freq,.5,1.)
    out=np.zeros((len(h),5));cut=np.zeros((2,4));h=h[:,None,None]
    for j in range(0,len(grid)-1,512):
        k=min(j+512,len(grid)-1);z=slice(j,k);H=h[z]
        v0=y[j:k];v1=y[j+1:k+1]
        d0=p[z,0]*H/5;d1=p[z,1]*H/5
        q0=q[z,0]*H**2/20;q1=q[z,1]*H**2/20
        ed0=ep[z,0]*H/5;ed1=ep[z,1]*H/5
        eq0=eq[z,0]*H**2/20;eq1=eq[z,1]*H**2/20
        b=np.stack([v0,v0+d0,v0+2*d0+q0,v1-2*d1+q1,v1-d1,v1],axis=1)
        base=(np.maximum(abs(v0),abs(v1))+2*(abs(d0)+abs(d1))+abs(q0)+abs(q1))*2e-14+1e-162
        eb=np.stack([base,base+ed0,base+2*ed0+eq0,base+2*ed1+eq1,base+ed1,base],axis=1)
        center=b@weights
        err=(eb@abs(weights)+2e-14*(abs(b)@abs(weights))+1e-155)*(1+2e-12)
        v=abs(center)+err
        dv=(abs(np.diff(center,axis=1))+err[:,1:]+err[:,:-1]+2e-15*(v[:,1:]+v[:,:-1]))*5/H[:,None]
        for col,(arr,order) in enumerate(((v,0),(dv,0),(v,1),(v,2),(dv,1))):
            norm=np.sqrt(np.sum(arr**2*(mass*(freq**(2*order)))[None,None,:,None],axis=2))
            out[z,col]=np.max(norm,axis=(1,2))*(1+1e-10)+1e-137
        for side,pos in ((0,0),(1,-1)):
            if (side==0 and j==0) or (side==1 and k==len(grid)-1):
                modes=v[pos,pos]
                for col,fac in enumerate((np.ones(47),freq,freq**2,1.01**np.arange(47)*freq**2)):
                    cut[side,col]=np.max(np.sum(fac[:,None]*modes,axis=0))*(1+1e-10)+1e-137
    return grid,out,cut,np.max(abs(par.T@weights),axis=1)*(1+1e-12)


# Each triple is a pointwise upper bound, angular L2 first derivative,
# and angular L1 half second derivative. All algebra is positive.
def jet(a,b=0,c=0):return (a,b,c)
def add(*x):return tuple(map(sum,zip(*x)))
def prod(*args):
    a=jet(1)
    for b in args:
        a=(a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0])
    return a
def chain(x,a,b,c):return (a,b*x[1],b*x[2]+c*x[1]**2)
def inv(x,L):return chain(x,1/L,1/L**2,1/L**3)
def scaled(x,v,iw,g,k):return jet(x,iw**k*v+k*x*g,k*g*iw**k*v+k*k*x*g*g/2)


def prices(data,g,gu,iw,w,u,lo):
    d=np.sqrt(lo)*(1-2e-12)
    Cmax=8.62+u*1.514*iw;Dmax=1.16+u*.515*iw
    z,px,ax,axx,pxx=data.T
    R=jet(10.1,2*z);p=scaled(1.514,px,iw,g,1);a=scaled(.515,ax,iw,g,1)
    C=scaled(Cmax,axx,iw,g,2);D=scaled(Dmax,pxx,iw,g,2)
    W=jet(w,w*g,w*g*g/2);U=jet(u,gu)
    S=add(R,prod(a,a));Wt=add(S,prod(p,p))
    b=chain(Wt,1/d,1/(2*d*lo),3/(8*d*lo**2))
    rw=chain(Wt,3.2,.5/d,.125/d**3);iS=inv(S,lo);iR=inv(R,lo)
    P=prod(b,add(prod(W,p,add(jet(1),C),iS),U))
    A=add(prod(b,iS,p,add(prod(W,D),prod(U,a))),prod(W,a,rw,iS,iR))
    V=add(prod(W,W,rw,iR,iR),prod(W,iR,add(prod(p,P),prod(a,A))))
    return np.column_stack((V[2],P[2],A[2]))*(1+2e-10)+1e-130


def endprice(data,g,side):
    w,iw,scale,den=[(.018316,54.61,.000712,.000698),(.009734,102.75,.000128,.0001255)][side]
    z,a0,c0,weighted=data
    e=max(weighted/den,z/2.09**2,g)*(1+1e-12)
    assert e<.0002
    R=jet(5,2*z);p=scaled(.10,6.1*scale*e,iw,g,1)
    a=scaled(.002,a0,iw,g,1);C=scaled(16,c0,iw,g,2);w=jet(w,w*g,w*g*g/2)
    S=add(R,prod(a,a));Wt=add(S,prod(p,p))
    b=chain(Wt,.5,1/(4*4.01),3/(16*4.01**2));U=jet(1.001)
    P=prod(b,add(prod(w,p,add(jet(1),C),inv(S,4.01)),U))
    return (P[2]+46*scale*e**2)*(1+1e-10)+1e-140,e


def run(root):
    head=json.loads(next(root.rglob('directional-head.json')).read_text())
    assert head['state']=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'
    grid,jets,cuts,par=trial_bounds(root,head)
    p=next(root.rglob('test-suprema.npz'))
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='f67d2a3e6cb801c711f255aabfc5f17cb76dcb28b9d027e54ab23ca872c33f34'
    with np.load(p) as T:nodes,phi,end=T['nodes'],T['upper'],T['cuts']
    shell=[6.2157,6.23099]
    material_groups=json.loads((Path(__file__).resolve().parents[1]/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())['groups']
    edges=np.unique(np.r_[nodes,grid,4.29,7.11,shell,material_groups])
    a,b=edges[:-1],edges[1:];h=(b-a)*(1+3e-14)
    k=np.searchsorted(grid,a,'right')-1;u=np.searchsorted(nodes,a,'right')-1
    assert np.all(grid[k+1]>=b) and np.all(nodes[u+1]>=b)
    x=1.84630601e-7;d=(7/2048)**2;dp=7/2048
    on=((b>shell[0])&(a<shell[1]));inn=(b>4.29)&(a<7.11)
    # L2(A3), L2(A3'), L2(A3'') follow from its four literal cosines.
    volume=jets[k]+x*on[:,None]*np.array([d*2.10,dp*2.10,d*.470,d*1.490,dp*.470])
    eta=par[0]/16
    gamma=1.235*eta+x*d*on
    rate=24.2*eta+x*dp*on
    # Whole polar wings satisfy w<=.209 and |u'|=|K|w^2.
    # The certified physical H1 positive-wing envelopes give w>=c exp(.97 distance).
    table=json.loads((Path(__file__).resolve().parents[1]/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    group=np.asarray(table['groups']);tb=np.array(table['upper']);tb[56]=np.maximum(tb[56],[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181])
    ind=np.clip(np.searchsorted(group,a,side='right')-1,0,95)
    mid=(a>=group[0])&(b<=group[-1]);south=b<=group[0]
    dist=np.maximum(0,np.where(south,a-nodes[0],nodes[-1]-b))
    # Crossing a group boundary is prevented by the time partition.
    assert np.all(b[mid]<=group[ind[mid]+1])
    iw=np.where(mid,tb[ind,8]+1e-6,1.000001*np.exp(-.96*dist)/np.where(south,.01831562,.00973326))
    wm=np.where(mid,tb[ind,7]+1e-6,.209)
    uu=np.where(mid,tb[ind,9]+1e-5,2.4)
    lo=np.where(inn,.628,.567)
    Q=prices(volume,gamma,rate,iw,wm,uu,lo)
    # At most sqrt(93) separates angular infinity from L2 for each
    # input or its angular derivatives. In a quadratic product it is
    # needed only once to bound L2 by L-infinity times L2.
    sqrows=93*(h[:,None]*Q**2)*(1+2e-9)+1e-150
    slot=np.zeros((4119,3))
    np.add.at(slot,u,sqrows)
    resultfile=root/'known-taylor-local.npz'
    np.savez(resultfile,nodes=nodes,order=np.array(['value','radial','angular']),squared=slot*(1+2e-9)+1e-143)
    cp=[endprice(cuts[i],0 if i==0 else 1.235*eta,i) for i in range(2)]
    prices_out=[]
    for proj in range(2):
        bulk=np.sum((h[:,None]*Q)[:,:,None]*phi[u,proj,:,:],axis=(0,1))*(1+1e-9)+1e-124
        boundary=np.sum(end[:,proj,:]*np.asarray([r[0] for r in cp])[:,None],axis=0)*(1+1e-10)+1e-138
        prices_out.append(dict(body=bulk.tolist(),cuts=boundary.tolist(),sum=((bulk+boundary)*(1+1e-12)).tolist()))
    print('KNOWN_PHYSICAL_TAYLOR',json.dumps(dict(result=prices_out,capShape=[r[1] for r in cp],
            scaledParameter=float(par[0]),maximumAngularJets=jets.max(axis=0).tolist(),volumeDual=float(np.sqrt(slot.sum())*(1+1e-8)),cutRemainders=[c[0] for c in cp],localSHA=hashlib.sha256(resultfile.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':run(Path(sys.argv[1]))
