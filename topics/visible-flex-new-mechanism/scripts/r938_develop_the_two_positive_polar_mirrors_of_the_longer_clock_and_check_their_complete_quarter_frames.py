"""Develop the longer free-pole disk's two actual mirrors and test their signed quarter-frame transport."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_close_two_real_polar_meridians_under_their_compatible_gauss_curvatures_and_registered_quarter_frames as m

def actual_balls(M,y,cloud,radius):
    cc,th,_,q,_=M.state(y);xs=[];ns=[]
    for i in range(2):
        er=np.eye(3)[i];ez=np.eye(3)[2]
        for sign in (-1,1):
            xs.append(sign*q[1:,i,0,None]*er+(M.H-q[1:,i,1,None])*ez)
            ns.append(sign*np.sin(th[1:,i,None])*er+np.cos(th[1:,i,None])*ez)
    X=np.vstack(([0,0,M.H],*xs,cloud[0]));N=np.vstack(([0,0,1],*ns,cloud[1]))
    refl=np.array([1.,1.,-1.]);out=m.d.old.spatial.balls(np.vstack((X,X*refl)),np.vstack((N,N*refl)),radius,28)
    return dict(radius=radius,measurement=out)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_clock_lp=0,old_scalar_fits=0,old_spatial_developments=0,
        new_endpoint_fits=0,new_coupled_directions=0,controls=[],coupled=[],held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(m.d.old.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,record):print(tag,json.dumps(m.d.old.spatial.plain(record),allow_nan=False),flush=True)
    try:
        save();opt=cfg['mirrors'];paths={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for key,p in paths.items():
            if m.paid.info(p)!=cfg['input_objects'][key]:raise ValueError('Changed polar meridian input '+key)
        with np.load(paths['native']) as z:cloud=(z['X'][::32],z['N'][::32])
        with np.load(paths['state']) as z:ruling=m.paid.NativeRuling.restore(z)
        with np.load(paths['newclock']) as z:
            F=m.d.Disk(ruling,cfg['disk'],z);source=z['parameters'].copy()
            if not np.array_equal(z['k'],F.coeff(source)):raise ValueError('The selected positive clock changed')
        doc['clock']=m.paid.exact_clock(F,source)
        if abs(F.clock(source,[0])[0]+F.collar-opt['registered_length'])>2e-9:raise ValueError('Wrong common length')
        def persist(name,M,y):
            p=out/name;c,_=M.controls(y);s=source.copy()
            h=M.H-F.O[2];n0=M.K0*c[0,0];n1=1/c[0,0]
            s[-2]=M.R**2*h*(n1-n0)/4
            np.savez_compressed(p,source=source,parameters_with_matched_polar_hessian=s,C=c,control=y,k=F.coeff(source),nodes=M.nodes,
                B=M.B,origin=F.O,pole=M.H,R=M.R,exact_C0_reciprocal='C_short(0)=1/(Kpolar*C_long(0))',
                scalar_rim_spectrum=F.spec,quarter_families=['chord','two frame columns','signed quarter Spin','four joint Euclidean-frame columns'])
            return m.paid.info(p)
        def key(rec):
            e=rec['maximum_endpoint_error'];quarter=max(rec['quarter_hard_max'])
            return (0,max(0.,quarter),e) if e<opt['endpoint_tolerance'] else (1,e,max(0.,quarter))
        best=None;winner=None
        for B in opt['curvature_caps']:
            M=m.Mirrors(F,source,opt,B,*opt['work_order'])
            jac=M.seed(opt['polar_seeds'][0]);de,je,qq,jq,_=M.metrics(jac)
            rng=np.random.default_rng(4733548);vec=rng.normal(size=len(jac));vec/=np.linalg.norm(vec);eps=2e-6
            a=M.metrics(jac+eps*vec);b=M.metrics(jac-eps*vec)
            # At equality of the top singular values the reported singular-vector derivative is only one valid support.
            dd=np.abs((a[2]-b[2])/(2*eps)-np.einsum('ijs,s->ij',jq,vec))
            chk=dict(B=B,endpoint=float(np.max(abs((a[0]-b[0])/(2*eps)-je@vec))),
                four_constraint_errors=np.max(dd[:,2:],axis=1).tolist(),target=M.target.tolist(),end_reciprocal_curvatures=M.endc.tolist())
            doc.setdefault('finite_differences',[]).append(chk);emit('POLAR_AXIS_INPUT',chk);save()
            initial=[]
            for j,polar in enumerate(opt['polar_seeds']):
                y,test=m.solve(M,polar,opt['endpoint_evaluations']);doc['new_endpoint_fits']+=1
                test.update(B=B,start=polar,state=persist('closed-polar-meridians-%d-%d.npz'%(len(doc['finite_differences']),j),M,y))
                test['shape']=M.certificate(y);doc['controls'].append(test);initial.append((key(test['report']),y))
                if best is None or key(test['report'])<best:best=key(test['report']);winner=(B,y.copy())
                emit('POLAR_AXIS_ENDPOINT',test);save()
                if test['report']['maximum_endpoint_error']<opt['endpoint_tolerance']:break
            initial.sort(key=lambda v:v[0]);_,y=initial[0]
            # One new optimization per actual physical cap, keeping all six terminal conditions in its equality block.
            yy,test=m.improve(M,y,opt['coupled_iterations']);doc['new_coupled_directions']+=1
            test.update(B=B,state=persist('coupled-polar-meridians-%d.npz'%len(doc['finite_differences']),M,yy),shape=M.certificate(yy))
            doc['coupled'].append(test);emit('POLAR_AXIS_COUPLED',test);save()
            if best is None or key(test['read'])<best:best=key(test['read']);winner=(B,yy.copy())
        if winner is None:raise ValueError('No measured polar meridian pair')
        B,y=winner
        for i,(order,sub) in enumerate(opt['independent_orders']):
            M=m.Mirrors(F,source,opt,B,order,sub);rec=M.report(y);rec.update(B=B,order=order,subdivisions=sub,whole_shape=M.certificate(y),
                actual_balls=[actual_balls(M,y,cloud,1/B),actual_balls(M,y,cloud,opt['necessary_tube_radius'])])
            arrays=M.waves(y);p=out/('full-polar-mirrors-and-their-true-scalar-jets-%d.npz'%i)
            np.savez_compressed(p,**arrays);rec['field']=m.paid.info(p);doc['held'].append(rec)
            emit('POLAR_AXIS_HELD',rec);save()
        doc['selected']=persist('selected-complete-polar-mirror-curves-and-scalar-donor.npz',M,y)
        passed=all(z['maximum_endpoint_error']<opt['endpoint_tolerance'] and max(z['quarter_hard_max'])<=0 for z in doc['held'])
        doc.update(status='complete',joint_endpoint_and_quarter_sample_pass=passed,scope='Unit-speed mirror curves obtained by integrating their signed normal curvatures. The radius and polar height remain those of the actual new registered candidate. The rational profile bounds hold on all spans, with the literal terminal circumferential curvature convention identified. End closure is a finite quadrature read at two orders. The 3 by 4 Euclidean frame and chord gate and actual normal-ball pairs are finite necessary tests. A new exact whole physical disk has not been inferred from either outcome.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('POLAR_AXIS_FINAL',{k:doc[k] for k in ('status','inner_ns','new_endpoint_fits','new_coupled_directions','joint_endpoint_and_quarter_sample_pass','selected','error') if k in doc})
if __name__=='__main__':main()
