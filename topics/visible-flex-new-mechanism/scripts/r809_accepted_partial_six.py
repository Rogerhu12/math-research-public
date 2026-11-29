"""Reconstruct only six missing fixed-material jets on the actual accepted R799 independent mesh.

All source arrays come from checked native units. This adapter never calls a
source shell observer, source projection, optimizer, spectrum, or column.
"""
import hashlib
import json
from types import SimpleNamespace
import numpy as np
from r785_actual_matched_pose_search import arrays
from r785_saved_bridge_rows import RHO,B
from r792_fourier_body_and_anchored_pose import Design as PriorDesign,rotation,chain,step,restricted_master
from r792_same_material_full_observer import make_phase
from r799_actual_lift_transfer import gram_polar
from r799_general_spatial_stiefel_ring import projected_rows,cayley,hopf,mul,rotate,trig
from r799_complete_shape_and_pose import Design,apply_pose


def six_and_material(r,st,rot,C,rate,rate_r,tau):
    R=r[:,None,None];M,Mr,Mrr=rot
    J,Jr,_=st['J'];P,Pr,Prr=st['P'];Phi,phir,phirr=st['Phi']
    z=phir-rate[:,None];rate_r=rate_r[:,None]
    # Same normalized fixed-material six entries as the original R799 physical observation.
    X=C[0][:,None]+R*rotate(M,P)
    Xr=C[1][:,None]+rotate(M,P)+R*(rotate(Mr,P)+rotate(M,Pr))
    Xrr=C[2][:,None]+2*(rotate(Mr,P)+rotate(M,Pr))+R*(rotate(Mrr,P)+2*rotate(Mr,Pr)+rotate(M,Prr))
    # Differentiate the declared position P and anchored primitive Phi themselves.
    Pp=trig(P,1);Prp=trig(Pr,1);Ppp=trig(P,2)
    Xp=R*rotate(M,Pp);Xrp=rotate(M,Pp)+R*(rotate(Mr,Pp)+rotate(M,Prp));Xpp=R*rotate(M,Ppp)
    jphi=J+(1.-J.mean(axis=1,keepdims=True));jrphi=Jr-Jr.mean(axis=1,keepdims=True)
    if np.any(jphi<=0):raise FloatingPointError('Actual material primitive has a nonpositive angular derivative.')
    Jp=trig(J,1);nu=-z/jphi;nup=(-jrphi-nu*Jp)/jphi;nur=(rate_r-phirr-nu*jrphi)/jphi
    n0=nu[...,None];ji=jphi[...,None];Xp0=Xp/ji
    frr=Xrr+2*n0*Xrp+n0*n0*Xpp+(nur+nu*nup)[...,None]*Xp
    frp=(Xrp+nup[...,None]*Xp+n0*Xpp)/ji;fpp=(Xpp-(Jp/jphi)[...,None]*Xp)/ji**2
    six=(X,Xr+n0*Xp,Xp0/R,frr,frp/R,fpp/R**2)

    return dict(six=np.stack(six),physical_J=jphi,material_labels=Phi-tau[:,None],
                center=C[0],actual_material_label_r=z)


