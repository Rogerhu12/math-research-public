"""Continue the last 294-control physical result. All previous optimization steps are read only."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_exchange_the_actual_metric_curvature_and_moving_normal_ball_extrema_of_the_frozen_spindle_world as solve
import r938_refine_the_complete_registered_spindle_surface_by_integrating_its_projected_material_first_and_second_jets as prior

sp=solve.sp

class Grid(prior.Map):
    def __init__(self,bank,basis,M,knobs,layout,fixed,op,dense=False):
        self.basis=basis;self.fixed=fixed;self.physical=bank['H']
        S,U,W,PP,LL=bank['s'],bank['u'],bank['six'],bank['p'],bank['lam'];self.full_shape=S.shape
        ii,jj=np.indices(S.shape)
        # Keep both hard rims on all real angular labels. The complete narrow
        # band surrounding the measured curvature maximum enters both working grids.
        sr,su,ar,au=layout
        normal=((ii%sr)==ar)&((jj%su)==au)
        near=(S>=op['focus_center']-op['focus_width'])&(S<=op['focus_center']+op['focus_width'])
        targeted=near|((ii==0)|(ii==S.shape[0]-1))|normal
        self.unseen=~targeted
        chosen=np.ones_like(targeted) if dense else targeted
        self.take=chosen;self.s=S[chosen];self.u=U[chosen];self.base=W[:,chosen]
        self.f=basis.factors(self.s,self.u)
        p,v,a=M.values(self.s);lam,prime=M.speed(self.s,knobs)
        if max(abs(PP[chosen]-p))>5e-7 or max(abs(LL[chosen]-lam))>5e-14:raise ValueError('Frozen field evaluation mismatch')
        self.param=(PP[chosen],v,a,LL[chosen],prime)

    def full_return(self,out,i,z,base_controls,first_control,op):
        E=self.base+self.change(z);shape=self.full_shape
        report,fields=self.read(E,5/self.physical,op)
        g,k,_=fields;p,v,a,lam,prime=self.param
        pass_s=np.maximum(abs(self.s-op['focus_center'])-op['focus_width'],0)
        mask=self.unseen.ravel();report.update(untouched_positions=int(mask.sum()),
            untouched_Gram=float(g[mask].max()),untouched_curvature=float(k[mask].max()),
            full_collar_curvature=float(k[pass_s==0].max()))
        ids=[int(np.argmax(g)),int(np.argmax(k)),int(np.argmax(k*(pass_s==0)))]
        T,U,N,area,ev,vec,cur,V=solve.features(E,p,lam)
        report['peak_tensors']=[]
        for j in ids:
            d=np.cross(E[2,j],E[1,j]);n=d/np.linalg.norm(d)
            report['peak_tensors'].append(dict(t=float(self.s[j]),u=float(self.u[j]),
                normalized_metric=[float(T[j]@T[j]),float(T[j]@U[j]),float(U[j]@U[j])],
                normalized_second_form=[float(n@E[3,j]/lam[j]**2),float(n@E[4,j]/(p[j]*lam[j])),float(n@E[5,j]/p[j]**2)],
                principal_curvatures=cur[j].tolist(),principal_directions_in_target_frame=V[j].tolist(),
                target_gauss=float((v[j]*prime[j]-a[j]*lam[j])/(lam[j]**3*p[j])),
                actual_gauss=float(np.prod(cur[j]))))
        W=E.reshape((6,*shape,3));old=self.base.reshape((6,*shape,3))
        seam=np.max(np.linalg.norm((W-old)[:,[0,-1]],axis=-1),axis=2)
        if seam.max()>5e-11:raise ArithmeticError('Physical coordinate corrections changed the true hard seam')
        A=E.copy();A[1]=E[1]/lam[:,None];A[3]=E[3]/lam[:,None]**2-E[1]*prime[:,None]/lam[:,None]**3
        A[4]=E[4]/lam[:,None];nm=out/('new-complete-spindle-extremum-world-%d.npz'%i)
        np.savez_compressed(nm,material_t=self.s.reshape(shape),material_u=self.u.reshape(shape),
            material_six=W,arc_six=A.reshape((6,*shape,3)),extremum_controls=z,projection_controls=base_controls,
            original_world_label_controls=first_control,local_refinement_breaks=np.array(op['radial_knots']),modes=op['modes'])
        return dict(shape=list(shape),seams=seam.tolist(),physical=report,
            object=dict(name=nm.name,bytes=nm.stat().st_size,sha256=hashlib.sha256(nm.read_bytes()).hexdigest()))


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','out','parent'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=144
    out=args.out;out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_least_squares_directions=0,old_world_trials=0,old_GC_solves=0,steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    try:
        files=[];save()
        for pin in cfg['files']:
            path=args.parent/pin.get('as_name',pin['name']);files.append(path)
            with path.open('rb') as h:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('Different paid material object')
        definition=json.loads(files[0].read_bytes());paid=json.loads(files[3].read_bytes());previous=json.loads(files[9].read_bytes())
        if paid['status']!='new_metric_frozen_with_old_whole_world' or previous['status']!='complete_world_jet_projection_read' or previous['fixed_metric_sha256']!=cfg['files'][0]['sha256']:
            raise ValueError('Different frozen bridge or reference')
        ref=definition['original_radius'];knobs=paid['selected']['knobs'];clock=definition['metric'];sel=prior.gates.sel
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clock['clock_knots'],endpoint_fraction=clock['collar_fraction']))
        M.delta=[[arb(x) for x in row] for row in paid['endpoint_corrections']];M.center=np.array([[float(x.mid()) for x in row] for row in M.delta])
        H=float(F(definition['H']));P=float(F(definition['P']));B=5/H
        basis=sp.Basis(M.L,op['radial_knots'],op['modes']);banks=[]
        degree=None;inherited=None
        for j in range(2):
            with np.load(files[1+j],allow_pickle=False) as a,np.load(files[7+j],allow_pickle=False) as b:
                if not np.array_equal(a['material_s'],b['material_t']) or not np.array_equal(a['material_u'],b['material_u']):
                    raise ValueError('The two physical reads have different material registrations')
                if not np.array_equal(a['control'],b['inherited_control']):raise ValueError('Different old world and label coefficients')
                if degree is not None and (not np.array_equal(b['correction'],degree) or not np.array_equal(inherited,b['inherited_control'])):
                    raise ValueError('The two holding charts represent different whole surfaces')
                degree=b['correction'];inherited=b['inherited_control']
                banks.append(dict(s=b['material_t'],u=b['material_u'],six=b['material_six'],H=H,
                    p=a['evaluation_target_radius'],lam=a['evaluation_target_speed']))
        if len(degree)!=294 or len(inherited)!=288:raise ValueError('The saved complete surface changed')
        hard=sp.hard_samples(files[4],files[5],files[6],P,H,*op['hard_strides'])
        dense=sp.hard_samples(files[4],files[5],files[6],P,H,*op['held_hard_strides'])
        grids=[Grid(a,basis,M,knobs,op['selection'][j],hard,op) for j,a in enumerate(banks)]
        z=np.zeros(3*basis.n);states=[g.base.copy() for g in grids]
        reads=[g.read(w,B,op)[0] for g,w in zip(grids,states,strict=True)]
        peak=np.max([r['peak'] for r in reads],axis=0);score=float(op['weights']@np.log1p(peak))
        doc.update(fixed_metric=cfg['files'][0]['sha256'],columns=len(z),initial=reads,
            working_points=[len(g.s) for g in grids],full_angle_collar=[op['focus_center']-op['focus_width'],op['focus_center']+op['focus_width']]);save()
        stalled=0
        for it in range(op['iterations']):
            opt=dict(op)
            if stalled:
                opt['jet_trust']=(np.array(op['jet_trust'])*(.65**min(stalled,3))).tolist()
                opt['family_weights']=op['recovery_weights'][stalled%len(op['recovery_weights'])]
            dy,lp=solve.exchange(grids,states,peak,B,H,opt,it)
            log=dict(iteration=it,LP=lp,center=z.tolist(),direction=None if dy is None else dy.tolist(),trials=[],accepted=0.)
            doc['steps'].append(log);save()
            best=None
            if dy is not None:
                D=[g.change(dy) for g in grids]
                for frac in op['fractions']:
                    proposal=[w+frac*d for w,d in zip(states,D,strict=True)]
                    try:r=[g.read(w,B,opt)[0] for g,w in zip(grids,proposal,strict=True)]
                    except ValueError as e:
                        log['trials'].append(dict(factor=frac,error=str(e)));save();continue
                    new=np.max([x['peak'] for x in r],axis=0);val=float(op['weights']@np.log1p(new))
                    ok=bool(np.all(new<=peak+op['true_slack']))
                    log['trials'].append(dict(factor=frac,merit=val,within_budget=ok,peak=new.tolist()));save()
                    if ok and val<score-op['step_floor'] and (best is None or val<best[0]):best=(val,frac,proposal,new)
            if best is not None:
                score,f,states,peak=best;z=z+f*dy;log['accepted']=f;stalled=0
            else:stalled+=1
            log.update(selected=z.tolist(),merit=score,peak=peak.tolist(),stalled=stalled)
            np.savez_compressed(out/'extremum-controls.npz',control=z,projection_controls=degree,
                original_world_label_controls=inherited,radial_knots=np.array(op['radial_knots']),modes=op['modes'])
            save()
            if stalled>=op['stop_after_stalls']:break
        for j,b in enumerate(banks):
            held=Grid(b,basis,M,knobs,op['selection'][j],dense,op,True)
            doc['held'].append(held.full_return(out,j,z,degree,inherited,op));save()
        doc.update(status='complete_physical_extremum_exchange',scope='One frozen metric and one world update in original material labels. All candidates use the two complete angular bands around the prior curvature peak and retained seam jets. Independent remaining points are read from the same two full archived meshes. Normal-ball and curvature bounds are numerical measurements of this position.');save()
    except Exception as e:
        doc.update(status='failed',error=str(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
