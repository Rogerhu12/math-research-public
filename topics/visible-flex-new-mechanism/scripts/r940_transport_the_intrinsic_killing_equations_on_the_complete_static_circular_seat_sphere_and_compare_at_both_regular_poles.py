"""Killing transport of a specified unit material clock on both halves of a complete physical sphere."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.spatial.distance import pdist

cfg_path,bank_path,out_path=map(Path,sys.argv[1:4])
cfg=json.loads(cfg_path.read_text())
out_path.mkdir(parents=True,exist_ok=True)
source=Path(cfg['carrier_source']).read_text()
original_argv=sys.argv[:]
sys.argv=['carrier',cfg['carrier_configuration'],str(out_path)]
geom={}
exec(compile(source[:source.rindex('W0=W')],cfg['carrier_source'],'exec'),geom)
sys.argv=original_argv
bank=np.load(next(bank_path.rglob('complete-static-high-sphere-for-a-rotational-metric-and-one-large-rigid-seat.npz')))
s=bank['material_s'];period=float(bank['period']);ds=period/len(s)
y=bank['upper_wall_y'];psi=bank['high_cap_psi'];whole=bank['world_six_global_rows'];all_normals=bank['world_normal']
center=len(whole)//2
p0=np.arctan(np.sqrt(.996));p1=np.arctan(np.sqrt(.998))
p_edge1=.5*np.arccos(1e-6);p_edge2=.5*np.arccos(-1e-6)
p_final=1.37
cap_edges=np.unique(np.r_[p0,psi[psi<p_final],p_final,p1,1.0,1.14,1.16,1.36])
cap_edges=cap_edges[(cap_edges>=p0)&(cap_edges<=p_final)]
r=geom['B']+geom['w']
def dot(x,y):return np.sum(x*y,axis=-1)
def connection(W,N,axis):
    fs,fv,fss,fsv,fvv=[W[...,i,:] for i in (1,2,3,4,5)]
    width=np.linalg.norm(fs,axis=-1);E=fs/width[...,None];B=np.cross(N,E)
    K=(dot(N,fss)*dot(N,fvv)-dot(N,fsv)**2)/dot(np.cross(fs,fv),np.cross(fs,fv))
    D=(fs,fv)[axis];mixed=(fss,fsv)[axis]
    return np.stack([dot(D,E),dot(D,B),dot(mixed,B)/width,K],axis=-1),E,B
def advance(z,C,h):
    t1,t2,spin,K=np.moveaxis(C,-1,0)
    def apply(Z):
        a,b,w=np.moveaxis(Z,-1,0)
        return np.stack([spin*b-w*t2,-spin*a+w*t1,K*(a*t2-b*t1)],axis=-1)
    x=(spin**2+K*(t1*t1+t2*t2))*h*h
    root=np.sqrt(np.abs(x));sn=np.broadcast_to(h,root.shape).copy()
    co=np.broadcast_to(.5*h*h,root.shape).copy()
    near=np.abs(x)<1e-6;pos=(x>=1e-6);neg=(x<=-1e-6)
    sn[near]=h*(1-x[near]/6+x[near]**2/120)
    co[near]=h*h*(.5-x[near]/24+x[near]**2/720)
    sn[pos]=h*np.sin(root[pos])/root[pos]
    co[pos]=h*h*.5*(np.sin(root[pos]/2)/(root[pos]/2))**2
    sn[neg]=h*np.sinh(root[neg])/root[neg]
    co[neg]=h*h*.5*(np.sinh(root[neg]/2)/(root[neg]/2))**2
    d=apply(z)
    return z+sn[...,None]*d+co[...,None]*apply(d)
def record(rows,z,W,N,rad,Cv,side,coordinate):
    C,E,B=connection(W,N,0);xyz=z[:,0,None]*E+z[:,1,None]*B
    # Two different angular integration grids. The residual per unit length is a diagnostic.
    C1=.5*(C+np.roll(C,-1,axis=0))
    defect=np.roll(z,-1,axis=0)-advance(z,C1,ds)
    C2=np.roll(C,-1,axis=0)
    coarse=np.roll(z,-2,axis=0)-advance(z,C2,2*ds)
    geom_width=np.maximum(np.linalg.norm(W[:,1],axis=1),.001)
    rows.append((rad,coordinate,xyz.copy(),z.copy(),Cv.copy(),defect/ds/geom_width[:,None],coarse/(2*ds)/geom_width[:,None]))
def solve(side,refine):
    ids=center+side*np.arange(len(y))
    wall=whole[ids].copy();wall[:, :,2]*=side;wall[:,:,4]*=side
    wn=all_normals[ids]
    C,_,_=connection(wall,wn,1)
    interp=PchipInterpolator(y,C,axis=0)
    z=np.zeros((len(s),3));z[:,0]=1
    rows=[];full_length=np.zeros(len(s));hard=0.;wall_gram_phase=[]
    record(rows,z,wall[0],wn[0],y[0],C[0],side,0)
    for i in range(1,len(y)):
        h=(y[i]-y[i-1])/refine
        for j in range(refine):
            q=interp(y[i-1]+(j+.5)*h);z=advance(z,q,h)
            full_length+=h*np.hypot(q[:,0],q[:,1])
        if y[i]<=1.22000001:
            pp=geom['Psol'](max(y[i]-1.10,0.))[0]
            pv=geom['Psol'](max(y[i]-1.10,0.))[1]
            hard=max(hard,float(np.max(np.abs(z-[pp,0,side*pv]))))
        record(rows,z,wall[i],wn[i],y[i],C[i],side,0)
    reflection=np.array([1.,float(side),1.])
    middles=[];steps=[];is_end=[]
    for a,b in zip(cap_edges[:-1],cap_edges[1:]):
        h=(b-a)/refine
        for j in range(refine):
            middles.append(a+(j+.5)*h);steps.append(h);is_end.append(j==refine-1)
    middles=np.asarray(middles);steps=np.asarray(steps)
    # Work in chunks to avoid duplicating the high-cap two-jet field in memory.
    for a in range(0,len(steps),16):
        wall_mid,n_mid=geom['cap'](s,middles[a:a+16,None]);wall_mid*=reflection;n_mid*=reflection
        coefficients,_,_=connection(wall_mid,n_mid,1)
        for j,(q,h) in enumerate(zip(coefficients,steps[a:a+16])):
            i=a+j;z=advance(z,q,h);full_length+=h*np.hypot(q[:,0],q[:,1])
            if is_end[i]:
                v=middles[i]+h/2
                W,N=geom['cap'](s,np.array([[v]]));W=W[0]*reflection;N=N[0]*reflection
                Cv,E,B=connection(W,N,1)
                record(rows,z,W,N,v,Cv,side,1)
    # Exact flat-cylinder development through the coordinate pole, verified in its regular chart.
    final_W,final_N=geom['cap'](s,np.array([[p_final]]));W=final_W[0]*reflection;N=final_N[0]*reflection
    Cv,E,B=connection(W,N,1);X=W[:,0];V=z[:,0,None]*E+z[:,1,None]*B
    hX=X[:,0];hY=X[:,1];hZ=X[:,2];eA=np.column_stack([np.abs(hY)/r,-side*hX/r,0*hX])
    eB=np.broadcast_to([0.,0.,-side],X.shape)
    U=r*np.arctan2(hX,np.abs(hY));D=-side*hZ
    polar=np.stack([dot(V,eA)+z[:,2]*D,dot(V,eB)-z[:,2]*U,z[:,2]],axis=-1)
    pole_world=np.column_stack([polar[:,0],0*polar[:,0],-side*polar[:,1]])
    pole=bank['pole_six'][(1+side)//2]
    polar_chart=np.column_stack([pole_world@pole[1],pole_world@pole[2],polar[:,2]])
    # The two reflected material mirrors are actual meridians. Their final open cylinder paths
    # have either pure circumferential or pure axial developed direction, hence known arclength.
    jj=np.array([0,len(s)//4,len(s)//2,3*len(s)//4])
    axis_lengths=full_length[jj]+np.hypot(U[jj],D[jj])
    assert np.max(np.abs(dot(X[:,[0,1]],X[:,[0,1]])-r*r))<1e-11
    dat=dict(material_s=s,period=period,rad=np.array([e[0] for e in rows]),coordinate=np.array([e[1] for e in rows]),
             transported_world=np.array([e[2] for e in rows]),transported_frame=np.array([e[3] for e in rows]),
             radial_connection=np.array([e[4] for e in rows]),angular_defect=np.array([e[5] for e in rows]),
             angular_defect_stride_two=np.array([e[6] for e in rows]),pole_world=pole_world,pole_regular_chart=polar_chart,
             required_omega=2*np.pi/period,pole_angular_speed=polar[:,2],axis_lengths=axis_lengths,axis_ids=jj)
    print('hemisphere',side,'refine',refine,'hard',hard,'two-pole paths',axis_lengths.tolist(),
          'polar field max',np.max(np.linalg.norm(pole_world,axis=-1)),'max pair',pdist(pole_world).max(),
          'omega min max',np.min(polar[:,2]),np.max(polar[:,2]),'required',2*np.pi/period,flush=True)
    print('layer defects',[(a,float(np.max(np.abs(dat['angular_defect'][dat['coordinate']==a])))) for a in [0,1]],flush=True)
    return dat
rec={}
for side in [-1,1]:
    history=None
    for n in cfg['refinements']:
        data=solve(side,n)
        if history is not None:
            print('independent refinement change',side,n,'pole XYZ',np.max(np.linalg.norm(data['pole_world']-history['pole_world'],axis=-1)),
                  'omega',np.max(abs(data['pole_angular_speed']-history['pole_angular_speed'])),'meridian lengths',np.max(abs(data['axis_lengths']-history['axis_lengths'])),flush=True)
        history=data
    np.savez_compressed(out_path/f'actual-intrinsic-clock-transport-and-regular-pole-{side}.npz',**data)
    rec[side]=history
print('reflected-world discrepancy',np.max(abs(rec[1]['pole_world']-rec[-1]['pole_world']*[1,-1,1])),
      'spin parity error',np.max(abs(rec[1]['pole_angular_speed']+rec[-1]['pole_angular_speed'])),flush=True)
