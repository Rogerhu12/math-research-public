"""Recover the saved regular outer surfaces for which ordinary height had folded."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as run
import r939_normalize_two_true_rounded_center_sections_by_their_mirror_widths_and_close_both_meridians_before_taking_the_outer_parallel as normalized
from r939_match_two_true_material_openings_in_an_ordered_orbit_chart_and_pull_back_the_same_outer_surface_with_both_spatial_derivatives import Material
from r939_develop_the_true_outer_two_jet_in_anisotropic_orbit_coordinates_from_a_center_support_without_inverting_outer_height import Orbit
chart=run.chart;ray=run.ray;old=run.old;op=run.op;PER=2*np.pi

def main():
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['orbit_join']
    archived=run.Archive(args.input/'bulk_return');out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='begin',frames=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=out/name;np.savez_compressed(f,**v);b=f.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def read(key,i):return op.prior.before.read(args.input/key,cfg[key][i])
    try:
        doc['folded_patch_verification']=run.analytic_check();write()
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=F.wide;u=np.arange(2048)*PER/2048
        port=wide.raw(np.full_like(u,wide.ta),u);N=np.cross(port[2],port[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        ig=2;oldrows=archived.summary['families'][ig];par=oldrows['parameters'];r=par['r'];baseline={}
        left=old.ports.Donor(wide,False,r);lo=float(np.max(port[0,:,2]-r*N[:,2])+.0045)
        F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
        for it,row in enumerate(oldrows['frames']):
            tau=row['time']
            if tau not in opt['material_times']:continue
            raw,_,_=F.field(tau)
            S=normalized.Body(raw.body,cfg['round_centers'],tau,par,left,lo,r,cached=(archived.member(row['mirror_curve']),row['mirror_displacements']))
            shape=S
            g=row.get('held',row['world'])
            v=dict(time=tau,archived_offset_factor=g['smallest_offset_factor'],archived_height_derivative=g['smallest_height_derivative'])
            doc['frames'].append(v);write()
            ell=S.body.L;conv=np.array([1.,ell,1.,ell**2,ell,1.])[:,None,None]
            def donor0(s,u):return conv*wide.raw(wide.ta+ell*s,u+S.body.beta)
            def donor1(s,u):return conv*S.body.cap.upper(ell*s,u,ell)
            u0=np.arange(129)*PER/129
            def cz(W):
                normal=np.cross(W[2],W[1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
                return W[0,:,2]-r*normal[:,2]
            lower=min(cz(donor0(np.zeros_like(u0),u0)))-.008
            upper=max(cz(donor1(np.ones_like(u0),u0)))+.013
            material=chart.Material(donor0,donor1,opt['lambda']);v['material']=[]
            try:O=ray.Orbit(shape.center,r,opt['lambda'],lower,upper,43,83);v['coarse_orbit']=O.prices
            except (ValueError,ArithmeticError) as exc:v['orbit_issue']=repr(exc);write();continue
            for il,(nr,nu,phase) in enumerate(opt['layouts']):
                x=np.unique(np.r_[0.,.0005,.0013,.004,.991,.998,.9995,1.,(np.arange(nr)+.347)/nr])
                xx,uu=np.meshgrid(x,PER*(np.arange(nu)+phase)/nu,indexing='ij')
                try:
                    W,info=material.evaluate(O,xx,uu)
                    G=op.prior.base.earlier.gram(W);area=op.prior.area(W,xx)
                    one=dict(area=area,chart=info,file=save(f'original-folded-orbit-material-{ig}-{it}-{il}.npz',W=W,G=G,x=xx,u=uu))
                    for side,f,i in (('lower',donor0,0),('upper',donor1,-1)):
                        hard=f(xx[i],uu[i]);one[side+'_hard_difference']=np.max(abs(W[:,i]-hard),axis=(1,2)).tolist()
                    # The two hard opening reflections coincide on material angles.
                    # Measure this specified involution on the actual registered interior.
                    shift=2*phase+S.body.beta*nu/np.pi
                    if abs(shift-round(shift))<1e-10:
                        order=(-np.arange(nu)-int(round(shift)))%nu
                        J=np.stack((W[1],W[2]),axis=-1);ref=J[:,order].copy();ref[...,1]*=-1
                        src=np.swapaxes(J,-1,-2)@J;dst=np.swapaxes(ref,-1,-2)@ref
                        Q=np.linalg.inv(np.linalg.cholesky(src))
                        ev=np.linalg.eigvalsh(Q@dst@np.swapaxes(Q,-1,-2))
                        one['prescribed_mirror_spectrum']=[float(ev.min()),float(ev.max())]
                    if tau==0.:baseline[il]=(G,area)
                    if il in baseline:one.update(relative_to_true_initial=op.prior.base.earlier.relative(baseline[il][0],W),area_ratio=area/baseline[il][1])
                    v['material'].append(one)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:v['material'].append(dict(issue=repr(exc)))
                write()

        doc['status']='complete';write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
