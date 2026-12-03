"""Representative-size numerical software timing only; synthetic coefficients and jet fields."""
import argparse
import hashlib
import json
import resource
import time
from types import SimpleNamespace
import numpy as np
from free_shell_4f20805d import FreeShell
from q151_ritz import Basis,Ritz,forms
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent


def clock(fun,count):
    durations=[]
    for _ in range(count):
        start=time.perf_counter()
        value=fun()
        durations.append(time.perf_counter()-start)
    return value,durations


def run(K,count,full):
    random=np.random.default_rng(346998+K)
    nr,nt=16,128
    q=np.linspace(.6,.7,nr)
    g=SimpleNamespace(q=q,u=np.arange(nt)*2*np.pi/nt,polar=q,polq=np.ones(nr),polqq=np.zeros(nr))
    g.y0=random.normal(size=(6,nr,nt,3))*.05
    g.y0[1,:,:,0]+=2.
    g.y0[2,:,:,1]+=3.
    s=FreeShell.__new__(FreeShell)
    s.grid=g
    s.basis=Basis(g,(np.ones(nr),np.zeros(nr),np.zeros(nr)),K,5)
    s.basis.extra=[.03*random.normal(size=g.y0.shape) for _ in range(15)]
    s.size=s.basis.size+len(s.basis.extra)
    s.Cm,s.Cb=325.,3.25
    s.s=Ritz.__new__(Ritz)
    s.s.a,s.s.b,_,j=forms(g.y0)
    s.s.detai=1/j**2
    s.s.ai=(s.s.a[2]*s.s.detai,-s.s.a[1]*s.s.detai,s.s.a[0]*s.s.detai)
    s.s.weights=j*.007
    x=random.normal(size=s.size)*1e-5
    v=random.normal(size=s.size)
    v/=np.linalg.norm(v)
    start=time.perf_counter()
    action=s.hessian_action(x)
    prep=time.perf_counter()-start
    ap,single=clock(lambda:action(v),count)
    _,grad=clock(lambda:s.energy_gradient(x),count)
    H,batch=clock(lambda:cartesian_tangent(s,x),3)
    probe=[]
    for i in range(8):
        v=random.normal(size=s.size);v/=np.linalg.norm(v)
        p=action(v)
        t=H@v
        fd=(s.energy_gradient(x+1.e-6*v)[1]-s.energy_gradient(x-1.e-6*v)[1])/2.e-6
        probe.append((np.linalg.norm(t-p)/np.linalg.norm(p),np.linalg.norm(t-fd)/np.linalg.norm(p)))
    if full:
        ident=np.eye(s.size)
        orig,old=clock(lambda:np.column_stack([action(ident[:,i]) for i in range(s.size)]),1)
        materr=np.linalg.norm(orig-H)/np.linalg.norm(orig)
    else:
        old=materr=None
    return dict(schema='q151-synthetic-block-kernel-cost-only-v1',K=K,rings=nr,azimuths=nt,
       coefficients=s.size,stationary_case=False,preparation_seconds=prep,scalar_hvp_seconds=single,
       scalar_gradient_seconds=grad,full_physical_matrix_seconds=batch,direct_dense_full_seconds=old,
       complete_matrix_relative_fro=materr,max_direct_action_relative=max(t[0] for t in probe),
       max_centered_gradient_relative=max(t[1] for t in probe),unsym_skew_relative=np.linalg.norm(H-H.T)/np.linalg.norm(H),
       max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--K',type=int,required=True)
    p.add_argument('--full',action='store_true')
    a=p.parse_args()
    print(json.dumps(run(a.K,10,a.full),indent=2))

