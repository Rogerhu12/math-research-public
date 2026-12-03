"""Retain every signed F15 displacement and append the twelve intervening direct material-phase fields."""
from types import MethodType
import numpy as np


def physical_delta(shell,geom,chart,q,u,side,deg,natural=None):
    """Difference of the two original geometric fields at identical material points and fixed markers."""
    scale=shell.scale*150/geom.height
    source=np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=np.deg2rad(deg),side=side,markers=False))*scale
    if natural is None:
        natural=np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))*scale
    return source-natural


def native_delta(shell,geom,deg):
    g=shell.grid
    delta=np.empty_like(g.y0)
    for chart,mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            ids=np.where(mask&(g.side==side))[0]
            delta[:,ids]=physical_delta(shell,geom,chart,g.q[ids],g.u,side,deg)
    return delta


def build(old,fine,geom,progress=None):
    if (old.K!=fine.K or old.M!=8 or fine.M!=8 or old.size!=fine.size or len(old.enrichment)!=15
            or tuple(old.angles)!=tuple(np.arange(15.,180.,15.)) or old.enrichment!=fine.enrichment
            or not all(np.array_equal(a,b) for a,b in zip(old.basis.extra,fine.basis.extra))):
        raise ValueError('The exact F15 parent chart was not preserved')
    if not all(np.array_equal(a,b) for a,b in zip(old.basis.B,fine.basis.B)):
        raise ValueError('The regular Cartesian basis changed')
    w=old.weights/old.area
    new_names=[]
    audit={}
    def inner(a,b):
        return sum(np.einsum('ruc,ruc,ru->',p,q,w) for p,q in zip(a,b))
    for deg in np.arange(7.5,180.,15.):
        label='phase_'+format(deg,'g')
        raw=native_delta(fine,geom,deg)
        initial=float(np.sqrt(inner(raw,raw)));v=raw.copy();coeff=np.zeros(len(fine.basis.extra))
        for _ in range(2):
            for i,prior in enumerate(fine.basis.extra):
                proj=inner(v,prior);coeff[i]+=proj;v-=proj*prior
        norm=float(np.sqrt(inner(v,v)))
        cutoff=1.e-11*max(1.,initial)
        audit[label]=dict(direct_native_norm=initial,orthogonal_complement_norm=norm,original_rank_cutoff=cutoff)
        if progress is not None:progress(dict(added_native=dict(audit),appended_order=[n for _,n in new_names],pending=label))
        if not norm>cutoff:
            raise ValueError('A requested direct phase field is below the unchanged independent-column criterion: '+label)
        fine.basis.extra.append(v/norm);fine.enrichment.append(label);new_names.append((deg,label))
        fine.enrichment_coeff[label]=np.r_[coeff,norm]
    fine.size=fine.basis.size+len(fine.basis.extra);fine.s.size=fine.size+2;fine._reference=None
    fine.angles=tuple(sorted(set(old.angles)|{d for d,_ in new_names}))
    fine._geom=geom
    def arbitrary(this,chart,q,u,side):
        field=old.sample(chart,q,u,side)
        scale=this.scale*150/geom.height
        natural=np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))*scale
        for deg,label in new_names:
            v=physical_delta(this,geom,chart,q,u,side,deg,natural)
            co=this.enrichment_coeff[label]
            for i,col in enumerate(field.basis.extra):
                v-=co[i]*col
            field.basis.extra.append(v/co[-1])
        field.size=this.size
        return field
    fine.sample=MethodType(arbitrary,fine)
    g=fine.grid
    # Recompute only the appended parts of every cached linear functional.
    # Old rows keep their original bit patterns.
    from q151_ritz import forms
    rev_jac=forms(g.yr)[3]
    rev_weight=rev_jac*g.w[:,None]*(2*np.pi/g.nt)
    extra_pose=fine.pose_rows(rev_weight,g.yr[0])
    fine.gauge=np.column_stack([old.gauge,extra_pose[:,old.size:]])
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    out=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(g.y0[0]);f[fine.rings]=er*(2*trig(2*g.u)/(len(fine.rings)*len(g.u)))[:,None]
        out.append(fine.position_adjoint(f))
    fine.observables=np.column_stack([old.observables,np.asarray(out)[:,old.size:]])
    return dict(raw_source='Q151Geometry.jets(alpha)-Q151Geometry.jets(0) at fixed material coordinates',
                added_native=audit,old_chart_order=list(old.enrichment),appended_order=[n for _,n in new_names],
                old_size=old.size,fine_size=fine.size,all_previous_coefficients_are_exact_prefix=True)


