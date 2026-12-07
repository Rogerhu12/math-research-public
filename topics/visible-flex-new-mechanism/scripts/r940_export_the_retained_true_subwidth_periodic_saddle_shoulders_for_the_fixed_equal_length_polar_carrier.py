"""Register just the two true saddle shoulders and their cutoff, before either polar construction."""
import ast
import json
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.spatial import cKDTree
cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);bank=Path(sys.argv[3])
ref=np.load(next(bank.rglob('complete-nonconstant-strong-arc-carrier-with-unchanged-large-circular-seat.npz')))
old=ref['world_six_global_rows'];old=old[(len(old)-1)//2:]
s=ref['material_s'];P=float(ref['period']);H=float(ref['physical_top_height']);nw=len(ref['upper_wall_y'])
args=sys.argv[:];sys.argv=[args[0],args[1],args[2]]
src=Path(cfg['gc_source']).read_text()
newsolver=src[:src.index('    ramp_state,count = advance')]
newsolver+="""
    little=cfg['new_wall_heights']-height
    take=little[(little>=-1.e-12)&(little<=cfg['shoulder_blend_end']+1.e-12)]
    sample=np.unique(np.round(np.r_[0,take,np.linspace(0,cfg['shoulder_blend_end'],181)],13))
    current=0.;y=z;layers=[];tests=[]
    for end in sample:
        if end>current+1.e-15:y,steps=advance(current,end,y,lambda a:.12*a)
        p,q,L,J,j,alpha,C,B,beta,rays=partials(y,.12*end)
        XX,EE,VV,NN,Xs,Es,Vs,Ns=np.split(rays[:,1:],8,axis=1)
        pp,qq=interpolate(np.c_[p,q],angle_map(rays[:,0])).T
        kk=1/pp;mm=qq/pp;nn=qq*mm-(.12*end)**2*pp
        W=np.stack([XX,J*EE,VV,(J*J*kk)[:,None]*NN-J*j*VV,j*EE+(J*mm)[:,None]*NN,nn[:,None]*NN],axis=1)
        layers.append(W);tests.append([maxnorm(Xs-W[:,1]),maxnorm(J*Es-W[:,3]),maxnorm(Vs-W[:,4])])
        current=end
    return sample,np.array(layers),np.array(tests)
"""
Wc=cfg['negative_full_width'];vb=cfg['shoulder_blend_end']
oldwall=ref['upper_wall_y']
add=np.r_[1.08+np.linspace(0,vb,85),1.08+Wc,1.08+vb]
wall=np.unique(np.round(np.r_[oldwall,add],13));assert wall[-1]<1.526
cfg['new_wall_heights']=wall
env={'cfg':cfg};exec(compile(newsolver,cfg['gc_source'],'exec'),env)
prev=None
for n in cfg['reciprocal_angular_resolutions']:
    sample,layers,checks=env['solve'](n)
    if prev is not None:
        print('independent native full-ring six refinement',n,np.linalg.norm(layers-prev,axis=-1).max(axis=(0,1)).tolist(),flush=True)
    prev=layers
print('material-variation residual',checks.max(axis=0).tolist(),flush=True)
sys.argv=args
seat=Path(cfg['seat_source']).read_text()
g={'np':np}
for node in ast.parse(seat).body:
    if isinstance(node,(ast.ClassDef,ast.FunctionDef)) and node.name in {'Jet','select','asjet','smoothstep','sphere_tri'}:
        exec(compile(ast.Module([node],type_ignores=[]),cfg['seat_source'],'exec'),g)
Jet=g['Jet'];sel=g['select'];ss=g['smoothstep']
def entries(c):
    return np.stack([np.stack(np.broadcast_arrays(*[v.c[k] for v in c]),axis=-1) for k in range(6)],axis=-2)
def jets(W):return [Jet(*np.moveaxis(W[...,i],-1,0)) for i in range(3)]
def blend_six(orig,act,weight):
    return entries([x+weight*(y-x) for x,y in zip(jets(orig),jets(act))])
def cylinder(v):
    w=np.broadcast_to(old[0],(len(v),len(s),6,3)).copy();w[:,:,0,1]=1.08+v[:,None];return w
def blend_field(v,W):
    base=cylinder(v)
    t=Jet((v[:,None]-Wc)/(vb-Wc),0.,1/(vb-Wc))
    return blend_six(base,W,1-ss(t))
small=blend_field(sample,layers)
newwall=cylinder(wall-1.08)
index=np.flatnonzero((wall>=1.08-1.e-12)&(wall<=1.08+vb+1.e-12))
newwall[index]=small[np.argmin(abs(sample[:,None]-(wall[index]-1.08)),axis=0)]
upper=np.concatenate([newwall,old[nw:]])
_,_,_,waist_k,waist_ks=env['g']['profile'](s)
np.savez_compressed(out/'retained-actual-subwidth-shoulder-checkpoint.npz',sample=sample,layers=layers,checks=checks,wall=wall,newwall=newwall,small=small,horizontal_core_curvature=waist_k,horizontal_core_curvature_s=waist_ks)
print('complete retained true shoulder checkpoint',layers.shape,checks.max(axis=0),flush=True)
