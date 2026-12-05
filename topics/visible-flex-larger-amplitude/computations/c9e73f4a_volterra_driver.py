"""Run the two-ended whole-shoulder design and audit the same frozen physical world on two grids."""
from pathlib import Path
import argparse,json
import numpy as np
from c9e73f4a_true_volterra import Body,Scalar,develop_world
from c9e73f4a_volterra_free import Free
from c9e73f4a_volterra_joint import fit

def report(data):print(json.dumps(data,allow_nan=False),flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('shape',type=Path);p.add_argument('field',type=Path);p.add_argument('state',type=Path);p.add_argument('output',type=Path);p.add_argument('--waist',choices=['original','ellipse'],required=True);p.add_argument('--steps',type=int,default=12);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    body=Body(a.source,a.shape,a.field,a.state,ellipse=a.waist=='ellipse')
    params=dict(ns=165,angles=96,tail=56,active=8,nrad=19);m=Scalar(body,**params);z=np.zeros(m.length);nr=9;nc=5
    free=Free(m,nr,nc);free.bind(np.zeros(nr+nc));e,_=m.audit(z)
    report(dict(stage='initial',waist=a.waist,params=params,r0=body.r0,S=body.S,**e,**develop_world(m,z,192,289,3)))
    def checkpoint(i,z,x,trace):
        np.savez_compressed(a.output/'checkpoint.npz',step=i,H=z,metric_and_cap=x,iterations=np.array(trace))
        report(dict(stage='iterate',step=i,previous_true_training_and_accepted_multiplier=trace[-1]))
    # Reset to the unadjusted source tensor before the working projection.
    body.cap=body.g.endcap;body.radial_extra=None;m=Scalar(body,**params)
    z,x,tr=fit(m,nq=96,steps=a.steps,rad=nr,cap=nc,checkpoint=checkpoint)
    e,_=m.audit(z,769);np.savez_compressed(a.output/'field-final.npz',H=z,metric_and_cap=x,radial_grid=m.s,source_field=m.fields(z),radius=m.r,radial_second=m.rpp,frequency=m.ks)
    report(dict(stage='final_source',waist=a.waist,**e,cap_abs_turn=float(np.max(abs(body.cap.turn(np.linspace(-body.rho,body.rho,2049))[0])))))
    for name,angles,steps in [('coarse',289,3),('fine',577,5)]:
        result=develop_world(m,z,192,angles,steps,mesh_path=a.output/'full-material.npz' if name=='fine' else None)
        report(dict(stage='frozen_world_audit',audit_density=name,waist=a.waist,**result))
if __name__=='__main__':main()
