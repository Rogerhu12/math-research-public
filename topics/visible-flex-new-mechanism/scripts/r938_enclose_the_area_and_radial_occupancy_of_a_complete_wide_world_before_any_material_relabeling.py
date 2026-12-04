"""Enclose physical area and the admissible target bands of every point of one fixed wide position."""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as world
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent

up,down=world.up,world.down
add,sub,mul,sq=world.add,world.sub,world.times,world.square

def norm_box(v):
    bound=add(add(sq(v[0]),sq(v[1])),sq(v[2]))
    return [np.maximum(0.,down(np.sqrt(np.maximum(bound[0],0.)))),up(np.sqrt(np.maximum(bound[1],0.)))]

def cross(v,w):
    return [sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])) for i in range(3)]

def point_values(A,order,error,table,ix):
    modes=np.arange(A.shape[2])
    Z=A*(1j*modes[None,None,:,None])**order
    n=len(modes);M=max(1e-150,float(np.max(abs(Z.real))),float(np.max(abs(Z.imag))))
    scale=2.**(24-int(np.ceil(np.log2(M))));U=table.units
    cr=np.rint(Z.real*scale).astype(np.int64);ci=np.rint(Z.imag*scale).astype(np.int64)
    if n>1024 or max(abs(cr).max(),abs(ci).max())>2**25:raise ArithmeticError('Integer trigonometric dot overflow')
    vv=np.moveaxis(cr,2,-1)@table.C[:,ix]-np.moveaxis(ci,2,-1)@table.S[:,ix]
    val=np.moveaxis(vv.astype(float)/(scale*U),-1,2)
    l1=np.sum(abs(Z.real)+abs(Z.imag),axis=2)*(1+1e-11)+1e-285
    ee=up((2*n/scale+(l1+2*n/scale)/U+4e-15*(l1+1)+2*n*max(1,(n-1)**order)*error)*(1+1e-12)+1e-275)
    return [[down(val[:,:,:,j]-ee[:,:,None,j]),up(val[:,:,:,j]+ee[:,:,None,j])] for j in range(3)]

def coefficient_bound(A,order,error):
    # Each upper is a vector norm bound on this radial cell, over every angle.
    n=A.shape[2];k=np.arange(n,dtype=float)[None,None,:,None]**order
    b=(np.sum((abs(A.real)+abs(A.imag))*k,axis=2)*(1+1e-11)+2*n*max(1,(n-1)**order)*error+1e-265)
    return up(np.sqrt(np.sum(b*b,axis=2)).max(axis=0)*(1+1e-11)+1e-260)

def cell_areas(Y,n,subangles):
    C=Y.C;h=float(Y.L)*np.diff(Y.x);e=Y.error
    V=5*np.diff(C,axis=0)/h[None,:,None,None]
    ev=up(12*(e+4e-15*max(1.,float(abs(C).max())))/min(h))
    tab=world.TrigTable(n,len(Y.modes));phase=world.TrigTable(2*n*subangles,len(Y.modes))
    P=tab.hull(C,0,e);T=tab.hull(V,0,ev);U=tab.hull(C,1,e)
    J=cross(U,T);Jraw=norm_box(J);Tupper=norm_box(T)[1]
    # A radial integral of B^5_i B^4_j has the positive normalized weight
    # choose(5,i)choose(4,j)/(10 choose(9,i+j)). Angular composite midpoints
    # enclose the remaining integral with sup |d_uu(U cross T)| h_u^2/24.
    ix=np.arange(1,2*n*subangles,2)
    tu=point_values(C,1,e,phase,ix);ts=point_values(V,0,ev,phase,ix)
    m2=up((coefficient_bound(C,3,e)*coefficient_bound(V,0,ev)
        +2*coefficient_bound(C,2,e)*coefficient_bound(V,1,ev)
        +coefficient_bound(C,1,e)*coefficient_bound(V,2,ev))*(1+1e-11)+1e-245)
    error=up(m2[:,None]*(6.284/(n*subangles))**2/24*(1+1e-12)+1e-245)
    avg=[[0.,0.] for j in range(3)]
    for i in range(6):
        for j in range(5):
            v=cross([[lo[i],hi[i]] for lo,hi in tu],[[lo[j],hi[j]] for lo,hi in ts])
            w=float(F(comb(5,i)*comb(4,j),10*comb(9,i+j)));wi=[down(w),up(w)]
            for l in range(3):avg[l]=add(avg[l],mul(v[l],wi))
    for l in range(3):
        lo,hi=avg[l];S=lo.reshape(len(h),n,subangles);Q=hi.reshape(len(h),n,subangles)
        d=(np.maximum(abs(S),abs(Q)).max(axis=2)+1)*3e-13*subangles
        avg[l]=[down(S.mean(axis=2)-error-d),up(Q.mean(axis=2)+error+d)]
    mean=norm_box(avg)
    var_hi=sum(up((up(j[1]-j[0]))**2/4) for j in J)
    ub=up(np.sqrt(mean[1]**2+var_hi)*(1+1e-12)+1e-260)
    area=[np.maximum(Jraw[0],mean[0]),np.minimum(Jraw[1],ub)]
    if np.any(area[1]<area[0]):raise ArithmeticError('Disjoint volume bounds')
    # L and knots are exact binary rationals. Floating h has at most a few
    # relative ulps in this normal input; verify the interval independently.
    factors=[]
    tau=2*arb.pi()/n
    al=parent.ref.ar
    for a,b,hh in zip(Y.x[:-1],Y.x[1:],h,strict=True):
        dx=Y.L*(F(float(b))-F(float(a)));exact=al(dx)
        fl,fu=down(float(dx)),up(float(dx));f=exact*tau
        factors.append([fl,fu,down(float(f.lower())),up(float(f.upper()))])
        if not fl<=hh<=fu and abs(float(dx)-hh)>3e-15*float(dx):raise ArithmeticError('Ill-scaled radial partition')
    h0,h1,hlo,hhi=np.array(factors).T
    da=[down(np.maximum(0,area[0])*hlo[:,None]),up(area[1]*hhi[:,None])]
    line=up(Tupper*h1[:,None])
    # Entire endpoint Fourier fields on exactly the same physical material.
    rims=[tab.hull(C[z:z+1,k:k+1],0,e) for z,k in ((0,0),(5,len(h)-1))]
    chord=[]
    for rim in rims:
        d=[]
        for i in range(len(h)):
            diff=[sub([P[q][0][i,:,None],P[q][1][i,:,None]],[rim[q][0][0,None,:],rim[q][1][0,None,:]]) for q in range(3)]
            d.append(norm_box(diff)[0].min(axis=1))
        chord.append(np.array(d))
    sleft=up(np.cumsum(line,axis=0)*(1+1e-12)+1e-270)
    sright=up(np.cumsum(line[::-1],axis=0)[::-1]*(1+1e-12)+1e-270)
    return da,chord,(sleft,sright)

