"""Evaluate the physical Cartesian control field on each true bearing before the last spindle maps."""
from pathlib import Path
import json
import sys
import numpy as np
from fractions import Fraction as Q
import r940_evaluate_the_shared_frozen_angular_polynomials_and_true_stopped_donor_curves_at_the_same_directed_normal_in_the_last_initial_focal_witnesses as paired
probe,rec,joint,p,I=paired.probe,paired.rec,paired.joint,paired.p,paired.I
one=I(1)
base_tensor=probe.Tensor
record=[]
tensor_queries=0
tensor_rows=[]


def widths(rows):
    return [float(np.max(x.h-x.l)) for x in rows]


class DirectionalTensor(base_tensor):
    def read(self,X,l,r):
        global tensor_queries
        before=super().read(X,l,r)
        raw=self.radial(l,r)
        x,y=X[:,0],X[:,1]
        c,s=self.c[::self.div],self.s[::self.div]
        arcs=probe.phys.midpoint_arc(x,y,c,s)
        n=(x.sq()+y.sq()).sqrt()
        span=one/self.factor
        lower=np.full((6,len(x.l),3),np.inf)
        upper=-lower.copy()
        for ai in range(arcs.shape[1]):
            cell=arcs[:,ai]
            sn=(c[cell]*y-s[cell]*x)/n
            cs=(c[cell]*x+s[cell]*y)/n
            ok=(cs.h>0)&(sn.h>=0)&(sn.l<=span.h)
            if not np.any(ok):continue
            j=np.flatnonzero(ok)
            u=I(np.maximum(0.,sn.l[j]),np.minimum(span.h,sn.h[j]))
            if np.any(u.h>=.95):raise ArithmeticError("The angular cardinal cubic spans too large an arc")
            u2=u.sq()
            # Positive Taylor coefficients of asin. The next terms are bounded
            # by u^(2m+3)/(1-u^2), since each remaining coefficient is below one.
            v=u
            f=Q(1)
            for k in range(1,13):
                f*=Q((2*k-1)**2,2*k*(2*k+1))
                v=v+p.bound(f)*power(u,2*k+1)
            tail=power(u,27)/(one-u2)
            frac=I(v.l,(v+tail).h)*self.factor
            keep=(frac.l<=1)&(frac.h>=0)
            if not np.any(keep):continue
            j=j[keep];cell=cell[j]
            frac=I(np.maximum(0.,frac.l[keep]),np.minimum(1.,frac.h[keep]))[:,None]
            band=0
            for i,C in enumerate(raw):
                a,b,c0,d=[C[(cell+k)%self.angular] for k in (-1,0,1,2)]
                controls=[[(a+4*b+c0)/6,(2*b+c0)/3,(b+2*c0)/3,(b+4*c0+d)/6],
                          [(c0-a)/2,c0-b,(d-b)/2],[a-2*b+c0,b-2*c0+d]]
                for k in range(3-i):
                    z=controls[k]
                    for _ in range(len(z)-1):z=[v+frac*(w-v) for v,w in zip(z,z[1:])]
                    val=z[0]
                    for _ in range(k):val=val*self.factor
                    lower[band,j]=np.minimum(lower[band,j],val.l)
                    upper[band,j]=np.maximum(upper[band,j],val.h)
                    band+=1
        if np.any(lower>upper):raise ArithmeticError("A true Cartesian control point lost its cubic angular sector")
        after=[joint.intersection(v,I(a,b)) for v,a,b in zip(before,lower,upper)]
        tensor_rows.append(dict(height=[str(l),str(r)],points=len(x.l),before=widths(before),after=widths(after)))
        tensor_queries+=len(x.l)
        return after


def power(x,k):
    out=one
    while k:
        if k%2:out=out*x
        x=x.sq()
        k//=2
    return out


def sizes(state):
    X,T,N,II=state
    return dict(point=widths([X])[0],tangents=widths(T),normal=widths([N])[0],correction_II=widths(II))


