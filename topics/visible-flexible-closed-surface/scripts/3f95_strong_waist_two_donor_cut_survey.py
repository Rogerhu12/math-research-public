"""Survey literal outer knots using true two-ended geodesic support constraints at fixed material angles."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares,minimize
from scipy.spatial.transform import Rotation

spec=importlib.util.spec_from_file_location('base',Path(__file__).with_name('3f95_strong_waist_two_donor_physical_meridians.py'))
B=importlib.util.module_from_spec(spec);spec.loader.exec_module(B)


def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-14)


def plane_row(row,theta,world,sign):
    k=np.arange(41)
    phase=theta[:,None]*k
    C=np.cos(phase)*sign;S=np.sin(phase)*sign
    co,si=np.cos(world),np.sin(world)
    out=[]
    for j in range(2):
        x=C@row[0,j];y=S@row[1,j];z=C@row[2,j]
        out.append(np.column_stack((co*x-si*y,si*x+co*y,z)))
    return out[0],unit(out[1])


def supports(left,right,pose,length,cap,wide=True):
    M=Rotation.from_rotvec(pose[:3]).as_matrix();pp=left[0]@M.T+pose[3:];T=left[1]@M.T
    X,U=right
    d=X-pp;aim=unit(d)
    gap=d.shape[0]
    dirs=[aim]
    if wide:
        vertical=np.broadcast_to([0.,0.,1.],aim.shape)
        h=unit(vertical-aim*np.sum(aim*vertical,axis=1)[:,None])
        b=unit(np.cross(aim,h))
        for c in (h,b):
            for scale in (-.45,.45):
                dirs.append(unit(aim+scale*c))
        dirs.extend((T,U))
    E=np.stack(dirs,axis=0)
    p=np.arccos(np.clip(np.sum(E*T,axis=2),-1.,1.))
    q=np.arccos(np.clip(np.sum(E*U,axis=2),-1.,1.))
    joint=np.clip((p-q+cap*length)/(2*cap),0.,length)
    def side(a,s):
        t=np.minimum(s,a/cap)
        return (np.sin(a)-np.sin(a-cap*t))/cap+s-t
    line=np.sum(d*E,axis=2)
    velocity=(line-side(p,joint)-side(q,length-joint))/length
    angular=np.arccos(np.clip(np.sum(T*U,axis=1),-1.,1.))/(cap*length)-1
    return np.vstack((velocity,angular))


def survey(folder,physical,top,fraction,indices,az0,cap):
    d=B.Donors(folder,physical,top,fraction)
    q=np.fromfile(folder/'knots.bin',dtype='<f8')
    arr=np.fromfile(folder/'physical.bin',dtype='<f8').reshape(217,3,3,41)
    native=np.unique(np.r_[np.linspace(0,.99999,4097),.045,q[1:]])
    e=d.reference.geometry(0 if top else 5,1-native if top else native,np.array([.153]))[0][:,0,0,0]
    arc=PchipInterpolator(native,cumulative_simpson(np.sqrt(e),x=native,initial=0))
    u=2*np.pi*(np.arange(az0)+.111)/az0
    held=2*np.pi*(np.arange(2*az0+11)+.647)/(2*az0+11)
    sets=[]
    for z in (u,held):
        left,_=d.traces(z)
        sets.append((left[0,0],unit(left[1,0])))
    sign=np.where(np.arange(41)%2,1.,-1.) if top else np.ones(41)
    phase=fraction*np.pi/2; results=[]
    for ix in indices:
        if not 1<=ix<len(q):raise ValueError('cut outside exact retained original knots')
        length=d.length+float(arc(q[ix])-arc(d.cut))
        def end(z,shift):
            # A constant material-origin change on the axial outer metric;
            # the opposite world rotation retains the same axial reference convention.
            return plane_row(arr[ix],z-phase+shift,phase-shift,sign)
        def res(p,which,wide=True):
            z=(u,held)[which]
            return supports(sets[which],end(z,p[6]),p[:6],length,cap,wide)
        def fun(p):
            return np.r_[np.maximum(res(p,0),0).ravel(),.00015*p[:6]]
        # A common proper pose of the complete inner annulus preserves all its marks and Gram.
        # The seventh variable re-registers the outer angular origin.
        bounds=([-.6,-.6,-1.5,-.4,-.4,-.55,-1.7],[.6,.6,1.5,.4,.4,.55,1.7])
        seeds=[np.zeros(7),np.array([0,0,0,0,0,(-1 if top else 1)*.13,.70]),
               np.array([0,0,0,0,0,(-1 if top else 1)*.13,-.65])]
        if results:seeds+=[np.asarray(results[-1]['pose_and_material_origin'])]
        candidates=[least_squares(fun,x,bounds=bounds,max_nfev=75,ftol=5e-8,xtol=2e-8).x for x in seeds]
        best=min(candidates,key=lambda p:np.max(res(p,0)))
        # Preserve actual signed clearances if they are already feasible.
        # For positive debt improve its max by an epigraph with the currently worst true constraints.
        if res(best,0).max()>0:
            active=np.argsort(res(best,0),axis=None)[-min(64,res(best,0).size):]
            for _ in range(3):
                def cons(v):return v[-1]-res(v[:-1],0).ravel()[active]
                v0=np.r_[best,res(best,0).max()+1e-8]
                sol=minimize(lambda v: v[-1]+1e-8*np.sum(v[:6]**2),v0,method='SLSQP',
                             bounds=list(zip(*bounds))+[(-.12,.8)],constraints=[dict(type='ineq',fun=cons)],
                             options=dict(maxiter=75,ftol=5e-9))
                if res(sol.x[:-1],0).max()<res(best,0).max():best=sol.x[:-1]
                active=np.unique(np.r_[active,np.argsort(res(sol.x[:-1],0),axis=None)[-40:]])
        tab=res(best,1)
        at=np.unravel_index(tab.argmax(),tab.shape)
        row=dict(knot=ix,v=float(q[ix]),length=length,site=held[at[1]],ray=int(at[0]),
                 native_frozen_pose_debt=float(res(np.zeros(7),1).max()),fit_debt=float(res(best,0).max()),
                 independent_debt=float(tab.max()),pose_and_material_origin=best.tolist())
        results.append(row)
        print(json.dumps(dict(stage='actual-two-end-curvature-length-survey',baseline=d.physical.physical,upper=top,
                              time=fraction,cap=cap,independent_angles=len(held),**row)),flush=True)
    return results


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('collar',type=Path);p.add_argument('outer',type=Path)
    p.add_argument('output',type=Path);p.add_argument('--cap',type=float,default=2.595)
    p.add_argument('--upper',action='store_true');p.add_argument('--fraction',type=float,default=0.)
    p.add_argument('--angles',type=int,default=73);p.add_argument('--knots',type=int,nargs='+',default=[216,176,144,112,80,48,24])
    a=p.parse_args();res=survey(a.outer,a.collar,a.upper,a.fraction,a.knots,a.angles,a.cap)
    a.output.write_text(json.dumps(dict(outer=B.D2_ID,collar=B.sha(a.collar),upper=a.upper,fraction=a.fraction,rows=res)))
