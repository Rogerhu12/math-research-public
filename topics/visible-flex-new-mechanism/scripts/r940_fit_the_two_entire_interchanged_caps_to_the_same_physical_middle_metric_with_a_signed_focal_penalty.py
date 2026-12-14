"""Physical two-cap film recalibrated to a shared symmetric material chart.

The entire middle surface supplies the one fixed target. The waist marks
and its common cylindrical two-jet are retained in all corrections.
"""
from r940_correct_the_whole_calibrated_cap_against_its_one_actual_initial_metric_in_cartesian_coordinates import *

def calibrated(F,F0,D,count=6):
    X,mult=physical_raw(F,D);X0,_=physical_raw(F0,D)
    phi=D.N.phi;vv=D.N.v
    V=vv[:,None]*np.ones_like(phi)
    active=V<.82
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
    chi,cd,cdd=smooth_cut(V,.002,.014)
    chi2,d2,d22=smooth_cut(V,.10,.82)
    x=V*(1+a*chi);y=phi+b*chi2
    xv=1+a*(chi+V*cd);xt=V*ap*chi
    yv=b*d2;yt=1+bp*chi2
    xvv=a*(2*cd+V*cdd);xvt=ap*(chi+V*cd);xtt=V*app*chi
    yvv=b*d22;yvt=bp*d2;ytt=bpp*chi2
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
    span=250.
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


