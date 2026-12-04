"""Read one common vertical pose from geodesics joining the two complete registered hard mouths.

The finite directional planes are necessary for an exact immersion of the stated radius
with the chosen curvature bound. They give numerical witnesses and do not enclose a true
Cauchy source by themselves. Heights, unlike tangent frames, may vary in these inequalities.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import r938_build_the_full_positive_radius_world_at_both_new_meridians_using_transverse_curvature_at_constant_physical_height as profiles
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as spatial
import r938_continue_the_full_larger_negative_shoulder_to_half_arclength_and_replace_the_retired_flat_polar_reference as extended


def dot(a,b):
    return np.einsum("...i,...i->...",a,b)


def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-15)


def tilt(T,U,slope):
    t=unit(T)
    e=unit(U-dot(t,U)[:,None]*t)
    return np.sqrt(1-slope**2)*t+slope*e


def travel(model,c,order):
    z,w=np.polynomial.legendre.leggauss(order)
    cuts=model.rk[model.rk>=model.xh]
    x=cuts[:-1,None]+np.diff(cuts)[:,None]*(1+z)/2
    ds=model.L*np.diff(cuts)[:,None]*w/2
    p=model.p(x)[0]
    if np.any(p<=abs(c)):
        raise ValueError('A requested through geodesic turns before reaching the other mouth.')
    mu=np.sqrt(1-(c/p)**2)
    return np.sum(ds/mu),np.sum(c*ds/(p**2*mu))


def charge(v,t0,t1,length,cap):
    # Allocate length optimally between the start and end loss integrals.
    a=np.arccos(np.clip(dot(v,t0),-1,1))
    b=np.arccos(np.clip(dot(v,t1),-1,1))
    l=np.clip((length+(a-b)/cap)/2,0,length)
    g=np.maximum(a-cap*l,0)
    h=np.maximum(b-cap*(length-l),0)
    loss=((a-np.sin(a))+(b-np.sin(b))-(g-np.sin(g))-(h-np.sin(h)))/cap
    # At antipodal directions this formula selects a bounded ascent seed,
    # while the value and all reported inequalities use the true clipped charge.
    da=(np.cos(g)-np.cos(a))/(cap*np.maximum(np.sin(a),1e-8))
    db=(np.cos(h)-np.cos(b))/(cap*np.maximum(np.sin(b),1e-8))
    return loss,da,db


def rays(D,T,S,length,cap):
    center=unit(D)
    chord=np.linalg.norm(D,axis=1)
    best=np.full(len(D),-np.inf)
    direction=np.zeros_like(D)
    for initial in (center,unit(D-.25*(T+S)),unit(D-.55*(T+S))):
        v=initial
        for j in range(9):
            loss,da,db=charge(v,T,S,length,cap)
            val=dot(v,D)+loss-length
            better=val>best
            best[better]=val[better]
            direction[better]=v[better]
            grad=D-da[:,None]*T-db[:,None]*S
            grad-=dot(grad,v)[:,None]*v
            v=unit(v+(.65/(1+j*.14))*grad/np.maximum(chord[:,None],.2))
    return direction,best


class HardRim:
    def __init__(self,path):
        with np.load(path) as z:
            self.u=z["u"];rho=z["rho"];self.L=float(z["L"])
            X,T=z["radial_position_velocity_acceleration"][-1,:2]
        n=len(self.u)
        mult=1j*np.arange(n//2+1)
        if n%2==0:mult[-1]=0
        self.U=np.fft.irfft(np.fft.rfft(X,axis=0)*mult[:,None],n=n,axis=0)/rho[:,None]
        self.T=T/self.L
        self.X=X


def cut(model,b,h,H,alpha,left,cc,cap,poses,subsample,order,out,file_id):
    ids=np.arange(0,len(left.u),subsample)
    u=left.u[ids]
    result=[]
    floor=-np.inf;roof=np.inf
    records=[]
    for c in cc:
        length,angle=travel(model,c,order)
        right=spatial.cap_six(b/h,h,H,alpha,u+angle)
        t0=tilt(left.T[ids],left.U[ids],c/model.p(model.xh)[0])
        t1=tilt(right[1],right[2],c/model.p(1.)[0])
        D=right[0]-left.X[ids]
        entries=[]
        for height in poses:
            moved=D.copy();moved[:,2]+=height-H
            v,val=rays(moved,t0,t1,length,cap)
            loss=charge(v,t0,t1,length,cap)[0]
            free=length-loss-dot(v,D)
            vz=v[:,2]
            above=np.where(vz>1e-5,H+free/np.maximum(vz,1e-5),np.inf)
            below=np.where(vz< -1e-5,H+free/np.minimum(vz,-1e-5),-np.inf)
            for isupper,array in ((True,above),(False,below)):
                i=int(np.argmin(array) if isupper else np.argmax(array))
                if not np.isfinite(array[i]):continue
                saved=dict(upper=isupper,H_bound=float(array[i]),native_index=int(ids[i]),u=float(u[i]),
                           c=float(c),offset=float(angle),length=float(length),w=v[i].tolist(),loss=float(loss[i]),
                           left_X=left.X[ids[i]].tolist(),right_X=right[0,i].tolist(),
                           left_T=t0[i].tolist(),right_T=t1[i].tolist(),seed_height=height)
                if isupper and array[i]<roof:roof=float(array[i]);records.append(saved)
                if not isupper and array[i]>floor:floor=float(array[i]);records.append(saved)
            i=int(np.argmax(val))
            entries.append(dict(height=height,excess=float(val[i]),native_index=int(ids[i]),
                                largest_chord_minus_length=float(np.max(np.linalg.norm(moved,axis=1)-length))))
        result.append(dict(c=float(c),offset=float(angle),length=float(length),heights=entries))
    name=f'common-height-supports-{file_id}.json'
    (out/name).write_text(json.dumps(dict(cuts=result,records=records),allow_nan=False)+'\n')
    obj=out/name
    bounds=[None if not np.isfinite(v) else v for v in (floor,roof)]
    return dict(bounds=bounds,cap=cap,angles=len(ids),order=order,
            maximum_excess_by_height=[max(a['heights'][j]['excess'] for a in result) for j in range(len(poses))],
            active=[next((a for a in reversed(records) if a['upper']==s),None) for s in (False,True)],
            object=dict(name=name,bytes=obj.stat().st_size,sha256=hashlib.sha256(obj.read_bytes()).hexdigest()))


def main(cfg,src,out):
    op=cfg['operator']
    with np.load(src/op['parent_world']['name']) as z:
        fields={k:z[k] for k in ('parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights')}
        ex,q,ret=(float(z[k]) for k in ('extension','hyperbolic_q','return_at'))
    model=extended.Radius(profiles.Model(fields),ex,q,ret)
    b,q,h,H,L=fields['parameters'][:5]
    cases=[(v,HardRim(src/v['name'])) for v in op['ends']]
    pL=model.p(model.xh)[0];pR=model.p(1.)[0]
    cc=np.array(op['slope_fractions'])*min(pL,pR)
    poses=[float(x) for x in op['pose_heights']]+[float(H)]
    doc=dict(P=[float(pL),float(pR)],H=float(H),L=float(L),heights=poses,reads=[])
    for j,(source,rim) in enumerate(cases):
        for radius in op['tube_radii']:
            answer=cut(model,b,h,H,h*q,rim,cc,1/radius,poses,op['stride'][j],
                       op['quadrature'][j],out,str(len(doc['reads'])))
            dT=np.linalg.norm(rim.T,axis=1)**2-1
            dU=np.linalg.norm(rim.U,axis=1)**2/pL**2-1
            answer['native_frame_gram_max']=float(max(np.max(abs(dT)),np.max(abs(dU)),np.max(abs(dot(rim.T,rim.U)/pL))))
            answer['input']=source['sha256'];doc['reads'].append(answer)
            print('POLAR_RANGE',json.dumps(answer,allow_nan=False),flush=True)
            (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    return doc


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
