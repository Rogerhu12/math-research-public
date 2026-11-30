"""True metric exchange with newly exposed physical curvature Rayleigh cuts."""
import numpy as np

def progress(stage, **data):
    pass

from scipy.optimize import linprog

def ray(info,loc,sign,at=None):
    g,V,U,h,E,F,G=info
    t,i,j=loc
    a,b,c=h[t,i,j]
    # h stores (aa,sqrt(2)ab,cc) in the material Cholesky frame.
    ang=.5*np.arctan2(np.sqrt(2)*b,a-c);v=np.cos(ang);w=np.sin(ang)
    if sign<0:v,w=-w,v
    f=F[i,j]/E[i,j];q=np.sqrt(G[i,j]-F[i,j]*f)
    ax=v/np.sqrt(E[i,j])-w*f/q;ay=w/q
    value=sign*(v*v*a+np.sqrt(2)*v*w*b+w*w*c)
    vec=ax*V[t,i,j]+ay*U[t,i,j]
    return ax,ay,sign*2*ax*vec,sign*2*ay*vec,value,v,w

def terms(g,idx,terms):
    t,i,j=idx;out=0.
    for ax,ay,vec in terms:
        out=out+np.einsum('i,j,k,l->ijkl',g.X[ax][i],g.Y[ay][j],g.T[t],vec)
    return out
def covariant_info(g,c):
    h,V,U,peak=g.residual(c);E,F,G=np.moveaxis(g.target,-1,0)
    return g,V,U,h,E,F,G

def points(info,limit,best=.55):
    g,V,U,h,*unused=info;a,b,c=np.moveaxis(h,-1,0)
    tr=(a+c)/2;gap=np.hypot((a-c)/2,b/np.sqrt(2))
    out=[]
    for sign,z in [(1,tr+gap),(-1,-tr+gap)]:
        thresh=max(0,float(np.max(z))*best)
        order=np.flatnonzero(z.ravel()>=thresh)
        if not len(order):continue
        order=order[np.argsort(z.ravel()[order])[::-1]]
        seen=set()
        for k in order:
            t,i,j=np.unravel_index(k,z.shape)
            bin=(int(g.x[i]/.009),int(g.y[j]/.00095),int(g.t[t]/.16))
            if bin in seen:continue
            seen.add(bin);out.append((float(z[t,i,j]),(t,i,j),sign))
            if len(seen)>=limit:break
    return out


def curvature_ray(g,c,loc,frame=None):
    """Differentiate one actual signed normal-curvature quotient at fixed w."""
    t,i,j=loc
    jj=[p[loc]+np.einsum('i,j,k,ijkc->c',g.X[dx][i],g.Y[dy][j],g.T[t],c,optimize=True)
        for p,(dx,dy) in zip(g.base,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))]
    _,V,U,VV,VU,UU=jj
    E,F,G=V@V,V@U,U@U
    det=E*G-F*F
    if det<=0:raise ArithmeticError('nonimmersed curvature trial')
    n=np.cross(V,U);n/=np.linalg.norm(n)
    aa,bb,cc=n@VV,n@VU,n@UU
    if frame is None:
        f=F/E;z=G-F*F/E
        B=np.array([[aa/E,(bb-f*aa)/np.sqrt(E*z)],
                    [(bb-f*aa)/np.sqrt(E*z),(cc-2*f*bb+f*f*aa)/z]])
        vals,vecs=np.linalg.eigh(B);j0=int(np.argmax(abs(vals)))
        v,w=vecs[:,j0];ax=v/np.sqrt(E)-f*w/np.sqrt(z);ay=w/np.sqrt(z)
        sg=1. if vals[j0]>=0 else -1.
        frame=(float(ax),float(ay),sg)
    ax,ay,sg=frame
    direct=ax*V+ay*U;r=direct@direct
    A=ax*ax*VV+2*ax*ay*VU+ay*ay*UU
    k=(n@A)/r
    av,bv=V@A,U@A
    dualx=(G*av-F*bv)/det;dualy=(E*bv-F*av)/det
    row=terms(g,loc,[(1,0,sg/r*(-dualx*n-2*k*ax*direct)),
                    (0,1,sg/r*(-dualy*n-2*k*ay*direct)),
                    (2,0,sg/r*ax*ax*n),(1,1,sg/r*2*ax*ay*n),
                    (0,2,sg/r*ay*ay*n)])
    return row,float(sg*k),frame