def corrected_step(Y,metric,D,lay,m,regularization,powers):
    rad,tr,extra,n=lay
    H=np.zeros((n,n));rhs=np.zeros(n)
    E,F,G,det,inv,chs,K,area=metric
    curG=raw_model(Y,D)
    physical=curG[:3];physical_christ=curG[5]
    R=.29867
    S=np.cross(Y[2],Y[1],axis=0);S/=np.sqrt(dot(S,S))
    II=[dot(S,z) for z in Y[3:]]
    for j in range(0,len(D.N.v),2):
        ix,com,Z=local(D,lay,j,m)
        if not len(ix):continue
        use=slice(0,None,2)
        u0=np.sqrt(E[j]);b=F[j]/E[j];u1=np.sqrt(G[j]-F[j]*b)
        p=Y[1,:,j]/u0;q=(Y[2,:,j]-Y[1,:,j]*b)/u1
        A=Z[1]/u0[:,None]; B=(Z[2]-b[:,None]*Z[1])/u1[:,None]
        ww=np.sqrt(area[j,use])[:,None]
        pc=p[com,:].T;qc=q[com,:].T
        mats=[2*pc*A,np.sqrt(2)*(pc*B+qc*A),2*qc*B];res=[np.sum(p*p,axis=0)-1,np.sqrt(2)*np.sum(p*q,axis=0),np.sum(q*q,axis=0)-1]
        eig=np.abs((res[0]+res[2])/2)+np.hypot((res[0]-res[2])/2,res[1]/np.sqrt(2))
        rw=ww*np.sqrt(1+(np.minimum(eig[use]/100e-6,15)**powers)[:,None])
        J=np.vstack([rw*z[use] for z in mats]);f=np.concatenate([rw[:,0]*v[use] for v in res])
        h=J.T@J
        ri=-(J.T@f)
        E1,F1,G1=[z[j] for z in physical]
        d0=np.sqrt(E1);sg=F1/E1;d1=np.sqrt(G1-F1*sg)
        a,bb,c=[z[j] for z in II]
        b0=a/E1;b1=(bb-sg*a)/(d0*d1);b2=(c-2*sg*bb+sg**2*a)/d1**2
        angle=.5*np.arctan2(2*b1,b0-b2)
        cov=[z-ch[0][j,:,None]*Z[1]-ch[1][j,:,None]*Z[2] for z,ch in zip(Z[3:],physical_christ)]
        for s in (angle,angle+np.pi/2):
            v0=np.cos(s)/d0-sg*np.sin(s)/d1;v1=np.sin(s)/d1
            k=a*v0**2+2*bb*v0*v1+c*v1**2
            hit=np.where(abs(k)*R>.992)[0]
            if not len(hit):continue
            tv=(Y[1,:,j]*v0+Y[2,:,j]*v1)[com,:].T
            Hn=v0[:,None]**2*cov[0]+2*(v0*v1)[:,None]*cov[1]+v1[:,None]**2*cov[2]
            hv=S[com,j,:].T*Hn-2*k[:,None]*tv*(v0[:,None]*Z[1]+v1[:,None]*Z[2])
            wj=.008*np.sqrt(area[j,hit]);Fj=wj[:,None]*hv[hit]
            rk=wj*(k[hit]-np.sign(k[hit])*.992/R)
            h+=Fj.T@Fj;ri-=Fj.T@rk
        # Covariant Hessians in the true reference chart. The penalty bounds
        # ordinary physical displacement jets, including the tangential part.
        if regularization:
            jets=[z-ch[0][j,:,None]*Z[1]-ch[1][j,:,None]*Z[2] for z,ch in zip(Z[3:],chs)]
            hv=[jets[0]/u0[:,None]**2,(jets[1]-b[:,None]*jets[0])/(u0*u1)[:,None],
                (jets[2]-2*b[:,None]*jets[1]+b[:,None]**2*jets[0])/u1[:,None]**2]
            for c in range(3):
                pos=np.where(com==c)[0]
                Bn=np.vstack([ww*t[use][:,pos] for t in hv])
                h[np.ix_(pos,pos)]+=regularization**2*(Bn.T@Bn)
        H[np.ix_(ix,ix)]+=h
        rhs[ix]+=ri
    d=1/np.maximum(np.sqrt(np.diag(H)),1e-13)
    H*=d[:,None];H*=d[None,:];H.flat[::n+1]+=1e-10
    v=d*splu(csc_matrix(H)).solve(rhs*d)
    corr=np.zeros_like(Y)
    for j in range(len(D.N.v)):
        ix,comp,Z=local(D,lay,j,m)
        for c in range(3):
            sel=comp==c
            if np.any(sel):
                for k in range(6):corr[k,c,j]=Z[k][:,sel]@v[ix[sel]]
    return corr,v


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D=Domain(setup,setup.sites,160,4)
    V=basis(D,old,False)
    shapes={};want={0,32,71,110,142}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in want:shapes[j]=Y.copy()
    m=int(sys.argv[6]);lay=layout(D,m)
    rawmid=shapes[142].copy()
    _,input_scale=calibrated(rawmid,shapes[0],D)
    rawmid*=input_scale["scale"]
    X0,data=calibrated(shapes[142],rawmid,D)
    model=raw_model(X0,D)
    stats=[]
    for j,side in ((0,0),(32,0),(71,0),(110,0)):
        base=swap(shapes[j]) if side else shapes[j]
        shape0,data=calibrated(base,rawmid,D)
        before=shape(shape0,X0,model,D)
        for reg in (.0003,.0015):
            cur=shape0.copy();total=np.zeros(lay[-1])
            prev=before
            for step in range(4):
                change,v=corrected_step(cur,model,D,lay,m,reg,2 if step else 1)
                opts=[]
                for h in (1.,.5,.125,.03125):
                    pr=shape(cur+h*change,X0,model,D)
                    # Reject a step if it increases peak focus by more than
                    # five per mille. Record final actual focus separately.
                    if pr['focus']<=max(.9998,prev['focus']+.00005):opts.append((pr['max_ppm']+.4*pr['rms_ppm'],h,pr))
                if not opts:break
                score,h,pr=min(opts,key=lambda x:x[0])
                if score>=prev['max_ppm']+.4*prev['rms_ppm']:break
                cur+=h*change;total+=h*v;prev=pr
            out=dict(node=j,side=side,modal=m,reg=reg,initial=before,final=prev,max_step=float(np.sqrt(dot(cur[0]-shape0[0],cur[0]-shape0[0])).max()),coeff=total.tolist())
            stats.append(out);print('TRUE_MIDDLE_CAP',json.dumps({k:z for k,z in out.items() if k!='coeff'},default=int),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(stats,default=int))

if __name__=='__main__':main()
