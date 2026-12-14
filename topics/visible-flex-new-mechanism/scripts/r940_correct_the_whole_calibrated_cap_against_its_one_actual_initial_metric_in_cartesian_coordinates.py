"""Direct Gram and true curvature on one complete prepared 142-link cap.

All three physical components are varied in the interior. The original
waist jet is preserved, and regular independent cusp-free Cartesian modes
are included at the pole. The reference is the actual corrected initial
position, not a separately chosen analytical tensor.
"""
from r940_a_single_actual_initial_metric_on_the_waist_calibrated_two_center_caps_and_their_full_radial_equation import *
import r940_a_single_actual_initial_metric_on_the_waist_calibrated_two_center_caps_and_their_full_radial_equation as calc
from scipy.interpolate import BSpline
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu


def layout(D,m):
    v=D.N.v
    knots=np.r_[v[::len(v)//102],1.]
    t=np.r_[[0.]*3,knots,[1.]*3]
    n=len(t)-4
    spl=BSpline(t,np.eye(n),3)
    radial=[spl(v,k)[:,3:-3] for k in range(3)]
    ns=radial[0].shape[1]
    psi=D.N.phi
    tr=[]
    for comp in range(3):
        k=(2*np.arange(m+1)+(1 if comp<2 else 0))[None,:]
        rot=psi[:,None]*k
        z=np.sin(rot) if comp==1 else np.cos(rot)
        d=k*np.cos(rot) if comp==1 else -k*np.sin(rot)
        tr.append([z,d,-k*k*z])
    # All regular modes in the local tangent Cartesian chart up to order 2.
    # The ordinary bases vanish cubically at the pole for every frequency.
    extra=[(0,0,1),(1,0,1),(2,0,0),(2,0,2),(2,1,2)]
    return radial,tr,extra,ns*(m+1)*3+len(extra)


def local(D,lay,j,m):
    rad,tr,extra,n=lay
    a=rad[0].shape[1]
    ids=np.where(sum(abs(x[j]) for x in rad)>0)[0]
    ci=[];vi=[];columns=[]
    W=float(D.lam[j,0]);L=float(np.array(D.N.L).ravel()[0]);na=len(D.N.phi)
    for b in ids:
        for c in range(3):
            xx,xt,xtt=tr[c]
            columns.extend([rad[0][j,b]*xx,rad[1][j,b]*xx/L,rad[0][j,b]*xt/W,
                            rad[2][j,b]*xx/L**2,rad[1][j,b]*xt/(L*W),rad[0][j,b]*xtt/W**2])
            ci.extend((b*3+c)*(m+1)+np.arange(m+1));vi.extend([c]*(m+1))
    t=1-D.N.v[j]
    cut,dc,dd=smooth_cut(np.array([t]),.04,.11)
    for h,(comp,k,pow) in enumerate(extra,start=1):
        if t>=.11:continue
        h0=t**pow;h1=pow*t**(pow-1) if pow>0 else 0.
        h2=pow*(pow-1)*t**(pow-2) if pow>1 else 0.
        u,du,ddu=h0*cut[0],-(h1*cut[0]+h0*dc[0]),h2*cut[0]+2*h1*dc[0]+h0*dd[0]
        xx,xt,xtt=[krow[:,k:k+1] for krow in tr[comp]]
        columns.extend([u*xx,du*xx/L,u*xt/W,ddu*xx/L**2,du*xt/(L*W),u*xtt/W**2])
        ci.append(n-len(extra)+h-1);vi.append(comp)
    if columns:Bs=[np.concatenate(columns[q::6],axis=1) for q in range(6)]
    else:Bs=[np.empty((na,0)) for _ in range(6)]
    return np.array(ci,dtype=int),np.array(vi,dtype=int),Bs


def shape(X,ref,metric,D,R=.29867):
    d0,d1,d2=metric[0],metric[1],metric[2]
    a0=np.sqrt(d0);beta=d1/d0;a1=np.sqrt(d2-d1*beta)
    p=X[1]/a0;q=(X[2]-beta*X[1])/a1
    E=dot(p,p)-1;F=dot(p,q);G=dot(q,q)-1
    err=np.abs((E+G)/2)+np.hypot((E-G)/2,F)
    norm=np.cross(X[2],X[1],axis=0)
    length=np.sqrt(dot(norm,norm));norm/=length
    Y=X.copy();Y[0,2]-=.7
    spt=dot(norm,Y[0]);N=norm
    A,B,C=[dot(N,f) for f in X[3:]]
    d=raw_model(X,D);s0,s1,s2=d[4]
    mean=(A*s0+2*B*s1+C*s2)/2
    K=(A*C-B*B)/d[3]
    price=R*(abs(mean)+np.sqrt(np.maximum(0.,mean**2-K)))
    i,j=np.indices(price.shape)
    return dict(max_ppm=float(err.max()*1e6),
                hold_ppm=float(err[(i%2==1)&(j%2==1)].max()*1e6),
                rms_ppm=float(np.sqrt(np.sum(metric[7]*err**2)/np.sum(metric[7]))*1e6),
                min_support=float(spt.min()),focus=float(price.max()),
                focus_cell=np.unravel_index(int(np.argmax(price)),price.shape),
                metric_cell=np.unravel_index(int(np.argmax(err)),err.shape),
                upper_ratio=float(np.min((X[0,2]-R*abs(N[2]))[1:]/np.maximum(D.N.v[1:,None],1e-12))))


def normal_step(Y,metric,D,lay,m,regularization):
    rad,tr,extra,n=lay
    H=np.zeros((n,n));rhs=np.zeros(n)
    E,F,G,det,inv,chs,K,area=metric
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
        J=np.vstack([ww*z[use] for z in mats]);f=np.concatenate([ww[:,0]*v[use] for v in res])
        h=J.T@J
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
        rhs[ix]-=J.T@f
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
    calc.COLLAR_LOG_SPAN=250.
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
    shapes={};want={0,71,142}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in want:shapes[j]=Y.copy()
    m=int(sys.argv[6]);lay=layout(D,m)
    X0,data=cap(shapes[0],shapes[0],D)
    model=raw_model(X0,D)
    stats=[]
    for j,side in ((0,1),(71,0),(142,0)):
        base=swap(shapes[j]) if side else shapes[j]
        shape0,data=cap(base,shapes[0],D)
        before=shape(shape0,X0,model,D)
        for reg in (.0002,.0015):
            cur=shape0.copy();total=np.zeros(lay[-1])
            prev=before
            for step in range(3):
                change,v=normal_step(cur,model,D,lay,m,reg)
                opts=[]
                for h in (1.,.5,.125,.03125):
                    pr=shape(cur+h*change,X0,model,D)
                    # Reject a step if it increases peak focus by more than
                    # five per mille. Record final actual focus separately.
                    if pr['focus']<=max(1.,prev['focus']+.005):opts.append((pr['rms_ppm'],h,pr))
                if not opts:break
                score,h,pr=min(opts,key=lambda x:x[0])
                if score>=prev['rms_ppm']:break
                cur+=h*change;total+=h*v;prev=pr
            out=dict(node=j,side=side,modal=m,reg=reg,initial=before,final=prev,coeff=total.tolist())
            stats.append(out);print('ACTUAL_COMMON_CAP',json.dumps({k:z for k,z in out.items() if k!='coeff'},default=int),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(stats,default=int))

if __name__=='__main__':main()
