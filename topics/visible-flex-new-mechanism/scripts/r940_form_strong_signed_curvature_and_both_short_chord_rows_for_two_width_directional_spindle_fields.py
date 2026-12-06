"""Construct actual peak-curvature and ordered-chord corrections from a sign-asymmetric compact Hessian."""
from fractions import Fraction
from unittest.mock import patch
import numpy as np
from scipy.optimize import linprog
import r940_retain_the_exact_normal_ball_endpoint_motion_of_a_compact_directional_curvature_field_with_two_flat_inner_slabs as flat
import r940_transport_the_two_signed_normal_chord_tests_through_arbitrary_overlapping_compact_quadratics_by_integrated_directional_hessians as short
import r940_refit_the_inherited_compact_focal_groups_at_their_true_source_on_two_full_material_neighborhoods_of_the_spindle as fitted
from r939_bound_the_distance_to_an_entire_true_moving_spindle_cap_by_its_material_quadrilaterals_and_normal_curvature import Cover

numbers={k:np.polynomial.legendre.leggauss(k) for k in (16,32)}


def breaks(field,P,D):
    v=field.v.astype(np.longdouble);p=(P-field.C).astype(np.longdouble);dd=D.astype(np.longdouble)
    s0=p@v;ds=dd@v;items=[0.,1.]
    planes=[0,-field.a,field.a,-field.b,field.b]
    if hasattr(field,'lam'):planes.extend(field.lam*np.array(planes[1:]))
    if ds!=0:
        items.extend(float((k-s0)/ds) for k in planes if 0<(k-s0)/ds<1)
    w=p-s0*v;dw=dd-ds*v;A=dw@dw;b=dw@w
    if A>0:
        for r in ([field.radius,field.radius*field.tau] if hasattr(field,'tau') else [field.radius]):
            c=w@w-np.longdouble(r)**2;disc=b*b-A*c
            if disc<=0:continue
            vr=-b-np.copysign(np.sqrt(disc),b)
            if vr!=0:items.extend(float(t) for t in (vr/A,c/vr) if 0<t<1)
    return np.unique(items)


def directional(field,P,D,U):
    J=np.zeros(len(P));fv,g=field.read(P,1);target=field.read(P+D,0)[0]
    at=np.flatnonzero((fv!=0)|(target!=0)|np.any(g!=0,axis=1));terms={}
    for order in ((16,32) if hasattr(field,'lam') else (16,)):
        nodes,weights=numbers[order];rows=[];factors=[];owner=[]
        for i in at:
            bounds=breaks(field,P[i],D[i])
            for l,r in zip(bounds,bounds[1:]):
                tt=(l+r)/2+nodes*(r-l)/2
                rows.extend(P[i]+tt[:,None]*D[i]);factors.extend(weights*(r-l)/2*(1-tt));owner.extend([i]*order)
        out=np.zeros(len(P))
        if len(rows):
            ids=np.array(owner);H=field.read(np.array(rows))[2]
            np.add.at(out,ids,np.array(factors)*np.einsum('ni,nij,nj->n',U[ids],H,U[ids]))
        terms[order]=out
    if 32 in terms and np.max(abs(terms[32]-terms[16]),initial=0)>2e-8:
        raise ArithmeticError("The two transverse radial-core integrals do not agree")
    return g,terms[max(terms)]


def principal(W,N):
    K,N=fitted.geometry(W,N);T=W[1:3].transpose(1,0,2)
    G=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(G))
    b=-np.einsum('ani,ni->an',W[3:],N)
    II=np.stack((b[0],b[1],b[1],b[2]),axis=-1).reshape(-1,2,2)
    k,v=np.linalg.eigh(L@II@L.transpose(0,2,1));ray=(T.transpose(0,2,1)@L.transpose(0,2,1)@v).transpose(0,2,1)
    return K,N,ray