def batch(mat,ids,proj,pd,prior_x,theta,d,x,N,rate,rate_r,tau):
    r=mat['r'][ids];g0=float(mat['oldtheta']);origin=mat['origin']
    endpoint_c=mat['raw'][0,ids,0]-origin
    q0,pose0,_=pd.split(prior_x)
    b0=np.nan_to_num(np.stack([pd.bs(r,nu=j) for j in range(3)]))
    L=.215-.080;c0,cp,cpp=step((.215-r)/L);w=np.stack((c0,-cp/L,cpp/L**2))
    z0=np.einsum('drb,bv->drv',b0,pose0);q=z0[:,:,:3].copy()
    q[:,:,1]+=theta*w;q[:,:,2]+=q0[0]*w
    Qold=chain(chain(chain(rotation(*q[:,:,1],1),rotation(*q[:,:,0],0)),rotation(*q[:,:,2],2)),rotation(*(-g0*w),1))
    told=z0[:,:,3:]+w[:,:,None]*q0[None,None,1:];told[0]+=origin
    basis=np.nan_to_num(np.stack([d.bs(r,nu=j) for j in range(3)]))
    rr=proj['r'];ii=np.searchsorted(rr,r);nu=proj['frequencies'];jj=np.searchsorted(d.nu,nu)
    if (np.any(ii>=len(rr)) or not np.array_equal(rr[ii],r)
            or np.any(jj>=len(d.nu)) or not np.array_equal(d.nu[jj],nu)):
        raise ValueError('The saved full projection lacks these actual physical radii or modes.')
    # Master.eval replaces its interpolation at these very knots by literal stored jets.
    normalized,_=gram_polar([proj['z'][j,ii] for j in range(3)])
    x0=np.zeros((3,len(r),len(d.nu),2),complex)
    for j in range(3):x0[j][:,jj,:]=normalized[j]
    cent=tuple(proj['body_centroid'][j,ii] for j in range(3))
    phi=2*np.pi*np.arange(N)/N;caps=(r==float(RHO[-1]*B))|(r==float(B))
    s,h,y=d.split(x);pose=np.einsum('drb,bv->drv',basis,h)
    y=y[...,0]+1j*y[...,1];free=np.zeros_like(np.array(x0))
    free[:,:,d.free,:]=np.einsum('drb,bfc->drfc',basis,y)
    X=cayley(x0,projected_rows(x0,free));st=hopf(X,d.nu,N)
    q=pose[:,:,:3].copy();q[:,:,2]+=s[0]*w
    A=chain(rotation(*q[:,:,0],0),chain(rotation(*q[:,:,1],1),rotation(*q[:,:,2],2)))
    # Conjugation puts an inner spin in the actual cap's body axis despite the donor's old tilt.
    rot=chain(Qold,chain(rotation(*(g0*w),1),chain(A,rotation(*(-g0*w),1))))
    tr=np.array(told)+pose[:,:,3:]+w[:,:,None]*s[None,None,1:]
    c=tuple(v.copy() for v in cent)
    # At the two isolated material boundary circles the native true cap is exactly a
    # rigid circle. Do not replace it by a truncated lift of a tilted tangent.
    for i in np.flatnonzero(caps):
        ang=g0 if r[i]<.1 else 0.;co=np.cos(ang);si=np.sin(ang)
        er=np.stack((co*np.cos(phi),np.sin(phi),-si*np.cos(phi)),axis=1)
        et=np.stack((-co*np.sin(phi),np.cos(phi),si*np.sin(phi)),axis=1)
        for order in range(3):
            st['P'][order][i]=er if order==0 else 0.;st['V'][order][i]=et if order==0 else 0.
            st['J'][order][i]=float(order==0);st['Phi'][order][i]=phi if order==0 else 0.
            c[order][i]=endpoint_c[i] if order==0 else 0.
    C=tuple(t+z for t,z in zip(tr,mul(rot,c,apply_pose)))

    return six_and_material(r,st,rot,C,rate[ids],rate_r[ids],tau[ids])


