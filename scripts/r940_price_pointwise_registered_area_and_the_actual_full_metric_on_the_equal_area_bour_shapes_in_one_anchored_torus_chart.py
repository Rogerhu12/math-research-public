"""Measure the actual off-grid metric and inverse-coordinate differential on five of the equal-area surfaces."""
from pathlib import Path
import json
import numpy as np
import physical_area as pa
import reduce_initial as red
import anchored as an
from sections import signed_witness
T=2*np.pi
def logs(G,H):
    e,u=np.linalg.eigh(H);q=(u/np.sqrt(e)[...,None,:])@u.swapaxes(-1,-2)
    v=np.linalg.eigvalsh(q@G@q)
    return np.max(abs(np.log(v)),axis=-1)
class One:
    def __init__(self,row,n,m):
        self.model=pa.build(dict(par=red.P,side=1),row['pitch'],row['radius'],4096)
        self.target=row['actual_area']
        u=np.arange(n)*T/n;q=np.arange(m)*T/m;q=(q+np.pi)%T-np.pi
        self.work,ls=pa.load_field(self.model,u[:,None],q[None,:]);self.rad=ls[0];self.basis=red.basis(u[:,None],q[None,:])
        q0,wq=pa.profile_angles(5,26);uu,W,ls,self.aw=pa.sleeve(self.model,97,q0,wq)
        self.areaW=W;self.areaRad=ls[0];self.areaB=red.basis(uu[:,None],q0[None,:])
    def reconstruct(self,x,y,do_reverse=False):
        W=red.field(self.areaW,self.areaB,x);a=pa.Area(W,self.areaRad,self.aw);s=a.solve(self.target)
        if s is None:raise ValueError('actual area scalar not bracketed')
        ds=None
        if do_reverse:
            A=W+s*self.areaRad;tv=A[...,1:3,:];gg=tv@tv.swapaxes(-1,-2)
            stress=np.linalg.solve(gg,tv)*np.sqrt(np.linalg.det(gg))[...,None,None]
            d=np.einsum('nm,nmvd,nmvb->bd',np.broadcast_to(self.aw,gg.shape[:2]),stress,self.areaB[...,1:3,:],optimize=True)
            ds=-d/a.evaluate(s,True)[1]
        def at(xx):
            u=(xx[:,0]%1)*T;q=((xx[:,1]+.5)%1-.5)*T
            F,l=pa.load_field(self.model,u,q);b=red.basis(u,q)
            return red.field(F,b,x)+s*l[0],(b,l[0])
        reg=red.field(self.work,self.basis,x)+s*self.rad
        obj=an.ActualDensity(reg,at,y)
        obj.world_control=(self.rad,obj.direct[1],ds)
        return obj
def center_obj(ob):
    e=np.stack([a.eta for a in ob]);delta=e-e.mean(axis=0)
    return .5*float(np.mean(delta**2)),delta/delta.size
def report(ob,y):
    H=[a.chart.P.H for a in ob];gg=[a.actual for a in ob]
    ref=[np.exp(a.eta[:,None,None])*np.sqrt(np.linalg.det(h))*np.linalg.inv(h) for a,h in zip(ob,H)]
    hh=[]
    for a in ob:
        us=np.arange(257)/257
        z=a.chart.values(np.stack([us,0*us],-1),0)[0]
        hh.append(z)
    xx=[a.W[:,0,:] for a in ob]
    return dict(J=center_obj(ob)[0],unfiltered_log_density_range=float(np.max(np.ptp(np.stack([a.eta for a in ob]),axis=0))),
        full_actual_canonical_log=max(float(logs(a,b).max()) for i,a in enumerate(gg) for b in gg[:i]),
        period_relative_log=max(float(logs(a,b).max()) for i,a in enumerate(H) for b in H[:i]),
        local_failure_of_conformality=max(float(logs(a,b).max()) for a,b in zip(gg,ref)),
        origin_inverse=max(a.residual for a in ob),hard_material_trace=max(float(abs(z-hh[0]).max()) for z in hh),
        orientation=[a.chart.determinant_margin() for a in ob],
        actual_marked_world_lower=[float(signed_witness(xx[0],xx[-1],s)['lower']) for s in (1,-1)],
        min_areas=[float(np.exp(a.eta).min()) for a in ob],max_areas=[float(np.exp(a.eta).max()) for a in ob])
def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    record=json.loads((prev/'true-full-area-radius-continuation.json').read_text());idx=[0,3,6,9,12];x=np.zeros((40,3));ans=dict(indices=idx,levels=[])
    for layer,(n,m,n1,n2) in enumerate(((47,57,27,31),(73,85,39,43))):
        y=np.stack(np.meshgrid((np.arange(n1)+.22)/n1,(np.arange(n2)+.31)/n2,indexing='ij'),axis=-1).reshape(-1,2)
        fits=[One(record['held'][j],n,m) for j in idx]
        ob=[f.reconstruct(x,y,True) for f in fits]
        val,load=center_obj(ob);facts=report(ob,y);checks=[]
        for j in (0,len(idx)-1):
            a=ob[j];first,second=a.reverse(load[j]);gr=an.pull_to_xyz(a.world_control,fits[j].basis,first,a.direct[0],second)
            rng=np.random.default_rng(3525+100*layer+j);dr=rng.normal(size=x.shape);dr/=np.linalg.norm(dr)
            pred=float(np.sum(gr*dr))
            for eps in (2e-5,6e-6):
                values=[]
                for sg in (-1,1):
                    q=list(ob);q[j]=fits[j].reconstruct(x+sg*eps*dr,y)
                    values.append(center_obj(q)[0])
                dif=(values[1]-values[0])/(2*eps);checks.append(dict(phase=idx[j],eps=eps,ad=pred,fd=dif,error=abs(pred-dif)))
                print('single true anchor and full density world FD',n,m,j,eps,pred,dif,abs(pred-dif),flush=True)
            np.save(out/f'unsmoothed-world-physical-gradient-{layer}-{j}.npy',gr)
        facts.update(work=[n,m],target=[n1,n2],fd=checks);ans['levels'].append(facts)
        (out/'actual_unsmoothed_anchored_full_metric.json').write_text(json.dumps(ans,indent=1))
        np.savez_compressed(out/f'actual-unsmoothed-physical-charts-{layer}.npz',
            y=y,inverse=np.stack([a.x for a in ob]),G=np.stack([a.actual for a in ob]),X=np.stack([a.W[:,0,:] for a in ob]),
            H=np.stack([a.chart.P.H for a in ob]),density=np.stack([a.eta for a in ob]),potentials=np.stack([a.chart.potential for a in ob]))
        print('unsmoothed registered whole actual metric',n,m,facts['full_actual_canonical_log'],facts['unfiltered_log_density_range'],facts['period_relative_log'],facts['local_failure_of_conformality'],facts['hard_material_trace'],[a['interpolation_lower'] for a in facts['orientation']],flush=True)
if __name__=='__main__':main()
