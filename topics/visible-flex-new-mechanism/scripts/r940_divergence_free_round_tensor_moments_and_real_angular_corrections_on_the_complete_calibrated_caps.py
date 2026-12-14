"""Evaluate divergence-free spherical moment tests on a complete physical cap.

Positions, first fundamental forms and recovered angular deformations use the
true prepared 142-link data. The spherical quadrature is over the true radial
projection of the four physical quadrants. The planted disk has zero input.
"""
from r940_joint_local_cartesian_splines_on_the_complete_calibrated_cap_and_its_untrained_intermediate_times import *
from scipy.special import gammaln,lpmv


def round_data(Y,model,D):
    X=Y[0].copy();X[2]-=.7
    r=np.sqrt(dot(X,X));n=X/r
    phi=np.arctan2(n[1],n[0]);z=n[2];c=np.hypot(n[0],n[1])
    ea=np.array([-z*np.cos(phi),-z*np.sin(phi),c])
    eb=np.array([-np.sin(phi),np.cos(phi),np.zeros_like(z)])
    q00,q01=dot(ea,Y[1])/r,dot(ea,Y[2])/r
    q10,q11=dot(eb,Y[1])/r,dot(eb,Y[2])/r
    d=q00*q11-q01*q10
    p,q,t,u=q11/d,-q01/d,-q10/d,q00/d
    def tensor(x,y,i):
        return np.array([x*p*p+2*y*p*t+i*t*t,x*p*q+y*(p*u+t*q)+i*t*u,
                         x*q*q+2*y*q*u+i*u*u])
    dr1=dot(n,Y[1])/r;dr2=dot(n,Y[2])/r
    sr=p*dr1+t*dr2;st=q*dr1+u*dr2
    actual=raw_model(Y,D)
    delta=tensor(*[(model[i]-actual[i])/r**2 for i in range(3)])
    H=delta+np.array([1+sr*sr,sr*st,1+st*st])
    norm=np.cross(Y[2],Y[1],axis=0);norm/=np.sqrt(dot(norm,norm))
    support=dot(X,norm)
    B=tensor(*[-dot(norm,v)/support for v in Y[3:]])
    wt=.5*actual[7]*support/r**3
    return dict(z=z,c=c,phi=phi,weight=wt,delta=delta,H=H,F=B+delta,r=r,sr=sr,st=st,
                i=(p,q,t,u),fw=(q00,q01,q10,q11))


def harmonics(Q,lmax):
    z=Q['z'];rho=Q['c'];theta=Q['phi']
    for l in range(lmax+1):
        lam=l*(l+1)
        for m in range(0,l+1,2):
            norm=np.sqrt((2*l+1)*(1 if not m else 2))*np.exp(.5*(gammaln(l-m+1)-gammaln(l+m+1)))
            A=norm*lpmv(m,l,z);P=0 if m==l else norm*lpmv(m,l-1,z)
            D=((l+m)*P-l*z*A)/rho
            D2=z/rho*D-(lam-m*m/rho**2)*A
            X=np.cos(m*theta);Y=np.sin(m*theta)
            yield l,m,A,D,D2,X,Y


def price_rows(Q,lmax):
    rows=[];F=Q['F'];H=Q['H'];delta=Q['delta'];w=Q['weight'];z=Q['z'];rho=Q['c']
    for l,m,A,D,D2,X,Y in harmonics(Q,lmax):
        if l==1:continue
        lam=l*(l+1)
        U=D2*X;W=(-m*m*A/rho**2-z*D/rho)*X
        B=-m*(D+z*A/rho)*Y/rho
        if l:
            v=(lam-1)*A*X
            Z=np.array([U+v,2*B,W+v])/(2*(lam-2))
        else:Z=np.array([.25*X,0.*X,.25*X])
        proj=lambda M:np.sum(Z*M,axis=0)
        rows.append(((l,m),float(np.sum(w*proj(delta))),
                     (w*proj(F)).ravel(),(w*proj(H)).ravel(),
                     [(w*Zi).ravel() for Zi in Z]))
    return rows


