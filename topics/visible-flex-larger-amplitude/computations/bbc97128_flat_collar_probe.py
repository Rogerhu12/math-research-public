"""Inspect complete activated potential inputs before any long nonlinear solve."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from bbc97128_whole_potential import State,develop
from bbc97128_flat_collar import FlatRadius,blend,diagnose
from bbc97128_potential_transport import midpoint_grid,transport,summary

class Activated:
    def __init__(self,old,width,transition):
        self.__dict__.update(old.__dict__);self.free=old
        self.width,self.transition=width,transition
        self.rs=FlatRadius(old.rs,old.L,old.cap.rho,width,transition)
        self.metric_id=hashlib.sha256((old.metric_id+json.dumps(dict(activation='logistic-reciprocal-Cinfty-v1',width=width,transition=transition,rho=old.cap.rho),sort_keys=True)).encode()).hexdigest()
    def fields(self,t,u):
        t,u=np.atleast_1d(t),np.atleast_1d(u)
        P=self.free.fields(t,u)
        r=np.stack([np.repeat(self.free.rs(t,i),len(u)) for i in range(3)])
        return blend(t,u,self.L,self.cap,self.p,self.width,self.transition,P,r)[0]

def screen(state):
    ends=np.linspace(0,1,241)
    if hasattr(state,'width'):
        ends=np.unique(np.r_[ends,1-(state.width+np.linspace(0,1,41)*state.transition)/state.L])
    t=midpoint_grid(ends);u=np.linspace(0,np.pi/2,97)
    P=state.fields(t,u);r=np.stack([np.repeat(state.rs(t,i),len(u)) for i in range(3)])
    W2=2*P[0]-(P[1]/state.L)**2-(P[2]/r[0])**2
    base=dict(metric_id=state.metric_id,min_W2=float(W2.min()),min_r=float(r[0].min()))
    if W2.min()<=0 or r[0].min()<=0:return dict(**base,valid=False)
    B,C,_,_,vend,_=transport(t,u,P,r,state.L,return_end=True)
    return dict(**base,valid=True,**summary(B,C,ends,u),terminal_v_max=float(abs(vend).max()))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pole');p.add_argument('flat');p.add_argument('out');a=p.parse_args()
    out=Path(a.out);out.mkdir(exist_ok=True,parents=True);rows=[]
    for label,path in [('pole',a.pole),('flat',a.flat)]:
        old=State(path);baseline=screen(old)
        print(json.dumps(dict(stage='unactivated_baseline',source=label,**baseline)),flush=True)
        for width,transition in [(0.04,.12),(.085,.20),(.12,.32)]:
            diagnostic=diagnose(old,width,transition)
            state=Activated(old,width,transition);test=screen(state);tag=f'{label}-{width:g}-{transition:g}'
            entry=dict(tag=tag,source_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),source_metric_id=old.metric_id,
                       width=width,transition=transition,diagnostic=diagnostic,world_transport=test)
            # The true free profile must already differ from its straight extension at
            # turn-on; otherwise a finite-order spline boundary is merely moved outward.
            nonzero=abs(diagnostic['mean_radius_free_minus_cylinder_at_turn_on'])>1e-10
            chosen=bool(test['valid'] and nonzero and test['spectral_max']<max(.12,3*baseline['spectral_max'])
                        and test['terminal_v_max']<.2)
            entry['eligible_for_independent_development']=chosen
            print(json.dumps(dict(stage='activated_input',**entry)),flush=True);rows.append(entry)
            if chosen:
                print(json.dumps(dict(stage='independent_development',tag=tag)),flush=True)
                develop(state,str(out/(tag+'.npz')),121,160)
    (out/'activation-parameters.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
