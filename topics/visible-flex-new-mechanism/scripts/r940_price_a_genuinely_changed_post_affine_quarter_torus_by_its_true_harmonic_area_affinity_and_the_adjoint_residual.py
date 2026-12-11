"""Enclose the intrinsic affinity and period windows on the new physical quartic torus.

The binding selects either an accepted nonzero postaffine clock or a saved
nonzero bounded-quadratic clock. No registered material approximation enters.
"""
from concurrent.futures import ThreadPoolExecutor,as_completed
from fractions import Fraction
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
import move_the_true_harmonic_and_affinity_rows_of_the_actual_quarter_torus as affine
import bounded_world_jets_of_the_quarter_torus as local
import directed_primal_adjoint_integrals_on_the_actual_torus as integrator
from retained_quarter_change_for_the_adjoint_test_forms import ID,ZIP,MODE,BOUNDED_REPORT,BOUNDED_FIELD,BOUNDED_BANK

OUT='the_marked_periods_and_true_primal_adjoint_affinity_intervals_on_the_newly_changed_quarter_torus.json'


def exact(x):
    return Fraction.from_float(float(x))


def interpolate(t,nodes,fields,den):
    if t==1:return fields[-1].astype(object)*Fraction(1,int(den))
    if t==0:return fields[0].astype(object)*Fraction(1,int(den))
    j=int(np.clip(np.searchsorted(nodes,float(t),side='right')-1,0,len(nodes)-2))
    z=(t-exact(nodes[j]))/(exact(nodes[j+1])-exact(nodes[j]))
    if not 0<=z<=1:raise ArithmeticError('clock interval')
    return (fields[j].astype(object)*(1-z)+fields[j+1].astype(object)*z)*Fraction(1,int(den))


def aq(q):
    q=Fraction(q);return arb(q.numerator)/q.denominator


def window(x):
    if x==0:return [0.,0.]
    lo=np.nextafter(float(x.lower()),-np.inf);hi=np.nextafter(float(x.upper()),np.inf)
    if not (arb(lo)<=x.lower() and arb(hi)>=x.upper()):raise ArithmeticError('bad binary outward coefficient')
    return [lo,hi]


def reopen(p):
    read=lambda n:json.loads((p/n).read_text())
    W=affine.State(p,parent_identity=(ID,ZIP));m=read(affine.OUT)
    if not m['finished'] or m['source']!=W.hash or m['reference']!=W.view['reference_sha']:raise ArithmeticError('unverified five-dimensional parent')
    if m['selected'] is not None:
        with np.load(p/affine.PAR,allow_pickle=False) as z:
            if str(z['world'])!=W.hash or str(z['target'])!=W.view['reference_sha'] or not np.array_equal(z['knots'],W.nodes):raise ArithmeticError('physical affine clock identity')
            W.old=z['coefficients'].copy()
    shape=(len(W.nodes),local.NF,3)
    if MODE=='affine':
        if m['selected'] is None:raise ArithmeticError('no new physical affine field')
        return W,np.zeros(shape,np.int64),dict(affine_selection=m['selected'])
    if MODE!='bounded':raise ValueError('unspecified world')
    r=read(BOUNDED_REPORT)
    if not r['finished'] or r['base_world']!=W.hash or r['target']!=W.view['reference_sha']:raise ArithmeticError('incomplete bounded world')
    k=r['selected']
    if k is not None:
        with np.load(p/BOUNDED_FIELD,allow_pickle=False) as z:
            if not np.array_equal(z['old_affine'],W.old) or not np.array_equal(z['knots'],W.nodes) or int(z['denominator'])!=affine.parent.DEN:raise ArithmeticError('changed retained world')
            field=z['fields'].copy()
    else:
        # Price a real, independently witnessed nonzero world even if it fell
        # short of admission. Its numerical and directed results stay separate.
        valid=[i for i,z in enumerate(r['trials']) if z['marks']['valid'] and 'sides' in z]
        if not valid:raise ArithmeticError('no nonzero witnessed physical field')
        k=min(valid,key=lambda i:(not r['trials'][i].get('complete_spectrum',False),max(r['trials'][i]['sides']),-r['trials'][i]['divisor']))
        row=r['trials'][k]
        with np.load(p/BOUNDED_BANK,allow_pickle=False) as z:
            if not np.array_equal(z['old_affine'],W.old) or not np.array_equal(z['knots'],W.nodes):raise ArithmeticError('changed spatial bank')
            ix=np.flatnonzero(z['numbers']==row['proposal'])
            if len(ix)!=1:raise ArithmeticError('missing finite world coefficient field')
            field=np.rint(z['fields'][ix[0]]/row['divisor']).astype(np.int64)
    if field.shape!=shape or not np.any(field):raise ArithmeticError('independent physical move is zero')
    return W,field,dict(affine_selection=m['selected'],bounded_shape=k,admitted=r['selected'] is not None,
                        endpoint=r['trials'][k]['marks'],spectral_window=r['trials'][k]['sides'])


