"""Manufactured finite-difference checks of the production yaw-only chain rule."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from contact_yaw_pose_audit_4f20805d import rz
from contact_yaw_relax_4f20805d import Equilibrium, Frames


class QuadraticShell:
    def energy_gradient(self,x):
        return .5*float(x@x),x.copy()


class PointSprings:
    """A differentiable spatial potential with a nonzero force and tipping moment."""
    def __init__(self):
        self.points=np.array([[1.,2.,.2],[-1.4,1.,-.4],[.5,-1.1,1.3]])
        self.targets=np.array([[2.,0.,1.],[-1.,2.,.3],[.1,.2,-.7]])
        self.rows=np.array([[[.3*np.cos(2*k+i+3*j) for j in range(3)] for i in range(3)]
                            for k in range(3)])

    def value(self,x,theta,d,penalty,pose,shift):
        Q=pose@rz(theta)
        body=self.points+self.rows@x
        rotating=body@Q.T
        force=rotating+shift-self.targets
        gx=np.einsum('kij,ki->j',self.rows,force@Q)
        return .5*float(np.vdot(force,force)),gx,np.zeros(2),0.,dict(
            pose_force_N=force.sum(axis=0),pose_moment_Nmm=np.cross(rotating,force).sum(axis=0))


def manufactured_problem(sync):
    theta=.58
    f=Frames.__new__(Frames)
    f.center=np.array([.14,-.18,2.1])
    f.H0=np.array([[[12.,1.,2.],[1.,15.,-1.],[2.,-1.,5.]],
                   [[10.,1.,-3.],[1.,9.,1.],[3.,-1.,4.]]])
    f.J=np.array([[[[np.sin((s+2)*(i+1)+(j+1)*(k+2)) for k in range(3)]
                     for j in range(3)] for i in range(3)] for s in range(2)])
    f.v=np.array([.1,-.05,1.])
    f.V=f.J@f.v
    f.upper_metric=np.trace(f.H0[0])*np.eye(3)-f.H0[0]
    problem=Equilibrium.__new__(Equilibrium)
    problem.fr,problem.sh,problem.cp=f,QuadraticShell(),PointSprings()
    problem.par=dict(penalty=1.,finger_stiffness=1.)
    problem.opt=SimpleNamespace(lever_mm=1.)
    problem.theta=theta
    problem.R=rz(theta)
    problem.pivot=problem.R@f.center
    problem.sync,problem.free,problem.waist,problem.soft=sync,False,True,False
    problem.W=np.eye(3)[:,:2]
    problem.n=2
    problem.base=np.zeros(3)
    return problem


def coupled_check(sync):
    problem=manufactured_problem(sync)
    z=np.array([.081,-.12,.3,-.14,.19,.015,-.029])
    ds=5.e-6
    energy,g=problem.evaluate(z)
    finite=np.array([(problem.evaluate(z+ds*v)[0]-problem.evaluate(z-ds*v)[0])/(2*ds)
                     for v in np.eye(len(z))])
    m=problem.fr.map(problem.base+problem.W@z[:2],np.r_[z[-2:],0.],problem.theta,sync)
    err=float(np.max(abs(finite-g)))
    if err>3.e-7 or abs(m['upper_error'])>1.e-12 or sync and abs(m['lower_error'])>1.e-12:
        raise AssertionError('manufactured coupled-gradient or yaw check failed')
    return dict(synchronized=sync,energy=float(energy),approximation_step=ds,input=z.tolist(),
                analytic_gradient=g.tolist(),centered_energy_gradient=finite.tolist(),
                max_abs_gradient_error=err,upper_yaw_error_rad=m['upper_error'],
                lower_yaw_error_rad=m['lower_error'])


def sphere_translation_check():
    points=np.array([[.9,.35,-.1],[.12,-.88,.3],[-.76,.22,.48],[1.3,-.2,.25]])
    w=np.array([.8,1.3,.7,1.2]);k=17.;R=1.
    def grad(t):
        p=points+t
        r=np.linalg.norm(p,axis=1)
        gap=np.maximum(R-r,0.)
        return -k*np.sum((w*gap/r)[:,None]*p,axis=0)
    r=np.linalg.norm(points,axis=1)
    use=r<R
    n=points[use]/r[use,None]
    ratio=(R-r[use])/r[use]
    H=k*(np.einsum('k,ki,kj->ij',w[use]*(1+ratio),n,n)-np.eye(3)*(w[use]@ratio))
    ds=2.e-6
    finite=np.column_stack([(grad(ds*v)-grad(-ds*v))/(2*ds) for v in np.eye(3)])
    err=float(np.max(abs(H-finite)))
    if err>1.e-7:
        raise AssertionError('sphere translation curvature test failed')
    return dict(active=int(sum(use)),centered_step=ds,analytic_hessian=H.tolist(),
                differentiated_force_hessian=finite.tolist(),max_abs_H_error=err)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    source=Path(__file__).with_name('contact_yaw_relax_4f20805d.py')
    result=dict(scope='manufactured mathematical field, no q151 physical equilibrium or real archive',
                production_source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                coupled=[coupled_check(False),coupled_check(True)],sphere=sphere_translation_check())
    encoded=json.dumps(result,indent=2,allow_nan=False)+'\n'
    if a.out:
        a.out.parent.mkdir(exist_ok=True,parents=True)
        a.out.write_text(encoded)
    else:
        print(encoded,end='')


if __name__=='__main__':
    main()
