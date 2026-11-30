"""Pay the large physical gripper shift at its true material coordinate in the fixed R407 metric."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('eight_moments',HERE/'3f95_short_cooriented_tangent_density.py')
D=importlib.util.module_from_spec(sp);sp.loader.exec_module(D)
# These are absolute coordinates at material y=.005 in the OTHER nonruled
# construction. This experiment aims for the same physical numbers on our new
# margin-.008 field, never the other construction's relative translations.
AIMS={0.:(.005002333,-.000119113),np.pi:(.004999404,-.0000390752)}


class Pose:
    def __init__(self,dy,dz,guard=None):
        self.dy,self.dz,self.guard=dy,dz,guard
    def __call__(self,y,w,h,t,a,side):return D.Jet(0.)
    def pose(self,t):return self.dy,self.dz
    def quadrature_window(self,y,w,h):
        v=D.window(y,w,h)
        if self.guard is None:return v
        return v*np.interp(y,*self.guard)


def guard_field(R):
    yy=R.all_y;top=np.zeros(len(yy))
    for t in (0.,.35*np.pi,.65*np.pi,np.pi):
        c=D.coef(yy,t)
        for a,p in zip(R.a,R.ap):
            _,_,tangent_y,_=D.native(c,D.Jet(a),D.Jet(p))
            top=np.maximum(top,np.linalg.norm(tangent_y,axis=1))
    ys,ids=np.unique(yy,return_index=True)
    return ys,.008+1/(1+(top[ids]/2.8)**6)


def calibrated(R,t,guard):
    c=D.coef(R.all_y,t);gg=R.target();H=R.seed.H_CENTER
    val=[];dyv=[];dzv=[];mincur=[]
    for i in range(len(R.x)):
        a=D.Jet(R.a[i],R.ap[i],R.app[i]);p=D.Jet(R.ap[i],R.app[i],R.appp[i])
        g=D.Jet(*gg[:3,i]);_,_,ty,_=D.native(c,a,p)
        for side in (0,1):
            inside=R.yn<H if side==0 else R.yn>H
            samples=[]
            for dy,dz in [(0.,0.),(1e-9,0.),(0.,1e-8)]:
                f=D.fit_wing(R,c,a,p,g,t,side,Pose(dy,dz,guard))[0]
                samples.append(f.v[:R.ordered][inside])
            val.extend(samples[0]);dyv.extend((samples[1]-samples[0])/1e-9);dzv.extend((samples[2]-samples[0])/1e-8)
            mincur.extend(np.maximum(.25,np.linalg.norm(ty[:R.ordered][inside],axis=1)/9.032))
    return tuple(map(np.array,(val,dyv,dzv,mincur)))


def observed(R,gg,t,dy,dz,guard):
    j,stat=D.assess(R,gg,t,Pose(dy,dz,guard))
    z0=j[0,np.argmin(abs(R.x)),np.argmin(abs(R.y-.005))]
    tangent=j[2,np.argmin(abs(R.x)),np.argmin(abs(R.y-.005))]
    stat['actual_grip_005']=z0.tolist()
    stat['actual_grip_angle']=float(np.arctan2(tangent[2],tangent[1]))
    return stat


def main():
    seed=D.C.M.N.Surface(8).s;w=seed.WIDTH
    x=np.unique(np.r_[-.171118,0.,.111,.12336,.1682,.22,.252,.28,.327,.358865,.38])
    y=np.unique(np.r_[np.linspace(-4*w,4*w,67),-.00278744,.00465,.00485,.005,.00505,.009594,.0096,.014528175])
    R=D.Material(seed,x,y,6);gg=R.target();guard=guard_field(R)
    def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
    def lp(dz,yref,cal):
        f,fy,fz,limit=cal
        # For the given actual Z use one true material Y translation. Maximize
        # the lower bound on f/|T_z| (with floor .25), not an inferred surface reach.
        mat=np.column_stack((-fy*1e-6,limit))
        res=linprog([0.,-1.],A_ub=mat,b_ub=f+fz*dz,bounds=[(-10.,10.),(None,None)],method='highs')
        if not res.success:raise ArithmeticError(res.message)
        return res.x[0]*1e-6,res.x[1]
    accepted={}
    for t,aim in AIMS.items():
        base=observed(R,gg,t,0.,0.,None);P=base['actual_grip_005'];dY,dZ=aim[0]-P[1],aim[1]-P[2]
        emit('true_large_pose_reference',t=t,actual_base=base,aim=aim,difference=[dY,dZ])
        for key,win in [('uniform',None),('turning_guard',guard)]:
            cal=calibrated(R,t,win)
            for step in (.25,.5,1.,1.3,-1.):
                dz=step*dZ
                opt,margin=lp(dz,step*dY,cal)
                for label,dy in [('specified',step*dY),('density_optimal',opt)]:
                    try:
                        obs=observed(R,gg,t,dy,dz,win)
                    except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                        emit('large_pose_unresolved',t=t,weight=key,step=step,mode=label,dy=dy,dz=dz,reason=str(exc));continue
                    actual=np.asarray(obs['actual_grip_005'])
                    err=float(np.max(np.abs(actual[1:]-np.asarray(P[1:])-[dy,dz])))
                    if err>3e-10:raise ArithmeticError(('wrong physical target',err))
                    emit('actual_large_pose_eight_moments',t=t,weight=key,step=step,mode=label,dy=dy,dz=dz,
                         expected_position_error=err,transverse_curvature_ratio=float(margin),observed=obs)
                    if step==1. and label=='specified':
                        accepted[t,key]=obs
    for key in ('uniform','turning_guard'):
        if (0.,key) not in accepted or (np.pi,key) not in accepted:continue
        i=accepted[0.,key];j=accepted[np.pi,key]
        yi,zi=i['actual_grip_005'][1:];yf,zf=j['actual_grip_005'][1:];ang=i['actual_grip_angle']-j['actual_grip_angle']
        support=(.70960-yi)*np.sin(ang)-2*.228056473465*np.sin(ang/2)**2+zi*np.cos(ang)-zf
        emit('specified_relative_pose_far_support',weight=key,actual_held=support)


if __name__=='__main__':main()
