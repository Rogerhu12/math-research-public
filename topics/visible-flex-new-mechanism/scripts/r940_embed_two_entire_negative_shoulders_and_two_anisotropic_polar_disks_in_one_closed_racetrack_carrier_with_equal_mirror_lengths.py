"""Insert two actual periodic GC shoulders and two off-axis spherical-metric caps in a complete closed carrier."""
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
qa,wa=leggauss(24)
R=cfg['positive_R'];h=cfg['spindle_ratio'];a=R*h
center=cfg['whole_cap_planar_radius'];outside=cfg['top_blend_end_radius']
def point_cap_jet(x,y,z):
    r2=x*x+z*z
    # Stereographic normal-plane distance, with the Euclidean metric at its origin.
    den=1+r2/(4*R*R);co=(1-r2/(4*R*R))/den;u=x/(R*den);v=z/(R*den)
    lat=v.unary(np.arcsin(v.v),1/np.sqrt(1-v.v*v.v),v.v/(1-v.v*v.v)**1.5)
    t=u/co
    phi=t.unary(np.arctan(t.v),1/(1+t.v*t.v),-2*t.v/(1+t.v*t.v)**2)/h
    vv=lat.v;t=vv[...,None]*(1+qa)/2
    zz=R*vv/2*np.sum(wa*np.sqrt(1-(h*np.sin(t))**2),axis=-1)
    rho=np.sqrt(1-(h*np.sin(vv))**2)
    znew=lat.unary(zz,R*rho,-R*h*h*np.sin(vv)*np.cos(vv)/rho)
    xnew=a*lat.cos()*phi.sin()
    ynew=H+a*(lat.cos()*phi.cos()-1)
    blend=1-ss((r2-center**2)/(outside**2-center**2))
    return [x+blend*(xnew-x),y+blend*(ynew-y),z+blend*(znew-z)]
xp=upper[:,:,0]
rad=np.hypot(xp[...,0],xp[...,2])
polar=(abs(xp[:,:,1]-H)<1.e-9)&(rad<outside+1e-10)
old_polar=upper[polar].copy();upper[polar]=entries(point_cap_jet(*jets(old_polar)))
def cap_speed(t,axis):
    rr=Jet(t,1.);zero=Jet(np.zeros_like(t));yy=Jet(np.full_like(t,H))
    vals=point_cap_jet(rr,yy,zero) if axis==0 else point_cap_jet(zero,yy,rr)
    return np.sqrt(sum(v.c[1]**2 for v in vals))
