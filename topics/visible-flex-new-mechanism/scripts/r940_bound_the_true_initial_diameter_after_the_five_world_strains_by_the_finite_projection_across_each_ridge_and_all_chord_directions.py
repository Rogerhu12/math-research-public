"""Bound finite contraction, including nonlinear saturation, on every possible direction of a nearly diametral initial chord."""
from pathlib import Path
from fractions import Fraction
from math import isqrt
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from certify_full_marked_world_positions import Endpoint,J,a,frac
from canonical_joint_normal import report


def support(A,normal,D):
    # A convex combination of the valid squared-ball inequalities
    # encloses the entire old physical convex hull.
    X=np.array([[float(v.mid()) for v in row] for row in A]);n=np.asarray(normal,float)
    d=float(D);x2=np.sum(X*X,axis=1);N=len(A)
    out=[]
    for sg in (-1,1):
        v=sg*n
        def value(w):
            center=w@X;s2=d*d-w@x2+center@center
            rad=np.sqrt(max(s2,1e-13));return center@v+np.linalg.norm(n)*rad,X@v+np.linalg.norm(n)*(2*X@center-x2)/(2*rad)
        r=minimize(value,np.ones(N)/N,method='SLSQP',jac=True,bounds=[(0.,1.)]*N,
            constraints=[dict(type='eq',fun=lambda w:w.sum()-1,jac=lambda w:np.ones_like(w))],
            options={'ftol':1e-10,'maxiter':60})
        u=np.maximum(0,np.rint(r.x*2**23)).astype(np.int64)
        if not u.sum():u[0]=1
        cand=[np.array([arb(int(h))/int(u.sum()) for h in u],dtype=object)]
        single=np.zeros(N,dtype=int);single[np.argmin(X@v)]=1;cand.append(single)
        best=None
        for w in cand:
            bar=w@A;var=sum(wi*sum((k-b)*(k-b) for k,b in zip(row,bar)) for wi,row in zip(w,A))
            ub=sum(a(s)*x for s,x in zip(v,bar))+sum(a(s)**2 for s in n).sqrt()*(frac(D)**2-var).sqrt()
            if best is None or ub.upper()<best.upper():best=ub
        out.append(best)
    return -out[0].upper(),out[1].upper()


def main():
    ctx.prec=128;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    P=z['control'];cs=P[0,0]-P[1,0]
    if np.any(cs<0):raise ArithmeticError('initial strain signs')
    ids=np.flatnonzero(cs>0);c=cs[ids];N=z['normals'][ids];b=z['levels'][ids];h=z['widths'][ids]
    qr=2**25;n=np.rint(N*qr).astype(np.int64)
    if not np.array_equal(N,n/qr) or np.any(np.sum(n*n,axis=1)>qr**2):raise ArithmeticError('norm enclosure')
    AB=Fraction(2634864521179,10**12);D=Fraction(724255760999517136588851,274877906944000000000000)
    L=Fraction(26312,10000)
    model=Endpoint(p,0);w=np.load(p/'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz')
    Pts=[model.anchor(q) for q in w['anchor_labels']]
    mark=[list(y) for y in model.f.raw_marks]
    mark+=list(np.indices((7,7)).reshape(2,-1).T/7)
    Pts += [model.actual([J(float(x)) for x in y])[0] for y in mark]
    A=np.array(Pts,dtype=object)
    # The old entire surface and its convex hull lie in every old-radius
    # ball centered at an enclosed original point. This includes every
    # anchor mixture defining the wider current pre-strain body.
    supp=[support(A,nn,AB) for nn in N]
    S=2**28;M=1024;limit=int(D*M)+1;table=np.zeros((len(c),limit+1),np.int64)
    for i,(lo,hi) in enumerate(supp):
        x=a(b[i]);rad=a(h[i])
        for j in range(1,limit+1):
            d=arb(j)/M
            if hi-lo<d:continue
            q1=((lo+d-x)/rad).tanh()-((lo-x)/rad).tanh()
            q2=((hi-x)/rad).tanh()-((hi-d-x)/rad).tanh()
            gain=d*rad*min(q1.lower(),q2.lower())
            val=max(0,int(np.floor(float(gain.lower())*S))-1)
            if val and not gain>=arb(val)/S:raise ArithmeticError('projected finite chord gain')
            table[i,j]=val
    qweight=2**25;cw=[Fraction.from_float(float(k)) for k in c]
    wi=np.array([int(v*qweight) for v in cw],np.int64);size=sum(cw)
    checks=[];globalgain=Fraction(0)
    for grid in (20,54,112):
        best=None;where=None
        ij=np.indices((grid,grid)).reshape(2,-1).T
        for axis in range(3):
            a1,b1=[j for j in range(3) if j!=axis]
            v=np.empty((len(ij),3),np.int64);v[:,axis]=grid;v[:,a1]=2*ij[:,0]+1-grid;v[:,b1]=2*ij[:,1]+1-grid
            # Bound the maximum norm anywhere on this face cell, with an
            # upward rational square root; direction sign need not be split.
            denom=np.array([1+isqrt(int(grid**2+(abs(i)+1)**2+(abs(j)+1)**2)) for i,j in v[:,[a1,b1]]],dtype=np.int64)
            dot=np.maximum(0,np.abs(v@n.T)-(np.abs(n[:,a1])+np.abs(n[:,b1])))
            scale=(L*M).limit_denominator()
            # Use Python integers if an input exceeds this small exact int64 product bound.
            if int(dot.max())*scale.numerator>=2**62:raise ArithmeticError('direction product')
            idx=dot*scale.numerator//(denom[:,None]*qr*scale.denominator)
            G=table[np.arange(len(c))[None,:],idx]@wi
            pos=int(np.argmin(G));g=int(G[pos])
            if best is None or g<best:best=g;where=[axis,*ij[pos].tolist()]
        gain=Fraction(best,S*qweight);globalgain=max(globalgain,gain)
        checks.append(dict(resolution=grid,directions=3*grid**2,minimum_scalar_product=str(gain),active=where))
    up2=D**2-(2-size)*globalgain
    Q=10**12;ub=Fraction(1+isqrt((up2.numerator*Q**2)//up2.denominator),Q)
    upper=min(D,max(L,ub))
    if upper< L:raise ArithmeticError('missing short chords')
    ans=dict(name='five nonuniform world steps on the two-ended torus',global_diameter=str(upper),display=float(upper),
        previous_upper=str(D),minimum_separation_requiring_contraction=str(L),positive_physical_strains=len(c),all_interior_base_balls=len(A),
        absolute_strain=str(size),direction_checks=checks,minimum_contraction_work=str(globalgain),squared_upper_on_long_chords=str(up2))
    report(out,'entire-contracted-initial-world-torus-diameter-from-saturated-finite-chords.json',ans)
    print('certified full finite chord contraction on the initial physical torus',ans,flush=True)


if __name__=='__main__':main()