def target(state,receipt,nbits,bands):
    # Directed Bernstein subdivision, including the common dyadic hard clock,
    # finite physical W,c and analytic endpoint interval coefficients.
    ref=parent.ref;L=ref.ar(F(state['length']));ell=state['degree']
    lr=[[ref.core.interval_from_pair(v) for v in z] for z in receipt['exact_donor_jets']]
    a,q=ref.terminal_base(*lr,L,ell);inc=list(map(F,state['coefficient_increments']))
    for j in range(ell-5):
        a[j+3]+=ref.ar(inc[j]);q[j+3]+=ref.ar(inc[ell-5+j])
    def split(c):
        l=[];r=[]
        while len(c)>1:
            l.append(c[0]);r.append(c[-1]);c=[(v+w)/2 for v,w in zip(c[:-1],c[1:],strict=True)]
        return l+c,c+r[::-1]
    rows=[(a,q)]
    for _ in range(nbits):
        nxt=[]
        for A,Q in rows:nxt.extend(zip(split(A),split(Q),strict=True))
        rows=nxt
    dt=L/len(rows);length=arb(0);area=arb(0);gr=[[length,area]]
    if len(rows)%bands:raise ValueError('Target bands require a dyadic divisor')
    for j,(A,Q) in enumerate(rows):
        # It is safe to use just the extremal Bernstein intervals, including
        # all original dependence between terminal coefficients.
        def hull(c):
            out=c[0]
            for v in c[1:]:out=out.union(v)
            return out
        AA,QQ=hull(A),hull(Q)
        if not (AA>0 and QQ>0):raise ArithmeticError('Unresolved target positivity')
        length+=dt*AA.sqrt();area+=2*arb.pi()*dt*(AA*QQ).sqrt()
        if (j+1)%(len(rows)//bands)==0:gr.append([length,area])
    return np.array([[[down(float(v.lower())),up(float(v.upper()))] for v in row] for row in gr])

def total(a,side):
    s=float(np.sum(a));err=2e-12*max(1.,float(np.sum(abs(a))))
    return float(down(s-err) if side==0 else up(s+err))

def bounds(Y,state,receipt,eps,options):
    eps=F(eps);epshi=up(float(eps));g=target(state,receipt,options['target_bits'],options['target_bands'])
    a,b=down(np.sqrt(1-epshi)*(1-1e-14)),up(np.sqrt(1+epshi)*(1+1e-14))
    da,chord,lines=cell_areas(Y,options['angles'],options['subangles']);L=g[-1,0]
    lo=np.maximum(0,np.maximum(down(chord[0]/b),down(L[0]-up(lines[1]/a))))
    hi=np.minimum(L[1],np.minimum(up(lines[0]/a),up(L[1]-down(chord[1]/b))))
    A=[total(da[i],i) for i in range(2)];T=list(g[-1,1]);bands=[];n=len(g)-1
    for i in range(n):
        for j in range(i+1,n+1):
            forced=((lo>=g[i,0,1]) if i else True)&((hi<=g[j,0,0]) if j<n else True)
            possible=(hi>=g[i,0,0])&(lo<=g[j,0,1])
            wlo=total(da[0] if np.isscalar(forced) and forced else da[0]*forced,0);whi=total(da[1]*possible,1)
            gl=max(0.,down(g[j,1,0]-g[i,1,1]));gh=up(g[j,1,1]-g[i,1,0])
            excess=down(wlo-up(up(1+epshi)*gh));deficit=down(down(down(1-epshi)*gl)-whi)
            bands.append(dict(left=i,right=j,forced_lower=wlo,possible_upper=whi,target=[gl,gh],excess=float(excess),deficit=float(deficit)))
    worstlo=max(bands,key=lambda z:z['excess']);worsthi=max(bands,key=lambda z:z['deficit'])
    return dict(whole_physical_area=A,whole_target_area=T,physical_meridian_lengths=L.tolist(),epsilon=str(eps),
        maximum_inconsistent_radial_window=float(np.max(down(lo-hi))),maximum_forced_excess=worstlo,
        maximum_capacity_deficit=worsthi,band_count=len(bands),exact_fixed_world_excluded=bool(worstlo['excess']>0 or worsthi['deficit']>0 or np.any(lo>hi)),
        angles=options['angles'],quadrature_subangles=options['subangles'],target_cells=2**options['target_bits'])
