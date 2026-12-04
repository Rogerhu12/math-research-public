"""Extend a registered H040 free-lower-end parent on its own K24 Cartesian shell chart in its direct material-phase chart."""
from types import MethodType
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_F15_append_direct_midphases_4f20805d import native_delta,physical_delta


def build(old,fine,geom,progress=None):
    if (old.K!=24 or fine.K!=24 or old.M not in (12,16) or fine.M!=old.M or old.h!=.4 or fine.h!=.4 or old.size!=72*(2*old.M+1)+15 or old.size!=fine.size or len(old.enrichment)!=15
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



def extended_frame(old,fine,H0,A0,W0,folder,owner,guard):
    from q151_ritz import D
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_append_direct_midphases_4f20805d import normalized_source_probes,representation
    from scipy.linalg import eigh,lstsq,cho_factor,cho_solve
    n=old.size
    w0=n-6
    check(n==72*(2*old.M+1)+15 and old.M in (12,16) and fine.size==n+12 and A0.shape==(6,n) and W0.shape==(n,w0)
          and H0.shape==(n,n),'Different signed H040 K24 free-lower-end frame')
    measured=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
    scale=np.linalg.norm(A0,axis=1)
    rowerr=float(max(np.linalg.norm(measured[:,:n]-A0,axis=1)/scale))
    check(rowerr<2e-10,'Different upper polar mean position and rotation')
    A=np.column_stack((A0,measured[:,n:]));w=np.vstack((W0,np.zeros((12,w0))))
    fp=folder/'phase_frame.json'
    if fp.exists():
        q=json.loads(fp.read_bytes())
        check(q['owner']==owner and q['A']==raw(A),'Different registered direct material frame')
        def read(key,shape):
            v=q['arrays'][key];f=folder/v['path']
            check(digest(f)==v['npz_sha256'],'Different phase matrix archive '+key)
            with np.load(f,allow_pickle=False) as z:M=z['values'].copy()
            check(M.shape==shape and raw(M)==v['raw_sha256'],'Different phase matrix '+key)
            return M
        border=read('phase_reference_border',(n+12,12))
        modes=read('phase_allowed_columns',(n+12,12))
    else:
        guard()
        local=representation(old,fine,fine._geom)
        check(local['all_normalized_native_columns_pass'],'Different six-jet phase representation on native rings')
        probes=normalized_source_probes(old,fine,fine._geom)
        check(probes['passed'],'Normalized phase columns differ from independent source sampling')
        action=fine.hessian_action(np.zeros(n+12));border=np.empty((n+12,12))
        for j in range(12):
            guard();unit=np.zeros(n+12);unit[n+j]=1.;border[:,j]=action(unit)
        border[n:]=(border[n:]+border[n:].T)/2
    H=np.empty((n+12,n+12));H[:n,:n]=H0;H[:,n:]=border;H[n:,:n]=border[:n].T
    if not fp.exists():
        probe=[]
        for frequency in (.619,1.117):
            v=np.cos((np.arange(n+12)+1)*frequency);v/=np.linalg.norm(v);t=action(v)
            err=np.linalg.norm(H@v-t)/np.linalg.norm(t);probe.append(float(err))
            check(err<2e-8,'Physical natural tangent differs from its independent action')
        lift,_,rank,_=lstsq(A0/scale[:,None],A[:,n:]/scale[:,None],lapack_driver='gelsy')
        check(rank==6,'Lost an upper polar mean-pose constraint')
        cols=np.vstack((-lift,np.eye(12)))
        Hcols=H@cols;corr=w.T@Hcols;G=W0.T@(H0@W0);G=(G+G.T)/2
        # The original allowed columns remain identical. Only twelve border columns are preconditioned.
        try:
            c=cho_solve(cho_factor(G,lower=True,check_finite=False),corr,check_finite=False);method='Cholesky'
        except np.linalg.LinAlgError:
            vals,V=eigh(G);floor=max(1.e-10,float(vals[-1])*1.e-13)
            check(vals[0]>=-1.e-9*max(1.,vals[-1]),'Indefinite original natural metric')
            c=V@((V.T@corr)/np.maximum(vals,floor)[:,None]);method='symmetric eigenvalue floors'
        cols-=w@c
        S=cols.T@(H@cols);e,V=eigh((S+S.T)/2)
        floor=max(1.e-10,float(e[-1])*1.e-13)
        check(np.all(np.isfinite(e)) and e[0]>=-1e-9*max(1.,e[-1]),'Indefinite twelve-column natural metric')
        modes=(cols@V)/np.sqrt(np.maximum(e,floor))
        audit=dict(reference_action_relative=probe,old_metric_solver=method,border_eigenvalues=e.tolist(),
                   denominator_floor=floor,original_control_row_relative=rowerr,normalized_native_relative=local['normalized_native_column_relative'],normalized_column_checks=probes['columns'],
                   raw_natural_cross_max=float(np.max(abs(w.T@(H@modes)))))
    W=np.column_stack((w,modes));control_err=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(np.array_equal(W[:n,:w0],W0) and not W[n:,:w0].any() and
          np.linalg.matrix_rank(W[n:,w0:])==12 and control_err<1e-7,'Incomplete augmented tangent')
    if fp.exists():
        check((q['W'],q['H0'])==(raw(W),raw(H)),'Reconstructed numerical chart differs')
    else:
        q=dict(owner=owner,A=raw(A),W=raw(W),H0=raw(H),allowed_rows_residual=control_err,checks=audit,
               arrays=preserve_arrays(folder,dict(phase_reference_border=border,phase_allowed_columns=modes)))
        save(fp,q)
    old._reference=H0;fine._reference=H
    return A,W,digest(fp)
