"""All material phases on both former rotational shoulders of a true sector-control descendant."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

B=load('2f975-closure-three-sector-time-fibers');J=B.J;F,C,T,S,I=B.F,B.C,B.T,B.S,B.I
Tile=load('3f95_strong_waist_rich_revolution_tube_tiles');Tile.S=S;Tile.C=C;Tile.T=T;Tile.I=I
D=F.D


def shoulder(f,side,sub):
    v=S.rows([C.box(a,b) for a,b in sub]);e,g,p,_=D.flat(f.ref,side)
    G=D.value(g,v);P=D.value(p,v);r=G.sqrt();rp=D.value(D.diff(g),v)/(2*r)
    rpp=D.value(D.diff(D.diff(g)),v)/(2*r)-rp.square()/r
    d=(P/G).sqrt();dp=(D.value(D.diff(p),v)-P*D.value(D.diff(g),v)/G)/(2*G*d)
    if np.max(d.h)>.1:raise ValueError('height primitive enclosure')
    sig=1 if side else -1
    z=sig*(C.rat(S.c*S.fz)+I(0,(S.powi(C.rat(f.v),3)/30).h))
    zp=sig*v.square()*d;zpp=sig*(2*v*d+v.square()*dp);O=I(0)
    return [[r,O,z],[rp,O,zp],[O,r,O],[rpp,O,zpp],[O,rp,O],[-r,O,O]]


def run(o):
    if min(o.rad,o.angles,o.phase,o.batch)<=0 or o.phase&(o.phase-1):raise ValueError('positive cells and dyadic time grid required')
    if o.radius<=0:raise ValueError('radius')
    T.Arc=lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.native,o.reference,o.overlay,o.arc)
    field=B.Fibers(o.native,o.reference,o.overlay,o.packet,o.kind,o.arc)
    if [F.sha(o.native),F.sha(o.reference),F.sha(o.overlay)]!=['257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f','275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5','f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6']:raise ValueError('foreign sector base')
    R=C.rat(o.radius);root=S.F.Bound();time=[Q(i,o.phase) for i in range(o.phase+1)]
    grid=[f.v*i/o.rad for i in range(o.rad+1)]
    best=np.full(5,np.inf);bad=0;cells=0
    for side in [True,False]:
        for k in range(0,o.rad,o.batch):
            sub=list(zip(grid[k:min(k+o.batch,o.rad)],grid[k+1:min(k+o.batch,o.rad)+1]))
            xyz=shoulder(f,side,sub);ph=C.parts(root,sub,side,True,False);co=field.radial(sub,ph,side,True)
            for half in (0,1):
                for a in range(0,o.angles,o.tile):
                    b=min(a+o.tile,o.angles);ang,tb=Tile.tables(o.angles,half,a,b,[field.ks])
                    xyz0=J.world_warp(xyz,ang,time[:-1],time[1:]);xyz1=field.add(xyz0,co,tb[0],time[:-1],time[1:]);bounds=J.gates(xyz1,side,R)
                    full=np.broadcast_arrays(*bounds,np.empty((len(sub),b-a,o.phase)))[:-1]
                    best=np.minimum(best,[float(v.min()) for v in full]);bad+=int(np.count_nonzero(np.minimum.reduce(full)<=0));cells+=len(sub)*(b-a)*o.phase
    rec=dict(physical=field.physical,g=field.metric,archive=field.archive,source=F.sha(__file__),fiber_source=F.sha(B.__file__),warp_source=F.sha(J.__file__),kind=o.kind,inputs=[F.sha(p) for p in (o.native,o.reference,o.overlay)],arc=o.arc,radius=str(o.radius),cut=str(f.v),rad=o.rad,half_azimuth=o.angles,phase=o.phase,batch=o.batch,tile=o.tile,cells=cells,bad=bad,margins=best.tolist(),whole_both_shoulders=bool(bad==0))
    o.out.write_text(json.dumps(rec));print(json.dumps(rec),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ['native','reference','overlay','packet','out']:p.add_argument(n,type=Path)
    p.add_argument('--kind',choices=['d3-two','c3-two','c3-five'],required=True);p.add_argument('--radius',type=Q,default=Q('.37'))
    for n,v in [('rad',48),('angles',96),('phase',8),('batch',8),('tile',48),('arc',4096)]:p.add_argument('--'+n,type=int,default=v)
    run(p.parse_args())
