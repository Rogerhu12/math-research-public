"""Restore actual previously computed fields and fit a changed spatial family in orbit coordinates."""
import argparse
import hashlib
import io
import json
import time
import zipfile
from pathlib import Path
import numpy as np
import r939_repair_the_one_sided_center_curvature_with_positive_section_sums_and_two_independent_displacements_of_actual_section_centers as relax
import r939_match_two_true_material_openings_in_an_ordered_orbit_chart_and_pull_back_the_same_outer_surface_with_both_spatial_derivatives as chart
import r939_measure_the_changed_bulk_polar_receiver_and_fit_the_whole_free_center_shapes_on_separate_layouts_before_comparing_the_registered_metrics as paid
ray=chart.orbit
new=relax.donor
old=new.old
op=new.op
PER=2*np.pi

def analytic_check():
    def field(z,u):
        c,s=np.cos(u),np.sin(u)
        h=1.1+2.8*z*s+2.15*z*z*c*c
        return np.stack((h,2.8*s+4.3*z*c*c,4.3*c*c,2.8*z*c-4.3*z*z*c*s,
                         2.8*c-8.6*z*c*s,1.1+2.15*z*z*(c*c-2*np.cos(2*u))))
    z=np.array([.0014,-.0013,.00035]);u=np.array([.021,-.031,.066]);r=.30;lam=.18
    f=ray.fields(field,z,u,r,lam);w,b=f['w'],f['beta'];W=ray.jets(f,lam)
    world=ray.Orbit(field,r,lam,-.025,.025,27,129)
    step=2.5e-4
    def at(i,j):return world.evaluate(w+i*step,b+j*step)[0][0]
    dx=(at(1,0)-at(-1,0))/(2*step);du=(at(0,1)-at(0,-1))/(2*step)
    xx=(at(1,0)-2*W[0]+at(-1,0))/step**2;uu=(at(0,1)-2*W[0]+at(0,-1))/step**2
    xu=(at(1,1)-at(1,-1)-at(-1,1)+at(-1,-1))/(4*step**2)
    error=[float(abs(A-B).max()) for A,B in zip((dx,du,xx,xu,uu),W[1:])]
    p,k=field(z,u)[[1,2]]
    if max(error[:2])>.00015 or max(error[2:])>.035 or np.max(1-r*k/(1+p*p)**1.5)>=0.:
        raise ArithmeticError('Independent synthetic orbit jet check failed '+str(error))
    return dict(finite_difference_error=error,folded_height=(1-r*k/(1+p*p)**1.5).tolist(),det=f['det'].tolist())

class Archive:
    def __init__(self,where):
        self.z=zipfile.ZipFile(where/'paid.zip')
        self.names={Path(p).name:p for p in self.z.namelist() if not p.endswith('/')}
        self.summary=json.loads((where/'summary.json').read_bytes())
    def member(self,ref):
        b=self.z.read(self.names[ref['name']])
        if len(b)!=ref['bytes'] or hashlib.sha256(b).hexdigest()!=ref['sha256']:raise ValueError(ref['name'])
        with np.load(io.BytesIO(b),allow_pickle=False) as arr:return dict(arr)

class Physical:
    def __init__(self,base,shape):
        self.base=base;self.shape=shape;self.body=base.body
        self.left,self.right,self.receiver=base.left,base.right,base.receiver
        self.zl,self.zr,self.r=base.zl,base.zr,base.r
    def center(self,z,u):return self.shape.center(z,u)

def select(archive):
    def price(F):
        frames=[v for v in F['frames'] if 'world' in v]
        vals=[v.get('held',v['world'])['smallest_offset_factor'] for v in frames]
        return [len(frames),min(vals,default=-1e9),sum(vals)/max(1,len(vals))]
    return sorted(range(len(archive.summary['families'])),key=lambda i:price(archive.summary['families'][i]),reverse=True)

