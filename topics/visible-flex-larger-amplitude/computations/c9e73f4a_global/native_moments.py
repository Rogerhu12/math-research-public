"""Read the actual 2396 or supplied fixed native donor and compute full intrinsic cylindrical observables."""
import argparse, json
from pathlib import Path
import numpy as np
from cartesian_capacity import reductions, capacity
from c9e73f4a_transport_parent import reopen
from c9e73f4a_boundary_forcing import ConformalLength

def read(g,ss,nq,phase=0.):
    if nq%4:raise ValueError('four equal mirror quadrants required')
    u=(np.arange(nq)+phase)*2*np.pi/nq
    fold=np.mod(u,np.pi);sgn=np.where(fold<=np.pi/2,1.,-1.);fold=np.where(fold>np.pi/2,np.pi-fold,fold)
    if phase==0.:fold=np.where(np.abs(fold)<1e-14,0.,fold)
    q,ind=np.unique(np.round(fold,14),return_inverse=True);q=np.clip(q,0.,np.pi/2);rows=[]
    for i in range(0,len(ss),4):
        jets=[np.moveaxis(f,0,-1) for f in g.world_jets(ss[i:i+4],q)]
        quadrant=reductions(*jets)[:,ind];quadrant[:,:,1]*=sgn;rows.append(quadrant)
    return np.concatenate(rows)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('source','warm','collar','state','sha','mix','guide'):p.add_argument(n)
    p.add_argument('--levels',nargs='+',type=int,default=[1,2,4])
    a=p.parse_args()
    g,ch,c,*_=reopen(Path(a.source),Path(a.warm),Path(a.collar),Path(a.state),a.sha,Path(a.mix),Path(a.guide))
    span=ConformalLength(ch,c).prefix[-1]
    for ref in a.levels:
        # The smooth FEM grid deliberately has no artificial sub-roundoff intervals between distinct source knots.
        # True jets are always evaluated by the archived source at frozen input, including its genuine cylinder.
        ss=np.unique(np.r_[np.linspace(0,1,64*ref+1),g.base.ends,g.conformal_breaks,0.,1.])
        ss=ss[np.r_[True,np.diff(ss)>1e-9]]
        if ss[-1]!=1.:ss[-1]=1.
        nq=32*ref;tab=read(g,ss,nq)
        gg=(.5-.5/np.sqrt(3),.5+.5/np.sqrt(3))
        cc={(x,y):read(g,ss[:-1]+x*np.diff(ss),nq,y) for x in gg for y in gg}
        d=capacity(ss,tab,span,cell_table=cc);d['source']=a.sha
        print(json.dumps(d),flush=True)
