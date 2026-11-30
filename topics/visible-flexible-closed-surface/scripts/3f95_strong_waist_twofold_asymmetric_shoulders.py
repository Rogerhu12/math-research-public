"""Asymmetric D2 torus with two independently prescribed true R395 shoulders."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


path=Path(__file__).with_name('3f95_strong_waist_twofold_gauss_jet_projection.py')
spec=importlib.util.spec_from_file_location('gauss',path);J=importlib.util.module_from_spec(spec);spec.loader.exec_module(J)
H=J.H;W=H.H.W;M=W.M;B=W.B


def lower_module(a,b):
    # Private module graph supplies the separate physical cuff. The upper
    # module and its source functions remain bound to their original constants.
    module=H.mod('3f95_strong_waist_twofold_free_equator')
    module.M.D.A=a
    module.M.D.B=b
    return module


class Field(H.Field):
    def __init__(self,upper,old,yaw,contact,lowered,extra,lower,amp,third,height,angle):
        super().__init__(upper,old,yaw,contact,-.20)
        for folder in [lowered]+list(extra):self.append(*H.pair(folder))
        self.large=W.Field(upper,None,None,yaw=angle)
        module=lower_module(amp,third)
        self.small=module.Field(lower,None,None,yaw=angle)
        self.rim_yaw=angle;self.pose_height=height
        self.descriptor=dict(parent=self.descriptor,parent_id=self.physical_id,metric='R395-original-angular-mean',
            upper_archive=hashlib.sha256(Path(upper).read_bytes()).hexdigest(),
            lower_archive=hashlib.sha256(Path(lower).read_bytes()).hexdigest(),
            upper_spherical_latitude=['3/10','3/400'],lower_spherical_latitude=[float(amp).hex(),float(third).hex()],
            lower_physical=self.small.physical_id,height=height,yaw=angle,
            source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.bind()

    def wall(self,outer,q,u):
        z=super().wall(outer,q,u)
        q=np.asarray(q)
        w=q**3*(10-15*q+6*q*q);dw=30*q*q*(1-q)**2;dd=60*q*(1-q)*(1-2*q)
        delta=self.small.oriented(outer,q,u,self.rim_yaw)-self.large.oriented(outer,q,u,self.rim_yaw)
        return z+M.multiply(delta,w,dw,dd)

    def six(self,j,t,u,h=0.,mark=True):
        if j==4:
            y=self.small.six(j,t,u,h,mark)
            y[0,...,2]-=self.pose_height
            return y
        return super().six(j,t,u,h,mark)


def main():
    a=argparse.ArgumentParser();a.add_argument('paths',nargs='+',type=Path)
    a.add_argument('--lower-shoulder',type=Path,required=True)
    a.add_argument('--amp',type=float,default=.03125);a.add_argument('--third',type=float,default=0.)
    a.add_argument('--height',type=float,default=-.24);a.add_argument('--yaw',type=float,default=np.pi/2)
    a.add_argument('--observe-only',action='store_true');a.add_argument('--after',type=Path,action='append',default=[])
    a.add_argument('--spans',type=int,default=54);a.add_argument('--modes',type=int,default=14)
    a.add_argument('--rad',type=int,default=47);a.add_argument('--angles',type=int,default=101)
    a.add_argument('--contacts',type=int,default=28);a.add_argument('--steps',type=int,default=14)
    o=a.parse_args()
    if len(o.paths)<6:a.error('upper, original, yaw, contacts, lowered, any overlays, output')
    upper,old,yaw,contact,lowered,*rest=o.paths
    p=Field(upper,old,yaw,contact,lowered,rest[:-1],o.lower_shoulder,o.amp,o.third,o.height,o.yaw)
    for folder in o.after:p.append(*H.pair(folder))
    seams=B.seams(p)
    if max(seams)>6e-11:raise ArithmeticError(('two different true cuffs do not join',seams))
    print(json.dumps(dict(stage='independent-rim-amplitudes-parent',joins=seams,
                     **M.observe(p,24 if o.observe_only else 39,47 if o.observe_only else 83,2))),flush=True)
    if o.observe_only:return
    out=rest[-1];out.mkdir(parents=True,exist_ok=True)
    for side,name in ((True,'outer.npz'),(False,'inner.npz')):
        J.S.run(p,side,o,out/name,extra_projections=J.proposals)
    p.append(*H.pair(out));seams=B.seams(p)
    if max(seams)>6e-11:raise ArithmeticError('final differing-rim seam')
    print(json.dumps(dict(stage='independent-rim-amplitudes-physical-terminal',joins=seams,**M.observe(p,69,137,7))),flush=True)


if __name__=='__main__':main()
