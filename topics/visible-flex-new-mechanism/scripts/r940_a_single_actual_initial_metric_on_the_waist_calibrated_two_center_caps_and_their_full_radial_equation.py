"""Physical two-center caps with equal waist length and a common flat collar.

This is a sampled continuation on the actual 40-span physical data. The
interval proof of strict geometry is separate. Six-point product interpolation
evaluates the prepared physical two-jets at their common material labels.
"""
from r940_correct_the_squared_radius_of_both_complete_cap_disks_about_their_axial_centers_on_all_142_links import (
    np,sys,json,hashlib,Path,Files,Domain,corrected,basis,dot,swap,raw_model,scalar_jets,report_price)
from r940_price_a_small_conformal_field_against_the_weighted_curvature_of_the_whole_moving_cap import material_operator,fields,operators
from scipy.interpolate import CubicSpline
from scipy.sparse import hstack,vstack,diags
from scipy.sparse.linalg import spsolve


def weights(nodes,points,count):
    start=np.clip(np.searchsorted(nodes,points)-count//2,0,len(nodes)-count)
    idx=start[:,None]+np.arange(count)
    where=nodes[idx]
    vals=np.ones_like(where)
    for j in range(count):
        for k in range(count):
            if k!=j:vals[:,j]*=(points-where[:,k])/(where[:,j]-where[:,k])
    return idx,vals


def sample_rect(U,x,y,xx,yy,count):
    ix,wx=weights(x,xx,count);iy,wy=weights(y,yy,count)
    out=np.zeros(U.shape[:2]+(len(xx),))
    for a in range(count):
        for b in range(count):
            out+=U[:,:,ix[:,a],iy[:,b]]*(wx[:,a]*wy[:,b])
    return out


def smooth_cut(x,lo,hi):
    t=np.clip((x-lo)/(hi-lo),0.,1.)
    h=1-10*t**3+15*t**4-6*t**5
    d=(-30*t**2+60*t**3-30*t**4)/(hi-lo)
    dd=(-60*t+180*t**2-120*t**3)/(hi-lo)**2
    return h,d,dd


def physical_raw(F,D):
    mult=[1,D.N.L,D.lam,D.N.L**2,D.N.L*D.lam,D.lam**2]
    return np.array([X*M for X,M in zip(F,mult)]),mult


def cap(F,F0,D,count=6):
    X,mult=physical_raw(F,D);X0,_=physical_raw(F0,D)
    phi=D.N.phi;vv=D.N.v
    V=vv[:,None]*np.ones_like(phi)
    active=V<.14
    def spl(y,parity,ax=-1):
        s=1 if parity=='even' else 2
        flat=np.zeros(np.take(y,0,axis=ax).shape)
        return CubicSpline(phi,y,bc_type=((s,flat),(s,flat)),axis=ax)
    speeds=[np.sqrt(dot(Xi[2,:,0,:],Xi[2,:,0,:])) for Xi in (X0,X)]
    c0,ct=[spl(a,'even') for a in speeds]
    s0,st=c0.antiderivative(),ct.antiderivative()
    lam=float((s0(phi[-1])-s0(phi[0]))/(st(phi[-1])-st(phi[0])))
    track=phi.copy()
    for _ in range(4):track-=((st(track)-st(phi[0]))-(s0(phi)-s0(phi[0]))/lam)/ct(track)
    track[0]=phi[0];track[-1]=phi[-1]
    # The equator angular derivative has nonzero length; the transverse
    # derivative of the original northern chart points upwards.
    f1=c0(phi)/(lam*ct(track))
    f2=(c0(phi,1)/lam-ct(track,1)*f1**2)/ct(track)
    h0=spl(X0[1,2,0],'even')
    hT=spl(X[1,2,0],'even')
    A=h0(phi)/(lam*hT(track))
    cv=spl(A-1,'even')
    a,ap,app=cv(phi),cv(phi,1),cv(phi,2)
    b,bp,bpp=track-phi,f1-1,f2
    chi,cd,cdd=smooth_cut(V,.025,.14)
    x=V*(1+a*chi);y=phi+b*chi
    xv=1+a*(chi+V*cd);xt=V*ap*chi
    yv=b*cd;yt=1+bp*chi
    xvv=a*(2*cd+V*cdd);xvt=ap*(chi+V*cd);xtt=V*app*chi
    yvv=b*cdd;yvt=bp*cd;ytt=bpp*chi
    if (xv*yt-xt*yv).min()<=0:raise ValueError('the material collar folded')
    R=lam*X.copy()
    P=lam*sample_rect(X,vv,phi,x[active],y[active],count)
    val=lambda A:A[active]
    def pull(d,e,i,j,second_v,second_t):
        return (P[3]*val(d*i)+P[4]*val(d*j+e*i)+P[5]*val(e*j)
                +P[1]*val(second_v)+P[2]*val(second_t))
    tmp=[P[0],P[1]*val(xv)+P[2]*val(yv),P[1]*val(xt)+P[2]*val(yt),
         pull(xv,yv,xv,yv,xvv,yvv),pull(xv,yv,xt,yt,xvt,yvt),pull(xt,yt,xt,yt,xtt,ytt)]
    for i,z in enumerate(tmp):R[i,:,active]=z.T
    gal=[R[j,:,0].copy() for j in (0,2,5)]
    # The cylinder is parametrized as gamma(theta)+v*h0(theta)*e_z.
    # All poses therefore induce the same cylindrical metric in these labels.
    C=np.zeros_like(R)
    C[0]=gal[0][:,None,:];C[0,2]+=V*h0(phi)
    C[1,2]=h0(phi);C[2]=gal[1][:,None,:];C[2,2]+=V*h0(phi,1)
    C[4,2]=h0(phi,1);C[5]=gal[2][:,None,:];C[5,2]+=V*h0(phi,2)
    rad=.015
    span=float(globals().get("COLLAR_LOG_SPAN",12.))
    positive=np.maximum(V,rad*np.exp(-span))
    h,d,dd=smooth_cut(np.log(positive/rad),-span,0.)
    d2=(dd-d)/(positive**2);d=d/positive
    near=V<=rad*np.exp(-span)
    d[near]=0.;d2[near]=0.
    # h equals one on the physical inner cylinder.
    Q=C-R
    result=R+h*Q
    result[1]+=d*Q[0];result[3]+=2*d*Q[1]+d2*Q[0];result[4]+=d*Q[2]
    result=np.array([P/M for P,M in zip(result,mult)])
    return result,dict(scale=lam,min_jac=float((xv*yt-xt*yv).min()),
                       alpha=float(abs(a).max()),waist_change=float(abs(b).max()))


def field_jets(D,fld,coeff):
    radial,idx,trig=fld
    coef=coeff.reshape(radial[0].shape[1],trig.shape[2])
    L=D.N.L;W=D.lam
    return np.array([radial[i]@coef@trig[j].T/(L**i*W**j)
                     for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])


def nonlinear_price(Z,V,model):
    u,u1,u2,U11,U12,U22=Z
    c,v1,v2,V11,V12,V22=V
    E,F,G,det,gi,christ,K,gwt=model
    du1=gi[0]*u1+gi[1]*u2;du2=gi[1]*u1+gi[2]*u2
    p2=2*u-du1*u1-du2*u2
    if min(u.min(),p2.min())<=0:return dict(positive=False)
    r=np.sqrt(2*u);a,b=u1/r,u2/r;va=du1/r;vb=du2/r
    pos=p2/(2*u)
    hu=[z-x*u1-y*u2 for z,(x,y) in zip((U11,U12,U22),christ)]
    hv=[z-x*v1-y*v2 for z,(x,y) in zip((V11,V12,V22),christ)]
    B=[g-h for g,h in zip((E,F,G),hu)]
    cur=-(2*u)**2/p2**2*((B[0]*B[2]-B[1]**2)/det-K*p2)
    H=[2*u*(g+d*e/pos) for g,d,e in zip(gi,(va,va,vb),(va,vb,vb))]
    rh=[(d-e*f)/r for d,e,f in zip(hu,(a,a,b),(a,b,b))]
    coef=(va*v1+vb*v2)/pos
    lap=sum(xx*(yy+coef*zz) for xx,yy,zz in zip((H[0],2*H[1],H[2]),hv,rh))
    weight=.5*gwt*np.sqrt(p2)/r**3*np.exp(2*c)
    err=np.exp(-2*c)*(cur-lap-np.expm1(2*c))
    ii,jj=np.indices(c.shape)
    def score(mask):
        return float(np.sqrt(np.sum((weight*err**2)[mask])*weight.sum()/weight[mask].sum()))
    return dict(positive=True,train=score((ii%2==0)&(jj%2==0)),hold=score((ii%2==1)&(jj%2==1)),
                b2=float(p2.min()),focus=report_price(Z,model)['focus'],
                grad=float(np.sqrt(np.maximum(0.,H[0]*v1*v1+2*H[1]*v1*v2+H[2]*v2*v2)).max()))


def correction(Y,model,D,fld,weight_cost):
    Z=scalar_jets(Y)
    cur,wt,gi_h,low=material_operator(Y,model)
    M,P,Vx,Vy=operators(D,fld,gi_h,low)
    u,u1,u2,U11,U12,U22=Z;E,F,G,det,gi,C,K,_=model
    au=gi[0]*u1+gi[1]*u2;bu=gi[1]*u1+gi[2]*u2
    p2=2*u-u1*au-u2*bu;fac=(2*u)**2/p2**2
    B=[ss-U+cx*u1+cy*u2 for ss,U,(cx,cy) in zip((E,F,G),(U11,U12,U22),C)]
    co=[fac*B[2]/det,-fac*B[1]/det,fac*B[0]/det]
    q0=[2*K*fac-4*cur/p2,2*cur/u]
    H0=q0[0]+q0[1]
    low0=-sum(A*c[0] for A,c in zip((co[0],2*co[1],co[2]),C))-q0[0]*au
    low1=-sum(A*c[1] for A,c in zip((co[0],2*co[1],co[2]),C))-q0[0]*bu
    JU=operators(D,fld,co,(low0,low1))[0]+diags((H0-2).ravel())@P
    ii,jj=np.indices(wt.shape)
    train=((ii%2)==0)&((jj%2)==0)
    hold=((ii%2)==1)&((jj%2)==1)
    w=wt.ravel()
    keep=np.flatnonzero(train.ravel()&(w>0))
    # Unknowns are delta(u) and V in an identical true zero-jet cap basis.
    J=hstack([JU,-M],format='csr')
    N=J[keep].multiply(np.sqrt(w[keep])[:,None]).tocsr()
    form=N.T@N
    k=JU.shape[1]
    # Preserve small resulting fields and suppress nearly dependent null rays.
    cap=diags(np.sqrt(w[keep])*weight_cost)@P[keep]
    from scipy.sparse import block_diag
    form=(form+block_diag((cap.T@cap*.0001,cap.T@cap))).tocsc()
    ds=diags(1/np.maximum(np.sqrt(form.diagonal()),1e-12))
    H=ds@form@ds;H+=diags(np.full(H.shape[0],1e-10))
    v=ds@spsolve(H,ds@(N.T@(-np.sqrt(w[keep])*cur.ravel()[keep])))
    y=(JU@v[:k]-M@v[k:]).reshape(wt.shape)
    def rms(q,mask):return float(np.sqrt(np.sum(wt[mask]*q[mask]**2)*wt.sum()/wt[mask].sum()))
    dz=field_jets(D,fld,v[:k]);dv=field_jets(D,fld,v[k:])
    nonlinear={str(t):nonlinear_price(Z+t*dz,t*dv,model) for t in (1.,.5,.25,.0625)}
    return dict(nonlinear=nonlinear,raw_hold=rms(cur,hold),raw_train=rms(cur,train),
                linear_train=rms(cur+y,train),linear_hold=rms(cur+y,hold),
                max_u=float(abs(P@v[:k]).max()),max_V=float(abs(P@v[k:]).max()),
                coeff=v.tolist())


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    legacy=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D=Domain(setup,setup.sites,120,4)
    V=basis(D,legacy,False)
    chosen={0,32,71,110,142};shapes={}
    for j,(_,_,X,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in chosen:shapes[j]=X.copy()
    modes=int(sys.argv[6])
    F0=shapes[0]
    X0,_=cap(F0,F0,D)
    X0[0,2]-=.70
    metric=raw_model(X0,D)
    fld=fields(D,modes);out=[]
    for j,side in [(0,1),(32,0),(71,0),(110,0),(142,0)]:
        actual=swap(shapes[j]) if side else shapes[j]
        R,data=cap(actual,F0,D)
        Z,_=cap(actual,F0,D,4)
        data['interpolation_difference']=np.max(abs(Z-R),axis=(1,2,3)).tolist()
        R[0,2]-=.7
        price=report_price(scalar_jets(R),metric)
        self_price=report_price(scalar_jets(R),raw_model(R,D))
        for scale in (1.,100.):
            fit=correction(R,metric,D,fld,scale);fit.update(data)
            fit.update(node=j,side=side,modes=modes,penalty=scale,raw=price,self_price=self_price)
            out.append(fit)
            print('CAP_TWO_FIELDS',json.dumps({k:v for k,v in fit.items() if k!='coeff'}),flush=True)
    Path('weak-cap-'+str(modes)+'.json').write_text(json.dumps(out,separators=(',',':')))

if __name__=='__main__':main()
