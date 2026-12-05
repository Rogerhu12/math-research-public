"""Certify phase stability of the true native lower metric and the marked waist chord change."""
from fractions import Fraction as Q
from bisect import bisect_right
from math import comb,isqrt
from pathlib import Path
from types import SimpleNamespace
import json
import sys
import time
import numpy as np
from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import I,UP,DOWN,controls2,stack


def between(q,bits=128):
    n=isqrt((q.numerator << (2*bits))//q.denominator)
    return Q(n,1<<bits),Q(n+1,1<<bits)


def exact_waist(w):
    n=w.count;period=Q(float(w.angle[-1]))-Q(float(w.angle[0]))
    if n%4:raise ValueError('Four quarter-turn material labels must exist')
    knots=[Q(float(z)) for z in w.angle]
    pts=[];locations=[]
    for i in range(4):
        u=knots[0]+(i*period/4-knots[0])%period
        j=bisect_right(knots,u)-1;d=knots[j+1]-knots[j];v=(u-knots[j])/d
        def point(axis):
            y,t,k=[Q(float(x)) for x in w.table[0,j,0,:,axis]]
            z,b,h=[Q(float(x)) for x in w.table[0,(j+1)%n,0,:,axis]]
            row=[y,y+d*t/5,y+2*d*t/5+d*d*k/20,z-2*d*b/5+d*d*h/20,z-d*b/5,z]
            while len(row)>1:row=[(1-v)*x+v*y for x,y in zip(row,row[1:])]
            return row[0]
        pts.append([point(axis) for axis in range(3)])
        locations.append(dict(cell=j,fraction=str(v)))
    chord=lambda i,j:sum((u-v)**2 for u,v in zip(pts[i],pts[j]))
    c,d=sorted([chord(0,2),chord(1,3)])
    lower=(between(d)[0]-between(c)[1])/2
    bound=Q(356055,100000)
    return dict(every_component_rational=True,actual_material_locations=locations,points=[[str(v) for v in p] for p in pts],
                chord_squares=list(map(str,(c,d))),marked_quotient_lower=str(lower),lower_float=float(lower),
                target=str(3*bound/10),strictly_exceeds_three_tenths_D_upper=lower>3*bound/10)


def gram_product(a,b):
    """Bernstein coefficients of a dot b, with an outward absolute error budget for every angular cell."""
    p=a.mid();v=b.mid()
    def sizes(a,mid):
        rad=UP(np.maximum(abs(mid-a.l),abs(mid-a.h))).max(axis=(0,1,3))
        bound=UP(abs(mid).max(axis=(0,1,3)))
        return I(rad),I(bound)
    er,ma=sizes(a,p);es,mb=sizes(b,v)
    # Each coefficient is a convex combination of <=36 three-term dot products.
    # Two rounded weights, five dot operations, their scaling and <=36 additions
    # have a total standard gamma bound below 2^-40 in normal arithmetic. The
    # absolute unit in that last budget also dominates underflow of these terms.
    error=(3*(ma*es+mb*er+er*es)+I(2.**-40)*(1+3*ma*mb)).h
    pr,pa=p.shape[:2];vr,va=v.shape[:2]
    prod=np.zeros((pr+vr-1,pa+va-1,p.shape[2]))
    for i in range(pr):
        for j in range(vr):
            wr=comb(pr-1,i)*comb(vr-1,j)/comb(pr+vr-2,i+j)
            for l in range(pa):
                for k in range(va):
                    wt=wr*comb(pa-1,l)*comb(va-1,k)/comb(pa+va-2,l+k)
                    prod[i+j,l+k]+=wt*np.einsum('nd,nd->n',p[i,l],v[j,k],optimize=False)
    if not np.all(np.isfinite(prod)) or not np.all(np.isfinite(error)):
        raise ValueError('Bernstein dot product is not finite')
    out=I(DOWN(prod-error),UP(prod+error))
    for axis in (0,1):
        t=I(np.moveaxis(out.l,axis,0),np.moveaxis(out.h,axis,0))
        while t.l.shape[0]<11:
            n=len(t.l)
            alpha=I(np.arange(1,n)) / I(n)
            alpha=alpha[:,None,None]
            mid=alpha*t[:-1]+(I(1)-alpha)*t[1:]
            t=I(np.concatenate((t.l[:1],mid.l,t.l[-1:])),np.concatenate((t.h[:1],mid.h,t.h[-1:])))
        out=I(np.moveaxis(t.l,0,axis),np.moveaxis(t.h,0,axis))
    return out


def partial(c,t):
    row=c;left=[row[0]]
    while row.l.shape[0]>1:
        row=(I(1)-t)*row[:-1]+t*row[1:];left.append(row[0])
    return stack(left)


def quarter_targets(w):
    knots=[Q(float(z)) for z in w.angle];p=knots[-1]-knots[0]
    idx=[];ts=[]
    for x in knots[:-1]:
        y=knots[0]+(x-knots[0]+p/4)%p
        j=bisect_right(knots,y)-1
        idx.append(j);ts.append(float((y-knots[j])/(knots[j+1]-knots[j])))
    t=np.array(ts)[:,None]
    return np.array(idx,dtype=int),I(DOWN(t),UP(t))


def nodal_probe(w,i,stop,target):
    if w.grid[i]>stop:return None
    T=w.table[i,:,1,0];U=w.table[i,:,0,1];nn=w.count
    j,v=target;end=(j+1)%nn
    from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import controls
    L=(I(w.angle[j+1])-I(w.angle[j]))[:,None]
    def poly(k):
        left=[I(w.table[i,j,k,a]) for a in range(3)]
        right=[I(w.table[i,end,k,a]) for a in range(3)]
        if k==0:
            right[0]=right[0]-left[0];left[0]=I(np.zeros_like(left[0].l))
        return controls(left,right,L)
    def value(c):
        while c.l.shape[0]>1:c=(I(1)-v)*c[:-1]+v*c[1:]
        return c[0]
    pos=poly(0);nu=value(5*(pos[1:]-pos[:-1])/L);nt=value(poly(1))
    def dot(a,c):return a[:,0]*c[:,0]+a[:,1]*c[:,1]+a[:,2]*c[:,2]
    t,u=I(T),I(U);g00,g01,g11=dot(t,t),dot(t,u),dot(u,u)
    d00=dot(nt,nt)-g00;d01=dot(nt,nu)-g01;d11=dot(nu,nu)-g11
    la=g00.sqrt();lb=g01/la;lc=(g11-lb.sq()).sqrt()
    a=d00/la.sq();b=(d01/la-lb*a)/lc;c=(d11-2*lb*lc*b-lb.sq()*a)/lc.sq()
    trace=(a+c)/2;diff=(a-c)/2
    radial=(diff.sq()+b.sq()).sqrt()
    low=np.maximum(0,np.maximum(trace.l,-trace.h))
    upper=UP(trace.absup()+radial.h);lower=DOWN(low+radial.l)
    j=int(np.argmax(lower))
    return dict(points=nn,radial_index=int(i),worst_material_angle=j,strict_lower=float(lower[j]),all_nodes_upper=float(upper.max()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);o=cfg['native_phase']
    m=json.loads((src/o['json']).read_text())
    with np.load(src/o['npz']) as data:
        table=np.moveaxis(data['native_nodes'],3,2)
        w=SimpleNamespace(table=table,grid=data['native_rad'],angle=data['native_grid'],count=table.shape[1])
    start=time.perf_counter();r=exact_waist(w);stop=float(m['domain_lower_material'])
    if abs(stop-.045)>1e-12:raise ValueError('Wrong retained lower material collar')
    print('REGISTERED_LOWER_PHASE_WAIST',json.dumps(r),flush=True)
    (out/'exact-four-waist-labels.json').write_text(json.dumps(r))
    targets=quarter_targets(w)
    data=[];nodes=[];area=I(0)
    for i in np.flatnonzero(w.grid[:-1]<stop):
        ss,st,tt=[(np.full(11,np.inf),np.full(11,-np.inf)) for _ in range(3)]
        for start_angle in range(0,w.count,o['chunk']):
            ids=np.arange(start_angle,min(w.count,start_angle+o['chunk']))
            c,ref,ds,du=controls2(w,i,ids)
            T=5*(c[1:]-c[:-1])/ds
            U=5*(c[:,1:]-c[:,:-1])/du
            for a,b,stat in ((T,T,ss),(T,U,st),(U,U,tt)):
                g=gram_product(a,b)
                if stop<w.grid[i+1]:g=partial(g,(I(stop)-I(w.grid[i]))/ds)
                stat[0][:]=np.minimum(stat[0],g.l.min(axis=(1,2)))
                stat[1][:]=np.maximum(stat[1],g.h.max(axis=(1,2)))
        aa=I(ss[0]);bb=I(tt[0]);ab=(aa*bb).sqrt()
        cross=I(np.maximum(abs(st[0]),abs(st[1])))/ab
        if np.any(cross.h>=1) or np.any(aa.l<=0) or np.any(bb.l<=0):
            raise ArithmeticError('No positive common metric minorant')
        us=(I(ss[1])-I(ss[0]))/aa;ut=(I(tt[1])-I(tt[0]))/bb
        uc=(I(st[1])-I(st[0]))/ab
        upper=((I(np.maximum(us.h,ut.h))+uc)/(I(1)-cross)).h
        upper=float(upper.max())
        ga=I(ss[0].min(),ss[1].max());gb=I(tt[0].min(),tt[1].max());gc=I(st[0].min(),st[1].max())
        dz=I(min(stop,float(w.grid[i+1])))-I(float(w.grid[i]))
        area=area+dz*(I(w.angle[-1])-I(w.angle[0]))*(ga*gb-gc.sq()).sqrt()
        data.append(dict(interval=[float(w.grid[i]),min(stop,float(w.grid[i+1]))],
                         azimuth_cells=w.count,normalized_spectral_upper=upper,passes=upper<=1e-6))
        nodes.append(nodal_probe(w,i,stop,targets))
        with (out/'native-phase-radial-cells.jsonl').open('a') as handle:
            handle.write(json.dumps(dict(cell=data[-1],nodes=nodes[-1]))+'\n')
    report=dict(seconds=time.perf_counter()-start,native_shape=list(w.table.shape),material_upper=stop,
        exact_target_cells_evaluated=True,marked_waist=r,lower_native_half_collar_area=[float(area.l),float(area.h)],
        quarter_turn_node_checks=nodes,all_phase_whole_cells=data,whole_cells=sum(x['azimuth_cells'] for x in data),
        global_all_phase_upper=max(x['normalized_spectral_upper'] for x in data),maximum_quarter_turn_node_lower=max(x['strict_lower'] for x in nodes),
        maximum_quarter_turn_node_upper=max(x['all_nodes_upper'] for x in nodes))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_LOWER_PHASE',json.dumps({k:v for k,v in report.items() if k not in ('quarter_turn_node_checks','all_phase_whole_cells')}),flush=True)
if __name__=='__main__':main()
