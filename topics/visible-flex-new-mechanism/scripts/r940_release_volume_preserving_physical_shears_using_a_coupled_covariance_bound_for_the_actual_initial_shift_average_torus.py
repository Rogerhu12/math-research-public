"""Use the actual first-frame shift covariance to release an ambient shear throughout the selected torus movie."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import hashlib,json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import integral_shift_physical_torus as donor
from actual_selected_shift_controls import NEW_RUN,NEW_ZIP,NEW_REPORT,NEW_PARAMS

OUT='joint_covariance_diameter_reserve_and_finite_volume_preserving_shear_of_the_smaller_torus.json'
PAR='accepted_ambient_shear_and_positive_scales_of_the_true_smaller_torus.npz'
INTEGER_DIRECTIONS=np.array([(5,0),(0,5),(3,4),(3,-4)],dtype=int)
DIRS=INTEGER_DIRECTIONS/5.
ORDERS=(1,2,3)
UNIT=2**22
dn=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)

def bernstein(K):
    W=donor.spline_coefficients()
    if (W<0).any() or not np.all(W.sum(axis=1)==120) or int(np.abs(K).max())*14400>=2**61:
        raise ArithmeticError('unexpected quintic weights or integer hull size')
    left=np.stack([sum(int(w)*np.roll(K,2-j,axis=0) for j,w in enumerate(row)) for row in W],axis=2)
    return np.stack([sum(int(w)*np.roll(left,2-j,axis=1) for j,w in enumerate(row)) for row in W],axis=3)

def bounds(B,den):
    lo=dn(dn(B.min(axis=(2,3)).astype(float))/den)
    hi=up(up(B.max(axis=(2,3)).astype(float))/den)
    return lo,hi

def norm2(box):
    lo,hi=box
    mn=np.where(lo>0,lo,np.where(hi<0,-hi,0.))
    mx=np.maximum(abs(lo),abs(hi));L=np.zeros(mn.shape[:-1]);U=np.zeros_like(L)
    for k in range(3):
        L=dn(L+dn(mn[...,k]*mn[...,k]));U=up(U+up(mx[...,k]*mx[...,k]))
    return np.maximum(L,0.),U

def cross_box(a,b):
    low=[];high=[]
    for i,j in ((1,2),(2,0),(0,1)):
        def prod(k,l):
            values=np.stack([x[...,k]*y[...,l] for x in a for y in b]);return dn(values.min(axis=0)),up(values.max(axis=0))
        p,q=prod(i,j),prod(j,i)
        low.append(dn(p[0]-q[1]));high.append(up(p[1]-q[0]))
    return np.stack(low,axis=-1),np.stack(high,axis=-1)

def certificate(K,d,coeff,oldcap,donorcap):
    weights=np.r_[donor.UNIT-sum(map(int,coeff)),coeff].astype(int)
    ids=np.flatnonzero(weights);steps=np.vstack([np.zeros((1,2),dtype=int),donor.SHIFTS])
    if ids[0]!=0 or len(ids)<2 or min(weights)<0:raise ValueError('wrong initial mixture')
    w=weights[ids].astype(float)/donor.UNIT
    Z=bernstein(K);ranges=[np.roll(Z,tuple(-int(j) for j in steps[i]),axis=(0,1)) for i in ids]
    den=14400*d
    if den>=2**53 or not float(den).is_integer():raise ArithmeticError('the hull denominator must be represented exactly')
    V=np.zeros(K.shape[:2]);Ui=np.zeros((len(ids),)+K.shape[:2]);columns=[]
    for i in range(len(ids)):
        for j in range(i+1,len(ids)):
            box=bounds(ranges[j]-ranges[i],float(den));lower,upper=norm2(box)
            prod=w[i]*w[j]
            V=dn(V+dn(prod*lower))
            upper_length=up(np.sqrt(np.maximum(upper,0.)))
            Ui[i]=up(Ui[i]+up(w[j]*upper_length));Ui[j]=up(Ui[j]+up(w[i]*upper_length))
            if i==0:columns.append((box,prod,upper))
    mu=np.zeros(K.shape[:2])
    for i,(u,a,au) in enumerate(columns):
        for v,b,bu in columns[i+1:]:
            low=norm2(cross_box(u,v))[0]
            denom=up(up(a*au)+up(b*bu))
            mu=np.maximum(mu,np.where(denom>0,dn(dn((a*b)*low)/denom),0.))
    m=max(F(0),F(float(mu.min())));v=max(F(0),F(float(V.min())));U=F(float(Ui.max()))
    extra=(2*m*m/U**2) if U else F(0)
    square=oldcap**2-2*v-extra
    if square<=0:raise ArithmeticError('inconsistent convex-hull bound')
    n=10**15;k=isqrt((square.numerator*n*n)//square.denominator)
    if F(k*k,n*n)<square:k+=1
    cap=min(donorcap,F(k,n));slack=1-cap/donorcap
    return cap,slack,dict(weights=weights.tolist(),minimum_variance=str(v),minimum_second_eigenvalue=str(m),maximum_centered_radius=str(U),additional_squared_diameter_deduction=str(extra),old_cap=str(oldcap),rolling_cap=str(donorcap),new_cap=str(cap),log_radius_reserve_lower=str(slack))

def basis(x,axis,H):
    # The two projections are orthogonal to the unchanged shear direction.
    ix=[j for j in range(3) if j!=axis];u=x[:,ix]
    D=[];coords=[]
    for dr in DIRS:
        a=u@dr/H
        if np.abs(a).max()>1.+1.e-12:raise ArithmeticError('world sample escaped its Bernstein coordinate cap')
        rows=[]
        for order in ORDERS:
            grad=np.zeros_like(x);grad[:,ix]=(a**(order-1))[:,None]*dr
            D.append(grad);coords.append(H*a**order/order)
    return np.stack(D,axis=1),np.stack(coords,axis=1)

def knots(t,nodes):
    j=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2));h=(t-nodes[j])/(nodes[j+1]-nodes[j])
    return [(k,w) for k,w in ((j,1-h),(j+1,h)) if w]

def slices(K,d,q,W,times):
    B=donor.law.Basis(q,*donor.law.SH,1)
    last=-1;a=b=None
    for t in times:
        k=min(int(t),434);z=t-k
        if k!=last:
            a=b if k==last+1 and b is not None else B.jets(K[k]/d)
            b=B.jets(K[k+1]/d);last=k
        X=(1-z)*a+z*b
        yield t,X[:,0],W@X[:,1:3]

def prices(K,d,q,W,times,x,nodes,axis,H):
    lo=np.inf;hi=-np.inf;arg=[None,None]
    for t,P,T in slices(K,d,q,W,times):
        coeff=sum(h*x[k] for k,h in knots(t,nodes));a=coeff[1:]
        if np.any(a):
            grads,_=basis(P,axis,H);grad=np.einsum('nsc,s->nc',grads,a)
            T=T.copy();T[:,:,axis]+=np.einsum('nic,nc->ni',T,grad)
        ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))*np.exp(2*coeff[0])
        i=int(ev[:,0].argmin());j=int(ev[:,1].argmax())
        if ev[i,0]<lo:lo=float(ev[i,0]);arg[0]=[float(t),q[i].tolist()]
        if ev[j,1]>hi:hi=float(ev[j,1]);arg[1]=[float(t),q[j].tolist()]
    # A single common positive similarity multiplies all these squared lengths.
    gamma2=float(F(round(2/(lo+hi)*2**34),2**34))
    if gamma2<=0:raise ArithmeticError('missing positive scale')
    return dict(lower=lo,upper=hi,peak=max(1-gamma2*lo,gamma2*hi-1),scale_squared=gamma2,arg=arg)

def equations(K,d,q,W,times,nodes,axis,H,gamma):
    width=1+len(DIRS)*len(ORDERS);total=len(nodes)*width;rows=[];rhs=[]
    for t,P,T in slices(K,d,q,W,times):
        ev,V=np.linalg.eigh(T@T.swapaxes(1,2));grads,_=basis(P,axis,H)
        for side,sign in ((0,-1),(1,1)):
            err=sign*(gamma*ev[:,side]-1);ix=np.argsort(-err)[:9]
            v=np.einsum('ni,nic->nc',V[ix,:,side],T[ix])
            shear=2*gamma*v[:,axis,None]*np.einsum('nc,nsc->ns',v,grads[ix])
            block=sign*np.column_stack([2*gamma*ev[ix,side],shear])
            A=np.zeros((len(ix),total+2));A[:,-2]=sign*ev[ix,side];A[:,-1]=-1
            for k,h in knots(t,nodes):A[:,k*width:(k+1)*width]=h*block
            rows.append(sparse.csr_matrix(A));rhs.extend(-err[ix])
    return sparse.vstack(rows,format='csr'),np.array(rhs)

def solve(A,b,n,m,cost,slack,limit):
    N=n*m;I=sparse.eye(N,format='csr');Z=sparse.csr_matrix((N,2))
    L=sparse.vstack([sparse.hstack([A,sparse.csr_matrix((A.shape[0],N))]),sparse.hstack([I,Z,-I]),sparse.hstack([-I,Z,-I])],format='csr')
    guard=np.zeros((n,2*N+2))
    bounds=[]
    for i in range(n):
        j=i*m;guard[i,j]=-1;guard[i,N+2+j+1:N+2+j+m]=cost
        bounds.extend([(0.,0.)]*m if i in (0,n-1) else [(-limit,limit)]*m)
    nslack=np.nextafter(float(slack),-np.inf) if slack else 0.
    G=sparse.vstack([L,sparse.csr_matrix(guard)],format='csr');rhs=np.r_[b,np.zeros(2*N),np.full(n,nslack)]
    limits=bounds+[(-.12,.12),(0.,2.)]+[(0.,limit)]*N
    fit=linprog(np.r_[np.zeros(N+1),1.,np.zeros(N)],A_ub=G,b_ub=rhs,bounds=limits,method='highs')
    if not fit.success:return None
    row=np.zeros(2*N+2);row[N+1]=1.
    low=linprog(np.r_[np.zeros(N+2),np.ones(N)],A_ub=sparse.vstack([G,sparse.csr_matrix(row[None,:])]),b_ub=np.r_[rhs,fit.x[N+1]+2.e-5],bounds=limits,method='highs')
    return (low if low.success else fit).x[:N].reshape(n,m)

def main():
    ctx.prec=200;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    hist=json.loads((p/NEW_REPORT).read_text());old=json.loads((p/donor.REPORT).read_text());j=hist['selected'];prior=hist['trials'][j]
    if j!=2 or not hist['finished'] or not prior['endpoint']['valid'] or set(prior['tube']['certified_slabs'])!=set(range(435)) or prior['tube']['remaining_box_counts']!=[0,0]:raise ValueError('missing chosen complete world')
    C=F(*prior['endpoint']['D_rational']);oldcap=F(*old['trials'][old['selected']]['ep']['D_rational'])
    with np.load(p/NEW_PARAMS,allow_pickle=False) as z,np.load(p/donor.PARAMETERS,allow_pickle=False) as a:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product'];c0=z['coefficients'][0]
        if int(z['choice'])!=2 or hashlib.sha256(K.tobytes()).hexdigest()!=str(z['world_sha256'].item()) or not np.array_equal(K,donor.new_array(a['controls'],z['nodes'],z['coefficients'])) or C!=F(2586851178169,10**12):raise ValueError('different smaller-diameter body')
        cap,slack,details=certificate(a['controls'][0],int(a['spatial_denominator']),c0,oldcap,C)
        if not np.array_equal(z['reference_controls'],a['reference_controls']) or not np.array_equal(z['log_metric'],a['log_metric']):raise ValueError('different reference')
        sha=str(z['world_sha256'].item());clock=z['clock']
    R=C/10
    # Two coordinate magnitudes together bound every horizontal ridge; all K values are exact controls.
    H=max(1,(2*int(np.abs(K).max())+d-1)//d)
    cost=[F(3,2)+R*(n-1)/H for dr in DIRS for n in ORDERS]
    fp=np.nextafter(np.array([float(a) for a in cost]),np.inf)
    def W(q):return donor.target(q,ref,rd,pr[0]/8,pr[1]/pr[2],f,fd)
    grid=donor.law.grid
    known=np.vstack([donor.EARLY,[r[1]['q'] for r in hist['old_true_rays']]])
    q=np.vstack([known,grid((31,37),.61),grid((37,39),.317)])
    T=donor.white_tangents(K,d,q,W(q));scores=donor.costs(T);del T
    hot=q[list(dict.fromkeys(r[2] for r in sorted(scores,reverse=True)))[:35]]
    q=np.unique(np.vstack([q,hot,hot+[.0011,.002],hot-[.0011,.002]]),axis=0)%1
    nodes=np.unique(np.r_[0,435,donor.active_nodes(scores,hist['old_true_rays']),[18,55,98,165,213,318,372]]).tolist()
    times=np.unique(np.r_[nodes,np.arange(0,436,4),np.arange(.5,435,5),.9998779296875])
    fine=np.vstack([q,grid((67,71),.349),grid((49,53),.789)])
    ft=np.unique(np.r_[np.arange(0,435.01,.5),.9998779296875])
    width=1+len(cost);zeros=np.zeros((len(nodes),width));Wq=W(q);Wf=W(fine)
    base=prices(K,d,fine,Wf,ft,zeros,nodes,0,H)
    report=dict(finished=False,source=NEW_RUN,archive=NEW_ZIP,world_sha=sha,source_choice=2,diameter=details,denominator=d,nodes=nodes,unit=UNIT,horizontal_bound=H,baseline=base,candidates=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();print('whole initial covariance, extra radius and pure similarity price',details,base,flush=True)
    best=base['peak'];chosen=None
    for ax in range(3):
        A,b=equations(K,d,q,Wq,times,nodes,ax,H,base['scale_squared'])
        for limit in (.025,.075):
            dx=solve(A,b,len(nodes),width,fp,slack,limit)
            if dx is None:continue
            for gain in (1.,.5,.25):
                N=np.rint(gain*UNIT*dx).astype(np.int64)
                for row in N:
                    need=sum(F(abs(int(z)),UNIT)*u for z,u in zip(row[1:],cost))-slack
                    row[0]=max(int(row[0]),-((-need.numerator*UNIT)//need.denominator))
                if N[[0,-1]].any() or not N[:,1:].any():continue
                cheap=prices(K,d,q,Wq,times,N/UNIT,nodes,ax,H)
                row=dict(axis=ax,limit=limit,gain=gain,coefficients=N.tolist(),training=cheap)
                report['candidates'].append(row);save()
                if cheap['peak']>base['peak']+.004:continue
                trial=prices(K,d,fine,Wf,ft,N/UNIT,nodes,ax,H);row['independent']=trial;save()
                print('true ambient shear with all-time reach',ax,limit,gain,trial['peak'],flush=True)
                if trial['peak']<best-1.e-9:
                    best=trial['peak'];chosen=(len(report['candidates'])-1,ax,N.copy(),trial)
    if chosen is not None:
        idx,ax,N,sp=chosen;report['selected']=idx
        if N[[0,-1]].any() or any(F(int(a[0]),UNIT)+slack<sum(F(abs(int(z)),UNIT)*u for z,u in zip(a[1:],cost)) for a in N):raise ArithmeticError('uncertified shear or endpoint')
        np.savez_compressed(o/PAR,coefficients=N,nodes=nodes,unit=UNIT,clock=clock,choice=idx,axis=ax,extent=H,directions_numerator=INTEGER_DIRECTIONS,directions_denominator=5,orders=ORDERS,scale_squared_numerator=round(sp['scale_squared']*2**34),scale_squared_denominator=2**34,source=NEW_RUN,source_sha=sha,diameter_numerator=cap.numerator,diameter_denominator=cap.denominator)
    report['finished']=True;save();print('chosen fully rolling ambient shear',report['selected'],flush=True)
if __name__=='__main__':main()
