"""Physical R763/R765 row instruments on top of the original R760 native tensors."""
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack

import r765_paired_material as pair

twist=pair.twist
model=pair.model


def split(q,degree):
    old=3*len(model.shoulders.tags(degree));aux=len(twist.basis_tags(degree));new=len(pair.tags(degree))
    if len(q)!=old+aux+new:raise ValueError('R765 coefficient vector has a different physical basis')
    return q[:old],q[old:old+aux],q[old+aux:]


def padded(q,low,high):
    old,z,y=split(np.asarray(q),low)
    def lift(values,before,after):
        lookup=dict(zip(before,values,strict=True))
        return np.asarray([lookup.get(t,0.) for t in after])
    return np.r_[model.shoulders.padded(old,low,high),
                 lift(z,twist.basis_tags(low),twist.basis_tags(high)),
                 lift(y,pair.tags(low),pair.tags(high))]


def subset(f,ix):
    return SimpleNamespace(shape=(len(ix),),degree=f.degree,r=f.r[ix],s=f.s[ix],det=f.det[ix],
        base=f.base[ix],br=f.br[ix],bs=f.bs[ix],B=f.B[ix],Br=f.Br[ix],Bs=f.Bs[ix],
        j0=tuple(a[ix] for a in f.j0))


def cut(rows,ix):
    return tuple(a[ix] for a in rows)


def geometry(build,phase,frame):
    ell=model.space.ell_data(frame.r)[0]
    d,kind,_=build.ring.label(frame.s)
    uv=(d-np.where(kind==1,2.,4.+build.ring.LU))/build.ring.LU
    ids=np.flatnonzero(((kind==1)|(kind==3))&(uv>.01)&(uv<.99)&
                    (ell>model.old.early.FORCED_END)&(ell<model.old.FLAT_START))
    a=subset(frame,ids)
    auxiliary=twist.radial_and_angular(build,frame.degree,a.r,a.s)
    partner=pair.source_companion(build,phase,a)
    return dict(rows=ids,auxiliary=auxiliary,paired=partner,degree=frame.degree)


def contexts(frame,extras,how_many=72):
    ids=extras['rows'];aux=extras['auxiliary'];p=extras['paired']
    loc=np.array([],dtype=int) if p is None else p['ids']
    left=np.setdiff1d(np.arange(len(ids)),loc,assume_unique=True)
    for start in range(0,len(left),how_many):
        pos=left[start:start+how_many];gids=ids[pos]
        yield gids,subset(frame,gids),None,cut(aux,pos),None,None
    for start in range(0,len(loc),how_many):
        ii=np.arange(start,min(start+how_many,len(loc)));pos=loc[ii];gids=ids[pos]
        yield gids,subset(frame,gids),subset(p['companion'],ii),cut(aux,pos),cut(p['pair_basis'],ii),p['first'][ii]


def residual(frame,extras,controls,base):
    old,z,y=split(np.asarray(controls),frame.degree)
    before=np.asarray(base).reshape(-1,3)
    if len(before)!=len(frame.r):raise ValueError('incomplete original R760 native field')
    if not np.any(z) and not np.any(y):return before
    new=before.astype(np.result_type(before.dtype,np.asarray(controls).dtype),copy=True)
    for ids,f,g,aux,paired,first in contexts(frame,extras):
        parts=[v@z for v in aux]
        p=[v@y for v in paired] if paired is not None else []
        if not any(np.any(a) for a in (*parts[:2],*p)):continue
        if paired is None:
            jets=twist.native_rows(f,old,z,aux)
        else:
            jets,_=pair.physical(f,g,old,z,y,aux,paired,first)
        new[ids]=jets[0]/f.det[:,None]
    return new


def tail_only(f,g,q,z,y,aux,paired,first):
    arrays=pair.physical_parts(f,q)
    original=twist.original_from_local(f,*arrays);source=twist.source_direction(f.j0)
    if paired is not None:
        other=twist.original_from_local(g,*pair.physical_parts(g,q))
        e0,e1=model.space.ell_data(f.r),model.space.ell_data(g.r)
    a=[v@z for v in aux];b=[v@y for v in paired] if paired is not None else []
    def run(az,by):
        base=twist.turn_jets(original,source,*az)
        if paired is not None:base,_=pair.paired_jet(base,other,e0,e1,first,by)
        return base[0]/f.det[:,None]
    n=len(f.r);mat=[]
    for group,grids,width in ((0,aux[:2],len(z)),(1,paired if paired is not None else (),len(y))):
        jac=np.zeros((n,3,width))
        for j,v in enumerate(grids):
            az=list(a);by=list(b);vals=by if group else az
            vals[j]=vals[j].astype(complex)+1.e-24j
            jac+=run(az,by).imag[:,:,None]*(1.e24*v[:,None,:])
        mat.append(csr_matrix(jac.reshape(3*n,width)))
    return hstack(mat,format='csr')


def complete_block(primary,other,old,z,y,aux,paired,first):
    if paired is None:
        data,_=twist.local_jacobian(primary,old,z,aux)
        return hstack((data,csr_matrix((data.shape[0],len(y)))),format='csr')
    data,_=pair.local_operator(primary,other,old,z,y,aux,paired,first)
    return data


