"""Price both signs of native first-variation columns together with the nonlinear characteristic packets."""
import argparse
from pathlib import Path
import sys
import importlib.util

import numpy as np
from scipy.linalg import cho_solve_banded

loc=Path(__file__).resolve().parent
for name in ("packet_minimax.py","fdae-fixed-packet-minimax.py"):
    if (loc/name).exists():break
else:raise FileNotFoundError("put registered packet_minimax.py beside this file")
spec=importlib.util.spec_from_file_location("physical_packet_exchange",loc/name)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
packets=m.rel.relaxed


def augment(A,grid,c,sites,peak,opt):
    native=packets(A,grid,c,sites,peak,opt)
    _,rows=grid.score(c,True)
    centers=[]
    picks=sorted(rows,key=lambda p:-p[0])
    for p in picks:
        v,j,t,u,sgn=p[:5]
        if v<peak*.55:break
        q=float(A.qpos(grid.s,j,np.array([t]))[0])
        if all(sgn!=zz[4] or abs(q-zz[1])>.011 or abs(u-zz[2])>.045 for zz in centers):
            centers.append((j,q,u,t,sgn,v,p))
            if len(centers)>=cfg.greens:break
    factors=[A.inverse(grid.s,scale) for scale in cfg.ell]
    add=[]
    for j,q,u,t,sgn,v,p in centers:
        cov=np.outer(p[5],p[7])+np.outer(p[6],p[8])
        for ff in factors:
            col=np.stack([cho_solve_banded(f,cov[:,k],check_finite=False) for k,f in enumerate(ff)],axis=1)
            add.append(col/np.linalg.norm(col))
    m.base.emit("signed-native-positions",rows=[list(x[:6]) for x in centers],length_scales=cfg.ell,columns=len(add))
    return np.concatenate([native,np.stack(add,axis=-1)],axis=-1)

if __name__=="__main__":
    args=argparse.ArgumentParser(add_help=False)
    args.add_argument("--greens",type=int,default=20)
    args.add_argument("--ell",type=float,nargs="+",default=[.045,.10])
    cfg,rest=args.parse_known_args()
    sys.argv=[sys.argv[0],*rest];m.rel.relaxed=augment;m.main()