def main():
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['orbit_join'];a=Archive(args.input/'bulk_return')
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='begin',families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=out/name;np.savez_compressed(f,**v);b=f.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def read(key,k):return op.prior.before.read(args.input/key,cfg[key][k])
    try:
        doc['folded_analytic_patch']=analytic_check();write()
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=F.wide;u=np.arange(2048)*PER/2048
        port=wide.raw(np.full_like(u,wide.ta),u);N=np.cross(port[2],port[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        options=cfg['round_centers'];rank=select(a);doc['ranking']=rank;write()
        for ig in rank[:opt['families']]:
            oldrows=a.summary['families'][ig];par=oldrows['parameters'];r=par['r']
            occ=dict(source_family=ig,parameters=par,anchors=[],frames=[]);doc['families'].append(occ);write()
            left=old.ports.Donor(wide,False,r);lo=float(np.max(port[0,:,2]-r*N[:,2])+.0045)
            F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
            templates=[a.member(row['file'])['weights'] if 'file' in row else None for row in oldrows['anchors']]
            for i,item in enumerate(templates):
                if item is None:templates[i]=templates[min((j for j,v in enumerate(templates) if v is not None),key=lambda j:abs(j-i))].copy()
            def restore(row):
                tau=row['time'];source,_,_=F.field(tau)
                S=new.Body(source.body,options,tau,par,left,lo,r,cached=(a.member(row['mirror_curve']),row['mirror_displacements']))
                S.weights=np.einsum('k,kij->ij',paid.audit.weights(tau),np.stack(templates))
                return S
            changes=[]
            for j in range(5):
                tau=j/4;row=next(v for v in oldrows['frames'] if v['time']==tau)
                if 'field' not in row:
                    changes.append(None);occ['anchors'].append(dict(time=tau,issue=row.get('construction_issue')));continue
                S=restore(row);variation=relax.Shape(S,tau);arr=a.member(row['field'])
                # Take genuine stations from the paid field and include all physical axes independently.
                axis_z,axis_u=np.meshgrid(np.unique(arr['z']),np.arange(4)*np.pi/2,indexing='ij')
                axis_z=axis_z.ravel();axis_u=axis_u.ravel()
                work=variation.evaluate_grid(np.r_[arr['z'][::2],axis_z],np.r_[arr['phi'][::2],axis_u],
                    np.column_stack((arr['H'][:,::2],S.center(axis_z,axis_u))))
                if 'held_field' in row:
                    other=a.member(row['held_field'])
                    check=variation.evaluate_grid(other['z'][::3],other['phi'][::3],other['H'][:,::3])
                else:
                    zh,uh=old.grid(S,27,41,.617,True);check=variation.evaluate_grid(zh,uh,S.center(zh,uh))
                before=variation.grade(check,variation.coeff)[1];steps=variation.fit(work,check,opt['steps'])
                after=variation.grade(check,variation.coeff)[1];changes.append(variation.coeff.copy())
                occ['anchors'].append(dict(time=tau,before=before,steps=steps,after=after,file=save(f'orbit-shape-{ig}-{j}.npz',c=variation.coeff,t=variation.s.t)))
                write()
            if all(c is None for c in changes):continue
            for i,c in enumerate(changes):
                if c is None:changes[i]=changes[min((j for j,v in enumerate(changes) if v is not None),key=lambda j:abs(j-i))].copy()
            baseline={}
            for it,row in enumerate(oldrows['frames']):
                tau=row['time'];v=dict(time=tau);occ['frames'].append(v)
                if 'field' not in row:
                    v['construction_issue']=row.get('construction_issue');write();continue
                S=restore(row);change=relax.Shape(S,tau);weights=paid.audit.weights(tau)
                change.coeff=np.einsum('i,ij->j',weights,np.stack(changes))
                if min(change.coeff[-2:])<.045-1e-12 or max(change.coeff[-2:])>.22+1e-12:raise ValueError('Interpolated center clock exited its positive amplitude interval')
                shape=Physical(S,change)
                if tau>0:
                    x=np.array([.28,.72]);c=64*x**3*(1-x)**3*tau
                    centers=np.c_[c*(1-x)*change.coeff[-2],c*x*change.coeff[-1]]
                    v['two_real_section_centers']=centers.tolist();v['signed_area_of_center_triangle']=float(np.linalg.det(centers)/2)
                g,A=paid.measures(shape,n,wide,tau,r,43,67,.237);v['world']=g
                v['file']=save(f'translated-outer-{ig}-{it}.npz',**A,coeff=change.coeff)
                if tau in opt['material_times']:
                    gg,HH=paid.measures(shape,n,wide,tau,r,57,89,.718);v['held']=gg
                    v['held_file']=save(f'translated-outer-held-{ig}-{it}.npz',**HH)
                else:gg=g
                write()
                if tau not in opt['material_times']:continue
                if min(g['smallest_offset_factor'],gg['smallest_offset_factor'])<=.009:
                    v['orbit_issue']='Nonpositive or small measured focal factor before assigning a global outer orbit chart';write();continue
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
                        one=dict(area=area,chart=info,file=save(f'translated-orbit-material-{ig}-{it}-{il}.npz',W=W,G=G,x=xx,u=uu))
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
            occ['status']='complete';write()
        doc['status']='complete';write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
