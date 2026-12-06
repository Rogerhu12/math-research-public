"""Evaluate both frozen and stopped live support at the same certified angle, before multiplying by transition derivatives."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
from flint import arb
import r940_recenter_the_original_biquintic_material_inverse_at_the_actual_normal_and_height_of_each_unresolved_focal_witness as rec

probe,joint,p,I = rec.probe,rec.joint,rec.p,rec.I
one = I(1)
old_frozen=probe.centered.TightFrozen
old_signed=probe.TwoEndedSigned
station_values=[]
stats=dict(frozen_queries=0,frozen_pieces=0,station_queries=0,station_axis_checks=0)


class PointFrozen(old_frozen):
    def __init__(self, data, div):
        super().__init__(data,div)
        tab=p.Table.hermite(data)
        P=tab.knots[-1]
        factor=p.arf(p.aq(P)/(2*arb.pi()))
        self.org_cos=self.cos[::div]
        self.org_sin=self.sin[::div]
        self.fractions=np.array([float(v/P) for v in tab.knots])
        self.org_size=len(tab.polys)
        spans=[r-l for l,r in zip(tab.knots,tab.knots[1:])]
        self.arc=p.join([p.arf(2*arb.pi()*p.aq(d/P)) for d in spans])
        pol=[[],[],[]]
        for v,d in zip(tab.polys,spans):
            dv=p.coeff.cert.derivative(v,d)
            dd=p.coeff.cert.elevate(p.coeff.cert.derivative(dv,d),5)
            pol[0].append([p.bound(w) for w in v])
            pol[1].append([factor*p.bound(w) for w in dv])
            pol[2].append([p.bound(w)+factor.sq()*p.bound(q) for w,q in zip(v,dd)])
        self.pol=[I(np.array([[float(v.l) for v in row] for row in slot]),np.array([[float(v.h) for v in row] for row in slot])) for slot in pol]

    def read(self,x,y):
        old=super().read(x,y)
        mid=np.arctan2(y.mid(),x.mid())/(2*np.pi)
        rr=np.stack([np.arctan2(Y,X)/(2*np.pi) for X in (x.l,x.h) for Y in (y.l,y.h)])
        unwrapped=mid+(rr-mid+.5)%1-.5
        def ix(v):
            k=np.floor(v);return k.astype(int)*self.org_size+np.searchsorted(self.fractions,v-k,side='right')-1
        lo=ix(unwrapped.min(axis=0));hi=ix(unwrapped.max(axis=0))
        for _ in range(7):
            left=lo%self.org_size;right=(hi+1)%self.org_size
            lc,ls=self.org_cos[left],self.org_sin[left]
            rc,rs=self.org_cos[right],self.org_sin[right]
            a=lc*y-ls*x;b=x*rs-y*rc
            cross=lc*rs-ls*rc
            if np.any(hi-lo+1>self.org_size//4):return old
            if np.all((a.l>=0)&(b.l>=0)&(cross.l>0)):break
            lo-=(a.l<0)|(cross.l<=0);hi+=(b.l<0)|(cross.l<=0)
        else:return old
        nn=(x.sq()+y.sq()).sqrt()
        lows=np.full((3,len(mid)),np.inf)
        highs=-lows.copy()
        for step in range(int((hi-lo).max())+1):
            site=np.flatnonzero(lo+step<=hi)
            cell=(lo[site]+step)%self.org_size
            cs,sn=self.org_cos[cell],self.org_sin[cell]
            t=(cs*y[site]-sn*x[site])/nn[site]
            c=(cs*x[site]+sn*y[site])/nn[site]
            # On the queried cell the true angular offset is nonnegative and acute.
            # Reject a cell only if it cannot contain any represented direction.
            ok=(t.h>=0)&(t.l<=self.arc[cell].h)&(c.h>0)
            site,cell=site[ok],cell[ok]
            if not len(site):continue
            cut=t[ok]
            ss=I(np.maximum(0.,cut.l),np.minimum(cut.h,self.arc[cell].h))
            if np.any(ss.h>=.25):return old
            ss2=ss.sq()
            asin_lo=ss*(one+ss2*(I(1)/6+3*ss2/40))
            # Positive asin series, all remaining coefficients bounded by 1.
            angle=I(asin_lo.l,(asin_lo+ss*ss2*ss2*ss2/(one-ss2)).h)
            frac=angle/self.arc[cell]
            sel=(frac.l<=1.)&(frac.h>=0.)
            site,cell=site[sel],cell[sel]
            if not len(site):continue
            tloc=I(np.maximum(0,frac.l[sel]),np.minimum(1,frac.h[sel]))[:,None]
            for j,pol in enumerate(self.pol):
                q=pol[cell]
                for k in range(q.l.shape[1]-1):q=q[:,:-1]+tloc*(q[:,1:]-q[:,:-1])
                lows[j,site]=np.minimum(lows[j,site],q.l[:,0]);highs[j,site]=np.maximum(highs[j,site],q.h[:,0])
            stats['frozen_pieces']+=len(site)
        if np.any(lows>highs):raise ArithmeticError("A certified angle lost every frozen polynomial")
        stats['frozen_queries']+=len(mid)
        return [joint.intersection(v,I(L,H)) for v,L,H in zip(old,lows,highs)]


class Paired(old_signed):
    def __init__(self,raw,i,frozen,source):
        super().__init__(raw,i,frozen,source)
        self.curve=frozen
        self.i=i
        self.station=p.bound(station_values[i])
        self.table=rec.old_direction.last
        if not isinstance(self.table,rec.Direct):raise ArithmeticError("The original Cartesian donor is unavailable")
        for k in (0,1):
            actual=self.table.axis(self.station,k)[0]-frozen.axes[k]
            stored=self.table.signed[i]['axes'][k]
            self.table.signed[i]['axes'][k]=joint.intersection(stored,actual)
            stats['station_axis_checks']+=1

    def read(self,x,y):
        old=super().read(x,y)
        frozen=self.curve.read(x,y)
        actual=self.table.direction(self.station,x,y)
        stats['station_queries']+=len(x.l)
        return [joint.intersection(v,actual[k]-f) for v,k,f in zip(old,(0,3,5),frozen)]


def representatives(cfg,src,out,test,n,unused):
    old=json.loads((src/'exact-points-after-true-biquintic-inversion.json').read_text())
    data=json.loads((src/'signed-focal-representative-centers-and-directional-subcells.json').read_text())
    lookup={(a['row'],a['sector']):a for a in data}
    selected=[a for a in old['rows'] if a['new'][0]<=0<=a['new'][1]]
    if len(selected)!=16:raise ArithmeticError("The sixteen incoming point intervals changed")
    rows=[]
    for i in sorted(set(a['row'] for a in selected)):
        group=[a for a in selected if a['row']==i]
        l,u=map(Q,lookup[i,group[0]['angle']]['z'])
        mid=(l+u)/2
        ids=np.array([a['angle'] for a in group])
        actual=test(mid,mid,ids,n,True)
        for k,orig in enumerate(group):
            before=orig['new']
            lo=max(before[0],float(actual['low'][k]))
            hi=min(before[1],float(actual['high'][k]))
            if lo>hi:raise ArithmeticError("The new and previous same-point focal intervals are disjoint")
            rows.append(dict(row=i,angle=orig['angle'],before=before,after=[lo,hi],negative_necessary=bool(actual['excluded_at_required'][k])))
        print('REGISTERED_PAIRED_STATION_ROW',json.dumps(rows[-1]),flush=True)
    table=rec.old_direction.last
    report=dict(rows=rows,remaining=sum(v['after'][0]<=0<=v['after'][1] for v in rows),
                positive=sum(v['after'][0]>0 for v in rows),negative_necessary=sum(v['negative_necessary'] for v in rows),
                diagnostics=stats,inverse_queries=table.calls,inverse_cache_hits=table.hits,candidate_native_cells=table.pairs)
    (out/'sixteen-focal-determinants-with-paired-true-station-and-frozen-angle.json').write_text(json.dumps(report,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_PAIRED_EXACT_DONOR_POINTS',json.dumps(report),flush=True)


def main(cfg,src,out):
    meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    z=p.q(meta['domain_lo'])
    widths=[p.q(meta['normalized_d']),*[p.q(v[0]) for v in meta['released_options']['clocks']]]
    station_values[:]=[z+Q(3,2)*d for d in widths]
    probe.centered.TightFrozen=PointFrozen
    probe.TwoEndedSigned=Paired
    probe.LiveNative=rec.Direct
    joint.native_quadratic=rec.point_quadratic
    probe.main(cfg,src,out,representatives)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