grid=np.linspace(0.,outside,2001)
delta=simpson(np.linalg.norm(small[:,[0,len(s)//4],2],axis=-1)-1,x=sample,axis=0)
delta+=np.array([simpson(cap_speed(grid,i)-1,x=grid) for i in range(2)])
# A vertical correction supported on the actual first bent strong meridian outside the hard cylinder.
ymin,ymax=cfg['length_correction_heights']
yy=upper[:,0,0,1];vel=upper[:,0,2];acc=upper[:,0,5];speed=np.linalg.norm(vel,axis=1);Ty=vel[:,1]/speed
dy=(acc[:,1]-vel[:,1]*np.sum(vel*acc,axis=1)/speed**2)/(speed*np.maximum(vel[:,1],1.e-12))
idx=np.flatnonzero((yy>ymin-.09)&(yy<ymax+.09)&(vel[:,1]>1.e-7))
idx=idx[np.r_[True,np.diff(yy[idx])>1.e-11]]
assert np.all(np.diff(yy[idx])>0) and yy[idx[0]]<ymin and yy[idx[-1]]>ymax
tinterp=CubicHermiteSpline(yy[idx],Ty[idx],dy[idx])
def lift(y):
    z=(y-ymin)/(ymax-ymin);z=sel(z.v<=0,0.,sel(z.v>=1.,1.,z))
    return 256*z**4*(1-z)**4
iy=np.linspace(ymin,ymax,1001);tt=tinterp(iy);vpr=lift(Jet(iy,1.)).c[1]
def length_difference(c):
    w=c*vpr*(2+c*vpr)
    return delta[0]-delta[1]+simpson(w*tt/(np.sqrt(1+w*tt*tt)+1),x=iy)
samples=np.r_[0,np.geomspace(1e-6,.12,70),-np.geomspace(1e-6,.12,70)];samples=np.sort(samples)
values=np.array([length_difference(t) for t in samples])
brackets=[(a,b) for a,b,x,y in zip(samples[:-1],samples[1:],values[:-1],values[1:]) if x*y<=0]
if not brackets:raise ValueError(('length registry did not bracket',delta.tolist(),values.min(),values.max()))
aa,bb=min(brackets,key=lambda ab:max(abs(x) for x in ab))
amp=brentq(length_difference,aa,bb,xtol=5e-15)
print('two full physical axis-length shifts and strong correction',delta.tolist(),amp,length_difference(amp),
      'independent axial speed extrema',tt.min(),tt.max(),flush=True)
iyrows=np.flatnonzero(((upper[:,:,0,1]>ymin)&(upper[:,:,0,1]<ymax)).any(axis=1))
ang=Jet(2*np.pi*s/P,2*np.pi/P)
aa=upper[iyrows].copy();xx,yy,zz=jets(aa)
upper[iyrows]=entries([xx,yy+amp*lift(yy)*ang.cos()**2,zz])
poles=ref['pole_six'].copy()
poles[1,3,1]=-h/R;poles[1,5,1]=-1/a
poles[0,3,1]=1/a;poles[0,5,1]=h/R
full=np.concatenate([upper[:0:-1]*np.array([1,-1,1]),upper]);m=len(upper)
full[:m-1,:,[2,4],:]*=-1
normal=np.cross(full[:,:,2],full[:,:,1])
norm=np.linalg.norm(normal,axis=-1);normal/=norm[...,None]
V=np.r_[full[:,:,0].reshape(-1,3),poles[:,0]];F=g['sphere_tri'](len(full),len(s))
N=np.r_[normal.reshape(-1,3),[[0,-1,0],[0,1,0]]]
r=.943
peaks=[];mink=1e12
for cut in np.array_split(np.arange(len(full)),24):
    W=full[cut];T=W[:,:,1:3];G=T@T.swapaxes(-1,-2)
    L=np.linalg.inv(np.linalg.cholesky(G))
    sec=(W[:,:,3:6]*normal[cut,:,:,None].swapaxes(-1,-2)).sum(axis=-1)
    B=sec[:,:,[0,1,1,2]].reshape(G.shape);kv=np.linalg.eigvalsh(L@B@L.swapaxes(-1,-2))
    peaks.append(np.max(np.abs(kv)));mink=min(mink,kv.min())
body=dict(vertices=len(V),faces=len(F),max_curvature=max(peaks),pole_curvatures=[1/a,h/R],
          pointD=2*np.linalg.norm(V,axis=1).max(),insideD=2*(r+np.linalg.norm(V-r*N,axis=1).max()),
          ordinary_positive_gap=cKDTree(V).query(V+r*N,workers=2)[0].min()-r,
          ordinary_negative_gap=cKDTree(V).query(V-r*N,workers=2)[0].min()-r,
          opposite_center_gap=cKDTree(V-r*N).query(V+r*N,workers=2)[0].min()-2*r,minimum_area=norm.min())
print('actual complete newly joined spatial certification mesh',json.dumps({k:float(v) if np.ndim(v)==0 else v for k,v in body.items()}),flush=True)
newsoft=np.r_[wall,ref['upper_core_height'],float(ref['top_core_start_radius'])+ref['top_inward_radius_coordinate']+ref['upper_core_height'][-1]]
u=np.clip((newsoft-1.08)/.25,0,1);M=np.c_[u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2/.25,60*u*(1-u)*(1-2*u)/.25**2]
M=np.r_[M[:0:-1]*[1,-1,1],M]
hard=np.zeros(upper.shape[:2],np.int8);hard[:len(wall)]=(wall[:,None]<=1.08+1e-11)+2*((wall[:,None]>1.08+1e-11)&(wall[:,None]<=1.08+Wc+1e-11))
hard[polar&(rad<=center+1e-12)]=3;hard=np.r_[hard[:0:-1],hard]
# An exact row interpolation from the old mesh allows reusing an existing material-coordinate field.
oldrows=np.r_[np.interp(wall,oldwall,np.arange(nw)),np.arange(nw,len(old))]
oldrows=np.r_[len(old)-1-oldrows[:0:-1],len(old)-1+oldrows]
record={key:ref[key] for key in ref.files if key not in {'V','F','world_six_global_rows','world_normal','upper_wall_y','pole_six','radial_material_mask_jets'}}
record.update(V=V,F=F,world_six_global_rows=full,world_normal=normal,upper_wall_y=wall,pole_six=poles,
              radial_material_mask_jets=M,hard_region=hard,fractional_original_row=oldrows,
              whole_positive_intrinsic_geodesic_radius=2*R*np.arctan(center/(2*R)),spindle_R=R,spindle_a=a,
              strong_length_correction_amplitude=amp,original_axis_length_shifts=delta,negative_full_width=Wc,
              gc_refinement_max=checks.max(axis=0),new_whole_geometry=json.dumps(body))
record['horizontal_core_curvature']=env['g']['profile'](s)[3]
record['horizontal_core_curvature_s']=env['g']['profile'](s)[4]
np.savez_compressed(out/'complete-two-negative-shoulders-and-two-anisotropic-positive-caps.npz',**record)
