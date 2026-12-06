"""Integrate the same bare material cells at three physical times using their curved edges and true area density."""
from pathlib import Path
import json
import sys
import time

import numpy as np
from scipy.optimize import brentq

import r940_replay_the_joint_endpoint_rotations_translations_and_dilations_on_the_complete_material_spindle_movie as live
import r940_integrate_material_cells_of_a_closed_spindle_by_their_curved_edge_jets_and_the_positive_quadratic_normal_remainder as planar
import r940_recover_the_actual_bare_material_parameters_of_spindle_ball_ends_and_focal_peaks_and_sample_their_physical_tangent_disks as rings

full=live.full
profile=full.base.old.initial.axial.profile


class Sampling:
    def __init__(self,M,x,u):
        self.M,self.x,self.u=M,x,u
        self.anchors=(0,3,8)
        n=len(x)*len(u)
        self.valid=np.zeros(n,dtype=bool)
        self.W={j:np.empty((6,n,3)) for j in self.anchors}
        self.K={j:np.empty((n,2)) for j in self.anchors}
        self.N={j:np.empty((n,3)) for j in self.anchors}
        self.traces={}

    def ids(self,cells):
        a,b,d,e=np.asarray(cells,int).T
        return np.stack([(a+i*d//2)*len(self.u)+(b+k*e//2)%len(self.u)
                         for i in range(3) for k in range(3)],axis=1).reshape(-1,3,3)

    def fetch(self,cells):
        ids=np.unique(self.ids(cells))
        ids=ids[~self.valid[ids]]
        if not len(ids):return 0
        q=np.column_stack([self.x[ids//len(self.u)],self.u[ids%len(self.u)]])
        for j in self.anchors:
            W,N,K=rings.jets(self.M,self.M.ts[j],q)
            self.W[j][:,ids]=W;self.N[j][ids]=N;self.K[j][ids]=K
        self.valid[ids]=True
        self.traces.clear()
        return len(ids)

    def save(self,out):
        ids=np.flatnonzero(self.valid)
        for j in self.anchors:
            np.savez_compressed(out/f'bare-and-complete-physical-area-nodes-{j}.npz',
                                x=self.x,u=self.u,ids=ids,W=self.W[j][:,ids],K=self.K[j][ids],N=self.N[j][ids])

    def base(self,j):
        if j not in self.traces:
            ix=np.flatnonzero(self.valid)
            W=self.W[j]
            n=len(self.valid)
            h=np.zeros(n);f=np.zeros(n)
            h[ix],_,f[ix]=profile(W[0,ix,2],.25,.67)
            self.traces[j]=(h,f)
        return self.traces[j]

    def cells(self,j,layout,c=0.,moments=False):
        rawids=self.ids(layout)
        if not np.all(self.valid[rawids]):raise ArithmeticError("Missing physical material cell nodes")
        a,b,d,e=np.asarray(layout,int).T
        wx=self.x[a+d]-self.x[a]
        if np.max(abs((self.x[a]+self.x[a+d])/2-self.x[a+d//2]))>3e-15:
            raise ArithmeticError("Material radial Simpson spacing changed")
        wu=2*np.pi*e/len(self.u)
        W=self.W[j][:3,rawids].copy()
        if c:
            h,f=self.base(j)
            factor=1+c*h[rawids]
            if factor.min()<=0:raise ArithmeticError("A trial vertical speed is not positive")
            W[0,:,:,:,2]+=c*f[rawids]
            W[1:,:,:, :,2]*=factor[None,:,:,:]
        X,Tx,Tu=W
        n=np.cross(Tx,Tu);mass=np.linalg.norm(n,axis=3)
        if np.min(mass)<=0:raise ArithmeticError("The actual geometric area density vanished")
        normal=n/mass[:,:,:,None];axis=normal[:,1,1];O=X[:,1,1]
        def edge(i,k,di,dk,T,length):
            P=X[:,i,k];U=X[:,i+di,k+dk];V=X[:,i+2*di,k+2*dk]
            correction=(4*np.cross(U-P,T[:,i+di,k+dk])+np.cross(V-P,T[:,i+2*di,k+2*dk]))/6
            return np.cross(P-O,V-P)+length[:,None]*correction
        C=.5*(edge(0,0,1,0,Tx,wx)+edge(2,0,0,1,Tu,wu)-edge(0,2,1,0,Tx,wx)-edge(0,0,0,1,Tu,wu))
        flux=np.einsum('ni,ni->n',axis,C)
        weight=np.outer([1.,4.,1.],[1.,4.,1.])[None,:,:]*((wx*wu)/36)[:,None,None]
        mass*=weight
        difference=normal-axis[:,None,None,:]
        remainder=.5*np.einsum('nabi,nabi,nab->n',difference,difference,mass)
        result=dict(curved=flux+remainder,direct=mass.sum(axis=(1,2)),remainder=remainder)
        if moments:
            if c:raise ValueError("The retained shape operators belong to the unmodified physical surface")
            curv=self.K[j][rawids]
            result['mean_integral']=(.5*(curv[:,:,:,0]+curv[:,:,:,1])*mass).sum(axis=(1,2))
            result['K_squared_integral']=((curv[:,:,:,0]*curv[:,:,:,1])**2*mass).sum(axis=(1,2))
        return result


def children(cells):
    A=np.asarray(cells,int);a,b,d,e=A.T
    if np.any((d%4!=0)|(e%4!=0)):
        raise ArithmeticError("Insufficient angular or radial spacing for four midpoint cells")
    return np.stack([np.column_stack((a+i*d//2,b+k*e//2,d//2,e//2)) for i in (0,1) for k in (0,1)],axis=1).reshape(-1,4)


def compare(S,layout):
    baseline=S.cells(0,layout,moments=True)
    # The marked caps and lower donor contribute a common fixed area in this
    # chart convention. Their term cancels identically from the area difference.
    hard=float(rings.previous.core.HARD)
    output=[];scores=[]
    for j in (3,8):
        current=S.cells(j,layout,moments=True)
        record=dict(index=j,cells=len(layout),measured_nodes=int(S.valid.sum()),focal_range=[float(S.K[j][S.valid].min()),float(S.K[j][S.valid].max())])
        for key in ('curved','direct'):
            source=baseline[key].sum()
            difference=(current[key]-baseline[key]).sum()
            den=hard+source
            fun=lambda v:(S.cells(j,layout,v)[key]-baseline[key]).sum()/den
            lower,upper=-.035,.035
            y0,y1=fun(lower),fun(upper)
            rec=dict(initial_free=float(source),current_free=float(source+difference),
                     common_hard_area=hard,unscaled_difference=float(difference),relative=float(difference/den),
                     bracket=[y0,y1])
            if y0*y1<0:
                root=brentq(fun,lower,upper,xtol=2e-13)
                other='direct' if key=='curved' else 'curved'
                trial=S.cells(j,layout,root)
                rec.update(root=float(root),root_error=fun(root),
                           other_rule_at_root=float((trial[other]-baseline[other]).sum()/(hard+baseline[other].sum())))
            record[key]=rec
        record.update(normal_remainder=float(current['remainder'].sum()),initial_normal_remainder=float(baseline['remainder'].sum()),
                      mean_free_area_integral=float(current['mean_integral'].sum()),initial_mean_free_integral=float(baseline['mean_integral'].sum()),
                      intrinsic_K_squared_free_integral=float(current['K_squared_integral'].sum()),
                      initial_K_squared_free_integral=float(baseline['K_squared_integral'].sum()))
        output.append(record);scores.append(np.stack([current[k]-baseline[k] for k in ('curved','direct')]))
    return output,np.stack(scores)


def main(cfg,src,out):
    tic=time.perf_counter()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=live.Movie(pc,src);fixture=planar.fixture()
    cuts=np.asarray(cfg['area_radial_cuts'])
    x=np.r_[np.concatenate([np.linspace(l,r,8,endpoint=False) for l,r in zip(cuts,cuts[1:])]),cuts[-1]]
    num=256
    u=2*np.pi*(np.arange(num)+.173)/num
    S=Sampling(M,x,u)
    initial=np.array([(8*i,8*a,8,8) for i in range(len(cuts)-1) for a in range(num//8)])
    fine=children(initial)
    stages=[]
    def save(layout,stage):
        nodes=S.fetch(layout);result,sc=compare(S,layout)
        stages.append(dict(stage=stage,new_nodes_each_time=nodes,physical_times=[float(v) for v in np.asarray(M.ts)[[0,3,8]]],physical=result))
        (out/'summary.json').write_text(json.dumps(dict(fixture=fixture,levels=stages,seconds=time.perf_counter()-tic),allow_nan=False))
        print('REGISTERED_COMPARATIVE_CURVED_CELL_AREAS',json.dumps(stages[-1],allow_nan=False),flush=True)
        return sc
    first=save(initial,'base')
    second=save(fine,'all_four_children')
    delta=abs(second.reshape(2,2,len(initial),4).sum(axis=3)-first)
    score=delta.max(axis=(0,1))
    order=np.argsort(score)[::-1]
    # Refine parents contributing most to the observed area disagreement.
    # This is an error indicator and gives no directed quadrature enclosure.
    limit=min(int(cfg['area_refined_parent_limit']),len(initial))
    positive=np.searchsorted(np.cumsum(score[order]),.985*score.sum(),side='left')+1
    chosen=order[:min(limit,positive)]
    per=np.zeros(len(initial),bool);per[chosen]=True
    selected=np.repeat(per,4)
    adapt=np.vstack((fine[~selected],children(fine[selected])))
    np.savez_compressed(out/'physical-area-adaptive-material-partition.npz',base=initial,fine=fine,
                        final=adapt,parent_disagreement=delta,selected=chosen)
    save(adapt,'refine_dominant_area_disagreements')
    S.save(out)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