def coefficients(Q,D,ops,lmax,reg):
    rows=price_rows(Q,lmax);ids=[r[0] for r in rows]
    raw=np.array([r[1] for r in rows]);F=np.array([q[2] for q in rows]);H=np.array([q[3] for q in rows])
    Zs=[np.array([q[4][j] for q in rows]) for j in range(3)]
    P,dx,dy,xx,xy,yy=ops
    p,q,t,u=Q['i']
    A=mul(dx,p)+mul(dy,t);B=mul(dx,q)+mul(dy,u)
    w=np.sqrt(Q['weight'].ravel())
    P0=mul(P,w);A0=mul(A,w);B0=mul(B,w)
    # The low-mode solve avoids using a second derivative of the unknown as a
    # curvature residual. The three roughness penalties retain physical cost.
    rough=P0.T@P0+.01*(A0.T@A0+B0.T@B0)
    for T in (xx,xy,yy):
        R=mul(T,w);rough+=2e-5*(R.T@R)
    dd=1/np.maximum(np.sqrt(rough.diagonal()),1e-11);di=diags(dd)
    solve=splu((di@rough@di+diags(np.full(len(dd),1e-8))).tocsc())
    def metric_inv(V):return dd[:,None]*solve.solve(dd[:,None]*V)
    # The stress formula is exact after integration by parts. Report the
    # independent undifferentiated rate and use the direct form in final tests.
    direct=-2*(P.T@H.T).T
    da=Q['sr'].ravel();db=Q['st'].ravel()
    direct-=(A.T@(2*Zs[0]*da+Zs[1]*db).T).T
    direct-=(B.T@(Zs[1]*da+2*Zs[2]*db).T).T
    J0=-2*(P.T@F.T).T
    rel=float(np.linalg.norm(J0-direct)/max(np.linalg.norm(direct),1.e-30))
    v=np.zeros(P.shape[1])
    for k in range(3):
        pv=P@v;av=A@v;bv=B@v
        rem=H@(np.expm1(-2*pv)+2*pv)-Zs[0]@(av*av)-Zs[1]@(av*bv)-Zs[2]@(bv*bv)
        res=raw+direct@v+rem
        J=direct+(P.T@(2*H*(1-np.exp(-2*pv))).T).T
        J-=(A.T@(2*Zs[0]*av+Zs[1]*bv).T).T
        J-=(B.T@(Zs[1]*av+2*Zs[2]*bv).T).T
        cols=metric_inv(J.T);ev=J@cols
        dv=-cols@np.linalg.solve(ev+reg*np.eye(len(raw)),res)
        def objective(z):
            pv=P@z;av=A@z;bv=B@z
            new=raw+direct@z+H@(np.expm1(-2*pv)+2*pv)-Zs[0]@(av*av)-Zs[1]@(av*bv)-Zs[2]@(bv*bv)
            return np.linalg.norm(new)
        score,h=min((objective(v+h*dv),h) for h in (0.,.25,.5,1.))
        v+=h*dv
    pv=P@v;av=A@v;bv=B@v
    end=raw+direct@v+H@(np.expm1(-2*pv)+2*pv)-Zs[0]@(av*av)-Zs[1]@(av*bv)-Zs[2]@(bv*bv)
    return v,dict(modes=len(raw),moment0=float(np.linalg.norm(raw)),moment1=float(np.linalg.norm(end)),
                  max0=float(abs(raw).max()),max1=float(abs(end).max()),stress_quadrature=rel)