def vector_rows(ii):
    return (3*np.asarray(ii)[:,None]+np.arange(3)).ravel()


def jacobian_block(f,g,old,z,y,aux,paired,first,original_prefix):
    """At unchanged material rows inherit the old prefix and compute only genuinely new columns."""
    fields=[v@z for v in aux[:2]]
    if paired is not None:fields.extend(v@y for v in paired)
    changed=np.flatnonzero(np.any(np.stack(fields)!=0.,axis=0))
    unchanged=np.setdiff1d(np.arange(len(f.r)),changed,assume_unique=True)
    parts=[]
    if len(unchanged):
        ii=unchanged;uu=cut(aux,ii)
        gg=None if g is None else subset(g,ii)
        pp=None if paired is None else cut(paired,ii)
        ff=None if first is None else first[ii]
        extra=tail_only(subset(f,ii),gg,old,z,y,uu,pp,ff)
        parts.append(hstack((original_prefix[vector_rows(ii)],extra),format='csr'))
    if len(changed):
        ii=changed;gg=None if g is None else subset(g,ii)
        pp=None if paired is None else cut(paired,ii)
        ff=None if first is None else first[ii]
        parts.append(complete_block(subset(f,ii),gg,old,z,y,cut(aux,ii),pp,ff))
    return vstack(parts,format='csr')[vector_rows(np.argsort(np.r_[unchanged,changed]))]


def residual_rows(frame,extras,q,old_rows,angles):
    base=residual(frame,extras,q,old_rows[:len(frame.r)])
    moments=old_rows[len(frame.r):]
    if len(moments)!=angles:raise ValueError('different inherited physical endpoint labels')
    return np.concatenate((base,moments))


def checks(frame,extras,q,original_field,jac,columns):
    errors=[]
    for j in columns:
        z=q.astype(complex);z[j]+=1.e-24j
        prior,_,_=split(z,frame.degree)
        # The caller supplies the exact original native response, including its
        # imaginary part for old physical axes; new endpoint columns vanish analytically.
        old=original_field(prior)
        actual=residual_rows(frame,extras,z,old,frame.shape[-1]).imag.ravel()*1.e24
        err=np.max(np.abs(actual-jac.getcol(j).toarray().ravel()))/max(1.,np.max(abs(actual)))
        errors.append(float(err))
    if not np.isfinite(errors).all() or max(errors)>2.e-10:
        raise ArithmeticError('R765 augmented physical native/relative column failed complex step')
    return np.asarray(errors)


def probe_labels(build,purpose):
    q={'train':.5,'validation':.371,'qualification':.297}[purpose]
    knots=np.array([0.,.125,.25,.50,.75,.875,1.])
    t=np.unique(np.r_[knots,knots[:-1]+q*np.diff(knots)])
    profile=np.unique(np.concatenate([a+(b-a)*t for _,a,b in twist.PANELS]+
                [pair.ACTIVE[0]+(pair.ACTIVE[1]-pair.ACTIVE[0])*t,.40+np.zeros(1)]))
    ell=np.unique(np.r_[profile,pair.SUM-(pair.ACTIVE[0]+(pair.ACTIVE[1]-pair.ACTIVE[0])*t)])
    u=np.unique(np.r_[.01,.10+.8*t,.99,.01+.98*t])
    per,lu=build.ring.length,build.ring.LU
    return build.radius_at(ell),np.r_[(2.+lu*u)/per,(4.+lu+lu*u)/per]


def probes(build,phase,degree,purpose,parent):
    r,s=probe_labels(build,purpose)
    rr,ss=np.broadcast_arrays(r[:,None],s[None,:])
    prior_rows=np.isin(rr,np.unique(parent.r)) & np.isin(ss,np.unique(parent.s))
    rr,ss=rr[~prior_rows],ss[~prior_rows]
    if not len(rr):raise ValueError('missing supplemental U differential labels')
    return model.R760Frame(build,phase,rr,ss,degree)


def embed(old_full,blocks,parent_samples,new_cols):
    """Replace only the supplied physical vector rows and append exact zero columns to all endpoint rows."""
    old=old_full.tocsr();n0=old.shape[1];total=old.shape[0]//3
    covered=np.concatenate([v for v,_ in blocks]) if blocks else np.array([],dtype=int)
    if len(np.unique(covered))!=len(covered) or np.any(covered>=parent_samples):
        raise ValueError('ambiguous modified U rows or attempted modification of original endpoint data')
    untouched=np.setdiff1d(np.arange(total),covered,assume_unique=True)
    rows=vector_rows(untouched)
    rem=hstack((old[rows],csr_matrix((len(rows),new_cols))),format='csr')
    filled=vstack([a for _,a in blocks]+[rem],format='csr')
    if filled.shape!=(old.shape[0],n0+new_cols):raise ValueError('R765 complete operator lost rows or columns')
    return filled[vector_rows(np.argsort(np.r_[covered,untouched]))]
