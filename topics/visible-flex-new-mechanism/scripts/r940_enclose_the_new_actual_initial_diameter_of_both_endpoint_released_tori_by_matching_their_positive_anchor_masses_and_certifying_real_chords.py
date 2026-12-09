"""Bound the initial diameters of the changed physical surfaces by coupling the actual shared anchor masses, and certify physical lower chords independently."""
from pathlib import Path
from fractions import Fraction
from math import comb,factorial
import numpy as np
from flint import ctx,arb
from scipy.spatial import ConvexHull,distance
from scipy.optimize import minimize
from geometry import Basis
from independent_registered_wide_torus import Wide
from wide_physical_endpoints import mix,secant_jets
from canonical_joint_normal import material,report
from certify_full_marked_world_positions import Endpoint,apply,J,a


def spline_uniform(n,cells):
    # Polynomial on one knot interval. Convert its power coefficients in
    # local x in [0,1] into degree-five Bernstein controls exactly.
    if cells%n:raise ArithmeticError('subdivision must respect original knots')
    out=[];Q=2**42
    for cell in range(cells):
        start=Fraction(n*cell,cells);h=Fraction(n,cells);left=start.numerator//start.denominator
        coeff=[[Fraction(0) for i in range(6)] for j in range(n)]
        for j in range(left-3,left+4):
            for k in range(7):
                b=start-j+3-k
                if b<0:continue
                for i in range(6):
                    coeff[j%n][i]+=Fraction((-1)**k*comb(6,k)*comb(5,i),factorial(5))*b**(5-i)*h**i
        bt=np.array([[sum(Fraction(comb(m,i),comb(5,i))*c[i] for i in range(m+1)) for m in range(6)] for c in coeff],dtype=object)
        if any(x<0 for x in bt.flat) or any(x!=1 for x in bt.sum(axis=0)):raise ArithmeticError('nonpositive or nonpartition Bernstein basis')
        out.append([[int((Q*x).numerator//(Q*x).denominator) for x in row] for row in bt])
    return np.array(out,dtype=np.int64),Q


def weights(P,shape,dim):
    # For each physical anchor return floor(2^39 times its least convex
    # weight on this cell, divided by the largest possible denominator).
    u,Q=spline_uniform(shape[0],dim[0]);v,Q2=spline_uniform(shape[1],dim[1])
    if Q!=Q2:raise ArithmeticError('different weight denominators')
    N=np.rint(P*2**45).astype(np.int64)
    if not np.array_equal(P,N/2**45) or N.min()<0:raise ArithmeticError('defining physical weights not admissible')
    C=N.reshape(*shape,N.shape[1]).astype(object);ww=[];q=2**39
    D=Fraction(2634864521179,10**12);upper=Fraction(281839,100000)
    if upper**2<1+D*D:raise ArithmeticError('incorrect secant length bound')
    denom=Q**2*2**45*upper.numerator
    for Bu in u:
        x=np.tensordot(Bu.T.astype(object),C,axes=(1,0))
        block=[]
        for Bv in v:
            t=np.tensordot(x,Bv.astype(object),axes=(1,0))
            m=t.min(axis=(0,2))
            block.append([int(k*q*upper.denominator//denom) for k in m])
        ww.extend(block)
    return np.array(ww,np.int64),q


def optimal_uniform_match(W,Q,D,A):
    # A deterministic feasible transport plan suffices for a rigorous upper
    # diameter: match equal atoms, then remaining fixed atoms by distance.
    n=len(A);scale=2**30;den2=2**22
    C=int((Fraction(2634864521179,10**12)*den2).__floor__())
    cost=np.zeros((n,n),dtype=np.int64)
    for i in range(n):
        for j in range(n):
            r=arb(0) if i==j else sum((a-b)**2 for a,b in zip(A[i],A[j])).sqrt()
            gain=D-r
            val=max(0,int(np.floor(float(gain.lower())*den2))-1)
            if val and not gain>=arb(val)/den2:raise ArithmeticError('invalid distance gain')
            cost[i,j]=val
    # Keep products below 2^63 by rounding all verified masses downward.
    U=W//(Q//scale);dirs=sorted([(int(cost[i,j]),i,j) for i in range(n) for j in range(n) if i!=j],reverse=True)
    common=np.full(len(U),np.iinfo(np.int64).max,dtype=np.int64);flow=common.copy();pair=None
    best=np.iinfo(np.int64).max
    for i,w in enumerate(U):
        mn=np.minimum(w,U[:i+1]);diag=mn.sum(axis=1)
        common[i]=int(diag.min());base=C*diag
        # Others already have a larger certified same-atom saving than the best full plan.
        jj=np.flatnonzero(base<best)
        if not len(jj):continue
        left=w-mn[jj];right=U[jj]-mn[jj];gain=base[jj].copy()
        for price,l,k in dirs:
            take=np.minimum(left[:,l],right[:,k]);gain+=price*take
            left[:,l]-=take;right[:,k]-=take
        k=int(np.argmin(gain));flow[i]=gain[k]
        if gain[k]<best:best=int(gain[k]);pair=[i,int(jj[k])]
    q=Fraction(best,scale*den2)
    return q,dict(shared_atom_min=float(Fraction(int(common.min()),scale)),mass_plan_gain=str(q),
                  weakest_cell_pair=pair,anchor_distance_saving_integer=cost.tolist())


def directional_saving(W,Q,D,A):
    from math import isqrt
    scale=2**29;unit=2**22;pos=2**28
    q=np.array([[round(float(x.mid())*pos) for x in row] for row in A],dtype=np.int64)
    for p,row in zip(q,A):
        if not all(abs(x-arb(int(k))/pos)<arb(2)/pos for k,x in zip(p,row)):raise ArithmeticError('anchor coordinate quantization')
    d=q[:,None]-q[None];U=W//(Q//scale);sigma=int(U.sum(axis=1).min())
    grid=24;answer=None;where=None;Dfloor=(D*unit).numerator//(D*unit).denominator
    for axis in range(3):
        a,b=[i for i in range(3) if i!=axis]
        for u in range(grid):
            for v in range(grid):
                m=np.empty(3,dtype=np.int64);m[axis]=grid;m[a]=2*u+1-grid;m[b]=2*v+1-grid
                lo=isqrt(grid**2+max(0,abs(int(m[a]))-1)**2+max(0,abs(int(m[b]))-1)**2)
                hi=1+isqrt(grid**2+(abs(int(m[a]))+1)**2+(abs(int(m[b]))+1)**2)
                err=abs(d[:,:,a])+abs(d[:,:,b])+4*(abs(m).sum()+2)
                dp=d@m
                # Each row k corresponds to the true stationary atom A_k.
                plus=np.maximum(0,(dp-err).max(axis=0))*unit//(hi*pos)
                minus=np.maximum(0,(-dp-err).max(axis=0))*unit//(hi*pos)
                breadth=(int((dp+err).max())*unit+lo*pos-1)//(lo*pos)
                gain=int((U@plus).min()+(U@minus).min())+sigma*max(0,Dfloor-breadth)
                if answer is None or gain<answer:answer=gain;where=[axis,u,v]
    return Fraction(answer,scale*unit),dict(direction_boxes=3*grid*grid,minimum_anchor_mass=str(Fraction(sigma,scale)),weakest_direction=where)


def actual(p,w,shape,P,z):
    f=w.original(0.,w.chart(z));A=w.original(0.,w.cache)[:,0]
    B=[b.toarray() for b in Basis(z,*shape,2).b]
    return mix(f,secant_jets(f,A),B,P)


def diameter_chord(p,w,model,shape,P,anchors):
    z=material((89,101),.337)
    X=actual(p,w,shape,P,z)[:,0];ids=ConvexHull(X).vertices
    tree=X[ids];best=[]
    for i in range(0,len(ids),128):
        d=distance.cdist(tree[i:i+128],tree)
        for j in range(len(d)):
            k=int(np.argmax(d[j]));best.append((d[j,k],ids[i+j],ids[k]))
    seeds=[]
    for val,i,j in sorted(best,reverse=True):
        v=np.r_[z[i],z[j]]
        if all(min(np.linalg.norm((v-u+.5)%1.-.5),np.linalg.norm((v-u[[2,3,0,1]]+.5)%1.-.5))>.04 for u in seeds):seeds.append(v)
        if len(seeds)>=4:break
    def loss(q):
        Y=actual(p,w,shape,P,q.reshape(2,2));d=Y[1,0]-Y[0,0];fn=np.linalg.norm(d)
        return -fn,np.r_[Y[0,1:3]@d,-Y[1,1:3]@d]/fn
    ans=None;pos=None
    for v in seeds:
        res=minimize(loss,v,jac=True,method='L-BFGS-B',options={'maxiter':22,'ftol':1e-14,'gtol':1.e-9})
        if ans is None or -res.fun>ans:ans=-res.fun;pos=res.x%1.
    pts=[]
    for q in pos.reshape(2,2):pts.append(apply(P,model.anchor(q),[J(v) for v in q],anchors,shape))
    ch=sum((v-u)**2 for v,u in zip(*pts)).sqrt()
    if abs(float(ch.mid())-ans)>1e-7:raise ArithmeticError(('physical point oracle mismatch',ans,str(ch)))
    return dict(initial_approximate_maximum=ans,actual_squared_diameter_lower=str(ch**2),directed_chord=str(ch),raw_material_pair=pos.tolist())


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=Wide(p);e=Endpoint(p,0)
    Dq=Fraction(2634864521179,10**12);D=arb(Dq.numerator)/Dq.denominator
    A=[e.anchor(z) for z in w.a];rows=[]
    for name in ('two-ended-saturated-convex-material-secant-torus-physical-controls.npz','wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz'):
        data=np.load(p/name);P=data['coefficients'][0];shape=data['spatial_shape']
        if not np.array_equal(data['anchor_labels'],w.a):raise ArithmeticError('distinct anchor set')
        low=diameter_chord(p,w,e,shape,P,A)
        W,Q=weights(P,shape,(48,60));q,info=optimal_uniform_match(W,Q,D,A)
        qd,angle=directional_saving(W,Q,Dq,A);cap=Dq-max(q,qd)
        info.update(angle,directional_gain=str(qd))
        rows.append(dict(family=name,**low,exact_upper=str(cap),upper_display=float(cap),
                         guaranteed_gain=float(max(q,qd)),cells=len(W),**info))
    ans=dict(reference_cap=str(D),new_initial_diameters=rows)
    report(out,'two-new-initial-diameter-bounds-from-true-physical-anchor-matching-and-real-world-chords.json',ans)
    print('diameter bounds of both newly released initial surfaces',ans,flush=True)


if __name__=='__main__':main()
