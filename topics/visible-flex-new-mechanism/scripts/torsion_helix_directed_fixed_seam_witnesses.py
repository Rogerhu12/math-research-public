"""Restore only feedback-selected points to test the two fixed physical seams and their first intrinsic jet."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import time

import numpy as np
import torsion_helix_true_graft_directed_shoulder_curvature as d


def interval(x):
    return [str(d.lo(x)),str(d.hi(x))]


class Witness:
    def __init__(self,geom,s,u):
        self.g=geom;self.s=s;self.u=u;self.points={}
    def at(self,idx):
        idx=int(idx)
        if idx in self.points:return self.points[idx]
        g=self.g;t=(d.dy(self.s[idx])/g.f.h)%4
        value=d.dy(self.u[idx]);sign=1 if value>=0 else -1
        options=[w for w in (g.inner,g.w) if float(w)==abs(self.u[idx])]
        if len(options)!=1:raise ValueError('Nominated physical row is not on the protected/outer rim')
        u=sign*options[0];U=d.aq(u);p,T,N,B,k,_=g.f.frame(t,t)
        P=d.add(p,d.mul(U,B));normal=d.mul(1/((1+U**2).sqrt()),d.add(N,d.mul(U,T)))
        seed=d.mid(d.add(P,d.mul(d.aq(g.f.r),normal)))
        S0,g0,_,_=g.soft.query(P,seed,False)
        S0=d.iv(max(-g.E,d.lo(S0)),min(g.E,d.hi(S0)))
        if abs(u)==g.inner:
            X=P;n=normal;z=d.aq(0)
            gz=d.dot(g0,N);den=d.iv(max(g.m,d.lo(gz)),d.hi(gz))
            jump=k*d.aq((-60+6*g.bias)/((g.w-g.inner)**3*(1+g.inner**2)))*S0/den
        else:
            low=-g.E/g.m;high=-low
            for _ in range(5):
                center=(low+high)/2;X=d.add(P,d.mul(d.aq(center),N))
                field,_,_,_=g.soft.query(X,seed,False)
                maxder=d.hi(d.norm(g0))+2*max(abs(low),abs(high))
                step=d.aq(center)-field/d.iv(g.m,maxder)
                low,high=max(low,d.lo(step)),min(high,d.hi(step))
                if low>high:raise ArithmeticError('Empty outer true column Newton bracket')
            z=d.iv(low,high);X=d.add(P,d.mul(z,N))
            _,n,_,_=g.soft.query(X,seed,False);jump=None
        data=dict(id=idx,s=str(d.dy(self.s[idx])),u=str(u),z=interval(z),
                  kappa=interval(k),entropy_at_P=interval(S0),jump=None if jump is None else interval(jump))
        self.points[idx]=(X,n,data);return self.points[idx]

    def chord(self,source,target):
        X,n,a=self.at(source);Y,_,b=self.at(target)
        delta=d.sub(Y,X);length=d.norm(delta);dot=d.dot(n,delta)
        low=max(Q(0),d.lo(dot.abs_lower()));U=None
        if low>0:
            U=d.hi(length)**2*d.hi(d.norm(n))/(2*low)
        world=U;column=None
        u,v=Q(a['u']),Q(b['u'])
        if a['s']==b['s'] and abs(u)==self.g.inner and abs(v)==self.g.w and u*v>0:
            zl,zr=map(Q,b['z'])
            if zl>0 or zr<0:
                colfac=d.hi(d.aq(1+u*u).sqrt())
                column=max(colfac*((v-u)**2+h*h)/(2*abs(h)) for h in (zl,zr))
                U=column if U is None else min(U,column)
        return dict(source=a['id'],target=b['id'],source_label=[a['s'],a['u']],target_label=[b['s'],b['u']],
                    chord_length=interval(length),abs_normal_numerator_lower=str(low),
                    normal_length=interval(d.norm(n)),world_reach_upper=None if world is None else str(world),
                    exact_column_upper=None if column is None else str(column),reach_upper=None if U is None else str(U),
                    excludes_all_interpolations_with_these_two_fixed_seams=bool(U is not None and 10*U<self.g.Dlower))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in (*d.NAMES,'jet-return','addresses','output'):p.add_argument('--'+name,required=True)
    p.add_argument('--precision',type=int,default=176);o=p.parse_args();beg=time.perf_counter_ns()
    paths={name:getattr(o,name.replace('-','_')) for name in (*d.NAMES,'jet-return')}
    planned=json.loads(Path(o.addresses).read_text())
    if set(planned)!=set(paths) or any(d.sha(path)!=planned[k] for k,path in paths.items()):
        raise ValueError('Actual inputs differ from the release manifest')
    jet=json.loads(Path(paths['jet-return']).read_text())
    if jet['inputs']!={k:planned[j] for k,j in [('cloud','cloud'),('shoulder_return','shoulder-return'),('graft','graft-return'),('shoulder','shoulder-seed')]}:
        raise ValueError('Wrong physical nomination source')
    geom,ss,_,_=d.geometry(paths,0,o.precision,12)
    with np.load(paths['shoulder-seed'],allow_pickle=False) as z:
        test=Witness(geom,z['s'],z['u'])
    out=Path(o.output);out.mkdir(parents=True,exist_ok=True)
    R=dict(input_sha256=planned,true_protected_D_lower=str(geom.Dlower),chords=[],jets=[],
           all_interpolations_thickness_excluded=False,full_longitudinal_action_excluded=False)
    def save():
        R['science_ns']=time.perf_counter_ns()-beg
        R['unique_physical_points']=len(test.points);R['new_addressed_Gibbs_queries']=geom.soft.count
        R['point_enclosures']=[v[2] for _,v in sorted(test.points.items())]
        (out/'return.json').write_text(json.dumps(R,sort_keys=True,separators=(',',':'))+'\n')
    save()
    nominees=jet['fixed_rim_federer']
    pairs={tuple(map(int,r['addresses'])) for r in nominees['all_oriented_classes']+nominees['paired_true_column_sources']}
    for a,b in sorted(pairs):
        # The source/target distinction matters. The predictor's four classes include both directions.
        if not 0<=a<len(test.s) or not 0<=b<len(test.s) or a==b:raise ValueError('Invalid chord nominee')
        row=test.chord(a,b);R['chords'].append(row)
        R['all_interpolations_thickness_excluded']|=row['excludes_all_interpolations_with_these_two_fixed_seams']
        save()
    for r in jet['rows']:
        rec=r['extreme_witnesses']
        ids=[int(e['index']) for e in rec]
        if len(ids)!=2 or any(not 0<=i<len(test.s) for i in ids):raise ValueError('Invalid two jet nominees')
        items=[test.at(i)[2] for i in ids]
        if any(abs(Q(e['u']))!=geom.inner or (1 if Q(e['u'])>0 else -1)!=r['sign'] for e in items):
            raise ValueError('Compared intrinsic jets do not belong to one protected rim')
        A,B=[[Q(z) for z in e['jump']] for e in items]
        disjoint=(A[1]<B[0] or B[1]<A[0])
        R['jets'].append(dict(sign=r['sign'],ids=ids,jumps=[e['jump'] for e in items],strictly_incompatible=disjoint))
        R['full_longitudinal_action_excluded']|=disjoint
        save()
    R['scope']='The thickness gate covers every C2 interpolant preserving the same fixed positions and tangent planes. A transverse jet mismatch concerns the actual static profile and the full group of true shifts. It does not exclude a moving-image realization or a changed outer seam.'
    save();print('TRUE_FIXED_SEAMS_RETURN '+json.dumps(R,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