def fields(patch,cloud,contact,r,target):
    W,oldn=patch;K,N,V=principal(W,oldn);P=W[0]
    cover=Cover(cloud);fs=[];description=[];selected=[]
    def safe(C,e,v,a,b,R,plateau):
        f=flat.CoreStrip(C,e,v,a,b,R) if plateau else flat.strip.Strip(C,e,v,a,b,R)
        if f.C[2]-f.height_extent<=.052:return None
        if cover.lower(f.C,f.r+.004)<=f.r+.001:return None
        return f
    for i in np.argsort(-abs(K).max(axis=1)):
        k=np.argmax(abs(K[i]));v=V[i,k];v/=np.linalg.norm(v)
        if abs(K[i,k])<max(1/r-.01,abs(K).max()-.65):break
        if any(np.linalg.norm(P[i]-x)<.008 for x in selected):continue
        local=np.linalg.norm(P-P[i],axis=1)<.065
        localscore=np.maximum(0,abs(K[local,k])-1/r)
        width=[.004,.011,.021]
        for a in width:
            b=max(.054,3.6*a);R=max(.046,3.2*a)
            f=safe(P[i],N[i],v,a,b,R,False)
            if f is None:continue
            fs.append(f);description.append(('curvature',int(i),int(k),float(K[i,k]),float(localscore.max(initial=0))))
        selected.append(P[i])
        if len(selected)>=target:break
    pp,qq,nn,sg,labels=short.witness_arrays(contact)
    Kch=2*sg*np.einsum('ni,ni->n',nn,qq-pp)/np.sum((qq-pp)**2,axis=1)
    chords=[]
    for i in np.argsort(-Kch):
        if Kch[i]<1/r-.015 or len(chords)>=5:break
        P0=pp[i].copy();Q0=qq[i].copy();N0=nn[i].copy()
        if P0[2]<0:P0*=short.FLIP;Q0*=short.FLIP;N0*=short.FLIP
        N0/=np.linalg.norm(N0);D=Q0-P0;w=D-(N0@D)*N0;h=np.linalg.norm(w)
        if h<1e-4 or h>.047 or any(np.linalg.norm(P0-y)<.006 for y in chords):continue
        v=w/h;a=1.02*h/.6
        f=safe(P0,N0,v,a,max(2.7*a,.055),max(.045,1.1*abs(D@N0)/.35),True)
        if f is None or not f.chord_in_core(P0,Q0):continue
        fs.append(f);description.append(('exact_chord',int(i),int(sg[i]),float(Kch[i]),float(h)));chords.append(P0)
    return fs,description


def direction(layouts,patch,cloud,contact,r,target=12):
    fs,record=fields(patch,cloud,contact,r,target)
    if not fs:return fs,record,None,{}
    blocks=[];current=[];base_peaks=[]
    for w,n in [*layouts,patch]:
        k,normal,v=principal(w,n);rows,signs=np.where(abs(k)>max(1/r-.24,abs(k).max()-.50))
        if len(rows)>950:
            ranks=np.argsort(-abs(k[rows,signs]))[:550];spread=np.linspace(0,len(rows)-1,400,dtype=int)
            keep=np.unique(np.r_[ranks,spread]);rows=rows[keep];signs=signs[keep]
        if not len(rows):continue
        X=w[0,rows];V=v[rows,signs];N=normal[rows];K=k[rows,signs]
        cols=[]
        for f in fs:
            _,g,H=f.read(X,2)
            ne=N@f.e;ve=V@f.e
            ng=np.einsum('ni,ni->n',N,g);vg=np.einsum('ni,ni->n',V,g)
            b=np.einsum('ni,nij,nj->n',V,H,V)
            cols.append(ne*(ng*K-b)-2*K*ve*vg)
        J=np.stack(cols,axis=1)*np.sign(K)[:,None]
        blocks.append(J);current.append(abs(K));base_peaks.append(float(abs(k).max()))
    p,q,n,sg,ids=short.witness_arrays(contact)
    with patch_scope():stable=short.columns(p,q,n,sg,fs)
    active=stable['k']>1/r-.20
    if np.any(active):
        blocks.append(stable['derivative'][active]);current.append(stable['k'][active])
    A=np.concatenate(blocks);k=np.concatenate(current)
    # The absolute full-gradient bound over all supports certifies a global ambient diffeomorphism.
    lips=np.array([np.sqrt(float(f.bounds()['gradient_squared']))*np.linalg.norm(f.e) for f in fs])
    nc=len(fs);nrow=len(k);linear=np.block([[A,-A,-np.ones((nrow,1))],
           [lips[None,:],lips[None,:],np.zeros((1,1))]])
    cost=np.r_[np.full(2*nc,2e-5),1.]
    ans=linprog(cost,A_ub=linear,b_ub=np.r_[-k,.31],bounds=[(0.,1.7)]*(2*nc)+[(0.,None)],method='highs')
    if not ans.success:return fs,record,None,dict(status=ans.message)
    co=ans.x[:nc]-ans.x[nc:2*nc]
    return fs,record,co,dict(base_peaks=base_peaks,predicted=float(ans.x[-1]),derivative_rows=len(k),
            global_gradient_float_bound=float(abs(co)@lips),maximum_planned_signed_chord=float(short.finite(stable,co).max()))


def patch_scope():
    return patch.object(short,'directional_integrals',directional)
