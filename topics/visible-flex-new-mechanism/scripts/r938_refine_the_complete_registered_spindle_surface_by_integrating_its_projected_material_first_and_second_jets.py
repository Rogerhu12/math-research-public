"""Refine only the world shape on the single complete hard-compatible metric selected in run 47278568043."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_bound_the_gaussian_curvature_and_tilted_geodesic_gates_of_a_new_exact_spindle_clock as gates
import r938_project_the_two_material_tangents_and_the_covariant_cartesian_second_derivatives_of_the_complete_spindle as space


class Map:
    def __init__(self,path,basis,M,knobs,sample,hard):
        with np.load(path,allow_pickle=False) as z:
            s=z['material_s'][::sample[0],::sample[1]].copy()
            u=z['material_u'][::sample[0],::sample[1]].copy()
            # Always retain both original hard seams, independently of the radial stride.
            if (len(z['material_s'])-1)%sample[0]:
                s=np.concatenate((s,z['material_s'][-1:,::sample[1]]))
                u=np.concatenate((u,z['material_u'][-1:,::sample[1]]))
            def fixed_grid(name):
                a=z[name][::sample[0],::sample[1]]
                return np.concatenate((a,z[name][-1:,::sample[1]])) if (len(z[name])-1)%sample[0] else a
            paid_p=fixed_grid('evaluation_target_radius').ravel();paid_lambda=fixed_grid('evaluation_target_speed').ravel()
            W=z['material_six'][:,::sample[0],::sample[1]].copy()
            if (len(z['material_s'])-1)%sample[0]:W=np.concatenate((W,z['material_six'][:,-1:,::sample[1]]),axis=1)
            self.physical=float(z['height']);self.control=z['control'].copy()
        self.dim=s.shape;self.s=s.ravel();self.u=u.ravel();self.base=W.reshape(6,-1,3)
        if abs(s[0]).max()>1e-13 or abs(s[-1]-M.L).max()>1e-13:raise ValueError('A true hard rim is unavailable')
        self.f=basis.factors(self.s,self.u);self.basis=basis;self.fixed=hard
        P,v,acc=M.values(self.s);lam,prime=M.speed(self.s,knobs)
        self.radius_evaluation_difference=float(np.max(abs(paid_p-P)))
        if self.radius_evaluation_difference>5e-7 or np.max(abs(lam-paid_lambda))>4e-14:
            raise ValueError('Different stored evaluations of the frozen radial metric')
        self.param=(paid_p,v,acc,paid_lambda,prime)
    def change(self,z):return self.basis.field(self.f,z)
    def read(self,W,B,options):
        p,v,acc,lam,prime=self.param
        g,k,n,area,rad=space.geometry(W,lam,p);H=self.physical
        balls,wit=space.balls(W[0],n,self.fixed,1/B)
        curvature=float(k.max());gm=float(g.max());rr=float(rad.max())
        vals=np.array([gm,max(0,curvature/B-1),B*balls[0],B*balls[1],max(0.,rr/H-1)])
        ix=[np.argmax(f) for f in (g,k,rad)]
        return dict(peak=vals.tolist(),merit=float(np.dot(options['weights'],np.log1p(vals))),metric=gm,
            curvature=curvature,curvature_diameter_lower=curvature*(2*H),radius=max(H,rr),
            minimum_area_ratio=float(area.min()),sphere_penetrations=balls,
            ball_pairs=[list(row) for row in wit],max_sites=[[float(self.s[i]),float(self.u[i])] for i in ix]),(g,k,rad)
    def output(self,where,z,M,knobs):
        s=self.s.reshape(self.dim);W=(self.base+self.change(z)).reshape((6,*self.dim,3))
        p,v,acc,lam,prime=self.param;lam=lam.reshape(self.dim);prime=prime.reshape(self.dim)
        A=W.copy();A[1]=W[1]/lam[...,None]
        A[3]=W[3]/lam[...,None]**2-W[1]*prime[...,None]/lam[...,None]**3
        A[4]=W[4]/lam[...,None]
        diff=(W-self.base.reshape((6,*self.dim,3)))[:,[0,-1]]
        seam=np.max(np.linalg.norm(diff,axis=-1),axis=2)
        if float(seam.max())>5e-11:raise ValueError('A corrective field changed a retained hard jet')
        np.savez_compressed(where,material_t=s,material_u=self.u.reshape(self.dim),material_six=W,
            arc_six=A,correction=z,inherited_control=self.control,frozen_clock=np.array(knobs))
        return dict(seam_difference=seam.tolist(),bytes=where.stat().st_size,
            file=where.name,sha256=hashlib.sha256(where.read_bytes()).hexdigest())


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parent','out'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=144
    out=args.out;out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_solver_steps=0,new_metric_selections=0,new_donor_solves=0,directions=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    try:
        save();files=[]
        for r in cfg['files']:
            f=args.parent/r.get('as_name',r['name']);files.append(f)
            with f.open('rb') as h:
                if f.stat().st_size!=r['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=r['sha256']:raise ValueError('An archived source changed')
        definition=json.loads(files[0].read_bytes());paid=json.loads(files[3].read_bytes())
        if paid['definition_sha256']!=cfg['files'][0]['sha256'] or paid['status']!='new_metric_frozen_with_old_whole_world':
            raise ValueError('This calculation needs the already-frozen full metric')
        ref=definition['original_radius'];knobs=paid['selected']['knobs'];clock=definition['metric']
        sel=gates.sel
        if list(map(sel.F,clock['free_knobs']))!=list(map(lambda x:sel.F(str(x)),knobs)):raise ValueError('Changed true speed')
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(sel.F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clock['clock_knots'],endpoint_fraction=clock['collar_fraction']))
        # The six small differences are enclosed directly in the paid clock receipt. This avoids
        # subtracting two large independently rounded IVP end values in the numerical shape reader.
        M.delta=[[arb(v) for v in row] for row in paid['endpoint_corrections']]
        M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
        H=float(sel.F(definition['H']));P=float(sel.F(definition['P']));B=5/H
        basis=space.Basis(M.L,op['radial_knots'],op['modes'])
        hard=space.hard_samples(files[4],files[5],files[6],P,H,*op['hard_strides'])
        dense=space.hard_samples(files[4],files[5],files[6],P,H,*op['held_hard_strides'])
        grids=[Map(files[j+1],basis,M,knobs,op['selection_stride'][j],hard) for j in range(2)]
        if not np.array_equal(grids[0].control,grids[1].control):raise ValueError('Original whole charts differ')
        z=np.zeros(3*basis.n);states=[g.base.copy() for g in grids]
        read=[g.read(W,B,op) for g,W in zip(grids,states,strict=True)]
        score=max(v[0]['merit'] for v in read)
        doc.update(fixed_metric_sha256=cfg['files'][0]['sha256'],height=H,B=B,columns=len(z),
            initial=[v[0] for v in read],world_definition='original paid 288-control map evaluated in its true material labels, plus the stored C2-clamped scalar tensor expansion in each Cartesian component',
            angular_modes=op['modes'],radial_knots=op['radial_knots']);save()
        for n,settings in enumerate(op['projections']):
            wi=n%2;work=grids[wi];W=states[wi];g,k,rad=read[wi][1]
            ix=space.select_sites(work.dim,g,k,rad,H,B,op,op['seed']+n)
            add=space.active_constraints(basis,work.f,W,ix,work.param,work.fixed,H,B,op)
            dy,raw=space.reduced_ls(basis,work.f,W,ix,work.param,B,H,op,settings['second_weight'],add)
            D=[q.change(dy) for q in grids]
            # Physical trust bounds are applied on the two selection meshes together.
            lim=np.array(settings['jet_trust']);maxima=np.max([np.linalg.norm(A,axis=2).max(axis=1) for A in D],axis=0)
            scale=float(min(1,np.min(lim/np.maximum(maxima,1e-15))));dy*=scale;D=[A*scale for A in D]
            step=dict(iteration=n,source_grid=wi,sites=len(ix),added_coupled_rows=len(add[1]),ls=raw,
                trust_scale=scale,unscaled_six=maxima.tolist(),center=z.tolist(),direction=dy.tolist(),trials=[],accepted=0.)
            doc['directions'].append(step);save()
            best=None;prior_peak=np.max([q[0]['peak'] for q in read],axis=0)
            for d in settings['amplitudes']:
                proposal=[A+d*B0 for A,B0 in zip(states,D,strict=True)]
                try:
                    candidate=[q.read(A,B,op) for q,A in zip(grids,proposal,strict=True)]
                except ValueError as e:
                    step['trials'].append(dict(factor=d,accepted_possible=False,error=str(e)));save();continue
                peak=np.max([x[0]['peak'] for x in candidate],axis=0)
                ok=np.all(peak<=prior_peak+np.array(op['physical_slack']))
                val=max(x[0]['merit'] for x in candidate)
                step['trials'].append(dict(factor=d,merit=val,accepted_possible=bool(ok),reads=[v[0] for v in candidate]));save()
                if ok and val<score-1e-9 and (best is None or val<best[0]):best=(val,d,proposal,candidate)
            if best is not None:
                score,d,states,read=best;z=z+d*dy;step.update(accepted=d,selected=z.tolist())
            step.update(merit=score,selected=z.tolist())
            np.savez_compressed(out/'physical-projection-parameters.npz',control=z,previous_complete=work.control,
                radial_knots=np.array(op['radial_knots']),modes=op['modes'],height=H,original_length=M.L)
            save()
        for i in range(2):
            held=Map(files[i+1],basis,M,knobs,(1,1),dense)
            W=held.base+held.change(z);ref=held.read(held.base,B,op)[0];stats=held.read(W,B,op)[0]
            record=held.output(out/('complete-projected-spindle-on-its-fixed-metric-%d.npz'%i),z,M,knobs)
            doc['held'].append(dict(shape=list(held.dim),radius_evaluation_difference=held.radius_evaluation_difference,old_world=ref,new_world=stats,archive=record));save()
        doc.update(status='complete_world_jet_projection_read',scope='Physical image changes on one fixed metric, keeping both hard six-jets in the original material coordinates. The independent dense reads of induced metric, principal curvatures and signed rolling balls are finite measurements.');save()
    except Exception as e:
        doc.update(status='failed',error=str(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
