"""Four physical pieces, registered materials, finite poses and the signed Herglotz loads."""
from pathlib import Path
import json
import sys
import math
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import differential_evolution, minimize, linprog
from scipy.spatial.transform import Rotation
from scipy.special import ellipeinc
from numba import njit

R=.371
T=.70
SC=.77
E=.0999
D0=3.71
DM=np.diag([-1.,1.,1.])
def packed(x,n):
    return np.ascontiguousarray(np.column_stack([x.reshape(-1,3),n.reshape(-1,3)]))
def local(lam,n):
    x=np.linspace(-np.pi/4,np.pi/4,n)
    xx,yy=np.meshgrid(x,x,indexing="ij")
    p=E*np.sin(2*xx);q=-E*np.sin(2*yy)
    A=np.sqrt(1-(lam*p)**2);B=np.sqrt(1-(q/lam)**2);d=np.sqrt(1-(p*q)**2)
    X=SC*np.stack([ellipeinc(2*xx,(lam*E)**2)/2,ellipeinc(2*yy,(E/lam)**2)/2,
             (E/2)*(lam*(1-np.cos(2*xx))-(1-np.cos(2*yy))/lam)],axis=-1)
    N=np.stack([-lam*p*B,-A*q/lam,A*B],axis=-1)/d[:,:,None]
    return packed(X,N)
def loads(o,lo,rr):
    # Direct fixed-label quadrature for both original positive disks.
    ans=[]
    for f,(x,n),shift in [(lo[0],rr[0],T),(lo[1],rr[1],0.)]:
        h=np.sum((x-o)*n,axis=-1)
        v=h.mean(axis=1)*np.asarray(f['c'])**2*np.asarray(f['P'])
        ans.append(float(-16*np.pi*np.sin(shift)**2*np.trapezoid(v,np.asarray(f['s']))))
    return np.array(ans)
