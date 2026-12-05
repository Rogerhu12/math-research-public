"""Bound both tangent losses of a minimizing geodesic by its actual endpoint tangent planes."""
import hashlib
import json
from pathlib import Path
import sys
import time
import numpy as np
from r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift import Motion,restore,stack_read,path_lengths,TAU,coupled


def outward_directions(n,base):
    z=(np.arange(n)+.5)/n
    t=np.arange(n)*np.pi*(3.-np.sqrt(5.))
    r=np.sqrt(1-z*z)
    pts=np.column_stack((r*np.cos(t),r*np.sin(t),z))
    # Include the unit chord direction at two different heights, in each actual plane.
    directions=[]
    for h in base:
        d=h/np.linalg.norm(h,axis=-1)[:,:,None]
        directions.append(d[:,:,None,:])
    return np.concatenate([np.broadcast_to(pts,(*base[0].shape[:2],*pts.shape)),*directions],axis=2)


def orientation_rows(L,D,N0,N1,r,eps,nd):
    if L.min()*np.sqrt(1+eps)<r*np.pi:raise ValueError('Two disjoint endpoint angle windows are required')
    E=np.array([0.,0.,1.])
    W=outward_directions(nd,[D,D+.10*E,D+.18*E])
    cos0=np.clip(abs(np.einsum('ijsk,ik->ijs',W,N0)),0,1)
    cos1=np.clip(abs(np.einsum('ijsk,ijk->ijs',W,N1)),0,1)
    # asin(|w.n|) is the least angle between w and a line in the relevant tangent plane.
    a,b=np.arcsin(cos0),np.arcsin(cos1)
    loss=r*(a+b-cos0-cos1)
    zero=np.einsum('ijsk,ijk->ijs',W,D)
    ceiling=np.full_like(zero,np.inf)
    np.divide(np.sqrt(1+eps)*L[:,:,None]-zero-loss,W[:,:,:,2],out=ceiling,where=W[:,:,:,2]>1e-10)
    i,j,k=np.unravel_index(np.argmin(ceiling),ceiling.shape)
    return dict(ceiling=float(ceiling[i,j,k]),i=int(i),j=int(j),u_direction=W[i,j,k].tolist(),loss=float(loss[i,j,k]),
                length=float(L[i,j]),base_displacement=D[i,j].tolist(),end_angles=[float(a[i,j,k]),float(b[i,j,k])],
                normal_lower=N0[i].tolist(),normal_upper=N1[i,j].tolist())


def audit(motion,folder,op,candidate):
    data=np.load(Path(folder)/'original-material-path-and-two-rim-bank.npz')
    x=data['lower_angles'];n=len(x);A=data['a'];B=data['b'];bows=data['bows']
    d=TAU*np.array(op['rim_steps'])/n
    ends=np.broadcast_to(d,A.shape)
    lengths=path_lengths(motion.world,x[A].ravel(),ends.ravel(),bows.ravel(),np.array(op['path_breaks']),
                          op['turn_order'],op['chunk']).reshape(A.shape)
    start=stack_read(motion.world,np.zeros(n),x+np.pi/2,op['chunk'])
    upper=stack_read(motion.world,np.ones(n),x+candidate['phase'],op['chunk'])
    vf=motion.physical(upper,candidate['h'],candidate['yaw'],0.)
    D=vf['X'][B]-start['X'][:,None,:];N1=vf['N'][B]
    w=orientation_rows(lengths,D,start['N'],N1,op['necessary_r'],op['epsilon'],op['directions'])
    j,k=w['i'],w['j'];w.update(initial_material_angle=x[j],final_material_angle=x[B[j,k]],previous_length=float(data['paths'][j,k]),
          old_lift=candidate['lift'],previous_max_change=float(abs(lengths-data['paths']).max()),
          previous_witness_difference=float(lengths[j,k]-data['paths'][j,k]),necessary_r=op['necessary_r'])
    safe=dict(candidate,lift=min(candidate['lift'],w['ceiling']-op['turn_margin']))
    out=dict(lengths=lengths,a=A,b=B,lower_X=start['X'],lower_T=start['T'],lower_N=start['N'],upper_X=vf['X'],upper_T=vf['T'],
             upper_N=vf['N'],path_bows=bows,angles=x)
    return w,safe,out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter();op=dict(cfg['single_movie'],**cfg['hard_turn'])
    s=restore(cfg,folder,'moving-reference')[0];m=Motion(s,op)
    with np.load(folder/'whole-interval-marked-definition.npz') as d:p={k:float(d[k]) for k in ('h','yaw','phase','lift')}
    w,c,Y=audit(m,folder,op,p)
    np.savez_compressed(out/'two-rim-intrinsic-paths-and-actual-hard-tangent-planes.npz',**Y)
    np.savez_compressed(out/'whole-interval-tangent-screened-polar-definition.npz',**c)
    b=dict(kind='turn_audit',original=p,adjusted=c,unmarked_lower=max(0.,m.H+c['lift']-m.initial_radius),**w)
    print('HARD_RIM_TURN turn_audit',json.dumps(b,default=coupled.root.scalar),flush=True)
    summary=dict(rows=[b],seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
           sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))])
    (out/'summary.json').write_text(json.dumps(summary,default=coupled.root.scalar))
    print('HARD_RIM_TURN complete',json.dumps(summary,default=coupled.root.scalar),flush=True)


if __name__=='__main__':
    main()