# In an exact graph for the fixed g, Hess_g(Z)=n_z II. On one elliptic
# branch and with |principal curvature|<=9.025, sigma Hess_g(Z) >=
# (K_g/9.025)*sqrt(1-|dZ|_g^2)*g. These cuts choose a candidate exact branch;
# they are not a rigidity conclusion for a finite C0 Gram approximation.
def elliptic_data(g,c):
    z=[p[...,2]+g.component(c[...,2:3],dx,dy)[...,0]
       for p,(dx,dy) in zip(g.base[1:],((1,0),(0,1),(2,0),(1,1),(0,2)))]
    zx,zy,zxx,zxy,zyy=z
    E,F,G=np.moveaxis(g.target,-1,0);det=E*G-F*F
    upx=(G*zx-F*zy)/det;upy=(E*zy-F*zx)/det
    margin=1-zx*upx-zy*upy
    if np.any(margin<=0):raise ArithmeticError('height exceeds fixed metric')
    nz=np.sqrt(margin)
    # gamma is (second pair, material direction, x, y).
    # The explicit indices below avoid accidental alignment of time and pair.
    h=np.stack((zxx-g.gamma[0,0]*zx-g.gamma[0,1]*zy,
                zxy-g.gamma[1,0]*zx-g.gamma[1,1]*zy,
                zyy-g.gamma[2,0]*zx-g.gamma[2,1]*zy))
    k=F/E;d=G-k*F;sigma=g.elliptic_sense
    a=sigma*h[0]/E;b=sigma*(h[1]-k*h[0])/np.sqrt(E*d)
    cc=sigma*(h[2]-2*k*h[1]+k*k*h[0])/d
    angle=.5*np.arctan2(-2*b,-a+cc);co,si=np.cos(angle),np.sin(angle)
    ax=co/np.sqrt(E)-k*si/np.sqrt(d);ay=si/np.sqrt(d)
    lower=(a+cc)/2-np.hypot((a-cc)/2,b)
    value=(g.Kg/9.025)*nz-lower
    return value,ax,ay,nz

def elliptic_stats(g,c):
    value,ax,ay,nz=elliptic_data(g,c)
    positive=g.Kg>1e-5
    if not np.any(positive):return dict(worst=0.,positive=0,deficient=0,min_target_nz=float(nz.min()))
    masked=np.where(positive,value,-np.inf)
    loc=np.unravel_index(masked.argmax(),masked.shape)
    return dict(worst=float(masked[loc]),positive=int(positive.sum()*len(g.t)),
                deficient=int(np.count_nonzero((value>0)&positive)),
                site=[float(g.x[loc[1]]),float(g.y[loc[2]]),float(g.t[loc[0]])],
                min_target_nz=float(nz.min()))

def elliptic_points(g,c,limit):
    value,ax,ay,nz=elliptic_data(g,c);active=(g.Kg>1e-5)&(value>0)
    order=np.flatnonzero(active.ravel())
    if not len(order):return []
    order=order[np.argsort(value.ravel()[order])[::-1]];seen=set();out=[]
    for ind in order:
        loc=tuple(np.unravel_index(ind,value.shape));t,i,j=loc
        key=(int(g.x[i]/.012),int(g.y[j]/.0012),int(g.t[t]/.20))
        if key in seen:continue
        seen.add(key);out.append((float(value[loc]),loc,(float(ax[loc]),float(ay[loc]))))
        if len(out)>=limit:break
    return out

def elliptic_ray(g,c,loc,frame=None):
    t,i,j=loc
    z=np.array([p[loc][2]+np.einsum('i,j,k,ijk->',g.X[dx][i],g.Y[dy][j],g.T[t],c[...,2],optimize=True)
       for p,(dx,dy) in zip(g.base[1:],((1,0),(0,1),(2,0),(1,1),(0,2)))])
    zx,zy=z[:2];gamma=g.gamma[:,:,i,j];E,F,G=g.target[i,j];det=E*G-F*F
    up=np.array([G*zx-F*zy,E*zy-F*zx])/det
    margin=1-np.dot(up,z[:2])
    if margin<=0:raise ArithmeticError('height exceeds fixed target')
    nz=np.sqrt(margin);hh=z[2:]-gamma@z[:2];sg=float(g.elliptic_sense[i,j])
    if frame is None:
        f=F/E;d=G-F*F/E
        B=sg*np.array([[hh[0]/E,(hh[1]-f*hh[0])/np.sqrt(E*d)],
             [(hh[1]-f*hh[0])/np.sqrt(E*d),(hh[2]-2*f*hh[1]+f*f*hh[0])/d]])
        _,vectors=np.linalg.eigh(B);v,w=vectors[:,0]
        frame=(float(v/np.sqrt(E)-f*w/np.sqrt(d)),float(w/np.sqrt(d)))
    ax,ay=frame;qq=np.array([ax*ax,2*ax*ay,ay*ay]);cg=qq@gamma
    kg=float(g.Kg[i,j])/9.025
    grad=sg*cg-kg*up/nz
    row=terms(g,loc,[(1,0,np.array([0.,0.,grad[0]])),
                    (0,1,np.array([0.,0.,grad[1]])),
                    (2,0,np.array([0.,0.,-sg*qq[0]])),
                    (1,1,np.array([0.,0.,-sg*qq[1]])),
                    (0,2,np.array([0.,0.,-sg*qq[2]]))])
    return row,float(kg*nz-sg*np.dot(qq,hh)),frame


