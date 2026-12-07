"""Keep the entire true saddle shoulders, move the whole positive cap by a single height and close both mirror lengths."""
import ast
import json
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson
from scipy.optimize import brentq,minimize_scalar
from scipy.spatial import cKDTree
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
bank=Path(sys.argv[3])
ref=np.load(next(bank.rglob('complete-nonconstant-strong-arc-carrier-with-unchanged-large-circular-seat.npz')))
qfile=next(bank.rglob('complete-two-negative-shoulders-and-two-anisotropic-positive-caps.npz'),None)
checkpoint=None
old=ref['world_six_global_rows'];old=old[(len(old)-1)//2:]
if qfile is not None:
    prior=np.load(qfile);upper=prior['world_six_global_rows'];upper=upper[(len(upper)-1)//2:].copy()
    wall=prior['upper_wall_y'];upper[len(wall):]=old[len(ref['upper_wall_y']):]
else:
    checkpoint=np.load(next(bank.rglob('retained-actual-subwidth-shoulder-checkpoint.npz')))
    wall=checkpoint['wall'];upper=np.concatenate([checkpoint['newwall'],old[len(ref['upper_wall_y']):]])
    prior=dict(material_s=ref['material_s'],period=ref['period'],negative_full_width=float(cfg['negative_full_width']),
               horizontal_core_curvature=checkpoint['horizontal_core_curvature'],
               horizontal_core_curvature_s=checkpoint['horizontal_core_curvature_s'],gc_refinement_max=checkpoint['checks'].max(axis=0))
s=prior['material_s'];P=float(prior['period']);H=float(ref['physical_top_height'])
Wc=float(prior['negative_full_width']);g={'np':np}
for node in ast.parse(Path(cfg['seat_source']).read_text()).body:
    if isinstance(node,(ast.ClassDef,ast.FunctionDef)) and node.name in {'Jet','asjet','select','smoothstep','sphere_tri'}:
        exec(compile(ast.Module([node],type_ignores=[]),cfg['seat_source'],'exec'),g)
Jet=g['Jet'];sel=g['select'];ss=g['smoothstep']
def entries(c):return np.stack([np.stack(np.broadcast_arrays(*[w.c[i] for w in c]),-1) for i in range(6)],-2)
def jets(W):return [Jet(*np.moveaxis(W[...,j],-1,0)) for j in range(3)]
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
    ynew=H+raise_height+a*(lat.cos()*phi.cos()-1)
    blend=(1-ss((r2-center**2)/(outside**2-center**2)) if original else
           1-ss((sel(r2.v<center**2,center**2,r2)**.5-center)/(outside-center)))
    return [x+blend*(xnew-x),y+blend*(ynew-y),z+blend*(znew-z)]
def arc_difference(gr):
    ans=[]
    for axis in range(2):
        rr=Jet(gr,1.);zero=Jet(np.zeros_like(gr));yy=Jet(np.full_like(gr,H))
        q=point_cap_jet(rr,yy,zero) if axis==0 else point_cap_jet(zero,yy,rr)
        ans.append(simpson(np.sqrt(sum(a.c[1]**2 for a in q))-1,x=gr))
    return np.array(ans)
original=True;raise_height=0.;outside=1.13
delta=(prior['original_axis_length_shifts']-arc_difference(np.linspace(0.,outside,2001)) if checkpoint is None else
       simpson(np.linalg.norm(checkpoint['small'][:,[0,len(s)//4],2],axis=-1)-1,x=checkpoint['sample'],axis=0))
original=False;outside=cfg['top_blend_end_radius']
grid=np.unique(np.r_[np.linspace(0,center,257),np.linspace(center,outside,769)])
def diff(height):
    global raise_height
    raise_height=height
    e=delta+arc_difference(grid)
    return e[0]-e[1]
ends=cfg['height_root_bracket'];signs=[diff(t) for t in ends];print('retained exact shoulder length increments',delta.tolist(),'changed cap endpoint signs',signs,flush=True)
heightroot=brentq(diff,*ends,xtol=5e-15);raise_height=heightroot
delta=delta+arc_difference(grid)
print('actual common cap translation',heightroot,'two full mirror length increments',delta.tolist(),flush=True)
xp=upper[:,:,0];rad=np.hypot(xp[...,0],xp[...,2])
polar=(abs(xp[:,:,1]-H)<1.e-9)&(rad<outside+1.e-10)
rows_inside=rad<outside+1.e-10
top_rows=np.arange(len(upper))>=len(wall)+len(ref['upper_core_height'])
if np.any(rows_inside & top_rows[:,None] & ~polar):raise ValueError('requested transition leaves the existing flat polar disk')
upper[polar]=entries(point_cap_jet(*jets(upper[polar].copy())))
amp=0.
poles=ref['pole_six'].copy()
poles[1,0,1]+=raise_height;poles[0,0,1]-=raise_height
poles[1,3,1]=-h/R;poles[1,5,1]=-1/a
poles[0,3,1]=1/a;poles[0,5,1]=h/R
full=np.concatenate([upper[:0:-1]*np.array([1,-1,1]),upper]);m=len(upper)
full[:m-1,:,[2,4],:]*=-1
normal=np.cross(full[:,:,2],full[:,:,1])
norm=np.linalg.norm(normal,axis=-1);normal/=norm[...,None]
V=np.r_[full[:,:,0].reshape(-1,3),poles[:,0]];F=g['sphere_tri'](len(full),len(s))
N=np.r_[normal.reshape(-1,3),[[0,-1,0],[0,1,0]]]
r=.944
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
C=V-r*N
side=C[:,0]*N[:,0]+C[:,2]*N[:,2];cy=C[:,1];ny=N[:,1]
def capsule_support(length):return float(np.min(side+ny*(cy-np.clip(cy,-length,length))))
ll=np.linspace(2.75,3.5,101);sv=np.array([capsule_support(t) for t in ll]);i=np.argmax(sv)
op=minimize_scalar(lambda x:-capsule_support(x),bounds=(ll[max(0,i-1)],ll[min(i+1,len(ll)-1)]),method='bounded')
body.update(capsule_segment_half_length=float(op.x),whole_minimum_capsule_support=float(-op.fun),actual_cap_raise=raise_height,
            retained_surface_P4_curvature_radius=r)
print('actual complete newly joined spatial certification mesh',json.dumps({k:float(v) if np.ndim(v)==0 else v for k,v in body.items()}),flush=True)
newsoft=np.r_[wall,ref['upper_core_height'],float(ref['top_core_start_radius'])+ref['top_inward_radius_coordinate']+ref['upper_core_height'][-1]]
u=np.clip((newsoft-1.08)/.25,0,1);M=np.c_[u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2/.25,60*u*(1-u)*(1-2*u)/.25**2]
M=np.r_[M[:0:-1]*[1,-1,1],M]
hard=np.zeros(upper.shape[:2],np.int8);hard[:len(wall)]=(wall[:,None]<=1.08+1e-11)+2*((wall[:,None]>1.08+1e-11)&(wall[:,None]<=1.08+Wc+1e-11))
hard[polar&(rad<=center+1e-12)]=3;hard=np.r_[hard[:0:-1],hard]
# An exact row interpolation from the old mesh allows reusing an existing material-coordinate field.
oldrows=np.r_[np.interp(wall,ref['upper_wall_y'],np.arange(len(ref['upper_wall_y']))),np.arange(len(ref['upper_wall_y']),len(old))]
oldrows=np.r_[len(old)-1-oldrows[:0:-1],len(old)-1+oldrows]
record={key:ref[key] for key in ref.files if key not in {'V','F','world_six_global_rows','world_normal','upper_wall_y','pole_six','radial_material_mask_jets'}}
record.update(V=V,F=F,world_six_global_rows=full,world_normal=normal,upper_wall_y=wall,pole_six=poles,
              radial_material_mask_jets=M,hard_region=hard,fractional_original_row=oldrows,
              whole_positive_intrinsic_geodesic_radius=2*R*np.arctan(center/(2*R)),spindle_R=R,spindle_a=a,
              strong_length_correction_amplitude=amp,original_axis_length_shifts=delta,negative_full_width=Wc,
              gc_refinement_max=prior['gc_refinement_max'],physical_top_height=H+raise_height,original_flat_reference_plane_height=H,actual_cap_raise=raise_height,new_whole_geometry=json.dumps(body))
record['horizontal_core_curvature']=prior['horizontal_core_curvature']
record['horizontal_core_curvature_s']=prior['horizontal_core_curvature_s']
np.savez_compressed(out/'complete-height-matched-closed-racetrack-hard-saddles-and-positive-spindle-caps.npz',**record)
