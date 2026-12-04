"""Optimize physical Cartesian velocity and its exact tangential Lie strain on paid complete spatial layouts."""
import json,sys,time
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import core_nine,info,plain
TAU=2*np.pi

def dot(a,b):return np.sum(a*b,axis=-1)
def mat(t):
    M=np.empty(t.shape[:-1]+(2,2));M[...,0,0]=t[...,0];M[...,0,1]=M[...,1,0]=t[...,1];M[...,1,1]=t[...,2];return M
def normed(L,t):
    a,b,c=L[:,0,0,None],L[:,1,0,None],L[:,1,1,None]
    if t.ndim==2:t=t[:,:,None]
    p,q,r=t[:,0],t[:,1],t[:,2]
    return np.stack((a*a*p,a*(b*p+c*q),b*b*p+2*b*c*q+c*c*r),axis=1)
def angular(u,m):
    F=[np.ones_like(u)];D=[np.zeros_like(u)]
    for k in range(1,m+1):F.extend((np.cos(k*u),np.sin(k*u)));D.extend((-k*np.sin(k*u),k*np.cos(k*u)))
    return np.array(F).T,np.array(D).T
def scalar_basis(x,u,L,nrad,m):
    F,D=angular(u,m);R=[];R1=[]
    for j in range(nrad):
        q=Polynomial([0,4,-4])*Chebyshev.basis(j,domain=[0.,1.]).convert(kind=Polynomial)
        R.append(q(x));R1.append(q.deriv()(x)/L)
    R,R1=np.array(R).T,np.array(R1).T
    def product(a,b):return np.einsum('ri,uj->ruij',a,b).reshape(len(x)*len(u),-1)
    return product(R,F),product(R1,F),product(R,D)
def geometry(W):
    X,S,U,SS,SU,UU=W.reshape(6,-1,3);N=np.cross(U,S);N/=np.linalg.norm(N,axis=1)[:,None]
    g=mat(np.stack((dot(S,S),dot(S,U),dot(U,U)),axis=1));L=np.linalg.inv(np.linalg.cholesky(g))
    II=np.stack((-dot(N,SS),-dot(N,SU),-dot(N,UU)),axis=1);shape=np.linalg.solve(g,mat(II))
    Ns=S*shape[:,0,0,None]+U*shape[:,1,0,None];Nu=S*shape[:,0,1,None]+U*shape[:,1,1,None]
    return dict(X=X,S=S,U=U,N=N,Ns=Ns,Nu=Nu,g=g,L=L,II=II)
def endpoints(native,par,u):
    left,_=native.rectangle(.008,u);B0,D0=left[0,1],left[0,2]
    C=core_nine(par,0.,u);S,U,SU,UU=C[1,0],C[0,1],C[1,1],C[0,2]
    R=par['S'];ct=1/np.tan(par['alpha']);sn=np.sin(u)[:,None];cs=np.cos(u)[:,None]
    B=np.stack((R*sn*S-ct*cs*U,-R*cs*S-ct*sn*U,U),axis=1)
    D=np.stack((R*cs*S+R*sn*SU+ct*sn*U-ct*cs*UU,
                R*sn*S-R*cs*SU-ct*cs*U-ct*sn*UU,UU),axis=1)
    return B0,D0,B,D
def strain(G,B,Bs,Bu):
    b=dot(G['N'],B)
    T=np.stack((dot(G['S'],Bs),.5*(dot(G['S'],Bu)+dot(G['U'],Bs)),dot(G['U'],Bu)),axis=1)-b[:,None]*G['II']
    return normed(G['L'],T)[:,:,0]