class Riesz:
    def __init__(self,b,project):
        self.b=b;self.project=project
        def kern(t,l):
            x=np.array([t[i+1:i+6].mean() for i in range(3,len(t)-9)])
            return np.exp(-.5*((x[:,None]-x[None,:])/l)**2)+np.eye(len(x))*.0002
        self.kernels=[(kern(b.tx,.020),kern(b.ty,.0024)),(kern(b.tx,.054),kern(b.ty,.0060))]
        self.allowed=b.allowed[:,:,None,None]*b.mask
        self.tw=1/(1+.12*np.floor((np.arange(b.shape[2])+1)/2)**2)
    def make(self,row,weight):
        row=self.project(row*self.allowed)
        r=row*self.tw[None,None,:,None]*np.array([1.,1.,100.])
        d=np.zeros_like(r)
        for kx,ky in self.kernels:
            v=(kx@r.reshape(len(kx),-1)).reshape(r.shape)
            d+=(ky@v.swapaxes(0,1).reshape(len(ky),-1)).reshape(len(ky),len(kx),*r.shape[2:]).swapaxes(0,1)
        d=self.project(d*self.allowed);product=float(np.sum(row*d))
        if product<1.e-17:return None
        return d*(weight/product)

def proposals(root,b,gs,c,project,seed_n=30,rounds=12):
    bases=[covariant_info(g,c) for g in gs];M=[root.CurvatureRows(g,c,8.94,9.015) for g in gs]
    progress('prepare-unrestricted-elastic-inverse', spatial_shape=list(b.shape[:2]))
    weights=Riesz(b,project);dirs=[];gram=[];curv=[];kept=set();frozen=None
    progress('prepared-unrestricted-elastic-inverse')
    curvature_kept=set();elliptic_kept=set();branch=[]
    def add_metric(gi,loc,sign,frame,add_dir):
        z=bases[gi];g,V,U,h,E,F,G=z;t,i,j=loc
        v,w=frame;key=(gi,t,i,j,sign,round(float(v),5),round(float(w),5))
        if key in kept:return
        kept.add(key)
        a,bb,cc=h[loc]
        value=sign*(v*v*a+np.sqrt(2)*v*w*bb+w*w*cc)
        f=F[i,j]/E[i,j];q=np.sqrt(G[i,j]-F[i,j]*f)
        ax=v/np.sqrt(E[i,j])-w*f/q;ay=w/q
        direct=ax*V[loc]+ay*U[loc]
        row=terms(g,loc,[(1,0,2*sign*ax*direct),(0,1,2*sign*ay*direct)])
        gram.append((row.ravel() if frozen is None else (row.ravel()@frozen.T),value))
        if add_dir:
            d=weights.make(row,-1e-6)
            if d is not None:dirs.append(d.ravel())

    def add_elliptic(gi,loc,frame,add_dir):
        key=(gi,*loc,*[round(float(v),7) for v in frame])
        if key in elliptic_kept:return
        elliptic_kept.add(key)
        row,value,_=elliptic_ray(gs[gi],c,loc,frame)
        branch.append((row.ravel() if frozen is None else row.ravel()@frozen.T,value,gs[gi].elliptic_scale))
        if add_dir:
            d=weights.make(row,-max(.005,min(.15,abs(value))))
            if d is not None:dirs.append(d.ravel())

    def init_curvature(gi,lim):
        g=gs[gi];K=M[gi]
        if not len(K.indices):return
        shape=bases[gi][3].shape[:3];seen=set()
        for j in np.argsort(-K.value):
            z=np.unravel_index(K.indices[j],shape);t,i,y=z
            key=(int(g.x[i]/.018),int(g.y[y]/.0018),int(g.t[t]/.22))
            if key in seen:continue
            seen.add(key)
            row=terms(g,z,[(1,0,K.ax[j]),(0,1,K.ay[j]),(2,0,K.hxx[j]),(1,1,np.sqrt(2)*K.hxy[j]),(0,2,K.hyy[j])])
            curv.append((row.ravel(),K.value[j]))
            if len(seen)<=2:
                d=weights.make(row,-.06)
                if d is not None:dirs.append(d.ravel())
            if len(seen)>=lim:break
    for gi,z in enumerate(bases):
        for val,loc,sg in points(z,seed_n):
            q=ray(z,loc,sg)
            add_metric(gi,loc,sg,q[-2:],True)
        init_curvature(gi,24)
        for val,loc,frame in elliptic_points(gs[gi],c,max(10,seed_n//2)):
            add_elliptic(gi,loc,frame,True)
    if 'extra_directions' in globals():
        for extra in extra_directions(root,b,gs,c,project,weights):
            if extra.shape!=c.shape or not np.all(np.isfinite(extra)):
                raise ArithmeticError('invalid complete metric direction')
            dirs.append(project(extra).ravel())
    if not dirs:return [],{}
    dirs=np.array(dirs);nd=len(dirs);frozen=dirs
    gram=[(v@dirs.T,q) for v,q in gram]
    branch=[(v@dirs.T,q,scale) for v,q,scale in branch]
    # Responses use selected true rows and all real coefficient columns.
    aK=np.array([v[0]@dirs.T for v in curv]) if curv else np.zeros((0,nd))
    qK=np.array([v[1] for v in curv])
    result=[];reports=[];base=max(float(abs(z[3]).max()) for z in bases)
    for iteration in range(rounds):
        progress('unrestricted-exchange-round',iteration=iteration+1,metric_rows=len(gram),curvature_rows=len(qK),elliptic_rows=len(branch),columns=nd)
        A=np.array([v[0]*1e6 for v in gram]);q=np.array([v[1]*1e6 for v in gram])
        HA=np.array([v*scale*1e6 for v,value,scale in branch]).reshape(-1,nd)
        hq=np.array([value*scale*1e6 for v,value,scale in branch])
        A=np.vstack((A,HA));q=np.r_[q,hq]
        c1=np.c_[A,-A,-np.ones(len(q))]
        c2=np.c_[aK,-aK,np.zeros(len(qK))]
        budget=np.r_[np.ones(2*nd),0][None,:]
        lp=linprog(np.r_[np.zeros(2*nd),1.],A_ub=np.r_[c1,c2,budget],b_ub=np.r_[-q,9.0249-qK,14.],bounds=[(0,3)]*(2*nd)+[(0,None)],method='highs')
        if not lp.success:
            reports.append(dict(iteration=iteration+1,status=int(lp.status),message=lp.message,metric_rows=len(gram),curvature_rows=len(curv),columns=nd));break
        w=lp.x[:nd]-lp.x[nd:2*nd];d=(w@dirs).reshape(c.shape)
        scores=[];new=[];new_curvature=[];curvature_peaks=[];new_branch=[];branch_peaks=[]
        for gi,g in enumerate(gs):
            tr=covariant_info(g,c+d)
            sites=points(tr,12)
            mx=max((v[0] for v in sites),default=0)
            scores.append(mx)
            esites=elliptic_points(g,c+d,8)
            branch_peaks.append(max((v[0] for v in esites),default=0.))
            for value,loc,frame in esites:new_branch.append((gi,loc,frame))
            for val,loc,sg in sites:
                rank=ray(tr,loc,sg)
                if val>=.90*mx:new.append((gi,loc,sg,rank[-2:]))
            # Actual second derivatives can expose peaks absent from the base.
            active=root.CurvatureRows(g,c+d,9.010,9.015)
            maximum=float(active.value.max()) if len(active.value) else 0.
            curvature_peaks.append(maximum)
            selected=set()
            for j0 in np.argsort(-active.value):
                loc=tuple(np.unravel_index(active.indices[j0],tr[3].shape[:3]))
                tt,ix,iy=loc
                key0=(int(g.x[ix]/.012),int(g.y[iy]/.0012),int(g.t[tt]/.16))
                if key0 in selected:continue
                selected.add(key0)
                if active.value[j0]<max(9.010,.93*maximum):break
                _,_,frame=curvature_ray(g,c+d,loc)
                key=(gi,*loc,*[round(float(v),7) for v in frame])
                if key not in curvature_kept:
                    curvature_kept.add(key)
                    row,value,_=curvature_ray(g,c,loc,frame)
                    new_curvature.append((row.ravel()@frozen.T,value))
                if len(selected)>=8:break
        result.append(d);before=len(gram)
        for gi,loc,sg,v in new:add_metric(gi,loc,sg,v,False)
        old_branch=len(branch)
        for gi,loc,frame in new_branch:add_elliptic(gi,loc,frame,False)
        if new_curvature:
            aK=np.vstack((aK,np.array([v[0] for v in new_curvature])))
            qK=np.r_[qK,[v[1] for v in new_curvature]]
        reports.append([iteration+1,len(gram),nd,float(lp.fun),float(max(max(scores),max((g.elliptic_scale*v for g,v in zip(gs,branch_peaks)),default=0.))*1e6),
                        float(max(curvature_peaks,default=0.)),len(qK),
                        float(max(scores)*1e6),float(max(branch_peaks,default=0.)),len(branch)])
        progress('completed-unrestricted-exchange-round',report=reports[-1])
        if not new_curvature and len(branch)==old_branch and (len(gram)==before or reports[-1][4]<lp.fun*1.007):break
    return result,reports

