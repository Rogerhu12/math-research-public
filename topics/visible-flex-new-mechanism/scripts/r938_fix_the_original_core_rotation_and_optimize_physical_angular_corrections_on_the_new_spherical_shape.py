"""Normalize the actual core angular frequency and optimize physical Cartesian corrections on the retained new shape."""
import json,sys,time
from pathlib import Path
import numpy as np
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R
import r938_minimize_the_actual_metric_strain_of_a_cartesian_world_velocity_on_saved_complete_support_layouts as P
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import core_nine,info,plain

def core_fields(par,u):
    C=core_nine(par,0.,u);S,U,SU,UU=C[1,0],C[0,1],C[1,1],C[0,2]
    rr=par['S'];ct=1/np.tan(par['alpha']);sn=np.sin(u)[:,None];cs=np.cos(u)[:,None]
    B=np.stack((rr*sn*S-ct*cs*U,-rr*cs*S-ct*sn*U,U),axis=1)
    D=np.stack((rr*cs*S+rr*sn*SU+ct*sn*U-ct*cs*UU,
                rr*sn*S-rr*cs*SU-ct*cs*U-ct*sn*UU,UU),axis=1)
    return B,D

def prepare(path,shape,delta,par,cfg,out,name):
    started=time.perf_counter_ns()
    with np.load(path,allow_pickle=False) as a:
        x,u=(a[k].copy() for k in ('x','u'));S=dict(nine=a['spherical_six'].copy())
        F=a['material_scalar_six_basis'].copy();B,Bs,Bu=(a[k].copy() for k in ('B','Bs','Bu'))
    W=R.actual_six(S,F,shape);G=P.geometry(W);Q,Qs,Qu=F[:,0,1:],F[:,1,1:],F[:,2,1:]
    E,Eu=core_fields(par,u);E=np.einsum('nki,k->ni',E,delta);Eu=np.einsum('nki,k->ni',Eu,delta)
    chi=x*x*(3-2*x);dc=6*x*(1-x)/cfg['physical_length']
    B=B+(chi[:,None,None]*E[None]).reshape(-1,3)
    Bs=Bs+(dc[:,None,None]*E[None]).reshape(-1,3)
    Bu=Bu+(chi[:,None,None]*Eu[None]).reshape(-1,3)
    n,q=Q.shape;H=np.empty((n,3,1+3*q));H[:,:,0]=P.strain(G,B,Bs,Bu)
    for j in range(3):
        T=np.stack((G['S'][:,j,None]*Qs-G['N'][:,j,None]*Q*G['II'][:,0,None],
            .5*(G['S'][:,j,None]*Qu+G['U'][:,j,None]*Qs)-G['N'][:,j,None]*Q*G['II'][:,1,None],
            G['U'][:,j,None]*Qu-G['N'][:,j,None]*Q*G['II'][:,2,None]),axis=1)
        H[:,:,1+j*q:1+(j+1)*q]=P.normed(G['L'],T)
    f=out/(name+'-normalized-boundary-physical-velocity-operator.npz')
    np.savez_compressed(f,x=x,u=u,six_physical_jets=W,scalar_basis=Q,scalar_basis_s=Qs,scalar_basis_u=Qu,
        normalized_half_lie_operator=H,base_world_velocity=B,base_world_velocity_s=Bs,base_world_velocity_u=Bu)
    return dict(x=x,u=u,W=W,G=G,Q=Q,Qs=Qs,Qu=Qu,B=B,Bs=Bs,Bu=Bu,H=H,
        record=dict(definition=info(f),points=n,columns=3*q,elapsed_ns=time.perf_counter_ns()-started))

def restore_operator(path,rec):
    if info(path)!=rec:raise ValueError('Changed retained normalized operator')
    with np.load(path,allow_pickle=False) as a:
        z={k:a[k].copy() for k in a.files}
    W=z['six_physical_jets']
    return dict(x=z['x'],u=z['u'],W=W,G=P.geometry(W),Q=z['scalar_basis'],
        Qs=z['scalar_basis_s'],Qu=z['scalar_basis_u'],B=z['base_world_velocity'],
        Bs=z['base_world_velocity_s'],Bu=z['base_world_velocity_u'],H=z['normalized_half_lie_operator'],
        record=dict(definition=rec,points=len(W[0]),columns=z['normalized_half_lie_operator'].shape[2]-1,
                    restored_without_repeating_the_operator=True))

