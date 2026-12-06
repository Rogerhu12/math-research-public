"""Change full waist curvature, refreeze each physical sphere, and test distinct fixed-g orders."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import r939_solve_the_third_and_fourth_metric_variations_then_test_the_fifth_on_one_frozen_thick_ellipsoid_capped_sphere as high

s=high.shooting
base=high.base


def make(tau,aspect,mu,eps):
    def at(x):
        o=s.Closed(x,eps,tau,aspect)
        # The polynomial bump is supported on the entire old hyperboloidal
        # waist and has three zero traces at the splice. The original Hermite
        # polynomial therefore remains exactly the quintic of the new endpoint jets.
        o.bend=o.left;o.mu=mu
        return o
    def f(x):
        return at(x).mismatch(2)
    xs=[.17,.28,.38,.49,.62,.79,.99,1.25]
    xa=xs[0];fa=f(xa)
    for xb in xs[1:]:
        fb=f(xb)
        if fa*fb<=0:
            seam=brentq(f,xa,xb,xtol=2.5e-14)
            o=at(seam);o.anchor()
            return o
        xa,fa=xb,fb
    raise ValueError('No standing-mode closure across the prescribed physical waist widths')


def fifth(o,cells,rule,out,number):
    fixed=high.FixedFields(o)
    cuts,borders=(o.material_partition(cells) if hasattr(o,'material_partition')
                  else high.material_partition(o,cells))
    B=base.Basis(cuts,borders,5)
    q,w=base.samples(cuts,6);geom=base.grid(o,q)
    az=2*np.pi*np.arange(48)/48
    states=fixed.data(q);T=[high.tangent_sum(m,az) for m in states]
    coeff=[]
    for j,ns in [(3,(2,6)),(4,(0,4,8))]:
        row={}
        for n in ns:
            row[n],_=high.solve_mode(B,q,w,geom,n,high.rhs(T,j,n,az),j==3 and n==2)
        coeff.append(row)
        T.append(high.tangent_sum({n:B.basis(q,n)@c for n,c in row.items()},az))
    q,w=base.samples(cuts,rule);geom=base.grid(o,q)
    states=high.evaluate_fields(B,q,fixed,coeff)
    T=[high.tangent_sum(m,az) for m in states]
    held={}
    for j,row in enumerate(coeff,3):
        for n,c in row.items():
            diff=base.operator(B.basis(q,n),n,geom)@c-base.scaled(high.rhs(T,j,n,az),geom)
            held[f'{j}_{n}']=float(np.max(abs(diff)))
    z,zq,r,p,d,rq,E=geom
    u,h=states[0][2][:,0],states[0][2][:,2]
    def integral(j):
        f=high.rhs(T,j,2,az);A,Bb,C=f.T
        parts=np.c_[u*A/(r*zq),u*d*Bb*zq/r**2,2*(u*p+h)*C/r**2]
        return w@parts,f
    p3,f3=integral(3);p5,f5=integral(5)
    name='fixed-new-reference-fields-'+str(number)+'.npz'
    cs={f'order{j}_mode{n}':c for j,row in enumerate(coeff,3) for n,c in row.items()}
    fields={f'field{j}_mode{n}':a for j,row in enumerate(states,1) for n,a in row.items()}
    np.savez_compressed(out/name,**cs,**fields,knots=B.knots,quadrature_radial_breaks=cuts,
                        q=q,w=w,az=az,force3=f3,force5=f5)
    return dict(cells=cells,cubic=float(sum(p3)),fifth=float(sum(p5)),fifth_parts=p5.tolist(),held=held,
                fields=name,finite=high.finite_movie(states,az,geom,[.05,.10,.20,.35]))


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    trials={};designs=[]
    summary=dict(raw=[],designs=designs)
    def save():
        (out/'continuation.json').write_text(json.dumps(summary,indent=2)+'\n')
    def cubic(tau,lam,mu):
        key=(float(tau),float(lam),float(mu))
        if key in trials:
            return trials[key]
        o=make(*key,cfg['width'])
        val,p,stats,field=s.numerical(o,cfg['cubic_order'])
        D,K=s.geometry(o);idx=len(summary['raw']);name='second-variation-'+str(idx)+'.npz'
        np.savez_compressed(out/name,**field)
        rec=dict(tau=key[0],aspect=key[1],mu=key[2],seam=o.x,cubic=val,cubic_parts=p,
                 mode2=o.mismatch(2),D=D,K=K,thickness=1/K-D/10,fields=name)
        summary['raw'].append(rec);trials[key]=(o,rec);save()
        print('NEW_WAIST_AND_TWO_REGULAR_ENDS',json.dumps(rec),flush=True)
        return trials[key]
    counter=0
    for lam,mu,center,preselected in cfg['designs']:
        try:
            if preselected:
                # Their second variations were already evaluated on the previous
                # official run. Only calculate the different fifth-order layouts.
                o=make(center,lam,mu,cfg['width'])
                D,K=s.geometry(o)
                meta=dict(tau=center,aspect=lam,mu=mu,seam=o.x,D=D,K=K,thickness=1/K-D/10,
                          mode2=o.mismatch(2),previous_cubic_run=47583898103)
            else:
                ts=sorted(set(max(.75,center+x) for x in cfg['tau_offsets']))
                bracket=None
                for a,b in [(ts[i],ts[i+1]) for i in range(len(ts)-1)]:
                    fa=cubic(a,lam,mu)[1]['cubic'];fb=cubic(b,lam,mu)[1]['cubic']
                    if fa*fb<=0:
                        bracket=(a,b);break
                if bracket is None:
                    designs.append(dict(aspect=lam,mu=mu,result='no signed cubic bracket',tau_range=ts));save()
                    continue
                root=brentq(lambda tau:cubic(tau,lam,mu)[1]['cubic'],*bracket,xtol=3e-11)
                o,meta=cubic(root,lam,mu)
            item=dict(reference=meta,modes={str(n):o.mismatch(n) for n in (4,6,8)},levels=[])
            designs.append(item);save()
            for cells in cfg['levels']:
                item['levels'].append(fifth(o,cells,cfg['fifth_order'],out,counter))
                counter+=1;save()
            sig=dict(aspect=lam,mu=mu,tau=o.tau,seam=o.x,thickness=meta['thickness'],
                     cubic=item['levels'][-1]['cubic'],fifth=[q['fifth'] for q in item['levels']],
                     residual=max(item['levels'][-1]['held'].values()),fine=item['levels'][-1]['fields'])
            print('NEW_CLOSED_WAIST_AT_ITS_CUBIC_ROOT',json.dumps(sig),flush=True)
        except (ValueError,ArithmeticError,FloatingPointError) as err:
            designs.append(dict(aspect=lam,mu=mu,error=str(err)));save()
if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