def normalized_source_probes(old,fine,geom):
    """Evaluate each new unit column independently on actual source nodes and halfway angular points."""
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    geometry=getattr(geom,'source',geom)
    old_count=len(old.enrichment)
    names=fine.enrichment[old_count:]
    detailed=[]
    global_squares=np.zeros((len(names),2),dtype=np.longdouble)
    samples=[]
    for order,nt,cap in ((3,256,16),(5,512,32)):
        rule=RadialRule(geometry,order,nt,cap)
        for chart in ('shoulder','cap'):
            axis=rule.axes[chart][0]
            rows=np.unique(np.linspace(0,len(axis)-1,9,dtype=int))
            at=np.unique(np.linspace(0,nt-1,19,dtype=int))
            for offset in (0.,.5):
                u=(at+offset)*(2*np.pi/nt)
                for side in (1,-1):
                    sq=np.zeros_like(global_squares)
                    largest=np.zeros((len(names),6))
                    for q in np.array_split(axis[rows],3):
                        previous=old.sample(chart,q,u,side)
                        current=fine.sample(chart,q,u,side)
                        ref0=np.asarray(geom.jets(chart,q,u,alpha=0.,side=side,markers=True),dtype=np.longdouble)
                        columns=[np.asarray(z,dtype=np.longdouble) for z in previous.basis.extra]
                        for i,label in enumerate(names):
                            phase=float(label.split('_')[1])
                            direct=np.asarray(geom.jets(chart,q,u,alpha=np.deg2rad(phase),side=side,markers=True),dtype=np.longdouble)
                            value=(direct-ref0)*(np.longdouble(fine.scale)*150/np.longdouble(geom.height))
                            coeff=np.asarray(fine.enrichment_coeff[label],dtype=np.longdouble)
                            # The registered native triangle determines one normalized column uniquely.
                            # Use the independently reconstructed predecessors, never a production new column.
                            for c,col in zip(coeff[:-1],columns):value-=c*col
                            value/=coeff[-1]
                            columns.append(value)
                            delta=current.basis.extra[old_count+i]-value
                            sq[i]+=np.sum(delta**2),np.sum(value**2)
                            largest[i]=np.maximum(largest[i],np.max(np.abs(delta),axis=(1,2,3)))
                    global_squares+=sq
                    samples.append(dict(order=order,angular=nt,chart=chart,side=side,angular_offset=offset,
                                        radial=axis[rows].tolist(),angular_indices=at.tolist(),
                                        per_column=[dict(label=name,absolute_L2=float(np.sqrt(sq[i,0])),
                                            reference_L2=float(np.sqrt(sq[i,1])),max_absolute_by_jet=largest[i].tolist())
                                            for i,name in enumerate(names)]))
    for i,label in enumerate(names):
        numerator,denominator=global_squares[i]
        detailed.append(dict(label=label,absolute_L2=float(np.sqrt(numerator)),reference_L2=float(np.sqrt(denominator)),
                             relative_L2=float(np.sqrt(numerator/denominator)) if denominator>0 else None))
    return dict(source_precision='signed binary64 geometric values; independent extended-precision normalization',
                extended_precision_bits=int(np.finfo(np.longdouble).nmant),samples=samples,columns=detailed,
                threshold=1.e-7,passed=all(d['relative_L2'] is not None and d['relative_L2']<=1.e-7 for d in detailed))


def representation(old,fine,geom):
    from q151_ritz import L,R
    from q151_geometry import INNER
    oldn=len(old.enrichment)
    sums=np.zeros((len(fine.enrichment)-oldn,2))
    g=fine.grid
    # Every native row; evaluate all original angular nodes with independent sampler.
    for chart,mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            idx=np.where(mask&(g.side==side))[0]
            for first in range(0,len(idx),4):
                ids=idx[first:first+4]
                f=fine.sample(chart,g.q[ids],g.u,side)
                for j,(native,off) in enumerate(zip(fine.basis.extra[oldn:],f.basis.extra[oldn:])):
                    base=native[:,ids];sums[j]+=[np.sum((off-base)**2),np.sum(base**2)]
    errors=np.sqrt(sums[:,0]/np.maximum(sums[:,1],1.e-300))
    points={}
    for chart,rs in [('shoulder',L*np.array([0.,.273,.617,1.])),('cap',np.unique(np.r_[R*np.array([1.e-7,1.e-4,.119,1/3,.741,1.]),INNER*np.array([1/32,1/3-1/48,1/3,1/3+1/48,1.])]))]:
        for side in (1,-1):
            u=np.unique(np.r_[np.array([.013,.411,.799,1.177,2.033,2.977,3.319,4.241,5.787,6.171]),0.,np.pi/2,np.pi])
            a,b=old.sample(chart,rs,u,side),fine.sample(chart,rs,u,side)
            if not np.array_equal(a.grid.y0,b.grid.y0) or not all(np.array_equal(v,z) for v,z in zip(a.basis.extra,b.basis.extra)):
                raise ValueError('An original independent-grid F15 function changed')
            for deg in np.arange(7.5,180.,15.):
                label='phase_'+format(deg,'g');co=fine.enrichment_coeff[label]
                unit=np.zeros(fine.size);unit[fine.basis.size:fine.basis.size+len(co)]=co
                exact=physical_delta(fine,geom,chart,rs,u,side,deg)
                fit=b.basis.apply(unit);err=fit-exact
                entry=points.setdefault(label,{})
                ref=np.linalg.norm(exact,axis=(2,3))
                de=np.linalg.norm(err,axis=(2,3))
                if chart=='cap':
                    disk=rs<=INNER
                    marked=(np.asarray(geom.jets(chart,rs[disk],u,alpha=np.deg2rad(deg),side=side))
                           -np.asarray(geom.jets(chart,rs[disk],u,alpha=0.,side=side)))*fine.scale*150/geom.height
                    if np.any(marked) or np.any(exact[:,disk]):
                        raise ValueError('Direct source increment in the material-fixed flat marker disk is nonzero')
                entry[chart+str(side)]=dict(max_abs_by_jet=np.max(abs(err),axis=(1,2,3)).tolist(),
                    full_relative=float(np.linalg.norm(err)/max(np.linalg.norm(exact),np.finfo(float).tiny)),
                    largest_row_relative_with_nonzero_source=float(np.max(np.divide(de,ref,out=np.zeros_like(de),where=ref>0))),
                    smallest_tested_row_source_norm=float(ref.min()))
    return dict(normalized_native_column_relative=errors.tolist(),independent_offgrid=points,
                normalized_threshold=1.e-7,all_normalized_native_columns_pass=bool(max(errors)<=1.e-7))