def field(data,co):
    q=data['Q'].shape[1];cc=co[1:].reshape(3,q).T
    B=data['B']+data['Q']@cc;Bs=data['Bs']+data['Qs']@cc;Bu=data['Bu']+data['Qu']@cc
    G=data['G'];b=P.dot(G['N'],B)
    bs=P.dot(G['Ns'],B)+P.dot(G['N'],Bs);bu=P.dot(G['Nu'],B)+P.dot(G['N'],Bu)
    T=B-b[:,None]*G['N'];Ts=Bs-bs[:,None]*G['N']-b[:,None]*G['Ns']
    Tu=Bu-bu[:,None]*G['N']-b[:,None]*G['Nu']
    Z=P.strain(G,T,Ts,Tu);eta=.5*abs(Z[:,0]+Z[:,2])+np.hypot(.5*(Z[:,0]-Z[:,2]),Z[:,1])
    v=np.linalg.solve(G['g'],np.stack((P.dot(G['S'],T),P.dot(G['U'],T)),axis=1)[...,None])[...,0]
    error=float(np.max(abs(Z-np.einsum('nij,j->ni',data['H'],co))))
    record=dict(maximum_normalized_half_lie=float(eta.max()),half_lie_quantiles=np.quantile(eta,[.5,.9,.99]).tolist(),
        maximum_tangential_speed=float(np.linalg.norm(T,axis=1).max()),minimum_material_angular_speed=float(v[:,1].min()),
        maximum_absolute_material_radial_speed=float(np.max(abs(v[:,0]))),projection_identity_error=error)
    return record,dict(B=T,Bs=Ts,Bu=Tu,raw_B=B,raw_Bs=Bs,raw_Bu=Bu,material_velocity=v,eta=eta,normalized_half_lie=Z)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_height_layouts=0,old_velocity_programs=0,
        old_shape_programs=0,old_normalized_operators_repeated=0,exchanges=[],working_operators=[],
        recovery_from_run=cfg['recovery_from_run'])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('NORMALIZED_ANGULAR_PROGRESS',json.dumps(dict(status=doc['status'],exchanges=len(doc['exchanges']),
            elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for key in ('paid_fourth','paid_shape'):
            if info(tmp/'shape'/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed shape input '+key)
        for folder,key in [('core','paid_core')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed input '+key)
        with np.load(tmp/'shape'/cfg['paid_shape']['name'],allow_pickle=False) as a:shape=a['coefficients'].copy()
        delta=np.asarray(cfg['target_core_rotation'],float)-np.asarray(cfg['retained_old_core_rotation'],float)
        with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        doc['old_core_rotation']=(np.asarray(cfg['target_core_rotation'])-delta).tolist()
        doc['target_core_rotation']=cfg['target_core_rotation'];data=[]
        for rec in cfg['paid_working_operators']:
            a=restore_operator(tmp/'normalized'/rec['name'],rec);data.append(a)
            doc['working_operators'].append(a['record']);save()
        H=np.concatenate([a['H'] for a in data]);base=np.zeros(H.shape[2]);base[0]=1
        doc['unoptimized_normalized_boundary_fields']=[field(a,base)[0] for a in data]
        def checkpoint(records):doc['exchanges']=records;save()
        co,records=P.exchange_solve(H,cfg,out,checkpoint)
        doc['working_fields']=[]
        for j,a in enumerate(data):
            report,vv=field(a,co);f=out/('normalized-core-angular-field-working-'+str(j)+'.npz')
            np.savez_compressed(f,x=a['x'],u=a['u'],coefficients=co,six_physical_jets=a['W'],**vv,
                target_core_rotation=cfg['target_core_rotation'],shape_coefficients=shape)
            doc['working_fields'].append(dict(**report,definition=info(f)))
        doc['status']='normalized_boundary_working_fields_saved';save()
        held=prepare(tmp/'shape'/cfg['paid_fourth']['name'],shape,delta,par,cfg,out,'independent')
        doc['independent_operator']=held['record'];doc['unoptimized_independent']=field(held,base)[0]
        report,vv=field(held,co);f=out/'normalized-core-angular-field-independent.npz'
        np.savez_compressed(f,x=held['x'],u=held['u'],coefficients=co,six_physical_jets=held['W'],**vv,
            target_core_rotation=cfg['target_core_rotation'],shape_coefficients=shape)
        doc['independent']=dict(**report,definition=info(f))
        doc['status']='complete_physical_field_with_the_original_core_angular_frequency'
        doc['scope']='The core angular coefficients are fixed at (0,0,1), matching the original angular rate at the lower native boundary. New physical spherical scalar corrections vanish in boundary bands. Their base field still inherits unresolved radial velocity jets and original spatial collars. Equal endpoint frequencies do not prove that intermediate orbits are closed or have one common period. No old spatial layout, shape solve or velocity program is repeated.'
    finally:
        save();print('NORMALIZED_ANGULAR_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
