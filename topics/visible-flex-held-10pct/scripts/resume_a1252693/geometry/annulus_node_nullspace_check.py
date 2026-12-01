"""Check the node-nullspace solver on a singular node block and an authentic e459 physical increment."""
import argparse,json
from pathlib import Path
import numpy as np
import annulus_node_nullspace as ns
from affine_macro_model import BASE,PORT,metric_key
from annulus_lobatto import Annulus,Q,fl,SOURCES,digest,assemble
from streamed_lobatto import correction as original


def exact(t):
    y=np.stack((.4+.8*t-.3*t*t,.1-.4*t+.1*t**3,.3-.1*t+.25*t*t),axis=1)
    v=np.stack((.8-.6*t,-.4+.3*t*t,-.1+.5*t),axis=1)
    return y,v


def toy():
    class Model:
        M=1
        H=np.array([.001])
        def bc(self,lo,hi):
            y,_=exact(np.array([0.,1.]))
            return np.r_[hi[0]-y[-1,0],lo[1:]-y[0,1:]]
        def bc_jac(self,lo,hi):
            L=np.zeros((3,3));R=L.copy();L[1:,1:]=np.eye(2);R[0,0]=1
            return L,R
    def equations(model,t,y,v,jac=False):
        a,b=exact(t);Y=y-a;V=v-b
        f=np.column_stack((Y[:,0]-(t-.5)*V[:,0],V[:,1]-.7*Y[:,0],V[:,2]+.4*Y[:,1]))
        A=np.zeros((len(t),3,3));G=np.zeros_like(A)
        A[:,0,0]=1;G[:,0,0]=.5-t;A[:,1,0]=-.7;G[:,1,1]=1;A[:,2,1]=.4;G[:,2,2]=1
        return f,[1,1,0,0],A,G
    t=np.linspace(0,1,9);y,v=exact(t);x=np.c_[y,v]
    perturb=np.random.default_rng(27).normal(size=x.shape)*.03
    old=ns.physical;diag={}
    try:
        ns.physical=equations
        step=ns.correction(Model(),t,x+perturb,1.,diagnostics=diag)
    finally:ns.physical=old
    e=float(np.max(abs(perturb-step)));assert e<3e-12 and max(diag['original_blockwise_backward'].values())<1e-12
    return dict(nodes=9,minimum_Fv_rank=2,full_node_rows=3,maximum_known_solution_error=e,**diag)


def compare(a):
    z=np.load(a.field);geo=json.loads(a.geometry.read_text());po=json.loads(a.port.read_text())
    records=json.loads((a.field.parent/'history.json').read_text())
    assert any(r['accepted'] and r['field_sha256']==digest(a.field) for r in records)
    assert z['geometry'].item()==BASE==metric_key(geo['geometry']) and tuple(geo['source_sha256'])==SOURCES
    assert digest(a.port)==PORT and po['config_sha256']==fl.CONFIG and po['graph_sha256']==digest(a.port.with_name('graph.json.gz'))
    fl.RO=Q(1,100000);cells=[(Q(l),Q(u),list(map(Q,c)))for l,u,c in geo['geometry']]
    md=Annulus(fl.numerical(cells),z['Hphysical'],np.asarray(po['D']),264)
    x=np.c_[z['y'].T,z['dy'].T];t=z['x'];scale=1.+2.**-16
    base,dom=assemble(md,t,x,1.);before,dom1=assemble(md,t,x,scale)
    assert dom>0 and dom1>0 and float(max(abs(base)))<3e-9
    diag={};step=ns.correction(md,t,x,scale,diagnostics=diag);old=original(md,t,x,scale)
    alt=ns.check_rows(md,t,x,old,scale)
    a1,d1=assemble(md,t,x-step,scale);a2,d2=assemble(md,t,x-old,scale)
    diff=float(np.max(abs(step-old)));den=max(float(np.max(abs(step))),float(np.max(abs(old))),1e-300)
    result=dict(input_sha256=digest(a.field),input_geometry=BASE,actual_parameter_scale=scale,nodes=len(t),modes=32,original_residual_before=float(max(abs(before))),
                original_residual_after_nullspace=float(max(abs(a1))),original_residual_after_Fv_pivot=float(max(abs(a2))),both_minimum_D=min(d1,d2),
                correction_absolute_difference=diff,correction_relative_difference=diff/den,nullspace_rows=diag,Fv_pivot_rows=alt)
    if not (d1>0 and d2>0 and max(abs(a1))<max(abs(before)) and max(abs(a2))<max(abs(before))):
        raise ArithmeticError(('Actual physical Newton did not reduce the stated micro-increment',result))
    assert max(diag['original_blockwise_backward'].values())<1e-8 and max(alt['original_blockwise_backward'].values())<1e-8
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','port'):p.add_argument('--'+k,type=Path)
    p.add_argument('--out',type=Path);a=p.parse_args()
    result={'singular_node_test':toy()}
    if any(v is not None for v in (a.field,a.geometry,a.port)):
        assert all(v is not None for v in (a.field,a.geometry,a.port));result['actual_e459']=compare(a)
    if a.out:a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':main()
