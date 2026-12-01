"""Refine a nonaxisymmetric physical position on both moving inner wings at the fixed b11c metric."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

D=load('3f95_strong_waist_inner_codazzi_positions')
R,C,S=D.R,D.C,D.S

def inspect(fam,grid):
    nr,na,nt=grid
    u=2*np.pi*(np.arange(na)+.371)/na
    x=np.unique(np.r_[0.,fam.cut,.045,.15*(np.arange(nr)+.447)/nr])
    delta=np.zeros(4);where=[None]*4;atnodes=[0.,0.,0.,0.]
    for h in np.linspace(0,np.pi/3,nt):
        for j in (2,3):
            v=x if j==2 else 1-x
            z=fam.six(j,v,u,h)
            p,V,U,A,B,E=z
            g,_,_=fam.original.geometry(j,v,u)
            X=np.stack((V,U),axis=-2);I=X@X.swapaxes(-1,-2)
            inv=np.linalg.inv(np.linalg.cholesky(g))
            gram=inv@I@inv.swapaxes(-1,-2)-np.eye(2)
            G=abs(np.linalg.eigvalsh(gram)).max(axis=-1)
            n=np.cross(V,U);n/=np.linalg.norm(n,axis=-1)[...,None]
            II=np.stack([np.sum(n*y,axis=-1) for y in (A,B,B,E)],axis=-1).reshape(I.shape)
            iv=np.linalg.inv(np.linalg.cholesky(I))
            K=abs(np.linalg.eigvalsh(iv@II@iv.swapaxes(-1,-2))).max(axis=-1)
            for k,y in enumerate((G,K,abs(gram[:,:,0,0]),abs(gram[:,:,1,1]))):
                ij=np.unravel_index(np.argmax(y),y.shape);a=float(y[ij])
                if a>delta[k]:
                    where[k]=[j,float(x[ij[0]]),float(u[ij[1]]),float(h)];delta[k]=a
                t=h/(np.pi/3)*(len(fam.c)-1)
                if abs(t-round(t))<1e-10:atnodes[k]=max(atnodes[k],a)
    return dict(grid=grid,gram_K_E_G=delta.tolist(),where=where,at_exact_time_nodes=atnodes)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for x in ('exterior','opening','dir'):p.add_argument(x,type=Path)
    p.add_argument('--levels',type=int,default=3)
    v=p.parse_args();v.dir.mkdir(parents=True,exist_ok=True)
    parent=R.load_family(v.exterior,v.opening)
    for i,(cells,modes,angles,phases) in enumerate(((28,96,384,5),(58,192,768,9),(112,320,1280,13))[:v.levels]):
        dest=v.dir/f'inner-physical-{cells}-{modes}-{phases}.npz'
        D.build(parent,dest,cells,modes,angles,phases,.15)
        fam=D.Family(parent,dest,.15)
        for grid in ((71,199,17),(94,281,25)):
            result=inspect(fam,grid)
            print(json.dumps(dict(stage='resolved-moving-inner-physical-wing',level=i+1,cells=cells,modes=modes,
                                  phases=phases,archive=C.sha(dest),physical=fam.physical,parent=parent.physical,
                                  g=parent.original.metric_id,**result)),flush=True)
