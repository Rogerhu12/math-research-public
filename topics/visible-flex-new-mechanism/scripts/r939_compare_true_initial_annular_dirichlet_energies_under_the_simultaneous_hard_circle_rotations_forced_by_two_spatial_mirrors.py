"""Read rotational Dirichlet-to-Neumann tests of one unchanged true initial metric.

Primal potentials and divergence-free dual fluxes are saved.  Their integrals
use numerical quadrature here; continuous certified energy brackets require
a directed enclosure of those same fixed integrals.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.linalg import eigh
import r939_close_the_five_physical_bridge_areas_in_two_actual_curvature_budgets_and_register_the_accepted_surfaces_by_full_positive_area_coordinates as parent

model=parent.prior;old=parent.old;mix=parent.mix;PER=2*np.pi

def restore_initial(cfg,folder):
    op=dict(cfg['outer'],**cfg['transport'])
    w,body,prev,hard=model.restore(folder,0,cfg,op)
    with np.load(folder/'meridian-map-0.npz') as m:
        if not np.array_equal(prev.c,m['previous']):raise ArithmeticError('Original material parent differs')
        base=model.clock.Basis(np.unique(m['knots'])[1:-1],m['cut'])
        density=model.clock.Density(base,m['coeff'])
        tr=model.clock.Transport(density,density,float(m['amplitude']))
    with np.load(folder/'new-outer-and-material-0.npz') as m:
        if not np.array_equal(w.inner.weights,m['parent_weights']):raise ArithmeticError('Physical parent differs')
        f=model.blank(cfg);f.c[:]=m['labels']
    with np.load(folder/'area-equation-0.npz') as m:
        shape=m['shape'];diff=np.max(abs(m['parent']+m['amplitude']*m['direction'].reshape(shape.shape)-shape))
        if diff>5e-14:raise ArithmeticError('Physical area shape differs')
        w.delta=shape
    return parent.Registered(mix.Surface(body,prev,tr),f),dict(shape_hash=hashlib.sha256(w.co.tobytes()).hexdigest(),
                      material_hash=hashlib.sha256(f.c.tobytes()).hexdigest(),area_shape_replay=float(diff))

def convert(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)

def boundary_values(nbase,modes,angles):
    u=PER*np.arange(nbase)/nbase
    cols=[(np.ones(nbase),-np.ones(nbase))]
    for edge in (0,1):
        for k in range(1,modes+1):
            for f in (np.cos,np.sin):
                v=f(k*u);z=np.zeros(nbase)
                cols.append((v,z) if edge==0 else (z,v))
    base=np.stack([np.r_[a,b] for a,b in cols],axis=1)
    rolled=[]
    for shift in angles:
        rolled.append(np.r_[np.roll(base[:nbase],shift,axis=0),np.roll(base[nbase:],shift,axis=0)])
    return base,np.concatenate(rolled,axis=1)

def assemble(surface,xgrid,na,order,counters):
    nr=len(xgrid)-1;hu=PER/na
    rr,aa=np.meshgrid(np.arange(nr),np.arange(na),indexing='ij')
    rr=rr.ravel();aa=aa.ravel();n=len(rr)
    v00=rr*na+aa;v01=rr*na+(aa+1)%na
    v10=(rr+1)*na+aa;v11=(rr+1)*na+(aa+1)%na
    tri=np.concatenate((np.column_stack((v00,v10,v11)),np.column_stack((v00,v11,v01))))
    xlo=xgrid[rr];hx=xgrid[rr+1]-xlo;ulo=aa*hu
    X=np.concatenate((np.column_stack((xlo,xlo+hx,xlo+hx)),np.column_stack((xlo,xlo+hx,xlo))))
    U=np.concatenate((np.column_stack((ulo,ulo,ulo+hu)),np.column_stack((ulo,ulo+hu,ulo+hu))))
    gx=np.zeros((2*n,3,2))
    gx[:n,0,0]=-1/hx;gx[:n,1,0]=1/hx;gx[:n,1,1]=-1/hu;gx[:n,2,1]=1/hu
    gx[n:,0,1]=-1/hu;gx[n:,1,0]=1/hx;gx[n:,2,0]=-1/hx;gx[n:,2,1]=1/hu
    area=np.r_[hx,hx]*hu/2
    if order==1:bary=np.array([[1/3,1/3,1/3]])
    elif order==2:bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    else:raise ValueError('Unsupported explicit triangle rule')
    Qx=(X@bary.T).ravel();Qu=(U@bary.T).ravel();A=np.empty((len(Qx),2,2))
    reference_digest=hashlib.sha256()
    for k in range(0,len(Qx),8192):
        sl=slice(k,min(k+8192,len(Qx)));F=surface.eval(Qx[sl],Qu[sl],False);T=F['frame']
        G=T@T.transpose(0,2,1);det=np.linalg.det(G)
        if det.min()<=0:raise ArithmeticError('Actual reference metric is not positive')
        A[sl]=np.sqrt(det)[:,None,None]*np.linalg.inv(G)
        reference_digest.update(np.ascontiguousarray(G).tobytes())
        counters['new_actual_initial_first_jet_calls']+=1;counters['new_actual_initial_points']+=len(Qx[sl])
    means=A.reshape(2*n,len(bary),2,2).mean(axis=1)
    K=area[:,None,None]*np.einsum('nik,nkl,njl->nij',gx,means,gx)
    rows=np.repeat(tri,3,axis=1).ravel();cols=np.tile(tri,(1,3)).ravel()
    N=len(xgrid)*na
    stiffness=sparse.coo_matrix((K.ravel(),(rows,cols)),shape=(N,N)).tocsc()
    cross_local=area[:,None]*np.einsum('nik,nk->ni',gx,means[:,:,1])
    cross=np.zeros(N);np.add.at(cross,tri.ravel(),cross_local.ravel())
    mass=float(np.sum(area*means[:,1,1]))
    return stiffness,cross,mass,tri,gx,area,means,dict(points=len(Qx),actual_metric_sha256=reference_digest.hexdigest(),
         minimum_eigenvalue=float(np.linalg.eigvalsh(A).min()),maximum_eigenvalue=float(np.linalg.eigvalsh(A).max()))

def prolong_boundary(P0,nbase,na):
    if na%nbase:raise ValueError('Angular refinements must retain the identical boundary functions')
    j=np.arange(na);r=na//nbase;i=j//r;f=(j%r)/r
    a=(1-f)[:,None]*P0[i]+f[:,None]*P0[(i+1)%nbase]
    b=(1-f)[:,None]*P0[nbase+i]+f[:,None]*P0[nbase+(i+1)%nbase]
    return np.r_[a,b]

def solve(stiffness,cross,mass,P,na):
    N=stiffness.shape[0];boundary=np.r_[np.arange(na),N-na+np.arange(na)]
    interior=np.arange(na,N-na)
    rhs=-(stiffness[interior][:,boundary]@P)
    factor=splu(stiffness[interior][:,interior])
    values=np.zeros((N,P.shape[1]));values[boundary]=P;values[interior]=factor.solve(rhs)
    primal=values.T@(stiffness@values);primal=(primal+primal.T)/2
    l=np.zeros_like(values);lc=PER/na*(P[na:].sum(axis=0)-P[:na].sum(axis=0))
    for offset,sign in ((0,-1),(N-na,1)):
        f=P[:na] if offset==0 else P[na:]
        av=(f+np.roll(f,-1,axis=0))/2
        l[offset+np.arange(na)]+=sign*(np.roll(av,1,axis=0)-av)
    # q=(psi_u+c,-psi_x) is divergence free across every edge and periodic.
    free=np.arange(1,N);kf=stiffness[free][:,free];fac=splu(kf)
    Z=fac.solve(l[free]);v=fac.solve(cross[free])
    schur=mass-cross[free]@v
    if schur<=0:raise ArithmeticError('The periodic flux period has nonpositive energy')
    c=(lc-cross[free]@Z)/schur
    psi=np.zeros_like(values);psi[free]=Z-v[:,None]*c
    linear=l.T@psi+lc[:,None]*c[None,:]
    quadratic=(psi.T@(stiffness@psi)+(psi.T@cross)[:,None]*c[None,:]+
               c[:,None]*(cross@psi)[None,:]+mass*c[:,None]*c[None,:])
    dual=linear+linear.T-quadratic;dual=(dual+dual.T)/2
    res=stiffness[interior]@values
    return primal,dual,values,psi,c,dict(primal_free_residual=float(np.max(abs(res))),
         flux_period_schur=float(schur),lower_upper_gap_eigenvalues=np.linalg.eigvalsh(primal-dual).tolist())

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['initial_dn'];started=time.perf_counter_ns();book={'rows':[]}
    counts=dict(new_actual_initial_first_jet_calls=0,new_actual_initial_points=0,new_primal_systems=0,new_dual_systems=0,
                repeated_area_roots=0,repeated_physical_steps=0,repeated_meridian_solves=0)
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));s=json.dumps(book,default=convert,allow_nan=False)
        (out/'summary.tmp').write_text(s+'\n');(out/'summary.tmp').replace(out/'summary.json')
        print('INITIAL_ROTATION_DN',k,json.dumps(row,default=convert,allow_nan=False),flush=True)
    surface,definition=restore_initial(cfg,folder);emit('restored',definition)
    nbase=op['base_angles'];m=1+4*op['boundary_modes'];shifts=op['rotations_in_base_cells']
    base,P0=boundary_values(nbase,op['boundary_modes'],shifts)
    np.savez_compressed(out/'one-exact-boundary-definition.npz',base_values=base,rotated_values=P0,
                         base_angles=nbase,rotations=np.array(shifts),fixed_initial_definition=json.dumps(definition))
    for level in op['levels']:
        repeat=2**level;edges=np.asarray(op['radial_breaks'])
        xgrid=np.r_[np.concatenate([np.linspace(a,b,repeat+1)[:-1] for a,b in zip(edges[:-1],edges[1:])]),edges[-1]]
        na=nbase*repeat;P=prolong_boundary(P0,nbase,na)
        K,v,mass,tri,grad,area,means,geometry=assemble(surface,xgrid,na,op['triangle_rule'],counts)
        upper,lower,potential,stream,flux,algebra=solve(K,v,mass,P,na)
        counts['new_primal_systems']+=1;counts['new_dual_systems']+=1
        phase=[]
        for j,shift in enumerate(shifts[1:],1):
            sl=slice(j*m,(j+1)*m);zero=slice(0,m)
            estimate=float(eigh(upper[sl,sl],upper[zero,zero],eigvals_only=True)[-1])
            values,vectors=eigh(lower[sl,sl],upper[zero,zero]);rr=float(values[-1]);coef=vectors[:,-1]
            inverse=float(eigh(lower[zero,zero],upper[sl,sl],eigvals_only=True)[-1])
            row=dict(rotation_base_cells=shift,rotation_angle=PER*shift/nbase,time_of_mirror_composition=2*shift/nbase,
                     numerical_primal_ratio=estimate,quadrature_dual_over_primal=rr,
                     reverse_quadrature_dual_over_primal=inverse,
                     conditional_fixed_reference_epsilon_lower=(max(1.,rr,inverse)-1)/(max(1.,rr,inverse)+1),
                     conditional_free_common_metric_epsilon_lower=(np.sqrt(max(1.,rr,inverse))-1)/(np.sqrt(max(1.,rr,inverse))+1))
            phase.append(row)
            np.savez_compressed(out/f'witness-level-{level}-rotation-{shift}.npz',
                 coefficient=coef,base_boundary=P[:,:m]@coef,rotated_boundary=P[:,sl]@coef,
                 primal_potential=potential[:,:m]@coef,dual_stream=stream[:,sl]@coef,
                 dual_constant_flux=float(flux[sl]@coef),radial_nodes=xgrid,angular_count=na,
                 triangles=tri,element_gradients=grad,element_area=area,
                 quadrature_mean_conductivity=means,
                 quadrature_primal_energy=float(coef@upper[:m,:m]@coef),
                 quadrature_dual_energy=float(coef@lower[sl,sl]@coef))
        np.savez_compressed(out/f'dn-level-{level}.npz',primal=upper,dual=lower,radial_nodes=xgrid,angular_count=na,
                    base_boundary=base,rotations=shifts)
        emit('level',dict(level=level,radial_cells=len(xgrid)-1,angular_cells=na,geometry=geometry,algebra=algebra,
                    rotations=phase,quadrature_is_directed=False,
                    certified_continuous_exclusion=False))
    emit('complete',dict(counts=counts,scientific_wall_ns=time.perf_counter_ns()-started,
         actual_initial_body_and_metric_unchanged=True,conditional_bounds_require_directed_integrals=True,
         files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
