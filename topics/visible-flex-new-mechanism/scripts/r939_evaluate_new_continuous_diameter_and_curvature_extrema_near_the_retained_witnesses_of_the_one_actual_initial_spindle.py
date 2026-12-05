"""Evaluate new continuous extrema near retained initial diameter/curvature witnesses.
The actual475273 initial geometry and all its coefficients are unchanged.
No graph, old rim bank, LP, physical fit or material solve is repeated.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as initial

def record(p):
    return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())

def main(args,cfg):
    start=time.perf_counter_ns();out=args.out;out.mkdir(exist_ok=True);op=cfg['initial_extrema']
    book=dict(status='working',rows=[],counts=dict(new_actual_points=0,retained_point_hits=0,new_point_cache_hits=0,
             new_continuous_extremum_solves=0,old_graphs_repeated=0,old_fits_repeated=0,material_models=0))
    memo={};newx=[];newu=[];newW=[];counts=book['counts']
    def save():
        if newW:
            np.savez_compressed(out/'new-actual-initial-extremum-six-jets.npz',x=np.array(newx),u=np.array(newu),
                W=np.stack(newW,axis=1),reference=op['reference'],actual_initial_definition=op['initial_definition'])
    def emit(tag,row):
        save();book['rows'].append(dict(kind=tag,**row))
        (out/'summary.json').write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n')
        print('INITIAL_ACTUAL_EXTREMA',tag,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        with np.load(args.input/'actual-fixed-initial-full-work-six-jet.npz') as z:
            x=z['x'];u=z['u'];W=z['W'];G=z['G'];reference=str(z['reference'])
        if reference!=op['reference'] or mat.digest((x,u,W))!=reference:raise ArithmeticError('Initial source changed')
        if np.max(abs(mat.gram(W)-G))>2e-12:raise ArithmeticError('Reference tensor changed')
        with np.load(args.input/'retained-initial-cloud-and-curvature.npz') as z:
            cloud=z['points'];indices=z['original_to_cloud'];pair=z['diameter_pair'];K0=z['curvature']
            if str(z['reference'])!=reference:raise ArithmeticError('The retained witnesses use another reference')
        R=initial.restore_initial(cfg,args.input)
        key=lambda a,b:(float(a),float(b%(2*np.pi)))
        seed={key(a,b):i for i,(a,b) in enumerate(zip(x,u))}
        def read(y):
            a,b=key(*y);k=(a,b)
            if k in seed:
                counts['retained_point_hits']+=1;return W[:,seed[k]]
            if k in memo:
                counts['new_point_cache_hits']+=1;return memo[k]
            F=R.eval(np.array([a]),np.array([b]),True);v=mat.pack(F)[:,0]
            if v.shape!=(6,3) or not np.isfinite(v).all():raise ArithmeticError('Invalid actual initial six-jet')
            memo[k]=v.copy();newx.append(a);newu.append(b);newW.append(v.copy());counts['new_actual_points']+=1
            return v
        origins=[];hemi=[]
        for q in pair:
            hit=np.flatnonzero(indices[:2*len(x)]==q)
            if not len(hit):raise ArithmeticError('The starting diameter witness is not in the material annulus')
            j=int(hit[0]);origins.append(j%len(x));hemi.append(1. if j<len(x) else -1.)
        y0=np.array([x[origins[0]],u[origins[0]],x[origins[1]],u[origins[1]]])
        signs=[np.array([1.,1.,z]) for z in hemi]
        def diameter(y):
            A=read(y[:2]);B=read(y[2:]);P=A[0]*signs[0];Q=B[0]*signs[1];d=P-Q
            TA=A[1:3]*signs[0];TB=B[1:3]*signs[1]
            return -.5*float(d@d),np.r_[-TA@d,TB@d]
        val,grad=diameter(y0)
        if abs(np.sqrt(-2*val)-np.linalg.norm(cloud[pair[0]]-cloud[pair[1]]))>3e-12:
            raise ArithmeticError('Retained diameter labels or reflection differ')
        bounds=[]
        for j in range(2):
            a,b=y0[2*j:2*j+2];bounds.extend([(max(0.,a-op['diameter_radial_window']),min(1.,a+op['diameter_radial_window'])),
                                         (b-op['diameter_angular_window'],b+op['diameter_angular_window'])])
        emit('retained_witnesses',dict(diameter=np.sqrt(-2*val),diameter_material=y0,hemispheres=hemi,
             curvature_peak=float(np.max(abs(K0))),original_indices=origins,new_geometry=0))
        opt=minimize(diameter,y0,jac=True,method='L-BFGS-B',bounds=bounds,
            options=dict(maxiter=op['diameter_iterations'],maxls=30,ftol=2e-15,gtol=1e-10))
        counts['new_continuous_extremum_solves']+=1
        D=float(np.sqrt(-2*diameter(opt.x)[0]));diam_points=np.stack((read(opt.x[:2])[0]*signs[0],read(opt.x[2:])[0]*signs[1]))
        emit('diameter_local_return',dict(success=bool(opt.success),status=int(opt.status),message=str(opt.message),
             iterations=int(opt.nit),evaluations=int(opt.nfev),material=opt.x,hemispheres=hemi,
             actual_sample_diameter=D,initial_sample_diameter=float(np.sqrt(-2*val)),
             gradient=diameter(opt.x)[1],bounds=bounds,global_diameter_upper_claim=False))
        peakidx=int(np.max(abs(K0),axis=1).argmax());q0=np.array([x[peakidx],u[peakidx]])
        def bend(q):
            field=mat.unpack(read(q)[:,None,:]);return -float(np.max(abs(mat.curvature(field))))
        cb=[(max(0.,q0[0]-op['curvature_radial_window']),min(1.,q0[0]+op['curvature_radial_window'])),
            (q0[1]-op['curvature_angular_window'],q0[1]+op['curvature_angular_window'])]
        co=minimize(bend,q0,method='Powell',bounds=cb,
            options=dict(maxiter=op['curvature_iterations'],maxfev=op['curvature_evaluations'],xtol=2e-9,ftol=2e-13))
        counts['new_continuous_extremum_solves']+=1
        candidates=[(float(np.max(abs(K0))),q0,W[:,peakidx])]
        if newW:
            kn=mat.curvature(mat.unpack(np.stack(newW,axis=1)));k=int(np.max(abs(kn),axis=1).argmax())
            candidates.append((float(np.max(abs(kn[k]))),np.array([newx[k],newu[k]]),newW[k]))
        best=max(candidates,key=lambda t:t[0]);peak,qbest,Wbest=best
        F=mat.unpack(Wbest[:,None,:]);T=F['T'][0];N=np.cross(T[0],T[1]);N/=np.linalg.norm(N)
        II=-np.einsum('k,ijk->ij',N,F['acc'][0]);gg=T@T.T;L=np.linalg.inv(np.linalg.cholesky(gg))
        ev,V=np.linalg.eigh(L@II@L.T);v=L.T@V[:,np.argmax(abs(ev))]
        np.savez_compressed(out/'actual-initial-thickness-witness.npz',diameter_material=opt.x,diameter_points=diam_points,
            hemispheres=hemi,curvature_material=qbest,curvature_W=Wbest,curvature_ray=v,
            curvature_values=ev,reference=reference,diameter=D,curvature_peak=peak,product=D*peak,
            bounds_verified=False)
        emit('curvature_local_return',dict(success=bool(co.success),status=int(co.status),message=str(co.message),
             iterations=int(co.nit),evaluations=int(co.nfev),returned_material=co.x,
             retained_best_material=qbest,actual_best_peak=peak,principal_values=ev,
             local_bounds=cb,global_curvature_upper_claim=False))
        emit('thickness_necessary_diagnostic',dict(actual_new_sample_diameter=D,actual_new_sample_curvature=peak,
             product=D*peak,required_product_upper=10.,numerical_violation=bool(D*peak>10),
             directed_source_enclosures_complete=False,
             claim='New actual witness values only; a strict contradiction requires directed evaluation of these same points and jets'))
        book['status']='complete'
        emit('complete',dict(scientific_wall_ns=time.perf_counter_ns()-start,counts=counts,
             files=[record(p) for p in sorted(out.glob('*.npz'))],same_actual_initial=True))
    except BaseException as e:
        book['status']='partial';emit('failure',dict(error=repr(e),scientific_wall_ns=time.perf_counter_ns()-start));raise

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();main(args,json.loads(args.config.read_bytes()))
