"""Independently evaluate both complete signed R862 shapes and their divided difference."""
import numpy as np
from r851_native_paid_book import aid
from r862_single_synchronized_world_tensor import ORD
from r862_whole_positive_root_and_clock_finite_secant import angular, poly, evaluate, synchronize
from r862_finite_secant_of_every_physical_row import Pair, pair, material_rows
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0

LD=np.longdouble


def norm(x):
    a=np.asarray(x,dtype=LD)
    return float(np.sqrt(np.sum(a*a,dtype=LD)))


def relative(a,b):
    return norm(a-b)/max(norm(a),norm(b),1.)


def exp_pair(grid,minus,plus,step):
    m=np.asarray(minus,dtype=LD);p=np.asarray(plus,dtype=LD)
    b=np.asarray(grid,dtype=LD)
    mid=b@((m+p)/2);half=b@((p-m)/2)
    return Pair(np.exp(mid-half),np.exp(mid+half),np.exp(mid)*np.sinh(half)/step)


def target(grid,minus,plus,step):
    count=grid.parent.stage['design']+1
    um,vm=minus[-2*count:].reshape(2,-1)
    up,vp=plus[-2*count:].reshape(2,-1)
    m=exp_pair(grid.dt,um,up,step)
    d=exp_pair(grid.dt,vm,vp,step)
    log=np.asarray(grid.dlog,dtype=LD)
    du=Pair(log@um,log@up,log@(up-um)/(2*step))
    return m*grid.m,d*grid.D,m*(grid.md+du*grid.m)


def raw(grid,minus,plus,step,orders=None):
    count=grid.parent.stage['design']+1
    old=grid.base if orders is None else grid.base[orders]
    center=np.array(old,dtype=LD);change=np.zeros_like(center)
    nz=np.flatnonzero((minus[:-2*count]!=0)|(plus[:-2*count]!=0))
    for k in nz:
        direction=grid.linear(grid.tags[k])
        if orders is not None:direction=direction[orders]
        mid=(minus[k]+plus[k])/2
        dif=(plus[k]-minus[k])/(2*step)
        if mid:center+=mid*np.asarray(direction,dtype=LD)
        if dif:change+=dif*np.asarray(direction,dtype=LD)
    return Pair(center-step*change,center+step*change,change)


def primitive(world,m):
    t=np.asarray(world.read_t,dtype=LD);h=np.diff(t);inside=t[1:]<=T0
    # The central reference quadrature normalization in the installed model is binary64.
    hd=np.diff(world.read_t);m0=world.quad_base.m
    fac=float(world.target.length)/np.sum((hd*(m0[1:]+m0[:-1])/2)[inside])
    def integ(a):
        ds=h*(a[1:]+a[:-1])/2
        ds[inside]*=fac
        return np.r_[LD(0),np.cumsum(ds)][world.iout]
    return Pair(*(integ(a) for a in (m.lo,m.hi,m.d)))


def evaluate_table(t,coeff,grid):
    t=np.asarray(t,dtype=LD)
    x=np.broadcast_to(np.asarray(grid.t,dtype=LD)[:,None],(len(grid.t),len(grid.phi)))
    derivatives={}
    for p in sorted(set(j for i,j in ORD)):
        wp=poly(t,angular(coeff,grid.phi,p))
        for i,j in ORD:
            if j==p:derivatives[i,j]=evaluate(t,wp,x,i)
    return np.stack([derivatives[dd] for dd in ORD])


def clock_controls(world,minus,plus,step):
    h=LD(step);lo=np.asarray(minus,dtype=LD);hi=np.asarray(plus,dtype=LD)
    states=[world.state(q) for q in (minus,plus)]
    branches=[x['branch'] for x in states]
    if len(set(branches))!=1:
        return dict(regular=False,reason='different_positive_root_branches',branches=branches)
    if branches[0]=='full_raw_Cartesian_branch':
        # This branch fixes every correction coefficient to zero for the whole ring.
        if any(np.any(z['coeff']) for z in states):raise ArithmeticError('nonzero fallback control')
        return dict(regular=True,branches=branches,coeff=tuple(np.zeros_like(states[0]['coeff']) for _ in range(3)),
                    detail=dict(raw_fallback=True))
    if branches[0]!='represented_positive_height_and_synchronized_material_clock':
        raise ValueError('unknown complete-ring source branch')
    g=world.chart_base
    m,_,md=target(g,lo,hi,h)
    qm,_,_=target(world.quad_base,lo,hi,h)
    out,detail=synchronize(world.t,world.phi,world.read_t,raw(g,lo,hi,h,[0,1,3]),m,md,
                           primitive(world,qm),states,h,world.cut)
    detail['fourier_endpoint_absolute_difference']=[
        float(np.max(np.abs(c-n['coeff']))) for c,n in zip(out[:2],states,strict=True)]
    return dict(regular=True,branches=branches,coeff=out,detail=detail)


def endpoint_rows(reader,minus,plus,step,control,selected,expected):
    world=reader.world;g=reader.grid;h=LD(step)
    if selected['t_pin']!=aid(g.t) or selected['phi_pin']!=aid(g.phi):
        raise ValueError('signed observations and physical selectors have different material labels')
    lo=np.asarray(minus,dtype=LD);hi=np.asarray(plus,dtype=LD)
    m,D,_=target(g,lo,hi,h)
    F=raw(g,lo,hi,h)
    if world.seam_anchor in (aid(minus),aid(plus)):
        # The native anchor uses only the previous stage's tables. Ordinary signed probes
        # on either side never equal the vector around which they are centered.
        return dict(regular=False,reason='one_endpoint_is_the_exact_prolongation_anchor')
    old=np.zeros_like(F.lo)
    for row in world.offset:
        old+=row['factor']*evaluate_table(row['t'],row['coeff'],g)
    parts=tuple(evaluate_table(world.t,c,g) for c in control['coeff'])
    F=F+pair(old)+Pair(*parts)
    rows=material_rows(g.t,F,m,D,selected)
    diagnostics=[]
    for i,(q,payload,r) in enumerate(zip((minus,plus),(F.lo,F.hi),(rows.lo,rows.hi),strict=True)):
        native=reader.field(q)
        if native['chart']!=control['branches'][i]:raise ValueError('different native field branch')
        fields=[relative(z,old) for z,old in zip(payload,native['physical'],strict=True)]
        diagnostics.append(dict(world_jet_relative=fields,
            maximum_by_jet=[float(np.max(abs(z-old))) for z,old in zip(payload,native['physical'],strict=True)],
            row_relative=relative(r,expected[i]),row_l2=norm(r-expected[i]),
            target_relative=[relative(x,y) for x,y in zip(((m.lo,m.hi)[i],(D.lo,D.hi)[i]),
                                                             (native['m'],native['D']),strict=True)]))
    return dict(regular=True,secant=np.asarray(rows.d,dtype=float),endpoint_rows=[np.asarray(r,dtype=float) for r in (rows.lo,rows.hi)],
                endpoint_comparison=diagnostics,t_pin=selected['t_pin'],phi_pin=selected['phi_pin'])