def prepared(W,field,i,basis):
    t=exact(W.M.ts[i]);maps=W.M.g['maps']
    pole=interpolate(t,maps['knots'],maps['centers'],int(maps['denominator']))
    c0=interpolate(t,W.bn,W.base,W.bd)
    c1=interpolate(t,W.nodes,W.old[:,W.nm:],affine.parent.DEN)
    P=np.eye(3,dtype=int)+sum((q*(a.astype(object)*Fraction(1,16)) for q,a in zip(c0,W.atoms)),np.zeros((3,3),object))
    Q=np.eye(3,dtype=int)+sum((q*a.astype(np.int64).astype(object) for q,a in zip(c1,affine.op.E)),np.zeros((3,3),object))
    directed=lambda v:np.array([aq(x) for x in v.flat],object).reshape(v.shape)
    A=affine.aff.directed_cholesky(directed(P))@affine.aff.directed_cholesky(directed(Q))
    C=interpolate(t,W.nodes,field,affine.parent.DEN)
    intervals=list(map(window,map(aq,pole)))+list(map(window,A.T.flat))+list(map(window,map(aq,C.flat)))
    F=affine.reg.rational_jets(basis.jets(W.M.K[i]/affine.reg.DEN),pole.astype(float))@np.asarray(A,float)
    F+=local.features(F)@C.astype(float)
    T=F[:,1:3].reshape(*affine.reg.SH,2,3)
    original,dual,mean=integrator.potentials(T,basis)
    intervals+=list(map(window,map(aq,mean)))
    if len(intervals)!=50:raise ArithmeticError('wrong nonlinear spatial clock input')
    return original,dual,intervals


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,coeff,selection=reopen(p);ids=[0,315,332]
    if MODE=='bounded' and not any(np.any(interpolate(exact(W.M.ts[i]),W.nodes,coeff,affine.parent.DEN)) for i in ids):
        size=[float(np.linalg.norm(np.asarray(interpolate(exact(t),W.nodes,coeff,affine.parent.DEN),float))) for t in W.M.ts]
        i=int(np.argmax(size))
        if size[i]<=0:raise ArithmeticError('new world vanishes at every defined knot')
        ids=[0,i,332]
    q=affine.fit.points(affine.reg.SH)
    basis=affine.reg.Basis(q,*affine.reg.SH,1)
    data=[prepared(W,coeff,i,basis) for i in ids]
    (o/'world-time-spline-sites.bin').write_bytes(np.stack([W.M.K[i]/affine.reg.DEN for i in ids]).astype('<f8').tobytes())
    (o/'registered-chart-spline-sites.bin').write_bytes(np.stack([a for d in data for a in d[:2]]).astype('<f8').tobytes())
    Path('affinity-world-parameters.bin').write_bytes(np.asarray([d[2] for d in data],dtype='<f8').tobytes())
    S=dict(finished=False,mode=MODE,source=ID,source_zip=ZIP,base=W.hash,selection=selection,sections={},pairs=[])
    save=lambda:affine.fit.report(o,OUT,S)
    save();integrator.build(affine.reg.SH);scores={};H={}
    import directed_energy_pairs as periods
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs={pool.submit(subprocess.run,['./affinity_cells',str(j)],check=True):j for j in range(len(ids))}
        for job in as_completed(jobs):
            job.result();j=jobs[job];k=ids[j];line=(o/f'intrinsic-flat-affinity-{j}.txt').read_text()
            B,doc=integrator.result(line);w=line.split()
            def bound(i):
                l,h=map(integrator.real,w[2*i:2*i+2]);return (l+h)/2+arb(0,((h-l)/2).upper())
            M=[bound(n) for n in (3,4,5)]
            for i,old in scores.items():
                gap=max(arb(0),B[0]-old[1],old[0]-B[1]).lower()
                angle=max(arb(0),old[1].acos()-B[0].acos(),B[1].acos()-old[0].acos()).lower()
                lower=arb(0);upper=arb(1)/2
                for _ in range(58):
                    mid=(lower+upper)/2
                    if angle>2*(mid.asin()+mid.atan()):lower=mid
                    else:upper=mid
                en,_=periods.distance(M,H[i]);eps=((en-1)/(en+1)).lower()
                S['pairs'].append(dict(sections=[k,i],unmarked_affinity_gap=str(gap),angle=str(angle),arbitrary_common_error_lower=str(lower.lower()),isotopic_common_error_lower=str(eps)))
            scores[k]=B;H[k]=M;S['sections'][str(k)]=doc;save()
    S['finished']=True;save()
    print('nonlinear physical quarter with genuine primal/adjoint intervals',selection,S['sections'],S['pairs'],flush=True)


if __name__=='__main__':main()
