"""Find a general two-component angular velocity on one saved spatial support, using its complete Lie derivative."""
import json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from r938_build_the_small_core_world_from_continuous_rim_supports_in_actual_spatial_height import RegisteredRim,MaterialWorld
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import Circle,Model
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import core_nine,info,plain
TAU=2*np.pi

def dot(a,b):return np.sum(a*b,axis=-1)
def unpack_metric(W):
    X,S,U,SS,SU,UU=W
    g=np.empty(S.shape[:-1]+(2,2));gs=g.copy();gu=g.copy()
    g[...,0,0]=dot(S,S);g[...,0,1]=g[...,1,0]=dot(S,U);g[...,1,1]=dot(U,U)
    gs[...,0,0]=2*dot(S,SS);gs[...,0,1]=gs[...,1,0]=dot(SS,U)+dot(S,SU);gs[...,1,1]=2*dot(U,SU)
    gu[...,0,0]=2*dot(S,SU);gu[...,0,1]=gu[...,1,0]=dot(SU,U)+dot(S,UU);gu[...,1,1]=2*dot(U,UU)
    return g,gs,gu

def angular(u,m):
    F=[np.ones_like(u)];D=[np.zeros_like(u)];names=['1']
    for k in range(1,m+1):
        F.extend((np.cos(k*u),np.sin(k*u)));D.extend((-k*np.sin(k*u),k*np.cos(k*u)));names.extend(('cos'+str(k),'sin'+str(k)))
    return np.array(F).T,np.array(D).T,names

def core_boundary_vectors(world,par,u):
    W=world.physical(np.array([world.L]),u)[0][:,0]
    C=core_nine(par,0.,u);S,U=C[1,0],C[0,1];SU,UU=C[1,1],C[0,2]
    sn=np.sin(u)[:,None];cs=np.cos(u)[:,None];cot=1/np.tan(par['alpha']);R=par['S']
    B=np.stack((R*sn*S-cot*cs*U,-R*cs*S-cot*sn*U,U),axis=1)
    Bu=np.stack((R*cs*S+R*sn*SU+cot*sn*U-cot*cs*UU,
                 R*sn*S-R*cs*SU-cot*cs*U-cot*sn*UU,UU),axis=1)
    g,gs,gu=unpack_metric(W);ig=np.linalg.inv(g)
    rhs=np.stack((np.einsum('ni,nki->nk',W[1],B),np.einsum('ni,nki->nk',W[2],B)),axis=-1)
    dr=np.stack((np.einsum('ni,nki->nk',W[4],B)+np.einsum('ni,nki->nk',W[1],Bu),
                 np.einsum('ni,nki->nk',W[5],B)+np.einsum('ni,nki->nk',W[2],Bu)),axis=-1)
    V=np.einsum('nij,nkj->nki',ig,rhs)
    Vu=np.einsum('nij,nkj->nki',ig,dr-np.einsum('nij,nkj->nki',gu,V))
    actual=W[1][:,None,:]*V[:,:,0,None]+W[2][:,None,:]*V[:,:,1,None]
    return V,Vu,dict(maximum_world_vector_projection_error=float(np.linalg.norm(actual-B,axis=-1).max()),
                     minimum_boundary_metric_eigenvalue=float(np.linalg.eigvalsh(g).min()))

def features(x,u,L,upper,upper_u,nrad,m):
    F,Fu,names=angular(u,m);nr,nu,nf=len(x),len(u),F.shape[1];count=nrad*nf
    v=np.zeros((nr,nu,1+2*count+3,2));vs=v.copy();vu=v.copy()
    chi=x*x*(3-2*x);dc=6*x*(1-x)/L
    z=upper[:,2].copy();z[:,1]-=1
    v[:,:,0,1]=1
    v[:,:,0]+=chi[:,None,None]*z[None]
    vs[:,:,0]=dc[:,None,None]*z[None]
    vu[:,:,0]=chi[:,None,None]*upper_u[None,:,2,:]
    envelope=Polynomial([0.,4.,-4.]);RR=[];DR=[]
    for j in range(nrad):
        q=envelope*Chebyshev.basis(j,domain=[0.,1.]).convert(kind=Polynomial)
        RR.append(q(x));DR.append(q.deriv()(x))
    RR=np.array(RR).T;DR=np.array(DR).T
    FF=np.einsum('ri,uj->ruij',RR,F).reshape(nr,nu,count)
    FS=np.einsum('ri,uj->ruij',DR,F).reshape(nr,nu,count)
    FU=np.einsum('ri,uj->ruij',RR,Fu).reshape(nr,nu,count)
    v[:,:,1:count+1,0]=L*FF;vs[:,:,1:count+1,0]=FS;vu[:,:,1:count+1,0]=L*FU
    v[:,:,count+1:2*count+1,1]=FF;vs[:,:,count+1:2*count+1,1]=FS/L;vu[:,:,count+1:2*count+1,1]=FU
    v[:,:,-3:]=chi[:,None,None,None]*upper[None]
    vs[:,:,-3:]=dc[:,None,None,None]*upper[None]
    vu[:,:,-3:]=chi[:,None,None,None]*upper_u[None]
    return tuple(a.reshape((-1,1+2*count+3,2)) for a in (v,vs,vu))

