"""Independent finite two-world test for the degree-seven field and smooth positive speed."""
import numpy as np
from r851_native_paid_book import aid
from r862_finite_secant_of_every_physical_row import Pair,pair,material_rows
from r862_whole_positive_root_and_clock_finite_secant import root,speed,primitive as integral
from r862_two_real_signed_worlds_at_the_original_material_labels import raw,target,primitive,relative,evaluate_table
from r876_positive_C2_speed_and_C3_Cartesian_preparation import (REAL,Septic,Clock,angular_coeff,bump,
                smooth,smooth_prime,smooth_second,primitive_smooth)


def quadrature_mean(fn,knots,lower,upper):
    """Integrate the actual piecewise polynomial, splitting all intervening true seams."""
    a=np.minimum(lower,upper);b=np.maximum(lower,upper)
    sq=np.sqrt
    x=sq((3+2*sq(REAL(6)/5))/7);y=sq((3-2*sq(REAL(6)/5))/7)
    wx=(18-sq(REAL(30)))/72;wy=(18+sq(REAL(30)))/72
    nodes=np.array([-x,-y,y,x]);weights=np.array([wx,wy,wy,wx])
    center=(a+b)/2;h=(b-a)/2
    avg=sum(w*fn(center+j*h) for j,w in zip(nodes,weights,strict=True))
    first=np.searchsorted(knots,a,side='right');last=np.searchsorted(knots,b,side='left')
    crossing=np.argwhere(first<last)
    for row,col in crossing:
        i,k=int(row),int(col)
        edges=np.r_[a[i,k],knots[first[i,k]:last[i,k]],b[i,k]]
        gaps=np.diff(edges)
        z=(edges[1:]+edges[:-1])[:,None]/2+gaps[:,None]*nodes/2
        points=np.broadcast_to(center[i:i+1],(z.size,center.shape[1])).copy()
        points[:,k]=z.ravel()
        v=fn(points)[:,k].reshape(len(gaps),4,-1)
        avg[i,k]=np.einsum('u,uqc,q->c',gaps,v,weights,optimize=False)/(b[i,k]-a[i,k])
    return avg,len(crossing)