def complete_allowed(old,fine,Aold,Wold,Anew):
    from contact_F15_ritz_order_map_4f20805d import nested_tangent
    if old.K!=fine.K or old.M!=fine.M or fine.size!=old.size+12:
        raise ValueError('Expected exactly twelve strictly appended physical directions')
    kept=np.arange(old.size);added=np.arange(old.size,fine.size)
    W,checks=nested_tangent(old,fine,Aold,Wold,Anew,kept,added)
    H=fine.reference_stiffness();energies={}
    for deg in np.arange(7.5,180.,15.):
        label='phase_'+format(deg,'g');co=fine.enrichment_coeff[label]
        raw=np.zeros(fine.size)
        raw[fine.basis.size:fine.basis.size+len(co)]=co
        incremental=np.zeros_like(raw)
        incremental[fine.basis.size+len(co)-1]=co[-1]
        e,ei=float(raw@H@raw),float(incremental@H@incremental)
        energies[label]=dict(full_source_natural_Koiter_quadratic=e,independent_part_natural_Koiter_quadratic=ei,
                             ratio=ei/e if e>0 else None)
    checks['native_koiter_source_and_independent_components']=energies
    return kept,added,W,checks


def same_material_contact(old,fine,cp,x,z,d,theta,p):
    from contact_waist_4f20805d import Contact
    from contact_loaded_tangent_4f20805d import visit
    parent=Contact(old,p.contact_radial,p.contact_angular,p.radius)
    if not np.array_equal(cp.rest_centers,parent.rest_centers) or len(cp.bands)!=len(parent.bands):
        raise ValueError('The physical fingertip pose or material bands changed')
    for a,b in zip(parent.bands,cp.bands):
        for k in ('ref','weights','sign','q','u','side','dq','B','H'):
            if not np.array_equal(np.asarray(getattr(a,k)),np.asarray(getattr(b,k))):
                raise ValueError('Different contact band geometry or Cartesian harmonic factor '+k)
        for old_extra,new_extra in zip(a.extra,b.extra):
            if not np.array_equal(old_extra,new_extra[...,:len(old.enrichment)]):
                raise ValueError('Original enriched contact field is not a literal prefix')
    lo,clo=visit(parent,x,theta,d,p.penalty,0.,None)
    hi,chi=visit(cp,z,theta,d,p.penalty,0.,None)
    if lo!=hi:raise ValueError('Material activation changed under zero-phase embedding')
    u,g,gd,m,_=parent.value(x,theta,d,p.penalty)
    v,h,hd,n,_=cp.value(z,theta,d,p.penalty)
    dev=float(np.linalg.norm(g-h[:old.size]))
    if (not np.isclose(v,u,rtol=2.e-8,atol=1.e-9) or not np.isclose(n,m,rtol=2.e-8,atol=2.e-9)
            or not np.allclose(gd,hd,rtol=2.e-8,atol=2.e-9) or dev>2.e-9+1.e-7*np.linalg.norm(g)):
        raise ValueError('Original fingertip energy, load, torque or retained derivative changed')
    return dict(material_faces_and_weights_identical=True,old_basis_is_exact_prefix=True,active_nodes=len(lo),
                old_active=clo['active_set_sha256'],extended_active=chi['active_set_sha256'],
                old_energy_Nmm=u,fine_energy_Nmm=v,old_torque_Nmm=m,fine_torque_Nmm=n,gradient_embedding_l2=dev)