def trace_maps():
    def wrap(fn,name):
        def observed(state,*args,**kw):
            old=sizes(state)
            out=fn(state,*args,**kw)
            active=out[-1] if name=='local_rank_one' else 1
            if active:
                record.append(dict(stage=name,before=old,after=sizes(out[0]),gram=widths(out[1])))
            return out
        return observed
    probe.rank.bounded_displacement=wrap(probe.rank.bounded_displacement,'bounded_cartesian')
    probe.rank.radial_frame=wrap(probe.rank.radial_frame,'radial_speed')
    probe.compact_rank_one=wrap(probe.compact_rank_one,'local_rank_one')
    old=probe.two_sided
    def final(state,gram,factor,H,*args,**kw):
        out=old(state,gram,factor,H,*args,**kw)
        record.append(dict(stage='focal_determinant',state=sizes(state),gram=widths(gram),factor=widths([factor])[0],support=widths(H),det=widths([out[3]])[0]))
        return out
    probe.two_sided=final


def evaluate(cfg,src,out,test,n,unused):
    before=json.loads((src/'sixteen-focal-determinants-with-paired-true-station-and-frozen-angle.json').read_text())
    raw=json.loads((src/'signed-focal-representative-centers-and-directional-subcells.json').read_text())
    lookup={(d['row'],d['sector']):d for d in raw}
    rows=[]
    for i in sorted(set(d['row'] for d in before['rows'])):
        group=[d for d in before['rows'] if d['row']==i and d['after'][0]<=0<=d['after'][1]]
        if not group:continue
        l,r=map(Q,lookup[i,group[0]['angle']]['z'])
        ids=np.array([d['angle'] for d in group])
        record.clear();tensor_rows.clear()
        actual=test((l+r)/2,(l+r)/2,ids,n,True)
        partial=[]
        for k,d in enumerate(group):
            a=max(float(d['after'][0]),actual['low'][k]);b=min(float(d['after'][1]),actual['high'][k])
            if a>b:raise ArithmeticError("The propagated intervals disagree on this material point")
            partial.append(dict(angle=d['angle'],old=d['after'],new=[float(a),float(b)],negative_necessary=bool(actual['excluded_at_required'][k])))
        row=dict(row=i,points=partial,cartesian_angular_widths=tensor_rows.copy(),true_map_widths=record.copy())
        rows.append(row)
        print('REGISTERED_ACTUAL_BEARING_ROW',i,json.dumps(partial),flush=True)
    point=[p0 for r in rows for p0 in r['points']]
    report=dict(rows=rows,positive=sum(d['new'][0]>0 for d in point),unresolved=sum(d['new'][0]<=0<=d['new'][1] for d in point),negative_necessary=sum(d['negative_necessary'] for d in point),cartesian_bearing_queries=tensor_queries)
    (out/'per-map-directed-widths-and-actual-Cartesian-control-bearings.json').write_text(json.dumps(report,allow_nan=False))
    (out/'summary.json').write_text(json.dumps({k:v for k,v in report.items() if k!='rows'}))
    print('REGISTERED_CARTESIAN_BEARING_COUNTS',json.dumps({k:v for k,v in report.items() if k!='rows'}),flush=True)


def main(cfg,src,out):
    meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    z=p.q(meta['domain_lo'])
    d=[p.q(meta['normalized_d']),*[p.q(v[0]) for v in meta['released_options']['clocks']]]
    paired.station_values[:]=[z+Q(3,2)*a for a in d]
    probe.centered.TightFrozen=paired.PointFrozen;probe.TwoEndedSigned=paired.Paired
    probe.LiveNative=rec.Direct;joint.native_quadratic=rec.point_quadratic
    probe.Tensor=DirectionalTensor
    trace_maps()
    probe.main(cfg,src,out,evaluate)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