def hard(inp):
    a=np.load(next(Path(inp).rglob("actual-positive-side-receiver-disk.npz")))
    b=np.load(next(Path(inp).rglob("new-positive-receiver-whole-disk.npz")))
    w,x,y,z=np.array([5363966,-8437649,-113545,-145128],float)
    den=w*w+x*x+y*y+z*z
    Q=np.array([[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
        [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
        [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]])/den
    X=a['six'][:,:,0];N=-a['normal']
    Y=b['six'][:,:,0]@Q.T+np.array([.007601,2.170633,-1.171403]);M=b['outward']@Q.T
    return (a,b),((X,N),(Y,M))
def center(f):
    z=np.vstack(f);N=z[:,3:];X=z[:,:3]
    A=np.column_stack([N,np.ones(len(N))]);b=np.sum(X*N,axis=1)
    res=linprog([0,0,0,-1],A_ub=A,b_ub=b,bounds=[(-5,5)]*3+[(None,None)],method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return res.x[:3],float(res.x[3])
def transform(v):
    return Rotation.from_rotvec(v[:3]).as_matrix(), v[3:]
def pieces(base,v,sgn):
    Q,c=transform(v[:6]);K,t=(DM@Q@DM,DM@c) if len(v)==6 else transform(v[6:])
    def term(Q,c):
        out=base.copy()
        out[:,:3]=out[:,:3]@Q.T+c;out[:,3:]=sgn*(out[:,3:]@Q.T)
        return out
    return term(Q,c),term(K,t)
@njit
def price(x,y,do_diam):
    # Result in squared distances. Signed margins get their square root only once.
    bare=1e3;one=1e3;opp=1e3;diam=0.
    for i in range(len(x)):
        for j in range(len(y)):
            q=0.;a=0.;b=0.;c=0.
            for k in range(3):
                d=x[i,k]-y[j,k]
                q+=d*d;a+=d*x[i,k+3];b+=d*y[j,k+3];c+=x[i,k+3]*y[j,k+3]
            bare=min(bare,q)
            one=min(one,q+R*R-2*R*max(abs(a),abs(b)))
            opp=min(opp,q+2*R*R*(1+c)-2*R*abs(a+b))
            if do_diam:diam=max(diam,q+2*R*R*(1-c)-2*R*(a-b))
    return np.array([math.sqrt(max(0.,bare))-2*R,math.sqrt(max(0.,one))-R,
          math.sqrt(max(0.,opp))-2*R,D0-2*R-math.sqrt(max(0.,diam)) if do_diam else 100.])
def price_all(v,sgn,H,B,origin):
    best=np.full(5,100.)
    for it,base in enumerate(B):
        a,b=pieces(base,v,sgn);parts=[*H,a,b]
        for i,j in [(0,2),(1,2),(0,3),(1,3),(2,3)]:
            best[:4]=np.minimum(best[:4],price(parts[i],parts[j],it==0))
        for piece in [a,b]:
            best[4]=min(best[4],float(np.min(np.sum((piece[:,:3]-origin)*piece[:,3:],axis=1))))
            if it==0:best[3]=min(best[3],price(piece,piece,True)[3])
    return best
def saddle_weight(v,sgn,origin):
    # Endpoint integrals in the exact sine angle, not vertex area or unsigned counts.
    n=257
    z=np.linspace(-np.pi/4,np.pi/4,n)
    x,y=np.meshgrid(z,z,indexing='ij')
    p=E*np.sin(2*x);q=-E*np.sin(2*y)
    d=np.sqrt(1-(p*q)**2)
    def vlam(a):return a*np.sqrt(1-(q/a)**2)/np.sqrt(1-(a*p)**2)
    t=vlam(10)/vlam(.1)
    G=(2*E)**2*np.cos(2*x)*np.cos(2*y)*(t+1/t-2)/d**3
    def integ(a):return float(np.trapezoid(np.trapezoid(a,z,axis=1),z))
    pa=pieces(local(.1,n),v,sgn);pb=pieces(local(10,n),v,sgn)
    ans=[]
    for a,b in zip(pa,pb):
        hh=np.sum((a[:,:3]-origin)*a[:,3:]+(b[:,:3]-origin)*b[:,3:],axis=1).reshape(n,n)
        ans.append(integ(hh*G))
    return ans,integ(G)
def main(inp,out,mode):
    mode=int(mode);data,surfs=hard(inp)
    def sampled(ri,ui):
        return [packed(x[::ri,::ui],n[::ri,::ui]) for x,n in surfs]
    coarse=sampled(16,32)
    fine=sampled(4,8)
    origin,hbase=center(fine)
    base=[local(l,5) for l in np.geomspace(.1,10,5)]
    bounds=[(-np.pi,np.pi)]*3+[(.05,1.7),(-.7,2.55),(-1.55,1.3)]
    sgn=[1,-1,1,-1][mode]
    def loss(v,hard,bs):
        gates=price_all(v,sgn,hard,bs,origin)
        a=gates[:4] if mode<2 else np.r_[gates[:4],gates[4]-.05]
        # Preserve ordering even when a candidate fails several physical gates.
        return -float(a.min()+.045*np.minimum(a,.12).sum())
    fit=differential_evolution(lambda v:loss(v,coarse,base),bounds,seed=341+mode*61,
                        maxiter=70,popsize=7,polish=False,tol=2e-4)
    v=fit.x
    best=minimize(lambda t:loss(t,coarse,base),v,method='Nelder-Mead',
                          options={'maxiter':550,'xatol':1e-5,'fatol':1.e-6})
    bs=[local(l,7) for l in np.geomspace(.1,10,7)]
    middle=sampled(12,16)
    sol=minimize(lambda t:loss(t,middle,bs),best.x,method='Nelder-Mead',
                          options={'maxiter':360,'xatol':3e-5,'fatol':1.e-6})
    v=sol.x
    Q,t=transform(v)
    full=np.r_[v,Rotation.from_matrix(DM@Q@DM).as_rotvec(),DM@t]
    free=minimize(lambda q:loss(q,middle,bs),full,method='Nelder-Mead',
                          options={'maxiter':450,'xatol':3e-5,'fatol':1.e-6})
    v=free.x
    lams=np.geomspace(.1,10,17)
    hi=[local(l,19) for l in lams]
    gates=price_all(v,sgn,fine,hi,origin)
    fs=[piece for block in hi for piece in pieces(block,v,sgn)]
    o,h=center([*fine,*fs])
    pos,unweighted=saddle_weight(v,sgn,o)
    neg=loads(o,data,surfs).tolist()
    result=dict(mode=mode,scaled=SC,clock_end=T,normal_sign=sgn,saddle_poses=v.tolist(),
        quality=gates.tolist(),ordering=['bare minus 2r','four one-sided','opposite signed','D budget','support at old center'],
        hard_center=origin.tolist(),hard_support=hbase,four_center=o.tolist(),four_support=h,
        unweighted_saddle=unweighted,signed_weighted_positive_disks=neg,signed_weighted_saddles=pos,
        complete_hard_weighted_sum=sum(neg+pos),hard_metric_clocks=[1,0],spatial_resolution='17 phases x 19 x19 saddle, hard upper 33x64,lower13x32')
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(dest/"true-four-component-placements.npz",lams=lams,poses=v,normal_sign=sgn,
        hard0=fine[0],hard1=fine[1],saddles=np.stack([np.stack(pieces(b,v,sgn)) for b in hi]),center=o)
    (dest/"four-weighted-saddle-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print("FOUR_WEIGHTED_SADDLES",json.dumps(result),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
