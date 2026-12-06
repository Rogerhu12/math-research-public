"""Certify only the residual mixed-resolution initial cells, with their genuine bounded-field bearings."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_evaluate_the_last_bounded_cartesian_spindle_field_in_its_actual_bearing_and_trace_the_remaining_initial_focal_enclosure_widths as point
probe,p,I,one=point.probe,point.p,point.I,point.one
coeff=[Q(1)]
for k in range(1,13):
    coeff.append(coeff[-1]*Q((2*k-1)**2,2*k*(2*k+1)))


class PhysicalTensor(probe.Tensor):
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
            q=u.sq();f=p.bound(coeff[-1])
            for c0 in reversed(coeff[:-1]):f=p.bound(c0)+q*f
            main=u*f
            tail=point.power(u,27)/(one-q)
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
                v=point.joint.intersection(v,hull)
                for _ in range(order):v=v*self.factor
                lower[d,ii]=np.minimum(lower[d,ii],v.l);upper[d,ii]=np.maximum(upper[d,ii],v.h)
        if np.any(lower>upper):raise ArithmeticError("The true Cartesian bearing lost every control segment")
        return [I(lo,hi) for lo,hi in zip(lower,upper)]


def cover(cfg,src,out,test,n,unused):
    tic=time.perf_counter()
    pack=json.loads((src/'remaining-initial-focal-physical-subrectangles.json').read_text())
    old=pack['residual_new_children']+pack['untested_from_previous']
    if sum(len(v['failed']) for v in pack['residual_new_children'])!=391838 or sum(len(v['failed']) for v in pack['untested_from_previous'])!=229:
        raise ArithmeticError("The last mixed partition changed")
    def measure(group):
        return sum(((Q(v['z'][1])-Q(v['z'][0]))*len(v['failed'])/v['sectors'] for v in group),Q())
    def split(group):
        rows=[]
        for p0 in group:
            l,r=map(Q,p0['z']);m=(l+r)/2
            ids=np.asarray(p0['failed'],int);fine=(2*ids[:,None]+np.arange(2)).ravel().tolist()
            for aa,bb in ((l,m),(m,r)):
                rows.append(dict(z=[str(aa),str(bb)],sectors=2*p0['sectors'],failed=fine))
        return rows
    def combine(group):
        accum={}
        for p0 in group:
            key=(Q(p0['z'][0]),Q(p0['z'][1]),p0['sectors'])
            accum.setdefault(key,[]).extend(p0['failed'])
        packed=[]
        for (l,r,s),ids in sorted(accum.items()):
            if len(set(ids))!=len(ids) or min(ids)<0 or max(ids)>=s:raise ArithmeticError("Malformed residual cover")
            packed.append(dict(z=[str(l),str(r)],sectors=s,failed=sorted(ids)))
        return packed
    original=measure(old);current=combine(old);rounds=[];wrong=[]
    total=0
    for layer in range(4):
        if layer:
            if 4*sum(len(p0['failed']) for p0 in current)>cfg['focal_region_budget']-total:break
            current=combine(split(current))
        incoming=measure(current);rest=[];count=passed=neg_goal=neg_nec=0;lo=np.inf
        for k,p0 in enumerate(current):
            z0,z1=map(Q,p0['z']);ids=np.asarray(p0['failed'],int);remaining=[]
            for ii in np.array_split(ids,max(1,(len(ids)+511)//512)):
                v=test(z0,z1,ii,p0['sectors'],False)
                L,H=v['low'],v['high']
                if not np.isfinite(L).all() or not np.isfinite(H).all() or np.any(L>H):raise ArithmeticError("Invalid signed focal enclosure")
                remaining.extend(map(int,ii[L<=0]));passed+=int(np.sum(L>0));count+=len(ii);lo=min(lo,float(L.min()))
                neg_goal+=int(np.sum(H<0))
                bad=ii[v['excluded_at_required']]
                if len(bad):wrong.append(dict(z=p0['z'],sectors=p0['sectors'],ids=bad.tolist()));neg_nec+=len(bad)
            if remaining:rest.append(dict(z=p0['z'],sectors=p0['sectors'],failed=remaining))
            if k%90==0:print('REGISTERED_PHYSICAL_TENSOR_REGION_PROGRESS',layer,k,count,passed,neg_nec,flush=True)
        total+=count;current=rest;left=measure(rest)
        if passed+sum(len(p0['failed']) for p0 in rest)!=count or not Q(0)<=left<=incoming:raise ArithmeticError("A signed rectangle was lost")
        rounds.append(dict(layer=layer,examined=count,passed=passed,unresolved=count-passed,worst_lower=lo,
                           negative_sufficient=neg_goal,negative_necessary=neg_nec,remaining_area=str(left),
                           fraction_input_area_closed=float(1-left/original)))
        (out/'remaining-mixed-resolution-initial-focal-cells-after-physical-Cartesian-bearing.json').write_text(json.dumps(current))
        (out/'summary.json').write_text(json.dumps(dict(rounds=rounds,actual_negative_necessary=wrong,seconds_after_setup=time.perf_counter()-tic)))
        print('REGISTERED_PHYSICAL_TENSOR_REGION_ROUND',json.dumps(rounds[-1]),flush=True)
        if not current or neg_nec:break


if __name__=='__main__':
    probe.Tensor=PhysicalTensor
    probe.main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]),cover)
