"""Read new positive-mass information on unchanged saved repaired bodies.

Reuse original zero-mass fields. No old physical evaluation, shape step or
Dirichlet problem is repeated. R894/R890 give the variational interpretation.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import r939_read_positive_mass_and_harmonic_product_forms_on_retained_annular_triangles_with_actual_metric_stresses as core
import r939_apply_a_genuine_height_dependent_rotation_and_linear_horizontal_deformation_to_the_registered_spindle_sphere_with_all_cartesian_derivatives as phys

def scalar(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)

def physical_data(data,height):
    X=data['base_X'];T=data['base_T'];c=data['physical_shape'];phase=float(data['phase'])
    tab=height.table(X[:,2]);O,B,C,D,h=height.field(tab,c,phase)
    a=T[:,:,2];baseT=phys.apply(B,T[:,:,:2])+a[:,:,None]*phys.apply(C,X[:,:2])[:,None,:]
    baseT=np.concatenate((baseT,((1+h[1])[:,None]*a)[:,:,None]),axis=2)
    YT=np.concatenate((phys.apply(O,baseT[:,:,:2]),baseT[:,:,2,None]),axis=2)
    true_error=float(np.max(abs(YT-data['T'])))
    if true_error>2e-10:raise ArithmeticError('Saved physical height map changed its true tangent')
    H=data['base_support'];phi=data['normal_angle'];J=data['base_chart']
    hh,p,k,hp,b,rho=H.T
    if min(hh.min(),rho.min())<=0:raise ArithmeticError('Saved positive horizontal support is invalid')
    n=np.c_[np.cos(phi),np.sin(phi),0*phi];e=np.c_[-np.sin(phi),np.cos(phi),0*phi]
    Z=J[:,:,0];beta=J[:,:,1]
    phij=(hh*hh+hp*hp)[:,None]/(hh*rho)[:,None]*beta-((b-p*hp/hh)/rho)[:,None]*Z
    CZ=p[:,None]*n+b[:,None]*e;CZ[:,2]+=1
    predicted=Z[:,:,None]*CZ[:,None,:]+(rho[:,None]*phij)[:,:,None]*e[:,None,:]
    chart_error=float(np.max(abs(predicted-T)))
    if chart_error>2e-9:raise ArithmeticError('Saved chart does not describe the original tangent')
    aa=np.sqrt(1+p*p);N0=(n-np.c_[0*p,0*p,p])/aa[:,None]
    II0=(-k[:,None,None]*Z[:,:,None]*Z[:,None,:]+rho[:,None,None]*phij[:,:,None]*phij[:,None,:])/aa[:,None,None]
    M=O@B;slope=phys.apply(O,phys.apply(C,X[:,:2]))
    nh=np.linalg.solve(M.transpose(0,2,1),N0[:,:2,None])[:,:,0]
    nz=(N0[:,2]-np.sum(slope*nh,axis=1))/(1+h[1])
    raw=np.c_[nh,nz];scale=np.linalg.norm(raw,axis=1);N=raw/scale[:,None]
    CX=phys.apply(D,X[:,:2])
    CT=phys.apply(C,T[:,:,:2])
    Hh=a[:,:,None,None]*CT[:,None,:,:]+a[:,None,:,None]*CT[:,:,None,:]
    Hh+=(a[:,:,None]*a[:,None,:])[:,:,:,None]*CX[:,None,None,:]
    Hess=np.concatenate((phys.apply(O,Hh),(h[2,:,None,None]*a[:,:,None]*a[:,None,:])[:,:,:,None]),axis=3)
    II=II0/scale[:,None,None]-np.einsum('nijk,nk->nij',Hess,N)
    G=data['G'];L=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    orth=float(np.max(abs(np.einsum('ni,nji->nj',N,data['T']))))
    if orth>2e-10:raise ArithmeticError('Actual reconstructed normal is not orthogonal')
    return dict(T_without_rotation=baseT,tab=tab,N=N,II=II,K=K,
                tangent_replay_error=true_error,base_chart_replay_error=chart_error,normal_error=orth)

def height_covector(data,geometry,Q):
    Q=Q.reshape(-1,2,2);S=2*Q@geometry['T_without_rotation']
    X=data['base_X'][:,:2];P=data['base_T'][:,:,:2];a=data['base_T'][:,:,2]
    c=data['physical_shape'];base,yaw=geometry['tab']
    values=np.einsum('knb,bj->knj',base,c)
    v=values[1,:,0]+float(data['phase'])*yaw[1]
    B=np.eye(2)+np.einsum('ni,ijk->njk',values[0,:,1:4],phys.E)
    BX=phys.apply(B,X);JBX=BX@phys.J.T
    Sxy=S[:,:,:2];g=np.zeros_like(c)
    g[:,0]=base[1].T@np.einsum('nri,nr,ni->n',Sxy,a,JBX)
    for j,E in enumerate(phys.E):
        ex=X@E.T;ep=P@E.T;jex=ex@phys.J.T
        first=np.einsum('nri,nri->n',Sxy,ep+v[:,None,None]*a[:,:,None]*jex[:,None,:])
        second=np.einsum('nri,nr,ni->n',Sxy,a,ex)
        g[:,j+1]=base[0].T@first+base[1].T@second
    g[:,4]=base[1].T@np.sum(S[:,:,2]*a,axis=1)
    return g

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();book={'rows':[]}
    counts=dict(restored_original_harmonic_systems=0,new_positive_mass_primal_systems=0,
                new_independent_flux_systems=0,new_zero_trace_poisson_systems=0,
                new_actual_surface_evaluations=0,new_physical_steps=0)
    def emit(kind,row):
        book['rows'].append(dict(kind=kind,**row))
        s=json.dumps(book,default=scalar,allow_nan=False)
        (out/'summary.tmp').write_text(s+'\n');(out/'summary.tmp').replace(out/'summary.json')
        print('RELEASED_MASS',kind,json.dumps(row,default=scalar,allow_nan=False),flush=True)
    height=phys.Height(**cfg['height'])
    definitions={};coarse_trace=None
    for level in cfg['levels']:
        current={}
        for index in cfg['indices']:
            name=f'physical-dirichlet-quadrature-{level}-{index}.npz';path=folder/name
            digest=hashlib.sha256(path.read_bytes()).hexdigest()
            if cfg.get('field_sha256',{}).get(name,digest)!=digest:raise ArithmeticError('Wrong saved physical field')
            with np.load(path) as z:data={k:z[k].copy() for k in z.files}
            na=len(data['hard_trace'])//2
            if np.max(abs(data['weights']-np.repeat(data['area']/3,3)))>1e-14:
                raise ArithmeticError('Original equal positive triangle weights changed')
            P=np.c_[np.ones(2*na),data['hard_trace']]
            C=np.c_[np.ones(len(data['primal'])),data['primal']]
            form=core.Forms(data['triangle'],data['gradient'],data['area'],na,P,data['G'],data['barycentric'])
            if np.max(abs(form.d.ravel()-data['sqrt_det_G']))>2e-10:
                raise ArithmeticError('Saved first form and area density differ')
            old_upper=core.sym(C[:,1:].T@(form.K@C[:,1:]))
            up_error=float(np.max(abs(old_upper-data['upper'])))
            if up_error>2e-8:raise ArithmeticError('Original zero-mass matrix changed')
            product=form.products(C);counts['new_zero_trace_poisson_systems']+=1
            mass_error=float(np.max(abs(product['mass_response'][1:,1:]-data['harmonic_mass'])))
            if mass_error>2e-8 or product['retained_harmonic_residual']>2e-8:
                raise ArithmeticError('Original harmonic data are inconsistent with this exact saved rule')
            counts['restored_original_harmonic_systems']+=1
            state=form.screened(cfg['mass'])
            counts['new_positive_mass_primal_systems']+=1;counts['new_independent_flux_systems']+=1
            geometry=physical_data(data,height)
            definition=hashlib.sha256(data['physical_shape'].tobytes()+data['clock_weights'].tobytes()+data['phase'].tobytes()).hexdigest()
            if index in definitions and definitions[index]!=definition:raise ArithmeticError('Physical body changed across mesh refinement')
            definitions[index]=definition
            statefile=out/f'positive-mass-state-{level}-{index}.npz'
            np.savez_compressed(statefile,**state,physical_definition=definition)
            np.savez_compressed(out/f'harmonic-products-{level}-{index}.npz',**product,physical_definition=definition)
            np.savez_compressed(out/f'normal-forms-{level}-{index}.npz',N=geometry['N'],II=geometry['II'],K=geometry['K'],
                                x=data['x'],u=data['u'],X=data['X'],physical_definition=definition)
            ix=np.argsort(-np.max(abs(geometry['K']),axis=1))[:8]
            emit('field',dict(level=level,index=index,time=index/4,input=name,input_sha256=digest,
                 physical_definition=definition,points=len(data['x']),area=product['mass_response'][0,0],
                 original_upper_replay_error=up_error,old_mass_replay_error=mass_error,
                 old_harmonic_residual=product['retained_harmonic_residual'],poisson_residual=product['poisson_residual'],
                 new_primal_residual=state['primal_residual'],new_flux_residual=state['flux_residual'],
                 positive_rule_bracket_gap=state['bracket_gap_eigenvalues'],
                 same_point_curvature_peak=[dict(x=data['x'][j],u=data['u'][j],z=data['base_X'][j,2],
                                                 phi=data['normal_angle'][j],k=geometry['K'][j]) for j in ix],
                 replay={k:geometry[k] for k in ('tangent_replay_error','base_chart_replay_error','normal_error')}))
            current[index]=(form,data,state,product,geometry)
        ref=current[cfg['indices'][0]]
        for index in cfg['indices'][1:]:
            form,data,state,product,geometry=current[index]
            if not np.array_equal(form.P,ref[0].P):raise ArithmeticError('Physical bodies have different hard traces')
            read=core.compare(state,ref[2]);top=[]
            invariant=np.flatnonzero(np.ptp(form.P[form.na:],axis=0)<5e-13)
            if len(invariant)<2:raise ArithmeticError('Missing constant upper-rim trace space')
            ix=np.ix_(invariant,invariant)
            invread=core.compare({'upper':state['upper'][ix],'lower':state['lower'][ix]},
                                {'upper':ref[2]['upper'][ix],'lower':ref[2]['lower'][ix]})
            branches=[
                ('moving_dual',state['lower'],ref[2]['upper'],'dual',1,None),
                ('moving_primal',ref[2]['lower'],state['upper'],'primal',-1,None),
                ('moving_mass',product['mass_response'],ref[3]['mass_response'],'mass',1,None),
                ('moving_mass_denominator',ref[3]['mass_response'],product['mass_response'],'mass',-1,None),
                ('upper_mark_invariant_dual',state['lower'][ix],ref[2]['upper'][ix],'dual',1,invariant),
                ('upper_mark_invariant_primal',ref[2]['lower'][ix],state['upper'][ix],'primal',-1,invariant)]
            for branch,A,B,kind,factor,indices in branches:
                val,V=eigh(A,B)
                for rank in range(1,cfg['stress_modes']+1):
                    lam=float(val[-rank])
                    if indices is None:v=V[:,-rank]
                    else:
                        v=np.zeros(form.P.shape[1]);v[indices]=V[:,-rank]
                    Q=form.stress(product if kind=='mass' else state,v,kind)
                    if factor<0:Q*=-lam
                    hcov=height_covector(data,geometry,Q)
                    flat=Q.reshape(-1,2,2);normal=2*np.sum(flat*geometry['II'],axis=(1,2))
                    name=f'stress-{level}-{index}-{branch}-{rank}.npz'
                    np.savez_compressed(out/name,Q=flat,weighted_normal_covector=normal,height_covector=hcov,
                         boundary_vector=v,ratio=lam,N=geometry['N'],II=geometry['II'],x=data['x'],u=data['u'],
                         physical_shape=data['physical_shape'],phase=data['phase'],physical_definition=definitions[index],
                         reference_definition=definitions[cfg['indices'][0]],mass=cfg['mass'],branch=branch)
                    hot=np.argsort(-abs(normal))[:8]
                    top.append(dict(branch=branch,rank=rank,value=lam,height_covector_norm=float(np.linalg.norm(hcov)),
                          total_absolute_normal_covector=float(np.sum(abs(normal))),
                          strongest_normal_samples=[dict(x=data['x'][j],u=data['u'][j],value=normal[j]) for j in hot],file=name))
            forward=max(1.,read['forward_dual_over_primal'][-1]);reverse=max(1.,read['reverse_dual_over_primal'][-1])
            ratio=max(forward,reverse)
            emit('comparison',dict(level=level,index=index,reference=cfg['indices'][0],mass=cfg['mass'],**read,
                harmonic_mass_generalized_spectrum=eigh(product['mass_response'],ref[3]['mass_response'],eigvals_only=True),
                conditional_common_metric_epsilon=(ratio-1)/(ratio+1),
                conditional_initial_reference_epsilon=max((forward*forward-1)/(forward*forward+1),1-1/reverse),
                requires_directed_integrals=True,mass_product_ratios_are_not_alone_an_error_certificate=True,
                upper_boundary_invariant_indices=invariant,upper_boundary_invariant_comparison=invread,stresses=top))
    emit('complete',dict(counts=counts,scientific_wall_ns=time.perf_counter_ns()-start,
         definitions=definitions,source_surfaces_unchanged=True,old_systems_not_resolved=True,
         files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