def prepare(path,native,par,L,cfg,out,name):
    started=time.perf_counter_ns()
    with np.load(path,allow_pickle=False) as a:x,u,W=(a[k].copy() for k in ('x','u','six_physical_jets'))
    G=geometry(W);Q,Qs,Qu=scalar_basis(x,u,L,cfg['radial_basis'],cfg['angular_degree'])
    n,q=len(Q),Q.shape[1];left,leftu,right,rightu=endpoints(native,par,u)
    chi=x*x*(3-2*x);dc=6*x*(1-x)/L
    B=((1-chi[:,None,None])*left[None]+chi[:,None,None]*right[None,:,2]).reshape(n,3)
    Bs=(dc[:,None,None]*(right[None,:,2]-left[None])).reshape(n,3)
    Bu=((1-chi[:,None,None])*leftu[None]+chi[:,None,None]*rightu[None,:,2]).reshape(n,3)
    extras=(chi[:,None,None,None]*right[None]).reshape(n,3,3)
    extras_s=(dc[:,None,None,None]*right[None]).reshape(n,3,3)
    extras_u=(chi[:,None,None,None]*rightu[None]).reshape(n,3,3)
    H=np.empty((n,3,1+3*q+3));H[:,:,0]=strain(G,B,Bs,Bu)
    for j in range(3):
        T=np.stack((G['S'][:,j,None]*Qs-G['N'][:,j,None]*Q*G['II'][:,0,None],
                    .5*(G['S'][:,j,None]*Qu+G['U'][:,j,None]*Qs)-G['N'][:,j,None]*Q*G['II'][:,1,None],
                    G['U'][:,j,None]*Qu-G['N'][:,j,None]*Q*G['II'][:,2,None]),axis=1)
        H[:,:,1+j*q:1+(j+1)*q]=normed(G['L'],T)
    for j in range(3):H[:,:,-3+j]=strain(G,extras[:,j],extras_s[:,j],extras_u[:,j])
    f=out/(name+'-physical-velocity-operator.npz')
    np.savez_compressed(f,x=x,u=u,six_physical_jets=W,normalized_half_lie_operator=H,
        scalar_basis=Q,scalar_basis_s=Qs,scalar_basis_u=Qu,base_world_velocity=B,base_world_velocity_s=Bs,
        base_world_velocity_u=Bu,core_fields=extras,core_fields_s=extras_s,core_fields_u=extras_u)
    return dict(x=x,u=u,W=W,G=G,Q=Q,Qs=Qs,Qu=Qu,H=H,B=B,Bs=Bs,Bu=Bu,E=extras,Es=extras_s,Eu=extras_u,
                record=dict(definition=info(f),points=n,columns=H.shape[2]-1,elapsed_ns=time.perf_counter_ns()-started))
def field(data,co):
    q=data['Q'].shape[1];cc=co[1:1+3*q].reshape(3,q).T;extra=co[-3:]
    B=data['B']+data['Q']@cc+np.einsum('nki,k->ni',data['E'],extra)
    Bs=data['Bs']+data['Qs']@cc+np.einsum('nki,k->ni',data['Es'],extra)
    Bu=data['Bu']+data['Qu']@cc+np.einsum('nki,k->ni',data['Eu'],extra)
    G=data['G'];b=dot(G['N'],B);bs=dot(G['Ns'],B)+dot(G['N'],Bs);bu=dot(G['Nu'],B)+dot(G['N'],Bu)
    T=B-b[:,None]*G['N'];Ts=Bs-bs[:,None]*G['N']-b[:,None]*G['Ns'];Tu=Bu-bu[:,None]*G['N']-b[:,None]*G['Nu']
    H=np.einsum('nij,j->ni',data['H'],co)
    actual=strain(G,T,Ts,Tu);eta=.5*abs(actual[:,0]+actual[:,2])+np.hypot(.5*(actual[:,0]-actual[:,2]),actual[:,1])
    at=int(np.argmax(eta));i,j=np.unravel_index(at,(len(data['x']),len(data['u'])))
    rep=dict(maximum_normalized_half_lie=float(eta.max()),half_lie_quantiles=np.quantile(eta,[.5,.9,.99]).tolist(),
        maximum_actual_spatial_speed=float(np.linalg.norm(T,axis=1).max()),worst_x=float(data['x'][i]),worst_original_u=float(data['u'][j]),
        tangential_projection_identity_error=float(np.max(abs(actual-H))),maximum_raw_normal_velocity=float(np.max(abs(b))))
    return rep,dict(B=T,Bs=Ts,Bu=Tu,raw_B=B,raw_Bs=Bs,raw_Bu=Bu,eta=eta,normalized_half_lie=actual)