def both_controls(world,qm,qp,h):
    qm,qp=(np.asarray(x,dtype=REAL) for x in (qm,qp))
    h=REAL(h);t=np.asarray(world.t,dtype=REAL);s=np.asarray(world.read_t,dtype=REAL)
    n=len(world.phi)
    gx=world.chart_base
    three=raw(gx,qm,qp,h,[0,1,3])
    m,_,md=target(gx,qm,qp,h)
    mr,_,_=target(world.quad_base,qm,qp,h);ell=primitive(world,mr)
    st=[world.state(np.asarray(x,float)) for x in (qm,qp)]
    branches=[z['branch'] for z in st]
    if branches[0]!=branches[1]:
        return dict(regular=False,branches=branches)
    if branches[0]=='full_raw_Cartesian_branch':
        if any(np.any(z['coeff']) for z in st):raise ValueError('the raw branch changed a control')
        zero=np.zeros_like(st[0]['coeff'])
        return dict(regular=True,coeff=(zero,zero,zero),branches=branches,detail=dict(all_zero=True))
    if branches[0]!='represented_C3_preparation_positive_C2_speed':raise ValueError('unexpected positive-clock branch')
    grids=[Septic(t,z) for z in (three.lo,three.hi,three.d)]
    labels=np.broadcast_to(s[:,None],(len(s),n))
    vel=[z.at(labels,1) for z in grids]
    chi=bump(s,1)[:,None]
    roots=[root(s,vel[i],chi,u[-1],st[i]['height_nodes']) for i,u in enumerate((ell.lo,ell.hi))]
    al,ar=(entry[0] for entry in roots)
    vl,wl=speed(al,vel[0],chi);vr,wr=speed(ar,vel[1],chi)
    normal=(wl+wr)/(vl+vr)[...,None]
    alpha=integral(s,normal[:,:,2]*chi)[-1]
    if np.any(alpha<=0):raise ValueError('nonpositive divided difference in the actual height equation')
    da=(ell.d[-1]-integral(s,np.sum(normal*vel[2],axis=2))[-1])/alpha
    dv=np.sum(normal*vel[2],axis=2)+normal[:,:,2]*chi*da
    V=Pair(vl,vr,dv);C=Pair(*(integral(s,o) for o in (vl,vr,dv)))
    k=ell[-1]/C[-1];V=V*k;C=C*k
    left=Clock(s,V.lo,ell.lo);right=Clock(s,V.hi,ell.hi)
    l,r=left.T,right.T
    idx,j=left.i,left.j;u=left.u
    dvleft=V.d[idx,j];change=V.d[idx+1,j]-dvleft
    fixed=C.d[idx,j]+left.h*(dvleft*u+change*primitive_smooth(u))
    def right_v(tau,order):
        cell=np.clip(np.searchsorted(s,tau,side='right')-1,0,len(s)-2)
        jj=np.broadcast_to(np.arange(n),cell.shape)
        hs=s[cell+1]-s[cell];w=(tau-s[cell])/hs
        a=V.hi[cell,jj];b=V.hi[cell+1,jj]-a
        if order==0:return (a+b*smooth(w))[...,None]
        if order==1:return (b*smooth_prime(w)/hs)[...,None]
        return (b*smooth_second(w)/hs**2)[...,None]
    av,changed=quadrature_mean(lambda x:right_v(x,0),s,l,r)
    if np.any(av<=0):raise ValueError('positive finite secant inverse lost its Euclidean speed')
    dt=(ell.d[:,None]-fixed)/av[...,0];dt[[0,-1]]=0
    ag,_=quadrature_mean(lambda x:right_v(x,1),s,l,r)
    gg,_=quadrature_mean(lambda x:right_v(x,2),s,l,r)
    vv=Pair(left.value,right.value,dvleft+change*smooth(u)+ag[...,0]*dt)
    vg=Pair(left.grad,right.grad,change*smooth_prime(u)/left.h+gg[...,0]*dt)
    dr=m[:,None]/vv;ddr=(md[:,None]-vg*dr*dr)/vv
    # The actual C3 bump boundaries are source knots in the original fixed work table.
    from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
    bound=np.unique(np.r_[t, REAL(T0)/8,7*REAL(T0)/8])
    pre=[];nr=0
    for order in range(3):
        def full(z,derivative):
            y=grids[1].at(z,derivative)
            y[:,:,2]+=ar*bump(z,derivative)
            return y
        av,ncross=quadrature_mean(lambda z:full(z,order+1),bound,l,r)
        nr+=ncross
        lv=grids[0].at(l,order);lv[:,:,2]+=al*bump(l,order)
        df=grids[2].at(l,order);df[:,:,2]+=da*bump(l,order)
        pre.append(Pair(lv,full(r,order),df+av*dt[...,None]))
    triple=(pre[0],pre[1]*dr[...,None],pre[2]*dr[...,None]*dr[...,None]+pre[1]*ddr[...,None])
    out=[]
    for label in ('lo','hi','d'):
        arr=np.stack([getattr(z,label) for z in triple])-getattr(three,label)
        arr[:,t>=world.cut]=0;arr[:,0]=0;out.append(angular_coeff(arr))
    return dict(regular=True,coeff=tuple(out),branches=branches,
        detail=dict(positive_height_root_halfwidth=[float(x[1]/2) for x in roots],
                    height_root_residual=[float(x[2]) for x in roots],
                    left_and_right_root_parameter_difference=[float(np.max(abs(rs[0]-ss['height_nodes'])))
                               for rs,ss in zip(roots,st,strict=True)],
                    coefficient_endpoint_relative=[relative(np.stack((x.real,x.imag)),np.stack((y['coeff'].real,y['coeff'].imag))) for x,y in zip(out[:2],st,strict=True)],
                    speed_crossings=changed,cartesian_crossing_reads=nr,
                    measured_material_clock_changes=[left.i,right.i],root_secant_slope_lower=float(alpha.min())))


def physical_secant(reader,minus,plus,h,control,selected,actual_rows):
    w=reader.world;g=reader.grid
    if selected['t_pin']!=aid(g.t) or selected['phi_pin']!=aid(g.phi):
        raise ValueError('selected operands are on other material labels')
    lo,hi=map(lambda q:np.asarray(q,dtype=REAL),(minus,plus))
    if not control['regular']:return dict(regular=False,reason='changed registered full-circle branch')
    m,D,_=target(g,lo,hi,REAL(h))
    F=raw(g,lo,hi,REAL(h))
    center=w.anchor_field(g)
    # Use the identical fixed physical center. Evaluate only the raw parameter
    # increments to avoid subtracting two nearby raw world positions.
    zero=raw(g,np.asarray(w.anchor,dtype=REAL),np.asarray(w.anchor,dtype=REAL),REAL(1))
    base=w.state(w.anchor)['coeff']
    a,b,c=control['coeff']
    changes=Pair(evaluate_table(w.t,a-base,g),evaluate_table(w.t,b-base,g),evaluate_table(w.t,c,g))
    F=F-pair(zero.lo)+pair(center['physical'])+changes
    rows=material_rows(g.t,F,m,D,selected)
    comparisons=[]
    for x,endpoint,out,mv,Dv,baseline in zip((minus,plus),(F.lo,F.hi),(rows.lo,rows.hi),
                (m.lo,m.hi),(D.lo,D.hi),actual_rows,strict=True):
        actual=reader.field(x)
        comparisons.append(dict(row_relative=relative(out,baseline),
            physical_seven_relative=[relative(jj,nn) for jj,nn in zip(endpoint,actual['physical'],strict=True)],
            metric_relative=[relative(mv,actual['m']),relative(Dv,actual['D'])]))
    return dict(regular=True,rows=[np.asarray(x,float) for x in (rows.lo,rows.hi)],
                secant=np.asarray(rows.d,float),endpoint_comparisons=comparisons)