def load_accepted(book,source,final,ledger,pin,base,cfg,prior_cfg,load_native):
    accepted=final['last_accepted'];stage=accepted['stage'];iteration=accepted['iteration']
    pending='r799_s2_i14_complete_column_190'
    if not (final['kind']=='paid_partial' and final.get('actual') is None and final['next']==pending
            and (stage,iteration)==(2,13) and ledger['r799_s2_i13_accepted']['data']==accepted):
        raise ValueError('Expected the exact accepted state before its unfinished column 190.')
    x=np.asarray(accepted['x'],dtype='<f8')
    if x.shape!=(934,) or hashlib.sha256(x.tobytes()).hexdigest()!=source['x_sha256']:
        raise ValueError('The accepted vector is different from the pinned 934 coefficients.')
    prior=final['prior'];ancestor=pin['completed_work'];theta=float(prior['theta']);par=np.asarray(prior['original_x'],dtype='<f8')
    if (theta!=ancestor['actual_theta'] or prior['fingerprint']!=pin['fingerprint']
        or hashlib.sha256(par.tobytes()).hexdigest()!=pin['terminal_parameters']['sha256']):
        raise ValueError('The original R792 embedding of the same material changed.')
    pd=PriorDesign(prior_cfg['stages'][prior['old_stage']]);d=Design(cfg['stages'][stage])
    m0=restricted_master(base,1);mat=restricted_master(base,2);r=mat['r']
    tag=f'r799_s{stage}_i{iteration}_trial_{accepted["group"]}_{accepted["ridge"]}_{accepted["scale"]}_actual_geometry_'
    keys=['new_transfer_full_angle_projection',tag+'0',tag+'1']
    projection,work,fine=[load_native(k) for k in keys]
    for a,name in ((work,'work'),(fine,'independent')):
        if not bool(a['regular']) or json.loads(bytes(a['summary']))!=accepted['observation'][name]:
            raise ValueError('The saved phase and accepted material observation do not agree.')
    report=accepted['observation']['independent']
    if not np.array_equal(projection['r'],r):raise ValueError('Not the same original independent radii.')
    def recover_phase():
        p,t=make_phase(SimpleNamespace(r=m0['r']),work['all_rate'],work['all_rate_r'])
        k=p(r);kr=p(r,nu=1);tt=t(r)
        gap=np.array([np.max(abs(k-fine['all_rate'])),np.max(abs(kr-fine['all_rate_r']))])
        if not np.array_equal(k,fine['all_rate']) or not np.array_equal(kr,fine['all_rate_r']):
            raise ValueError('The computed phase interpolation is different from the saved independent rates.')
        return dict(tau=tt,r=r,gap=gap)
    ph=arrays(book,'r809_accepted934_missing_phase_primitive',recover_phase)
    N=4*(len(d.nu)-1)+1+2*cfg['stages'][stage]['comparison_extra']
    if (len(r),N)!=(report['radius_count'],report['angle_count']):raise ValueError('Not the accepted independent mesh.')
    chunks=[]
    for start in range(0,len(r),16):
        ids=np.arange(start,min(start+16,len(r)))
        z=arrays(book,f'r809_accepted934_missing_six_{start}_{ids[-1]}',
                 lambda ids=ids:batch(mat,ids,projection,pd,par,theta,d,x,N,
                                      fine['all_rate'],fine['all_rate_r'],ph['tau']))
        chunks.append(z)
    result={k:np.concatenate([v[k] for v in chunks],axis=int(k=='six')) for k in chunks[0]}
    six=result['six'];C=result['center'][0]
    def compare():
        e=mat['E'][:,None];fr,et=six[1:3];dot=lambda a,b:np.sum(a*b,axis=-1)
        a=dot(fr,fr)/e-1;b=dot(fr,et)/np.sqrt(e);c=dot(et,et)-1
        peaks=np.array([np.max(abs(v)) for v in (a,b,c)])
        geom=np.max(abs(peaks-np.array(report['material_three_gram_peaks'])))
        center=np.max(abs(C-np.array(report['true_center'])))
        spin=abs(par[0]+x[0]+ph['tau'][0]-report['actual_primary_cap_twist'])
        rim=[]
        from r761_unrestricted_frame_and_solid import cap_fields
        for i,angle,org,tw in ((0,theta,C,par[0]+x[0]),(-1,0.,np.zeros(3),0.)):
            phi=2*np.pi*np.arange(N)/N+tw;er,et,_=cap_fields(phi,angle);rr=r[i]
            target=(org+rr*er,er,et,np.zeros_like(er),et/rr,-er/rr)
            rim.append([float(np.max(np.linalg.norm(v[i]-w,axis=-1))) for v,w in zip(six,target)])
        rims=np.max(abs(np.asarray(rim)-np.asarray(report['actual_rim_six'])))
        if (not all(np.isfinite(z) for z in (geom,center,spin,rims)) or geom>2.e-10 or center>1.e-12 or spin>1.e-12 or rims>3.e-9):
            raise ArithmeticError('Recovered jets do not reproduce the original independent three Gram peaks, cap pose and rim jets.')
        return dict(material_three_gram_peaks=peaks.tolist(),maximum_difference=float(geom),center_error=float(center),
                    spin_error=float(spin),rim_error=float(rims),original_spectrum_and_shell_calls=0)
    check=book.once('r809_accepted934_new_six_against_archived_observation',compare)
    result['summary']=fine['summary'];result['regular']=True
    names={k:ledger[k]['data'] for k in keys}
    return x,stage,theta,result,dict(selected='actual accepted, before incomplete J',stage=stage,iteration=iteration,
             original_kind=final['kind'],original_next=pending,sources=names,new_six_check=check,prior_shell_replays=0)