def exchange_solve(H,cfg,out,checkpoint):
    ncol=H.shape[2]-1;ang=np.arange(cfg['test_directions'])*np.pi/cfg['test_directions'];c,s=np.cos(ang),np.sin(ang)
    P=(H[:,0,:,None]*c*c+2*H[:,1,:,None]*c*s+H[:,2,:,None]*s*s).transpose(0,2,1).reshape(-1,ncol+1)
    A,b=P[:,1:],P[:,0];scale=np.maximum(np.max(abs(A),axis=0),1e-4);A=A/scale
    count=min(len(b),cfg['initial_rows_per_column']*ncol)
    active=np.unique(np.r_[np.linspace(0,len(b)-1,count,dtype=int),np.argsort(abs(b))[-cfg['new_rows_per_exchange']:]])
    limits=np.full(ncol,cfg['world_coefficient_bound']);limits[-3:]=cfg['core_coefficient_bound']
    bounds=[(-float(v*t),float(v*t)) for v,t in zip(limits,scale)]+[(0.,None)]
    obj=np.zeros(ncol+1);obj[-1]=1
    co=np.zeros(ncol+1);co[0]=1;records=[]
    for k in range(cfg['maximum_exchanges']):
        start=time.perf_counter_ns();AA=csr_matrix(A[active]);minus=csr_matrix(-np.ones((len(active),1)))
        matA=vstack((hstack((AA,minus)),hstack((-AA,minus))),format='csr')
        res=linprog(obj,A_ub=matA,b_ub=np.r_[-b[active],b[active]],bounds=bounds,method='highs-ipm',
            options=dict(primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8,ipm_optimality_tolerance=1e-9))
        row=dict(exchange=k,working_direction_rows=len(active),status=int(res.status),message=str(res.message),
                 iterations=int(res.nit),crossover_iterations=int(res.crossover_nit),elapsed_ns=time.perf_counter_ns()-start)
        if res.x is not None:
            co[1:]=res.x[:-1]/scale;violation=abs(b+A@res.x[:-1])-res.x[-1]
            row.update(polygon_objective=float(res.fun),maximum_full_row_violation=float(violation.max()))
        records.append(row)
        f=out/('physical-velocity-exchange-'+str(k)+'.npz')
        np.savez_compressed(f,coefficients=co,active_direction_rows=active,column_scale=scale)
        row['checkpoint']=info(f);checkpoint(records)
        if not res.success:break
        if violation.max()<=cfg['exchange_tolerance']:row['entire_working_direction_set_passed']=True;break
        candidates=np.flatnonzero(violation>cfg['exchange_tolerance']);candidates=np.setdiff1d(candidates,active,assume_unique=True)
        if not len(candidates):row['no_unseen_violating_rows']=True;break
        chosen=candidates[np.argsort(violation[candidates])[-cfg['new_rows_per_exchange']:]]
        active=np.union1d(active,chosen)
    return co,records

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    t=time.perf_counter_ns();doc=dict(status='entered',old_material_velocity_programs=0,
        old_height_geometry_evaluations=0,old_shoulder_developments=0,exchanges=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-t
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('PHYSICAL_VELOCITY_PROGRESS',json.dumps(dict(status=doc['status'],exchanges=len(doc['exchanges']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('angular','paid_training'),('angular','paid_independent'),('native','paid_native'),('core','paid_core')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed input '+key)
        with np.load(tmp/'native'/cfg['paid_native']['name'],allow_pickle=False) as a:native=NativeRuling.restore(a)
        with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        train=prepare(tmp/'angular'/cfg['paid_training']['name'],native,par,cfg['physical_length'],cfg,out,'working')
        doc['working_operator']=train['record'];base=np.zeros(train['H'].shape[2]);base[0]=1
        doc['unoptimized_physical_field']=field(train,base)[0];doc['status']='new_physical_operator_saved';save()
        def update(records):doc['exchanges']=records;save()
        co,records=exchange_solve(train['H'],cfg,out,update)
        doc['working'],vv=field(train,co)
        f=out/'selected-physical-angular-field-working.npz'
        np.savez_compressed(f,x=train['x'],u=train['u'],coefficients=co,six_physical_jets=train['W'],
            **vv,physical_length=cfg['physical_length'],radial_basis=cfg['radial_basis'],angular_degree=cfg['angular_degree'])
        doc['working_field']=info(f);doc['core_rotation_coefficients']=[float(co[-3]),float(co[-2]),float(1+co[-1])];save()
        held=prepare(tmp/'angular'/cfg['paid_independent']['name'],native,par,cfg['physical_length'],cfg,out,'independent')
        doc['independent_operator']=held['record'];doc['independent'],vv=field(held,co)
        f=out/'selected-physical-angular-field-independent.npz'
        np.savez_compressed(f,x=held['x'],u=held['u'],coefficients=co,six_physical_jets=held['W'],
            **vv,physical_length=cfg['physical_length'],radial_basis=cfg['radial_basis'],angular_degree=cfg['angular_degree'])
        doc['independent_field']=info(f)
        doc['status']='complete_physical_velocity_on_the_retained_spatial_layouts'
        doc['scope']='A Cartesian world field is projected onto the actual old support. Its Lie strain is read through sym(dX.dB)-(B.N)II and checked after projection. Native and analytic-core physical boundary velocities are used. The parent C2 spatial joins and its full collar registrations remain unresolved. Finite operator minima are not a no-go theorem for other fields, and no uniform metric or normal tube is inferred.'
    finally:
        save();print('PHYSICAL_VELOCITY_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
