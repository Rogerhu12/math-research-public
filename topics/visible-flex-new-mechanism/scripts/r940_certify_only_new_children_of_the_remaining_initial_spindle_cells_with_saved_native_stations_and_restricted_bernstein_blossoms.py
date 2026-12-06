"""Use saved native enclosures on new directional subdivisions of the residual initial curvature domain."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_tighten_the_five_actual_stopped_shoulder_support_curves_at_every_half_knot_and_verify_the_remaining_initial_curvature_cells as previous

p,I,one,probe=previous.p,previous.I,previous.one,previous.probe
station_archive=None


class SavedStation(previous.original_signed):
    def __init__(self,raw,i,frozen,source):
        super().__init__(raw,i,frozen,source)
        table=previous.rec.old_direction.last
        co,si,order,_,_=previous.interleave_original_and_half(p.Table.hermite(source))
        if len(order)!=2*self.size:raise ArithmeticError('Station control counts differ')
        self.cos,self.sin,self.approx,self.size=co,si,order,len(order)
        def entry(tag):
            a,b=(station_archive[f'station_{i}_{tag}_{v}'] for v in ('lower','upper'))
            if len(a)!=self.size or a.shape!=b.shape or not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)) or np.any(a>b):
                raise ArithmeticError('Invalid saved directed station enclosure')
            return I(a.copy(),b.copy())
        self.anchor=[entry('node_h'),entry('node_phi')]
        self.values=[entry('arc_h'),entry('arc_phi'),entry('arc_forcing')]
        cap=station_archive[f'station_{i}_axes']
        for k in (0,1):
            table.signed[i]['axes'][k]=previous.joint.intersection(table.signed[i]['axes'][k],I(cap[k,0],cap[k,1]))
        for key,row in zip(('vn','pn'),self.anchor):
            table.signed[i][key]=I(min(float(table.signed[i][key].h),float(row.absup().max())))


def restricted_hull(controls,z):
    # Multiaffinity supplies the Bernstein controls on the actual query subinterval.
    lo=I(z.l);hi=I(z.h)
    result=[]
    for count in range(len(controls)):
        row=list(controls)
        for t in [lo]*(len(controls)-1-count)+[hi]*count:
            complement=one-t
            row=[complement*x+t*y for x,y in zip(row,row[1:])]
        result.append(row[0])
    return I(np.minimum.reduce([a.l for a in result]),np.maximum.reduce([a.h for a in result]))

class ContractedTensor(probe.Tensor):
    def read(self,X,l,r):
        key=(l,r)
        if not hasattr(self,'last_radius') or self.last_radius!=key:
            raw=self.radial(l,r)
            self.cardinal=[]
            ids=np.arange(self.angular)
            for i,C in enumerate(raw):
                a,b,c,d=[C[(ids+k)%self.angular] for k in (-1,0,1,2)]
                self.cardinal.extend([[(a+4*b+c)/6,(2*b+c)/3,(b+2*c)/3,(b+4*c+d)/6],
                                      [(c-a)/2,c-b,(d-b)/2],[a-2*b+c,b-2*c+d]][:3-i])
            self.last_radius=key
        c,s=self.c[::self.div],self.s[::self.div]
        x,y=X[:,0],X[:,1]
        arcs=probe.phys.midpoint_arc(x,y,c,s)
        norm=(x.sq()+y.sq()).sqrt()
        span=one/self.factor
        lower=np.full((6,len(x.l),3),np.inf);upper=-lower.copy()
        for a in range(arcs.shape[1]):
            cell=arcs[:,a]
            st=(c[cell]*y-s[cell]*x)/norm
            ct=(c[cell]*x+s[cell]*y)/norm
            idx=np.flatnonzero((ct.h>0)&(st.h>=0)&(st.l<=span.h))
            if not len(idx):continue
            u=I(np.maximum(0.,st.l[idx]),np.minimum(st.h[idx],span.h))
            if u.h.max()>=.95:raise ArithmeticError("Unresolved compact-field angular sector")
            q=u.sq();f=p.bound(previous.parent.coeff[-1])
            for c0 in reversed(previous.parent.coeff[:-1]):f=p.bound(c0)+q*f
            main=u*f
            tail=previous.point.power(u,27)/(one-q)
            frac=self.factor*I(main.l,(main+tail).h)
            take=(frac.l<=1)&(frac.h>=0)
            ii=idx[take];jj=cell[ii]
            if not len(ii):continue
            z=I(np.maximum(0,frac.l[take]),np.minimum(1,frac.h[take]))[:,None]
            for d,(row,order) in enumerate(zip(self.cardinal,(0,1,2,0,1,0))):
                controls=[a0[jj] for a0 in row]
                val=controls
                for k in range(len(val)-1):val=[m+z*(n-m) for m,n in zip(val,val[1:])]
                v=val[0]
                # All true Bernstein basis functions are nonnegative and sum to one.
                hull=I(np.minimum.reduce([m.l for m in controls]),np.maximum.reduce([m.h for m in controls]))
                v=previous.joint.intersection(v,previous.joint.intersection(hull,restricted_hull(controls,z)))
                for _ in range(order):v=v*self.factor
                lower[d,ii]=np.minimum(lower[d,ii],v.l);upper[d,ii]=np.maximum(upper[d,ii],v.h)
        if np.any(lower>upper):raise ArithmeticError("The true Cartesian bearing lost every control segment")
        return [I(lo,hi) for lo,hi in zip(lower,upper)]



def measure(rows):
    return sum(((Q(row['z'][1])-Q(row['z'][0]))*len(row['failed'])/row['sectors'] for row in rows),Q())


def combine(rows):
    groups={}
    for row in rows:
        if not row['failed']:continue
        a,b=map(Q,row['z']);n=row['sectors']
        group=groups.setdefault((a,b,n),[]);group.extend(row['failed'])
    result=[]
    for (a,b,n),ids in sorted(groups.items()):
        if min(ids)<0 or max(ids)>=n or len(set(ids))!=len(ids):raise ArithmeticError('Invalid residual sector partition')
        result.append(dict(z=[str(a),str(b)],sectors=n,failed=sorted(ids)))
    return result


def certify(cfg,src,out,test,n,discard):
    rows=combine(json.loads((src/'unresolved-initial-spindle-rectangles-after-paired-half-knot-contraction.json').read_text()))
    reference=Q(4845961495553969283797427857522900689,43556142965880123323311949751266331066368)
    if measure(rows)!=reference or sum(len(v['failed']) for v in rows)!=638607:
        raise ArithmeticError('The incoming residual support measure or count changed')
    start=time.perf_counter();total=0;logs=[];witness=[]
    for level in range(cfg['subdivision_limit']):
        if not rows:break
        before=measure(rows);old_count=sum(len(v['failed']) for v in rows)
        rest=[];count=passed=0;testing=0;cut_z=cut_phi=0
        worst=np.inf;negative=0
        def snapshot(unprocessed,finished):
            left=combine(rest+unprocessed);rem=measure(left)
            if not 0<=rem<=before:raise ArithmeticError('An enclosure stage enlarged the residual measure')
            info=dict(level=level,completed_level=finished,children_examined=count,children_passed=passed,directed_evaluations=testing,
                      height_first_rows=cut_z,angle_first_rows=cut_phi,goal_negative=negative,necessary_negative=len(witness),
                      smallest_lower=None if not np.isfinite(worst) else worst,remaining_cells=sum(len(v['failed']) for v in left),
                      remaining_measure=str(rem),fraction_incoming_closed=float(1-rem/reference),seconds=time.perf_counter()-start)
            (out/'remaining-initial-spindle-after-adaptive-directional-sectors.json').write_text(json.dumps(left))
            (out/'summary.json').write_text(json.dumps(dict(rounds=logs+[info],necessary_witnesses=witness,station_nodes_reused=5*4096),allow_nan=False))
            return left,info
        for ix,row in enumerate(rows):
            a,b=map(Q,row['z']);m=(a+b)/2;sector=row['sectors'];ids=np.array(row['failed'],int)
            cache={}
            def evaluate(lo,hi,sec,ii):
                nonlocal testing
                seen=cache.setdefault((lo,hi,sec),{})
                missing=np.array([int(s) for s in ii if int(s) not in seen],int)
                if len(missing):
                    v=test(lo,hi,missing,sec,False)
                    for k,L,U,bad in zip(missing,v['low'],v['high'],v['excluded_at_required']):
                        if not np.isfinite(L) or not np.isfinite(U) or L>U:raise ArithmeticError('Invalid directed pencil')
                        seen[int(k)]=(float(L),float(U),bool(bad))
                        if bad:witness.append(dict(z=[str(lo),str(hi)],sectors=sec,sector=int(k),upper=float(U)))
                    testing+=len(missing)
                return [seen[int(s)] for s in ii]
            if len(ids)>=24:
                probe_ids=ids[np.unique(np.linspace(0,len(ids)-1,5,dtype=int))]
                ztest=evaluate(a,m,sector,probe_ids)+evaluate(m,b,sector,probe_ids)
                atest=evaluate(a,b,sector*2,(2*probe_ids[:,None]+np.arange(2)).ravel())
                def score(array):
                    return sum(q[0]>0 for q in array),float(np.mean([q[0] for q in array]))
                vertical=score(ztest)>=score(atest)
            else:
                vertical=float(b-a)*sector>.30
            if vertical:
                partitions=[(a,m,sector,ids),(m,b,sector,ids)];cut_z+=1
            else:
                partitions=[(a,b,sector*2,(2*ids[:,None]+np.arange(2)).ravel())];cut_phi+=1
            for l,r,ns,ii in partitions:
                bad=[]
                for off in range(0,len(ii),512):
                    jj=ii[off:off+512];recs=evaluate(l,r,ns,jj)
                    for k,(L,U,nec) in zip(jj,recs):
                        count+=1;worst=min(worst,L);negative+=int(U<0)
                        if L>0:passed+=1
                        else:bad.append(int(k))
                if bad:rest.append(dict(z=[str(l),str(r)],sectors=ns,failed=bad))
            if ix%180==0:print('REGISTERED_DIRECTIONAL_FOCAL_PROGRESS',level,ix,count,passed,flush=True)
            if (ix+1)%120==0 or witness:
                _,info=snapshot(rows[ix+1:],False)
                if witness or total+testing>=cfg['additional_cell_limit'] or time.perf_counter()-start>=cfg['wall_limit_seconds']:
                    print('REGISTERED_DIRECTIONAL_FOCAL_PARTIAL',json.dumps(info),flush=True)
                    return
        rows,info=snapshot([],True)
        if count!=2*old_count or count!=passed+sum(len(v['failed']) for v in rows):raise ArithmeticError('A new child is missing')
        logs.append(info);total+=testing
        print('REGISTERED_DIRECTIONAL_FOCAL_ROUND',json.dumps(info),flush=True)
        if witness or total>=cfg['additional_cell_limit'] or time.perf_counter()-start>=cfg['wall_limit_seconds']:break


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3])
    probe.Tensor=ContractedTensor
    probe.LiveNative=previous.NativeStations
    probe.TwoEndedSigned=SavedStation
    probe.angular=previous.cached_angles
    with np.load(src/'five-stopped-physical-support-intervals-at-every-true-twice-refined-station-knot.npz') as original:
        station_archive={k:original[k] for k in original.files}
    probe.main(cfg,src,out,certify)