def normalized_lie(g,gs,gu,v,vs,vu):
    n=len(v);g=g.reshape(n,2,2);gs=gs.reshape(n,2,2);gu=gu.reshape(n,2,2)
    def c(a,i,j):return a[:,i,j,None]
    T00=.5*(v[:,:,0]*c(gs,0,0)+v[:,:,1]*c(gu,0,0))+c(g,0,0)*vs[:,:,0]+c(g,0,1)*vs[:,:,1]
    T11=.5*(v[:,:,0]*c(gs,1,1)+v[:,:,1]*c(gu,1,1))+c(g,0,1)*vu[:,:,0]+c(g,1,1)*vu[:,:,1]
    T01=.5*(v[:,:,0]*c(gs,0,1)+v[:,:,1]*c(gu,0,1)+c(g,0,0)*vu[:,:,0]+c(g,0,1)*vu[:,:,1]+c(g,0,1)*vs[:,:,0]+c(g,1,1)*vs[:,:,1])
    T=np.linalg.inv(np.linalg.cholesky(g));a,b,c0=T[:,0,0,None],T[:,1,0,None],T[:,1,1,None]
    return np.stack((a*a*T00,a*(b*T00+c0*T01),b*b*T00+2*b*c0*T01+c0*c0*T11),axis=1)

def evaluate(world,par,x,u,cfg,out,name):
    started=time.perf_counter_ns();W=world.physical(world.L*x,u)[0]
    g,gs,gu=unpack_metric(W);uv,udu,br=core_boundary_vectors(world,par,u)
    v,vs,vu=features(x,u,world.L,uv,udu,cfg['radial_basis'],cfg['angular_degree'])
    H=normalized_lie(g,gs,gu,v,vs,vu)
    f=out/(name+'-complete-geometry-and-lie-operator.npz')
    np.savez_compressed(f,x=x,u=u,six_physical_jets=W,metric=g,metric_s=gs,metric_u=gu,
                       normalized_half_lie_operator=H,velocity_basis=v,upper_fields=uv,upper_field_u=udu)
    rec=dict(definition=info(f),points=int(len(x)*len(u)),radial_stations=len(x),angular_stations=len(u),
             minimum_actual_metric_eigenvalue=float(np.linalg.eigvalsh(g).min()),
             height_inverse_residual=world.world.error,upper_boundary=br,elapsed_ns=time.perf_counter_ns()-started)
    return dict(x=x,u=u,W=W,g=g,H=H,v=v,record=rec)

def lp(H,active,cfg):
    started=time.perf_counter_ns();a=np.arange(cfg['test_directions'])*np.pi/cfg['test_directions'];cs,sn=np.cos(a),np.sin(a)
    P=(H[:,0,:,None]*cs**2+2*H[:,1,:,None]*(cs*sn)+H[:,2,:,None]*sn**2).transpose(0,2,1).reshape(-1,H.shape[2])
    A=P[:,1:][:,active];b=P[:,0]
    scale=np.maximum(np.max(abs(A),axis=0),1e-3);A=A/scale
    As=csr_matrix(A);minus=csr_matrix(-np.ones((len(b),1)))
    mat=vstack((hstack((As,minus)),hstack((-As,minus))),format='csr');rhs=np.r_[-b,b]
    nc=2*cfg['radial_basis']*(1+2*cfg['angular_degree'])
    limits=np.where(np.asarray(active)<nc,cfg['velocity_coefficient_bound'],cfg['core_coefficient_bound'])
    bounds=[(-float(z*s),float(z*s)) for z,s in zip(limits,scale)]+[(0.,None)]
    obj=np.zeros(len(active)+1);obj[-1]=1.
    res=linprog(obj,A_ub=mat,b_ub=rhs,bounds=bounds,method='highs',
                options=dict(primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8))
    coeff=np.zeros(H.shape[2]);coeff[0]=1.
    if res.x is not None:coeff[1+np.asarray(active)]=res.x[:-1]/scale
    record=dict(status=int(res.status),success=bool(res.success),message=str(res.message),active_columns=len(active),
                constraints=int(mat.shape[0]),iterations=int(res.nit),elapsed_ns=time.perf_counter_ns()-started)
    if res.x is not None:
        record.update(polygon_objective=float(res.fun),maximum_constraint_residual=float(np.max(mat@res.x-rhs)),
                      coefficients_at_bound=int(np.sum(abs(res.x[:-1]/scale)>limits*(1-1e-7))))
    dual=np.array(res.ineqlin.marginals) if res.success else np.empty(0)
    return coeff,record,dual