def physical_price(Q,D,model,ops,v,lmax):
    P,dx,dy,*_=ops
    p,q,t,u=Q['i'];shape=Q['r'].shape;r=Q['r'];sr,st=Q['sr'],Q['st']
    f=(P@v).reshape(shape);fx=(dx@v).reshape(shape);fy=(dy@v).reshape(shape)
    da=p*fx+t*fy;db=q*fx+u*fy
    F=Q['delta']+Q['H']*np.expm1(-2*f)-np.array([2*sr*da+da*da,sr*db+st*da+da*db,2*st*db+db*db])
    wt=Q['weight'];zz=Q['z'];rho=Q['c']
    field=np.zeros((2,)+shape);J=np.zeros((2,2)+shape)
    shear=F[0]-F[2]
    for l,m,A,Ad,Add,X,Y in harmonics(Q,lmax):
        if not l:continue
        lam=l*(l+1);h=(Add+lam*A/2);d=m*(Ad+zz*A/rho)/rho
        if l==1:ue=-np.sum(wt*(F[0]+F[2])*A*X)/(2*lam);vm=0.
        else:
            ue=np.sum(wt*(shear*h*X-2*F[1]*d*Y))/(lam*(lam-2))
            vm=np.sum(wt*(-shear*d*X+2*F[1]*h*Y))/(lam*(lam-2)) if m else 0.
        field[0]+=ue*Ad*X-vm*(m*A/rho)*X
        field[1]+=-ue*(m*A/rho)*Y+vm*Ad*Y
        ha=Add;hb=-m*m*A/rho**2-zz*Ad/rho
        J[0,0]+=ue*ha*X-vm*d*X;J[0,1]+=-ue*d*Y-vm*hb*Y
        J[1,0]+=-ue*d*Y+vm*ha*Y;J[1,1]+=ue*hb*X+vm*d*X
    # Keep the actual material waist (and a whole open cylindrical region).
    # Pay the angular correction's cutoff directly in the true Gram.
    cut,dc,d2=smooth_cut(D.N.v[:,None],.008,.15);cut=1-cut;dc=-dc
    ca=p*dc/D.N.L;cb=q*dc/D.N.L
    J[:,0]=cut*J[:,0]+field*ca
    J[:,1]=cut*J[:,1]+field*cb
    field*=cut
    M=J.copy();M[0,0]+=1;M[1,1]+=1
    fn=1+np.sum(field*field,axis=0)
    g=[]
    for i,j in ((0,0),(0,1),(1,1)):
        xx=(np.sum(M[:,i]*M[:,j],axis=0)+field[i]*field[j])/fn
        xx-=np.sum(J[:,i]*field,axis=0)*np.sum(J[:,j]*field,axis=0)/fn**2
        g.append(xx)
    Hp=r*r*np.exp(2*f)*np.array([g[0]+(sr+da)**2,g[1]+(sr+da)*(st+db),g[2]+(st+db)**2])
    hh,hi,hj=Hp;a,b,c,d=Q['fw']
    orig=[hh*a*a+2*hi*a*c+hj*c*c,hh*a*b+hi*(a*d+b*c)+hj*c*d,hh*b*b+2*hi*b*d+hj*d*d]
    A0,B0,C0=model[:3];alpha=B0/A0;W=C0-B0*alpha
    e0=orig[0]/A0-1
    e1=(orig[1]-alpha*orig[0])/np.sqrt(A0*W)
    e2=(orig[2]-2*alpha*orig[1]+alpha*alpha*orig[0])/W-1
    err=abs((e0+e2)/2)+np.hypot((e0-e2)/2,e1)
    return dict(max_log_radius=float(abs(f).max()),max_ang=float(np.sqrt(np.sum(field**2,axis=0)).max()),
                max_ppm=float(err.max()*1e6),rms_ppm=float(np.sqrt(np.sum(model[7]*err**2)/model[7].sum())*1e6))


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
    m=int(sys.argv[6])
    rawmid=shapes[142].copy()
    _,input_scale=calibrated(rawmid,shapes[0],D)
    rawmid*=input_scale["scale"]
    X0,data=calibrated(shapes[142],rawmid,D)
    model=raw_model(X0,D)
    ops=construct(D,24)[2];all_rows=[]
    for j in (0,71):
        Y,_=calibrated(shapes[j],rawmid,D);Q=round_data(Y,model,D)
        for lmax in (10,20):
            for reg in (1.e-3,1.e-5):
                coeff,pr=coefficients(Q,D,ops,lmax,reg)
                pr.update(node=j,lmax=lmax,reg=reg,actual=physical_price(Q,D,model,ops,coeff,lmax),
                          angular_only=physical_price(Q,D,model,ops,np.zeros_like(coeff),lmax),
                          unchanged_ppm=shape(Y,X0,model,D)['max_ppm'])
                all_rows.append(dict(pr,coefficients=coeff.tolist()))
                print('CAP_MOMENTS',json.dumps(pr),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(all_rows,separators=(',',':')))

if __name__=='__main__':main()
