"""A manufactured two-direction perturbation replayed through every original 977/264 row without a new linear solve."""
import argparse
import json
import numpy as np
from pathlib import Path
from scaled_plane_quartic_step import improve,quartic_step,assemble
from annulus_lobatto import Annulus,fl,Q
from affine_macro_model import install_background
from run_angular_refinement import digest

p=argparse.ArgumentParser(description=__doc__);p.add_argument('--center',required=True,type=Path);p.add_argument('--out',required=True,type=Path);p.add_argument('--multiple',type=float,required=True);a=p.parse_args();root=a.center
f=root/'spectral-strong-return/field-001.npz';g=f.with_name('geometry-001.json');native=root/'strong-quad-native';r=json.loads((native/'result.json').read_text());assert r['field']==digest(f) and r['geometry']==digest(g)
bd=native/'independent-cut/boundary.npz';assert digest(bd)==r['cut'];spec=json.loads(g.read_text());fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(h),list(map(Q,co))) for l,h,co in spec['log_bernstein']]);
with np.load(f) as z,np.load(bd) as boundary:
 t=z['x'];H=z['Hphysical'];md=Annulus(mesh,H.copy(),np.zeros(32),264);install_background(md,z['coefficients']);md.U0,md.P0,md.J0=boundary['U'],boundary['P'],boundary['J'];base=np.c_[z['y'].T,z['dy'].T]
pd=np.zeros_like(base);qd=pd.copy();tt=t/(t[-1]-t[0]);pd[:,0]=2e-5*(1+.3*np.sin(4*tt));pd[:,65]=2e-5*1.2*np.cos(4*tt)/(t[-1]-t[0]);qd[:,34]=1.6e-5*(1-.2*np.cos(3*tt));qd[:,99]=1.6e-5*.6*np.sin(3*tt)/(t[-1]-t[0]);state=base+pd+.6*qd
direction=pd*a.multiple;one,line=quartic_step(md,t,state,direction,1.);assert one is not None
point,report=improve(md,t,state,direction,qd,1.,one,line);assert report['used'];rootF,D=assemble(md,t,base,1.)
assert report['selected']['new_original_norm']<1e-7 and report['selected']['new_original_norm']<.005*report['fallback_max']
out=dict(newton_preconditioning=a.multiple,windows=report['coordinate_windows'],polarization_balance=report['polarization_balance'],purpose='Synthetic two-direction perturbation of the real cloud center; all original nonlinear rows and domain replayed. No new nonlinear root or new tangent solve claimed.',field=digest(f),geometry=digest(g),cut=digest(bd),true_center_original_norm=float(np.max(abs(rootF))),old_original_norm=report['origin_max'],one_original_norm=report['fallback_max'],two_original_norm=report['selected']['new_original_norm'],selected=report['selected'],ratio_squared=report['selected_squared']/report['fallback_squared'],actual_proposals=len(report['actual_trials']))
a.out.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