def report(data,co):
    H=np.einsum('nij,j->ni',data['H'],co)
    eta=.5*abs(H[:,0]+H[:,2])+np.hypot(.5*(H[:,0]-H[:,2]),H[:,1])
    v=np.einsum('nki,k->ni',data['v'],co);g=data['g'].reshape(-1,2,2)
    speed=np.sqrt(np.maximum(0,np.einsum('ni,nij,nj->n',v,g,v)))
    j=int(np.argmax(eta));ir,iu=np.unravel_index(j,(len(data['x']),len(data['u'])));top=float(eta[j])
    base=dict(maximum_normalized_half_lie=top,half_lie_quantiles=np.quantile(eta,[.5,.9,.99]).tolist(),
              worst_x=float(data['x'][ir]),worst_original_u=float(data['u'][iu]),
              maximum_actual_spatial_speed=float(speed.max()),minimum_actual_spatial_speed=float(speed.min()))
    base['quarter_flow_relative_metric_bound_if_uniform']=float(np.expm1(np.pi*top)) if np.pi*top<600 else 'exceeds floating exponential range'
    return base,H,v,eta

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_shoulder_developments=0,old_support_layouts=0,
        old_hamiltonian_fields=0,old_harmonic_coordinate_fits=0,completed_linear_programs=0,candidates=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for folder,key in [('world','paid_world'),('core','paid_core')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('The saved input changed '+key)
        with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as a:
            r=float(a['radius']);L=float(a['physical_length'])
            XL,NL,uL,theta=(a[k].copy() for k in ('left_X','left_N','left_u','left_theta'))
            XR,NR,uR=(a[k].copy() for k in ('right_X','right_N','right_u'))
            opt=dict(cross_width=float(a['cross_width']),same_width=float(a['same_width']));coarse=int(a['coarse_circle_angles'])
        with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        rims=[RegisteredRim(XL,NL,uL,r),RegisteredRim(XR,NR,uR,r)]
        circles=[Circle(theta,XL-r*NL,coarse),Circle(uR,XR-r*NR,coarse)]
        model=Model(SimpleNamespace(r=r,rims=rims),circles,opt);world=MaterialWorld(model,L,'height')
        nr,nu,shift=cfg['training_layout'];x=np.unique(np.r_[(np.arange(nr)+.5)/nr,cfg['training_extra_radial']])
        u=TAU*(np.arange(nu)+shift)/nu
        train=evaluate(world,par,x,u,cfg,out,'training');doc['training_geometry']=train['record'];save()
        nc=2*cfg['radial_basis']*(1+2*cfg['angular_degree']);solutions=[]
        for label,active in [('fixed_original_core_rotation',np.arange(nc)),('free_three_core_rotations',np.arange(nc+3))]:
            co,rec,dual=lp(train['H'],active,cfg);rr,HH,vv,eta=report(train,co)
            f=out/(label+'-complete-angular-field.npz')
            np.savez_compressed(f,coefficients=co,radial_basis=cfg['radial_basis'],angular_degree=cfg['angular_degree'],
                physical_length=L,training_strain=HH,training_velocity=vv,training_eta=eta,
                dual_inequality_multipliers=dual,spatial_definition_sha256=cfg['paid_world']['sha256'])
            item=dict(name=label,linear_program=rec,training=rr,definition=info(f),
                core_rotation_coefficients=[float(co[-3]),float(co[-2]),float(1+co[-1])],
                boundary_scope='Only the full boundary velocity values are registered here. No open hard collar or derivative gluing is inferred from this finite linear program.')
            doc['candidates'].append(item);doc['completed_linear_programs']+=1;solutions.append(co);save()
        nr,nu,shift=cfg['held_layout'];x=np.unique(np.r_[(np.arange(nr)+.5)/nr,cfg['held_extra_radial']])
        u=TAU*(np.arange(nu)+shift)/nu
        held=evaluate(world,par,x,u,cfg,out,'independent');doc['independent_geometry']=held['record'];save()
        for item,co in zip(doc['candidates'],solutions):
            rr,HH,vv,eta=report(held,co);item['independent']=rr
            f=out/(item['name']+'-independent-angular-field.npz')
            np.savez_compressed(f,x=x,u=u,coefficients=co,normalized_half_lie=HH,velocity=vv,eta=eta)
            item['independent_field']=info(f);save()
        doc['active_support_branches']=model.stats
        doc['status']='complete_general_two_component_angular_velocity_tests'
        doc['scope']='All spatial derivatives are from the same saved support world. The two optimizations change only a general tangential velocity, not that world or its first form. They do not impose divergence freedom, a scalar Hamiltonian, a fixed period, a fixed pole, or a fixed angular parity. Finite Lie residuals do not certify continuous flow bounds. The inherited hard-curve jet discrepancies and the missing C2 spatial joins remain open.'
    finally:
        save();print('GENERAL_ANGULAR_FLOW_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
