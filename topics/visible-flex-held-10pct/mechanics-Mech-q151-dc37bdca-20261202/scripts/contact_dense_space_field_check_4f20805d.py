"""Independent source polar coefficient audit and archived 30-degree scalar-contact replay."""
import argparse
import gc
import json
import resource
import tempfile
from pathlib import Path
from types import SimpleNamespace

import contact_dense_space_correction_4f20805d as model
import numpy as np
from contact_phase_cap_spectrum_4f20805d import analytic_cap_spectrum, full_phase_displacement
from q151_geometry import INNER
from q151_ritz import D


def analytic_columns(spectrum, analytic, u):
    # Spectrum.columns stores the positive even pairs with factor two. At
    # the negative Nyquist slot keep the full complex analytic coefficient:
    # the real ring DFT loses the arbitrary-angle sine information there.
    slots = np.zeros(analytic.shape[:2]+(spectrum.count,3), dtype=complex)
    for k in spectrum.k:
        slots[:,:,k%spectrum.count] = analytic[:,:,k%analytic.shape[2]]*(2. if k<0 else 1.)
    return spectrum.columns(slots,u)


def relative_modes(target, error):
    _, s, vt = np.linalg.svd(target, full_matrices=False)
    cutoff = s[0]*max(target.shape)*np.finfo(float).eps
    rank = int(np.count_nonzero(s>cutoff))
    w = error@vt.T
    column = np.linalg.norm(target,axis=0)
    delta = np.linalg.norm(error,axis=0)
    return dict(rank=rank,dimension=len(s),cutoff=float(cutoff),smallest=float(s[-1]),
        largest=float(s[0]),largest_error_column=float(np.max(delta)),maximum_target_column=float(np.max(column)),
        smallest_target_column=float(np.min(column)),relative_to_largest_local_singular=float(np.linalg.norm(error,2)/s[0]) if rank else None,
        max_individual_column_relative=float(np.max(delta[column>cutoff]/column[column>cutoff])) if np.any(column>cutoff) else None,
        relative_on_resolved_input_combinations=float(np.linalg.norm(w[:,:rank]/s[:rank],ord=2)) if rank else None,
        absolute_on_unresolved_input_combinations=float(np.linalg.norm(w[:,rank:],ord=2)) if rank<len(s) else None)


def polar_modes(geometry,spectrum,extension,plan):
    phase=list(np.arange(2.5,180.,2.5))+plan['heldout_angles_deg']
    result=[]
    for j,(q,u) in enumerate(((model.R*np.array(plan['probe_q_fractions']),np.array(plan['probe_u_rad'])),
                (model.R*np.array([.029,.177,.411,.731,.972]),np.array([.191,.741,1.437,2.399,3.913,4.821,5.701])),
                (INNER*np.array([.27,1/3,.37]),np.array([0.,.08,.2,1.57,3.14])))):
        for side in (-1,1):
            spec=analytic_cap_spectrum(geometry,q,side,512)
            exact=analytic_columns(spectrum,spec,u)
            sampled=spectrum.columns(spectrum.spectra('cap',q,side),u)
            nat=np.asarray(geometry.jets('cap',q,u,side=side))*150/geometry.height
            closed_error=direct_error=fft_error=phase_norm=0.
            for theta in phase:
                closed=exact@spectrum.weights(theta)
                reference=full_phase_displacement(spec,u,theta,spectrum.components)
                direct=(np.asarray(geometry.jets('cap',q,u,alpha=np.deg2rad(theta),side=side))*150/geometry.height-nat).ravel()
                closed_error=max(closed_error,float(np.linalg.norm(closed-reference)))
                direct_error=max(direct_error,float(np.linalg.norm(closed-direct)))
                fft_error=max(fft_error,float(np.linalg.norm(sampled@spectrum.weights(theta)-direct)))
                phase_norm=max(phase_norm,float(np.linalg.norm(direct)))
            ideal=exact@extension.unit
            delta=(sampled-exact)@extension.unit
            result.append(dict(probe=j,side=side,q=q.tolist(),u=u.tolist(),phase_count=len(phase),phase_max_direct_norm=phase_norm,
                closed_minus_full512_absolute=closed_error,closed_minus_direct_absolute=direct_error,
                fft256_minus_direct_absolute=fft_error,normalization=relative_modes(ideal,delta)))
    return result


