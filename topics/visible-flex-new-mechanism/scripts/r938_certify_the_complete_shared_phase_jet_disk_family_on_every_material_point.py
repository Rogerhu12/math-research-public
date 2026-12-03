"""Prove (or report an unresolved bound for) each of the twelve actual phase spans."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,fmpq
import r938_enclose_the_relative_gauss_residual_on_an_entire_dirichlet_disk_and_phase_span as cert

def main():
    ap=argparse.ArgumentParser()
    for n in ('config','inputs','out'):ap.add_argument('--'+n,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_text());opt=cfg['directed'];out=o.out;out.mkdir(exist_ok=True,parents=True)
    started=time.perf_counter_ns();doc=dict(status='entered',old_solves=0,cells=[],completed=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        path=o.inputs/'complete-shared-q-jets-for-continuum-enclosure.npz'
        if hashlib.sha256(path.read_bytes()).hexdigest()!=cfg['inputs'][path.name]:raise ValueError('Different returned family')
        with np.load(path,allow_pickle=False) as f:
            q=f['q'].copy();jets=f['shared_jet'].copy();b=f['boundary'].copy()
            degree=int(f['degree']);modes=tuple(map(int,f['boundary_modes']))
        if degree!=20 or not np.array_equal(q[[0,-1]],[0.,1.]) or .5 not in q or len(q)!=13 or np.any(np.diff(q)<=0):
            raise ValueError('Different phase coverage')
        if jets.shape[0:2]!=(len(q),3) or b.shape!=(3,len(modes)) or modes!=(2,4,6):
            raise ValueError('Malformed stored shared phase jets')
        coef=[*b[0],*jets[0,0]]
        Hxx=arb(25)/21;Hyy=arb(21)/25
        for row,c in zip(cert.spatial_polynomials(degree,modes),coef,strict=True):
            Hxx+=cert.ar(c)*row[0].get((0,0),0)/9
            Hyy+=cert.ar(c)*row[2].get((0,0),0)/9
        if not(Hxx>0 and Hyy>0):raise ValueError('Positive branch not established at the material pole')
        doc['positive_initial_pole']=[str(Hxx),str(Hyy)]
        validators=[cert.Validator(degree,modes,*w) for w in opt['rules']]
        for i in range(len(q)-1):
            reports=[]
            for v in validators:
                row=v.span(i,q,jets,b);reports.append(row)
                if cert.ar(row['uniform_relative_MA'])<arb(fmpq(68,10**7)):break
            selected=min(reports,key=lambda r:r['uniform_relative_MA'])
            doc['cells'].append(dict(interval=i,attempts=reports,best=selected));doc['completed']=i+1;save()
        e=cert.ar(max(z['best']['uniform_relative_MA'] for z in doc['cells']))
        r=(arb(3)/5).asin();delta=(r/(arb(3)/5)-1)*e
        G=2*delta+delta**2
        doc.update(uniform_relative_MA=cert.upper(e),continuous_radial_Gram_upper=cert.upper(G),
                   positive_complete=bool(e<1),strong_Gram_pass=bool(G<arb(fmpq(1,10**6))))
        if e<1:
            lam=cert.ar(min(c['best']['conditional_positive_hessian_lower'] for c in doc['cells']))
            if not lam>0:raise ArithmeticError('No uniform positive branch bound')
            # U +/- t(|x|²-a²)/2, t=e/lam, bracket the genuine solution if t < lam.
            t=e/lam
            if t<lam:
                doc['exact_Dirichlet_boundary_normal_derivative_error']=cert.upper((arb(3)/4)*t)
                doc['uniform_potential_error']=cert.upper((arb(9)/32)*t)
                doc['positive_Hessian_lower']=-cert.upper(-lam)
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
