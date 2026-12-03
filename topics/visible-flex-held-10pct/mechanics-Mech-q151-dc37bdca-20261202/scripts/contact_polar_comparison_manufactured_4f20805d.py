"""Check the local polar energy, gradient and natural second variation on two constructed curved fields."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from contact_local_polar_field_comparison_4f20805d import compare_polar_fields, phase_weights
from q151_ritz import NU


def field(q, u, side):
    r=q[:,None]
    c=np.cos(u)[None,:]
    s=np.sin(u)[None,:]
    zero=np.zeros((len(q),len(u)))
    def vector(x,y,z):
        return np.stack((x+zero,y+zero,z+zero),axis=-1)
    k=.23*side
    ref=np.array([vector(r*c,r*s,k*r*r),vector(c,s,2*k*r),vector(-r*s,r*c,0.),
                  vector(0.,0.,2*k),vector(-s,c,0.),vector(-r*c,-r*s,0.)])
    maps=np.array([[[.6,.2,.3],[.1,-.25,.2],[.15,.1,.15]],[[.2,-.4,.1],[.5,.4,.0],[-.2,.3,-.2]],
                   [[0.,.2,-.4],[.1,.3,.5],[.3,-.2,.8]],[[.25,0.,.8],[.1,.7,-.2],[-.3,.6,.2]]])
    modes=np.einsum('kij,aruj->karui',maps,ref)
    return ref,modes


def compare(x0,x1):
    h=.2
    material=dict(h=h,Cm=1300*h/(2*(1-NU**2)),Cb=1300*h**3/(24*(1-NU**2)))
    def reader(x):
        def read(q,u,side):
            ref,modes=field(q,u,side);modes=modes[:len(x)]
            def adjoint(forces):
                return np.einsum('karui,arui->k',modes[:,1:],forces)
            return ref,ref+np.einsum('k,karui->arui',x,modes),adjoint
        return read
    return compare_polar_fields(SimpleNamespace(size=len(x0),**material),x0,
              SimpleNamespace(size=len(x1),**material),x1,readers=(reader(x0),reader(x1)),
              rules=[('small',np.array([0.,.13,.34,.62]),4,24)])


def verify():
    x0=np.array([.028,-.021,.035]);x1=np.array([.031,.01,-.013,.012])
    d0=np.array([.31,-.59,.17]);d1=np.array([-.53,.12,.26,.35])
    obs,grad=compare(x0,x1)
    row=obs['levels']['small']
    analytic=np.array([grad['small_old']@d0,grad['small_new']@d1])
    offsets=[]
    for step in (.0002,.0001,.00005,.000025,.0000125,.00000625):
        plus=compare(x0+step*d0,x1+step*d1)[0]['levels']['small']
        minus=compare(x0-step*d0,x1-step*d1)[0]['levels']['small']
        ep=np.sum(plus['membrane_and_bending_Nmm'],axis=1)
        em=np.sum(minus['membrane_and_bending_Nmm'],axis=1)
        numerical=(ep-em)/(2*step)
        offsets.append(dict(step=step,directional_fd_Nmm=numerical.tolist(),
                            relative_error=(abs(numerical-analytic)/abs(analytic)).tolist()))
    target=np.array([.022,-.018,.011,.015])
    base=np.zeros(3)
    natural=np.array(compare(base,target)[0]['levels']['small']['natural_delta_quadratics_membrane_bending_Nmm'])
    seconds=[]
    for step in (.01,.005,.0025):
        ep=np.array(compare(base,step*target)[0]['levels']['small']['membrane_and_bending_Nmm'][1])
        em=np.array(compare(base,-step*target)[0]['levels']['small']['membrane_and_bending_Nmm'][1])
        fd=(ep+em)/step**2
        seconds.append(dict(step=step,quadratic_fd_membrane_bending_Nmm=fd.tolist(),
                            relative_error=(abs(fd-natural)/abs(natural)).tolist()))
    exact=compare(x0,np.r_[x0,0.])[0]['levels']['small']
    expected=np.array([[.7,-.2,.05],[0.,.6,.3],[0.,0.,1.2]])
    shell=SimpleNamespace(enrichment=['rigid_rotation_0','phase_15','phase_30'],
         enrichment_coeff=dict(rigid_rotation_0=expected[:1,0],phase_15=expected[:2,1],phase_30=expected[:,2]),
         basis=SimpleNamespace(size=2))
    weights=phase_weights(shell,np.r_[[2.,1.],expected@np.array([.1,-.3,.8])])
    if (not max(offsets[-1]['relative_error'])<1.e-7 or not max(seconds[-1]['relative_error'])<1.e-7
        or max(exact['physical_delta_max_euclidean_by_jet'])>1.e-13
        or max(abs(weights['phase_15']+.3),abs(weights['phase_30']-.8))>1.e-14):
        raise ValueError('Manufactured gradient, natural variation or same-field check failed')
    return dict(schema='q151-local-polar-operator-manufactured-check-v1',source_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
        for p in (Path(__file__),Path(__file__).with_name('contact_local_polar_field_comparison_4f20805d.py'),
                  Path(__file__).with_name('contact_material_marker_disk_4f20805d.py'),Path(__file__).with_name('q151_ritz.py'))},
        numpy_version=np.__version__,material=dict(E_MPa=1300.,nu=NU,h_mm=.2),
        sample=dict(meridian_edges=[0.,.13,.34,.62],gauss_order=4,angular_nodes=24,physical_sides=[-1,1]),
        actual_directional_gradients_Nmm=analytic.tolist(),central_energy_derivatives=offsets,
        natural_membrane_bending_quadratics_Nmm=natural.tolist(),symmetric_energy_second_variations=seconds,
        same_sixjet_field_maxima=exact['physical_delta_max_euclidean_by_jet'],raw_phase_weights=weights,
        scope='Constructed curved material patch with independent three- and four-coordinate displacement readers. No q151 equilibrium or material-pole geometric convergence is inferred.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path)
    out=p.parse_args().out;out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(verify(),indent=2,allow_nan=False)+'\n')
