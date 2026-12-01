"""Certify both cubic roots on the real octic ground graph from complex continuation and rational interpolation."""
import argparse
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from time import monotonic_ns
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import Data,mids,ser,signed
from r935_complex_parameter_disks_for_the_octic_ground_and_its_regular_cubic_works import (
    pair,real_family,disk,magnitudes,isolate)
from r935_rational_bernstein_ranges_and_cauchy_remainders_for_the_octic_parameter_interval import matrices,bound
from r935_the_actual_cubic_work_coefficients_across_the_returned_octic_rectangle import work


def run(cfg,source,ends,out):
    t0=monotonic_ns();exc_io=0;cost={}
    doc=dict(identity=cfg['identity'],source=cfg['source'],parameter_disks=[],nodes=[],interpolations=[],
             two_simple_cubic_roots_on_whole_graph=False,finite_qualification=False)
    def io(fn):
        nonlocal exc_io
        t=monotonic_ns()
        try:return fn()
        finally:exc_io+=monotonic_ns()-t
    def pay(key,call):
        b=monotonic_ns();i=exc_io
        try:return call()
        finally:
            val=cost.setdefault(key,[0,0]);val[0]+=1;val[1]+=monotonic_ns()-b-(exc_io-i)
    def save():
        total=monotonic_ns()-t0-exc_io;doc['exclusive_science_ns']=total
        doc['costs']={**cost,'other current scientific operations':[1,total-sum(v[1] for v in cost.values())]}
        def write():
            a=out/'summary.tmp';a.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n');a.replace(out/'summary.json')
        io(write)
    def say(*what):io(lambda:print(*what,flush=True))
    io(lambda:out.mkdir(parents=True,exist_ok=True));save()
    try:
        old=io(lambda:json.loads(source.read_text()))
        if old['exclusive_science_ns']!=cfg['source']['fee'] or old['source']['metric']!=cfg['source']['metric']:
            raise ValueError('wrong original real ground graph')
        f=pay('original five analytic norm rows and current high-precision profile',lambda:real_family(old,cfg))
        B,D=f.range;mean=Q(old['sigma']);sources={}
        if not any(q['unique_normalized_ground_graph'] and q['positive_ground'] and pair(q['d'])==D for q in old['strips']):
            raise ValueError('the true original ground must exist on the entire d interval')
        def add_source(key,rows,name):
            d=sources.setdefault(key,{})
            for r in rows:
                if r.get('cubic_coefficient') in ('mean','traceless'):
                    d[r['cubic_coefficient']]=(pair(r['bounds']),name)
        h=old['selected_strip']
        if not (pair(h['d'])[0]<=mids(D)<=pair(h['d'])[1]):raise ValueError('central node not contained in the paid strip')
        add_source((Q(0),),h['work_records'],'original proved central strip')
        for j,p in enumerate(ends):
            s=io(lambda p=p:json.loads(p.read_text()));z=cfg['end_sources'][j]
            if (s['exclusive_science_ns']!=z['fee'] or s['source']['artifact']!=cfg['source']['artifact']
                or s['task']!=('left','right')[j] or pair(s['d'])!=(D[j],D[j])):
                raise ValueError('not the independently received fifth job at this true d face')
            add_source((Q(2*j-1),),s.get('field_progress',[]),z['sha256'])
        doc['earlier_end_costs_not_added']=[z['fee'] for z in cfg['end_sources']]
        homogeneous=None;fallback=None
        for R in cfg['complex_radius_multipliers']:
            for factor in cfg['width_factors']:
                current={};doc['parameter_disks'].append(current)
                def checkpoint(v):current.update(v);save()
                try:
                    rec,data=pay('transfer five existing norms and test the complex implicit ground map',
                                 lambda:disk(f,old,Q(R),Q(factor),checkpoint))
                    if data and fallback is None:fallback=(current,data)
                    if rec.get('analytic_ground_disk'):
                        homogeneous=current,data;break
                except (ValueError,ArithmeticError) as e:current['error']=repr(e);save()
            if homogeneous is not None:break
        if homogeneous is None and fallback is None:
            doc['status']='no expanded complex operator disk was certified';return
        dim=1 if homogeneous is not None else 2
        receipt,data=homogeneous or fallback
        report=[]
        def emit(name,explicit,errors):
            report.append(dict(coefficient=name,bounds=explicit,meridian_errors=errors));save()
        receipt['complex_work_steps']=report
        ub=pay('absolute cubic work bound on the verified complex disk product',lambda:magnitudes(receipt,data,mean,emit))
        doc.update(complex_absolute_bounds=ub,interpolation_dimension=dim)
        rd=Q(receipt['radius_multiple']);rb=(Q(receipt['b_radius'])-abs(Q(receipt['b_center'])-mids(B)))/((B[1]-B[0])/2)
        if rd<=1 or (dim==2 and rb<=1):raise ValueError('the contour must enclose the entire normalized real interval')
        db=pair(old['full_box_gradients']['0']);mem={}
        for degree in cfg['interpolation_degrees']:
            xs,_,_=matrices(degree,cfg['bernstein_subdivision'])
            for key in product(xs,repeat=dim):
                if key in mem:continue
                di=mids(D)+(D[1]-D[0])/2*key[-1];row=dict(coordinates=ser(key),d=str(di),coefficients={},newton=[])
                doc['nodes'].append(row)
                collected={k:v[0] for k,v in sources.get(key,{}).items()} if dim==1 else {}
                for k,v in (sources.get(key,{}) if dim==1 else {}).items():
                    row['coefficients'][k]=dict(bounds=ser(v[0]),restored=v[1])
                if len(collected)<2:
                    def logstep(x):row['newton'].append(x);save()
                    if dim==1:
                        bx=pay('contract a new real graph node using the original positive ground slope',
                               lambda:isolate(f,B,di,db,cfg['newton_steps'],logstep))
                    else:
                        bx0=mids(B)+(B[1]-B[0])/2*key[0];bx=bx0,bx0
                    row['b']=ser(bx)
                    plan=pay('normalized meridian parameters at the new rational interpolation node',
                             lambda:Data(f,bx,(di,di)))
                    V,A=pay('normalized primary meridian at this node',plan.ground)
                    for name,P in [('mean',(mean,mean,Q(1))),('traceless',(Q(1),Q(-1),Q(0)))]:
                        if name in collected:continue
                        def evaluate():
                            W,i=plan.responses([V],1,P,2)
                            return work(plan,V,A,W,i,P)
                        val=pay('new cubic integral at this specific rational parameter node',evaluate)
                        row['coefficients'][name]=dict(bounds=ser(val),errors={str(k):v.err[-1] for k,v in plan.inv.items() if v.err})
                        collected[name]=val;save()
                mem[key]=collected;save()
                say('CUBIC_PARAMETER_NODE',dim,ser(key),{k:ser(v) for k,v in collected.items()})
            iv={};stage=dict(degree=degree,coefficient_bounds={});doc['interpolations'].append(stage)
            for name in ('mean','traceless'):
                ranges={key:v[name] for key,v in mem.items()}
                v,info=pay('Bernstein real range and complex Cauchy interpolation error',
                    lambda:bound(ranges,degree,cfg['bernstein_subdivision'],Q(ub[name]),rb,rd,dim))
                iv[name]=v;stage['coefficient_bounds'][name]=dict(bounds=ser(v),**info)
            v=iv['traceless']
            if signed(v):
                u=[-x/y for x in iv['mean'] for y in v];u=min(u),max(u)
                stage['q_squared']=ser(u)
                if 0<u[0]<=u[1]<mean*mean:
                    from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN
                    q=Box.bounds(*u).sqrt()
                    doc.update(two_simple_cubic_roots_on_whole_graph=True,d=ser(D),q_squared=ser(u),
                               positive_q=ser((Q(q.a,DEN),Q(q.b,DEN))))
                    save();say('TWO_CUBIC_ROOTS_ON_EVERY_TRUE_OCTIC_GROUND',ser(D),doc['positive_q']);break
            save();say('CUBIC_COVERAGE_AT_DEGREE',degree,{k:ser(v) for k,v in iv.items()})
        doc['status']='all completed original-graph interpolations returned'
    except Exception as e:
        doc.update(status='interrupted with verified subresults retained',error=repr(e));raise
    finally:save();say('COMPLEX_OCTIC_GRAPH_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','left','right','out'):p.add_argument('--'+k,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),v.source,[v.left,v.right],v.out)
