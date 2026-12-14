"""Analytic fixed-target Gram, immersion and genuine normal-curvature linearizations for R770."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,cg
from scipy.interpolate import CubicSpline

def clock(nodes,times):
    if len(nodes)==1:return np.zeros((len(times),0))
    return CubicSpline(nodes,np.eye(len(nodes)),axis=0,bc_type=("natural",(1,np.zeros(len(nodes)))))(times)[:,1:]

def geometry(f):
    a,b=f[:,1],f[:,2];A=np.linalg.norm(a,axis=1)
    t=a/A[:,None];v=np.einsum("ij,ij->i",t,b);per=b-t*v[:,None]
    B=np.linalg.norm(per,axis=1);n=np.cross(t,per/B[:,None])
    # coordinate columns giving an orthonormal material basis
    C=np.zeros((len(f),2,2));C[:,0,0]=1/A;C[:,1,1]=1/B;C[:,0,1]=-v/(A*B)
    return C,n

def transformed(f,C):
    a=C[:,0,0,None];b=C[:,0,1,None];c=C[:,1,1,None]
    return np.stack((f[:,0],a*f[:,1],b*f[:,1]+c*f[:,2],a*a*f[:,3],
                     a*b*f[:,3]+a*c*f[:,4],b*b*f[:,3]+2*b*c*f[:,4]+c*c*f[:,5]),axis=1)

def fixed(f,B):
    C,n=geometry(f);return transformed(f,C),transformed(B,C),C

def dot(a,b):return np.einsum("ij,ij->i",a,b)

def residual(F,B,w,par,linear=True):
    npts,_,k=B.shape;one=np.ones(npts);a,b=F[:,1],F[:,2];P,Q=B[:,1],B[:,2]
    ncr=np.cross(a,b);area=np.linalg.norm(ncr,axis=1)
    nn=ncr/np.maximum(area,1.e-14)[:,None];ab=dot(a,b)
    aa=dot(a,a);bb=dot(b,b);r=[];jac=[]
    def add(value,j,wgt):
        weight=w*wgt;r.append(value*weight)
        if linear:jac.append(j*weight[:,None,None])
    if linear:
        ja=2*P[:,:,None]*a[:,None,:];jb=2*Q[:,:,None]*b[:,None,:]
        jab=P[:,:,None]*b[:,None,:]+Q[:,:,None]*a[:,None,:]
    else:ja=jb=jab=None
    add(aa-1,ja,1.);add(ab,jab,2**.5);add(bb-1,jb,1.)
    # Relative area barrier. delta |a cross b|=delta a.(b cross n)+delta b.(n cross a).
    dm=np.maximum(par["area_floor"]-area,0)
    jj=None
    if linear:
        jj=-(P[:,:,None]*np.cross(b,nn)[:,None,:]+Q[:,:,None]*np.cross(nn,a)[:,None,:])*(dm>0)[:,None,None]
    add(dm,jj,par["area_weight"])
    worst=np.zeros(npts)
    for co,si in ((1.,0.),(0.,1.),(2**-.5,2**-.5),(2**-.5,-2**-.5)):
        v=co*a+si*b;vv=dot(v,v)
        H=co*co*F[:,3]+2*co*si*F[:,4]+si*si*F[:,5]
        h=dot(nn,H);active=np.maximum(abs(h)-par["curvature_bound"]*vv,0.)
        worst=np.maximum(worst,abs(h)/np.maximum(vv,1.e-15))
        j=None
        if linear:
            hp=(H-h[:,None]*nn)/np.maximum(area[:,None],1.e-14)
            # delta n.H = delta a.(b cross Hperp)/area + delta b.(Hperp cross a)/area.
            ah=np.cross(b,hp);bh=np.cross(hp,a)
            BH=co*co*B[:,3]+2*co*si*B[:,4]+si*si*B[:,5]
            hj=P[:,:,None]*ah[:,None,:]+Q[:,:,None]*bh[:,None,:]+BH[:,:,None]*nn[:,None,:]
            j=np.sign(h)[:,None,None]*hj-2*par["curvature_bound"]*(co*P+si*Q)[:,:,None]*v[:,None,:]
            j*=(active>0)[:,None,None]
        add(active,j,par["curvature_weight"])
    e=.5*(aa+bb)-1;d=np.hypot(.5*(aa-bb),ab);op=np.maximum(abs(e+d),abs(e-d))
    return np.concatenate(r),(np.concatenate(jac,axis=0).reshape(-1,3*k) if linear else None),op,area,worst

def stats(F):
    a,b=F[:,1],F[:,2];normal=np.cross(a,b);ar=np.linalg.norm(normal,axis=1)
    n=normal/np.maximum(ar[:,None],1.e-15)
    aa,bb,ab=dot(a,a),dot(b,b),dot(a,b);E=.5*(aa+bb)-1;D=np.hypot(.5*(aa-bb),ab)
    op=np.maximum(abs(E+D),abs(E-D));coef=ar**2
    h,j,k=dot(n,F[:,3]),dot(n,F[:,4]),dot(n,F[:,5])
    mean=(bb*h+aa*k-2*ab*j)/(2*np.maximum(coef,1.e-30));gauss=(h*k-j*j)/np.maximum(coef,1.e-30)
    rr=np.sqrt(np.maximum(0.,mean*mean-gauss))
    pk=np.maximum(abs(mean-rr),abs(mean+rr))
    return op,pk,ar

def shape_step(tables,base,W,Z,par):
    # One frozen side per call. All positive time knots enter the common Gauss-Newton system.
    K=len(Z[0].ravel());nt=len(Z);H=[];g=[];value=0.;ill=0.
    for ib,(phase,rows) in enumerate(base):
        c=np.tensordot(W[ib],Z,axes=1);HH=np.zeros((K,K));gg=np.zeros(K)
        for (B,w),F0 in zip(tables,rows):
            F=F0+B@c
            for start in range(0,len(F),par["jac_chunk"]):
                sl=slice(start,start+par["jac_chunk"])
                r,J,op,ar,pk=residual(F[sl],B[sl],w[sl],par)
                HH+=J.T@J;gg+=J.T@r
                value+=r@r;ill=max(ill,float(op.max()))
        H.append(HH);g.append(gg)
    H=np.array(H);g=np.array(g);G=W.T@g
    diag=np.einsum("tp,ti->pi",W*W,np.diagonal(H,axis1=1,axis2=2))
    reg=par["damping"]*np.maximum(np.mean(diag),1.e-7)
    def mul(x):
        z=W@x.reshape(nt,K)
        return (W.T@np.einsum("tij,tj->ti",H,z)+reg*x.reshape(nt,K)).ravel()
    A=LinearOperator((nt*K,nt*K),matvec=mul)
    M=LinearOperator(A.shape,matvec=lambda x:x/(diag.ravel()+reg))
    its=[0]
    def count(_):its[0]+=1
    step,info=cg(A,-G.ravel(),M=M,rtol=par["cg_tol"],atol=0.,maxiter=par["cg_max"],callback=count)
    out=step.reshape(Z.shape)
    # Bound actual Euclidean displacement of every training point at every phase.
    move=0.;slope=0.
    for i,(_,rows) in enumerate(base):
        dx=np.tensordot(W[i],out,axes=1)
        for B,w in tables:
            d=B@dx
            move=max(move,float(np.linalg.norm(d[:,0],axis=-1).max()))
            slope=max(slope,float(np.linalg.norm(d[:,1:3],axis=-1).max()))
    fac=min(1.,par["step_displacement"]/max(move,1.e-15),par["step_tangent"]/max(slope,1.e-15))
    return fac*out,dict(current_objective=float(value),raw_max_gram=ill,cg_status=int(info),
           cg_iterations=its[0],raw_update_norm=float(np.linalg.norm(out)),raw_physical_move=move,
           raw_orthonormal_tangent_move=slope,trust_factor=fac)

def objective(tables,base,W,Z,par):
    val=0.;peak=0.
    for i,(_,rows) in enumerate(base):
        c=np.tensordot(W[i],Z,axes=1)
        for (B,w),f0 in zip(tables,rows):
            r,_,op,_,_=residual(f0+B@c,B,w,par,False)
            val+=r@r;peak=max(peak,float(op.max()))
    return float(val),peak


# The four systems use the same intrinsic residuals and ordered pairs.
# The two waist solves pass their own field and harmonic stress law.
def gram_and_curvature_residual(dot, F,B,w,par,linear=True):
    npts=len(F);k=B.shape[2] if linear else 0;a,b=F[:,1],F[:,2];P,Q=B[:,1:3].transpose(1,0,2,3) if linear else (None,None)
    ncr=np.cross(a,b);area=np.linalg.norm(ncr,axis=1)
    nn=ncr/np.maximum(area,1.e-14)[:,None];ab=dot(a,b)
    aa=dot(a,a);bb=dot(b,b);r=[];jac=[]
    def add(value,j,wgt):
        weight=w*wgt;r.append(value*weight)
        if linear:jac.append(j*weight[:,None,None])
    if linear:
        ja=2*P*a[:,None,:];jb=2*Q*b[:,None,:]
        jab=P*b[:,None,:]+Q*a[:,None,:]
    else:ja=jb=jab=None
    add(aa-1,ja,1.);add(ab,jab,2**.5);add(bb-1,jb,1.)
    # Relative area barrier. delta |a cross b|=delta a.(b cross n)+delta b.(n cross a).
    dm=np.maximum(np.log(par["area_floor"]/np.maximum(area,1.e-12)),0)
    jj=None
    if linear:
        jj=-(P*np.cross(b,nn)[:,None,:]+Q*np.cross(nn,a)[:,None,:])*((dm>0)/np.maximum(area,1.e-12))[:,None,None]
    add(dm,jj,par["area_weight"])
    worst=np.zeros(npts)
    for co,si in ((1.,0.),(0.,1.),(2**-.5,2**-.5),(2**-.5,-2**-.5)):
        v=co*a+si*b;vv=dot(v,v)
        H=co*co*F[:,3]+2*co*si*F[:,4]+si*si*F[:,5]
        h=dot(nn,H);active=np.maximum(abs(h)-par["curvature_bound"]*vv,0.)
        worst=np.maximum(worst,abs(h)/np.maximum(vv,1.e-15))
        j=None
        if linear:
            hp=(H-h[:,None]*nn)/np.maximum(area[:,None],1.e-14)
            # delta n.H = delta a.(b cross Hperp)/area + delta b.(Hperp cross a)/area.
            ah=np.cross(b,hp);bh=np.cross(hp,a)
            BH=co*co*B[:,3]+2*co*si*B[:,4]+si*si*B[:,5]
            hj=P*ah[:,None,:]+Q*bh[:,None,:]+BH*nn[:,None,:]
            j=np.sign(h)[:,None,None]*hj-2*par["curvature_bound"]*(co*P+si*Q)*v[:,None,:]
            j*=(active>0)[:,None,None]
        add(active,j,par["curvature_weight"])
    # Both symmetric matrix inequalities +-II <= K*g, evaluated in the actual current metric.
    h11,h12,h22=(dot(nn,F[:,j]) for j in (3,4,5))
    bound=par["curvature_bound"]
    for sign in (1.,-1.):
        u,v,z=sign*h11-bound*aa,sign*h12-bound*ab,sign*h22-bound*bb
        ang=.5*np.arctan2(2*v,u-z);co,si=np.cos(ang),np.sin(ang)
        active=np.maximum(.5*(u+z)+np.hypot(.5*(u-z),v),0.);Jtop=None
        if linear:
            tdir=co[:,None]*a+si[:,None]*b
            HH=co[:,None]**2*F[:,3]+(2*co*si)[:,None]*F[:,4]+si[:,None]**2*F[:,5]
            hp=(HH-dot(nn,HH)[:,None]*nn)/np.maximum(area[:,None],1.e-14)
            cb,sb=co[:,None,None],si[:,None,None]
            dh=(P*np.cross(b,hp)[:,None,:]+Q*np.cross(hp,a)[:,None,:]+
                   (cb*cb*B[:,3]+2*cb*sb*B[:,4]+sb*sb*B[:,5])*nn[:,None,:])
            Jtop=(sign*dh-2*bound*(cb*P+sb*Q)*tdir[:,None,:])*(active>0)[:,None,None]
        add(active,Jtop,par["principal_weight"])
    e=.5*(aa+bb)-1;d=np.hypot(.5*(aa-bb),ab);op=np.maximum(abs(e+d),abs(e-d))
    return np.concatenate(r),(np.concatenate(jac,axis=0).reshape(-1,3*k) if linear else None),op,area,worst


def ordered_material_pairs(cKDTree, dot, F,material,par):
    a,b=F[:,1],F[:,2];cr=np.cross(a,b);ar=np.linalg.norm(cr,axis=1);n=cr/np.maximum(ar[:,None],1.e-14)
    pts=F[:,0];ids=cKDTree(pts).query(pts,k=par["neighbor_ranks"])[1]
    ii=np.broadcast_to(np.arange(len(pts))[:,None],ids.shape).ravel();jj=ids.ravel()
    use=(ii!=jj)&(np.linalg.norm(material[jj]-material[ii],axis=1)>par["distinct_material_distance"])
    ii,jj=ii[use],jj[use];ch=pts[jj]-pts[ii]
    length=np.sqrt(dot(ch,ch)+par["chord_smoothing"]**2);sc=dot(n[ii],ch)
    r=np.maximum(2*abs(sc)/length-length/par["radius"],0.)
    idx=np.flatnonzero(r>0.)
    if len(idx)>par["worst_pairs"]:
        idx=idx[np.argpartition(r[idx],-par["worst_pairs"])[-par["worst_pairs"]:]]
    return ii[idx],jj[idx],r[idx],n,ar


def distant_waist_pairs(cKDTree, dot, pts,material,par):
    # Exact all-current-pairs screen: outside 2r the endpoint inequality is automatic.
    r=.03*par["proved_initial_D_lower"];tree=cKDTree(pts)
    worst=par["metric_reach_pair_count"];best=np.empty(0)
    bi=np.empty(0,int);bj=np.empty(0,int);active=0
    for start in range(0,len(pts),96):
        stop=min(start+96,len(pts))
        neighbors=tree.query_ball_point(pts[start:stop],2*r)
        rows=[];cols=[]
        for p,nb in enumerate(neighbors,start):
            take=np.asarray(nb,int);take=take[take>p]
            if len(take):rows.append(np.full(len(take),p,int));cols.append(take)
        if not rows:continue
        i,j=np.concatenate(rows),np.concatenate(cols)
        target_chord=np.linalg.norm(material[i]-material[j],axis=1)
        angle=np.minimum(np.pi/2,np.sqrt(1-par["metric_allowance"])*target_chord/(2*r))
        dd=pts[i]-pts[j]
        value=np.sin(angle)**2-dot(dd,dd)/(4*r*r)
        keep=value>0;active+=int(keep.sum())
        if not np.any(keep):continue
        best=np.r_[best,value[keep]];bi=np.r_[bi,i[keep]];bj=np.r_[bj,j[keep]]
        if len(best)>worst:
            take=np.argpartition(best,-worst)[-worst:]
            best,bi,bj=best[take],bi[take],bj[take]
    return bi,bj,best,active,r


def harmonic_waist_system(dot, far_constraints, field, pairs, residual, waist_cost, tables,rows,coef,level_floor,par,linear):
    K=coef.size;H=np.zeros((K,K)) if linear else None;G=np.zeros(K) if linear else None
    obj=0.;peak=0.;fs=[];mat=[];chunk=par["jac_chunk"];move_basis=0.
    for (B,w,pos0,groups),f0 in zip(tables,rows):
        arr=[]
        for i in range(0,len(f0),chunk):
            ix=slice(i,i+chunk);F,D=field.apply(f0[ix],B[ix],coef,level_floor,linear)
            r,J,op,ar,pk=residual(F,D,w[ix],par,linear);arr.append(F)
            obj+=float(r@r);peak=max(peak,float(op.max()))
            if linear:H+=J.T@J;G+=J.T@r
        whole=np.concatenate(arr)
        value,HH,gg=waist_cost(whole,B,groups,par,linear)
        obj+=value
        if linear and HH is not None:
            H+=HH;G+=gg
        fs.append(whole);mat.append(pos0)
    F=np.concatenate(fs);coords=np.concatenate(mat)
    # Exact active rows of the sum of the largest pointwise Gram Frobenius deficits.
    vv,ww=F[:,1],F[:,2]
    ra,rb,rc=dot(vv,vv)-1,np.sqrt(2.)*dot(vv,ww),dot(ww,ww)-1
    loss=ra*ra+rb*rb+rc*rc
    npeak=min(len(F),par["gram_peak_count"])
    ids=np.argpartition(loss,len(F)-npeak)[-npeak:]
    wg=par["gram_peak_weight"]/np.sqrt(npeak)
    obj+=float(wg*wg*np.sum(loss[ids]))
    if linear:
        start=0
        for (B,wwt,pos,groups),f0 in zip(tables,rows):
            where=ids[(ids>=start)&(ids<start+len(B))]
            if len(where):
                ind=where-start
                _,der=field.apply(f0[ind],B[ind],coef,level_floor,True)
                X,Y=der[:,1],der[:,2]
                vr,wr=vv[where,None,:],ww[where,None,:]
                JJ=wg*np.concatenate(((2*X*vr).reshape(len(where),K),
                       (np.sqrt(2.)*(X*wr+Y*vr)).reshape(len(where),K),(2*Y*wr).reshape(len(where),K)),axis=0)
                rr=wg*np.r_[ra[where],rb[where],rc[where]]
                H+=JJ.T@JJ;G+=JJ.T@rr
            start+=len(B)
    ii,jj,r,n,ar=pairs(F,coords,par);w=par["pair_weight"]/np.sqrt(par["worst_pairs"])
    obj+=float(w*w*(r@r))
    if len(ii) and linear:
        chosen,inv=np.unique(np.r_[ii,jj],return_inverse=True);i0,j0=np.split(inv,2)
        D=np.empty((len(chosen),6,K//3,3));start=0
        for (B,ww,pos,groups),f0 in zip(tables,rows):
            loc=np.flatnonzero((chosen>=start)&(chosen<start+len(B)))
            if len(loc):
                idx=chosen[loc]-start
                D[loc]=field.apply(f0[idx],B[idx],coef,level_floor,True)[1]
            start+=len(B)
        delta=F[jj,0]-F[ii,0];length=np.sqrt(dot(delta,delta)+par["chord_smoothing"]**2)
        sc=dot(n[ii],delta);sg=np.sign(sc)
        v=2*sg[:,None]*n[ii]/length[:,None]-(2*abs(sc)/length**3+1/(par["radius"]*length))[:,None]*delta
        hp=(delta-sc[:,None]*n[ii])*(2*sg/(length*np.maximum(ar[ii],1.e-14)))[:,None]
        j=(D[j0,0]-D[i0,0])*v[:,None,:]+D[i0,1]*np.cross(F[ii,2],hp)[:,None,:]+D[i0,2]*np.cross(hp,F[ii,1])[:,None,:]
        j=j.reshape(len(r),K)*w;H+=j.T@j;G+=j.T@(r*w)
    fi,fj,vr,total,rr=far_constraints(F[:,0],coords,par)
    fw=par["metric_reach_pair_weight"]/np.sqrt(par["metric_reach_pair_count"])
    obj+=float(fw*fw*(vr@vr))
    if len(vr) and linear:
        take,inv=np.unique(np.r_[fi,fj],return_inverse=True);i0,j0=np.split(inv,2)
        Dv=np.empty((len(take),K//3,3));start=0
        for (B,ww,pos,groups),f0 in zip(tables,rows):
            at=np.flatnonzero((take>=start)&(take<start+len(B)))
            if len(at):
                ix=take[at]-start
                Dv[at]=field.apply(f0[ix],B[ix],coef,level_floor,True)[1][:,0]
            start+=len(B)
        chord=F[fi,0]-F[fj,0]
        JJ=-fw*((Dv[i0]-Dv[j0])*chord[:,None,:]/(2*rr*rr)).reshape(len(vr),K)
        H+=JJ.T@JJ;G+=JJ.T@(fw*vr)
    return obj,peak,H,G,len(r),float(r.max(initial=0.)),total,float(vr.max(initial=0.))


def stress_ritz_model(total,stress,dimension,budget):
    # Deterministic bounded Krylov spaces for both the full Gram-curvature model and
    # the stress alone. All Rayleigh values are recomputed on the actual final vectors.
    x=np.arange(1,dimension+1,dtype=float);space=[]
    for j,mul in enumerate((stress,total)):
        q=np.sin((.119+.072*j)*x)+np.cos((.617-.21*j)*x)
        for _ in range(budget):
            for __ in range(2):
                for p in space:q-=np.dot(p,q)*p
            size=np.linalg.norm(q)
            if not np.isfinite(size) or size<1.e-12:break
            q=q/size;space.append(q.copy());q=mul(q)
    if not space:return []
    Q=np.column_stack(space);out=[]
    for name,mul in (("total",total),("compressive",stress)):
        M=np.column_stack([mul(q) for q in space]);A=Q.T@M
        vals,vec=np.linalg.eigh(.5*(A+A.T));direction=Q@vec[:,0]
        out.append((name,direction,float(np.dot(direction,total(direction))),
                    float(np.dot(direction,stress(direction))),len(space)))
    return out


def compressed_shape_step(LinearOperator, cg, field, old, ritz_model, stress_at, tables,values,W,Z,par):
    nt,k,_=Z.shape;K=3*k;H=[];g=[];C=[];loss=peak=0.;nnormal=nfar=0
    chord=maxfar=0.
    for i,(t,rows,floor) in enumerate(values):
        x=np.tensordot(W[i],Z,axes=1)
        score,pk,HH,gg,nn,rd,nf,rf=old.system_at(tables,rows,x,floor,par,True)
        H.append(HH);g.append(gg);C.append(stress_at(tables,rows,x,floor,par))
        loss+=score;peak=max(peak,pk);nnormal+=nn;nfar+=nf;chord=max(chord,rd);maxfar=max(maxfar,rf)
    H=np.asarray(H);C=np.asarray(C);G=W.T@np.asarray(g)
    diag=np.einsum("tp,ti->pi",W*W,np.diagonal(H,axis1=1,axis2=2))
    penalty=par["damping"]*max(np.mean(diag),1.e-7)
    denom=diag.ravel()+penalty;scale=1/np.sqrt(denom)
    def gn_model(x):
        b=W@x.reshape(nt,K)
        return (W.T@np.einsum("tij,tj->ti",H,b)).ravel()
    def stress_model(x):
        b=(W@x.reshape(nt,K)).reshape(-1,k,3)
        c=np.einsum("taij,tja->tia",C,b)
        return (W.T@c.reshape(-1,K)).ravel()
    A=LinearOperator((nt*K,nt*K),matvec=lambda x:gn_model(x)+penalty*x)
    M=LinearOperator(A.shape,matvec=lambda x:x/denom)
    count=[0]
    def hit(_):count[0]+=1
    step,st=cg(A,-G.ravel(),M=M,rtol=par["cg_tol"],atol=0.,maxiter=par["cg_max"],callback=hit)
    eig=ritz_model(lambda x:scale*(gn_model(scale*x)+stress_model(scale*x)),
                   lambda x:scale*stress_model(scale*x),len(step),par["stress_krylov_per_operator"])
    names=["gauss-newton"];directions=[step.reshape(Z.shape)]
    eiglog=[]
    for tag,vec,full,compression,nsub in eig:
        eiglog.append(dict(label=tag,total_rayleigh=full,stress_rayleigh=compression,subspace=nsub))
        if (full if tag=="total" else compression)<0.:
            names.append(tag);directions.append((scale*vec).reshape(Z.shape))
    motions=np.zeros(len(directions));slopes=np.zeros(len(directions))
    for i,(t,rows,floor) in enumerate(values):
        x=np.tensordot(W[i],Z,axes=1);dsteps=[np.tensordot(W[i],v,axes=1) for v in directions]
        for (B,_,_,groups),f0 in zip(tables,rows):
            for j in range(0,len(B),par["jac_chunk"]):
                ix=slice(j,j+par["jac_chunk"])
                D=field.apply(f0[ix],B[ix],x,floor,True)[1]
                for ii,d in enumerate(dsteps):
                    qr=np.einsum("nrkd,kd->nrd",D,d)
                    motions[ii]=max(motions[ii],np.linalg.norm(qr[:,0],axis=-1).max())
                    slopes[ii]=max(slopes[ii],np.linalg.norm(qr[:,1:3],axis=-1).max())
    output=[];sizing=[]
    for j,(tag,v) in enumerate(zip(names,directions)):
        f=min(par["step_displacement"]/max(motions[j],1.e-15),par["step_tangent"]/max(slopes[j],1.e-15))
        if not j:f=min(1.,f)
        output.append((tag,f*v))
        sizing.append(dict(label=tag,unscaled_position=float(motions[j]),unscaled_tangent=float(slopes[j]),
                           scale=float(f),raw_coordinate_norm=float(np.linalg.norm(v))))
    return output,dict(current_objective=loss,raw_max_gram=peak,cg_status=int(st),cg_iterations=count[0],
       stress_ritz=eiglog,physical_step_scales=sizing,active_global_ordered_pairs=nnormal,worst_pair_residual=chord,
       active_metric_reach_pairs=nfar,worst_metric_reach_pair=maxfar)