def frozen_contact(shell,spectrum,x,d,p,theta):
    field=model.collapsed_field(shell.grid,shell.basis.apply(x))
    field.h,field.weights=shell.h,shell.weights
    def sample(chart,q,u,side):
        q,u=np.asarray(q),np.asarray(u)
        shape=(6,len(q),len(u),3)
        y0=np.empty(shape)
        delta=np.empty(shape)
        for i in range(0,len(q),4):
            for j in range(0,len(u),256):
                r=slice(i,i+4)
                a=slice(j,j+256)
                grid,displacement=model.fixed_view(shell,spectrum,None,x,chart,q[r],u[a],side)
                y0[:,r,a]=grid.y0
                delta[:,r,a]=displacement
                if j==0:
                    if i==0:
                        dq=np.empty(len(q))
                    dq[r]=grid.dq
        grid=SimpleNamespace(q=q,u=u,y0=y0,side=np.full_like(q,side),dq=dq)
        return model.collapsed_field(grid,delta)
    field.sample=sample
    contact=model.Contact(field,p.contact_radial,p.contact_angular,p.radius)
    energy,_,_,moment,stats=contact.value(np.array([0.,0.,0.,1.]),theta,d,p.penalty)
    return dict(contact_J=energy/1000,drive_torque_Nm=moment/1000,
                force_N=[f['outward_center_force_N'] for f in stats['fingers']])


def check():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--archive',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    opts=parser.parse_args()
    opts.nt=256
    planfile=model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json'
    plan=json.loads(planfile.read_text())
    with tempfile.TemporaryDirectory() as temp:
        p,row,x,d,parent=model.unpack_parent(opts,plan,Path(temp))
        old=model.FreeShell(opts.cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=opts.grid_dir)
        geom=model.Q151Geometry.from_cache(opts.cache)
        spectrum=model.Spectrum(geom,model.components)
        versions={f:model.sha(model.HERE/f) for f in ('contact_dense_space_correction_4f20805d.py','contact_phase_cap_spectrum_4f20805d.py','contact_phase_source_subspace_stream_4f20805d.py',Path(__file__).name)}
        data=dict(source=parent,parent_index=3,source_x_sha256=model.rawsha(x),scripts_sha256=versions,
              source_plan_sha256=model.sha(planfile),physical_states_optimized=0)
        contact=frozen_contact(old,spectrum,x,d,p,np.deg2rad(30.))
        archived=dict(contact_J=row['contact_J'],drive_torque_Nm=row['drive_torque_Nm'],force_N=[f['outward_center_force_N'] for f in row['fingers']])
        data['frozen_contact']=dict(replay=contact,archived=archived,absolute={k:np.abs(np.array(v)-archived[k]).tolist() for k,v in contact.items()})
        model.save(opts.out,data)
        dense=model.dense_shell(opts,old,spectrum,None,False)
        data['dense_sixjet_transfer']=model.validate_transfer(dense,old,x)
        for label,sh in [('old',old),('dense',dense)]:
            frame=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
            frame=frame/np.linalg.norm(frame,axis=1)[:,None]
            data[label]=dict(raw_upper_mean_constraint=(frame@x).tolist(),shell_energy_J=sh.energy_gradient(x)[0]/1000)
        del dense
        gc.collect()
        model.save(opts.out,data)
        mat,area=model.fit_factor(old,spectrum)
        n=len(old.basis.extra)
        extension=model.Completion(mat[:,:n],mat[:,n:],spectrum,24,1.e-7)
        data['training_area_ratio']=area
        data['analytic_source_modes']=polar_modes(geom,spectrum,extension,plan)
        data['peak_rss_kib_linux']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        model.save(opts.out,data)

if __name__=='__main__':
    check()

