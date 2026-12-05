"""Measure the unrepresented part of the 60 degree chord in positions and all six physical jets."""
from copy import copy

import numpy as np

import fold_a60_preserve_actual_chord_frame_4f20805d as frame
from fold_measured_24_material_space_4f20805d import SELECT, phase

radial,require=frame.radial,frame.require


def residual_direction(model,A):
    common=model.common
    old=common.phase_parent
    length=model.chord_parent.chord_norm
    require(old.size==3720 and common.size==3744 and model.size==3745 and length>0,
            'Different common space or chord normalization')
    column=np.zeros(common.size)
    for angle,weight in ((55,.5),(60,-1.),(65,.5)):
        j=phase.DEGREES.index(angle)
        column[:old.size]+=(weight/length)*old.phase_seed(angle)
        if angle!=60:
            k=np.flatnonzero(SELECT==j)
            require(len(k)==1,'Missing original adjacent material field')
            column[old.size+k[0]]=(weight/length)*common.phase_units[j]
    raw=np.r_[-column,1.]
    full=np.vstack((model.gauge,A))
    scales=np.linalg.norm(full[:,:-1],axis=1)
    fix,_,rank,_=np.linalg.lstsq(full[:,:-1]/scales[:,None],(full@raw)/scales,rcond=None)
    require(rank==8,'Original pose or fixed harmonic control is deficient')
    direction=raw.copy()
    direction[:-1]-=fix
    require(direction[-1]==1. and max(abs(full@direction))<=1e-8,'Candidate left the full fixed-C/S control')
    report=dict(chord_norm=length,raw_coefficient_norm=float(np.linalg.norm(raw)),raw_rows=(full@raw).tolist(),
                feasible_rows=(full@direction).tolist(),correction_coefficient_l2=float(np.linalg.norm(fix)),
                field_units='One unit of the original final chord coefficient',
                formula='(F55/2+F65/2-F60)/norm minus its representation using actual 55/65 and the legacy 60 seed')
    return direction,report


def jets(view,d):
    basis=view.basis
    bulk=d.copy()
    bulk[basis.size:]=0.
    # Avoid summing almost cancelling material columns at the precision of the final nodal position.
    result=np.asarray(basis.apply(bulk),dtype=np.longdouble)
    absolute=np.abs(result)
    for c,extra in zip(d[basis.size:],basis.extra,strict=True):
        if c:
            term=np.multiply(c,extra,dtype=np.longdouble)
            result+=term
            absolute+=abs(term)
    return np.asarray(result,float),np.asarray(absolute,float)


def reduce_qr(upper,block):
    # The small triangular array preserves the least squares geometry of all preceding rows.
    return np.linalg.qr(np.vstack((upper,block)),mode='r')


def high_modes(v):
    # Every bulk Cartesian column and each of its q/u derivatives has angular order <=9.
    # Dropping those harmonics permits even arbitrary meridional coefficients for them.
    f=np.fft.rfft(v,axis=1,norm='ortho')
    a=f[:,10:].copy()
    a*=np.sqrt(2.)
    if v.shape[1]%2==0:
        a[:,-1]/=np.sqrt(2.)
    return np.concatenate((a.real.ravel(),a.imag.ravel()))


def geometric_rank(model,d):
    old=model.common.phase_parent
    n=len(model.basis.extra)
    require(n==40 and model.basis.shape==(19,65,3),'Wrong M9 geometric rank test')
    qr=[np.empty((0,n)) for _ in range(6)]
    count=np.zeros(6,int)
    noise=np.zeros(6)
    observed=[]
    for chart,side,q,u,label in phase.single.probe_sets(old):
        if label=='off_grid':
            # Preserve the original arbitrary material nodes as six-jet witnesses.
            view=model.sample(chart,q,u,side)
            v,_=jets(view,d)
            observed.append(dict(chart=chart,side=side,label=label,samples=v.shape[1]*v.shape[2],
                                 maximum=np.max(abs(v),axis=(1,2,3)).tolist()))
            continue
        if label=='fixed_polar_markers':
            vu=model.sample(chart,q,u,side)
            v,_=jets(vu,d)
            observed.append(dict(chart=chart,side=side,label=label,samples=v.shape[1]*v.shape[2],
                                 maximum=np.max(abs(v),axis=(1,2,3)).tolist()))
            u=np.arange(256)*2*np.pi/256
        require(len(u)>=128 and np.max(abs(np.diff(u)-2*np.pi/len(u)))<1e-13,'Expected an original uniform angular sample')
        view=model.sample(chart,q,u,side)
        v,vabs=jets(view,d)
        for j in range(6):
            matrix=np.column_stack([high_modes(col[j]) for col in view.basis.extra[:-1]]+[high_modes(v[j])])
            qr[j]=reduce_qr(qr[j],matrix)
            count[j]+=matrix.shape[0]
            noise[j]=np.hypot(noise[j],64*np.linalg.norm(vabs[j])*np.finfo(float).eps)
        observed.append(dict(chart=chart,side=side,label=label,samples=v.shape[1]*v.shape[2],
                             maximum=np.max(abs(v),axis=(1,2,3)).tolist()))
    rows=[]
    for j,R in enumerate(qr):
        M,b=R[:,:-1],R[:,-1]
        norm=np.linalg.norm(M,axis=0)
        M=M[:,norm>0]/norm[norm>0]
        U,s,V=np.linalg.svd(M,full_matrices=False)
        # Include every returned left vector, even when its singular value is numerically small.
        # The resulting residual is conservative for independence of the sampled columns.
        distance=float(np.linalg.norm(b-U@(U.T@b)))
        coeff=np.divide(U.T@b,s,out=np.zeros_like(s),where=s>0)
        perturbation=float(noise[j]+64*np.finfo(float).eps*(np.linalg.norm(b)+np.linalg.norm(M,ord=2)*np.linalg.norm(coeff)))
        rows.append(dict(jet=j,rows=int(count[j]),high_mode_norm=float(np.linalg.norm(b)),
                         distance_after_all_retained_high_modes=distance,
                         coefficient_l2_scaled=float(np.linalg.norm(coeff)),singular_values=s.tolist(),
                         numerical_scale=perturbation,distinguished_at_sampled_precision=bool(distance>perturbation)))
    return dict(rows=rows,independent_material_probes=observed,position_rank_witness=rows[0]['distinguished_at_sampled_precision'],
                six_jet_rank_witness=any(r['distinguished_at_sampled_precision'] for r in rows),
                scope='High harmonics annihilate every M9 bulk trial on each uniform ring. A residual on a sampled subset detects a physical difference there. Agreement on these samples alone does not prove exact dependency.')


def physical_actions(block,x,d):
    """One true virtual work, one Hessian action, and their geometric measure at an unchanged field."""
    delta,absolute=jets(block,d)
    y=block.jets(x)
    current=copy(block)
    current.basis=copy(block.basis)
    current.jets=lambda unused:y
    current.basis.apply=lambda unused:delta
    def projection(force):
        products=np.multiply(force,delta[1:],dtype=np.longdouble)
        return np.array([np.sum(products),np.sum(abs(products))],float)
    current.basis.adj=projection
    _,work=current.energy_gradient(x)
    current.basis.adj=lambda field:np.r_[block.basis.adj(field),projection(field)]
    hp=current.hessian_action(x)(d)
    geom=np.sum(delta*delta,axis=-1)
    return work,hp[:len(d)],hp[len(d):],np.einsum('jru,ru->j',geom,block.s.weights),np.max(abs(delta),axis=(1,2,3))
