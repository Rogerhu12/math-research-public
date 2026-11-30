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
    curvature_kept=set()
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
    if 'extra_directions' in globals():
        for extra in extra_directions(root,b,gs,c,project,weights):
            if extra.shape!=c.shape or not np.all(np.isfinite(extra)):
                raise ArithmeticError('invalid complete metric direction')
            dirs.append(project(extra).ravel())
    if not dirs:return [],{}
    dirs=np.array(dirs);nd=len(dirs);frozen=dirs
    gram=[(v@dirs.T,q) for v,q in gram]
    # Responses use selected true rows and all real coefficient columns.
    aK=np.array([v[0]@dirs.T for v in curv]) if curv else np.zeros((0,nd))
    qK=np.array([v[1] for v in curv])
    result=[];reports=[];base=max(float(abs(z[3]).max()) for z in bases)
    for iteration in range(rounds):
        progress('unrestricted-exchange-round',iteration=iteration+1,metric_rows=len(gram),curvature_rows=len(qK),columns=nd)
        A=np.array([v[0]*1e6 for v in gram]);q=np.array([v[1]*1e6 for v in gram])
        c1=np.c_[A,-A,-np.ones(len(q))]
        c2=np.c_[aK,-aK,np.zeros(len(qK))]
        budget=np.r_[np.ones(2*nd),0][None,:]
        lp=linprog(np.r_[np.zeros(2*nd),1.],A_ub=np.r_[c1,c2,budget],b_ub=np.r_[-q,9.0249-qK,14.],bounds=[(0,3)]*(2*nd)+[(0,None)],method='highs')
        if not lp.success:
            reports.append(dict(iteration=iteration+1,status=int(lp.status),message=lp.message,metric_rows=len(gram),curvature_rows=len(curv),columns=nd));break
        w=lp.x[:nd]-lp.x[nd:2*nd];d=(w@dirs).reshape(c.shape)
        scores=[];new=[];new_curvature=[];curvature_peaks=[]
        for gi,g in enumerate(gs):
            tr=covariant_info(g,c+d)
            sites=points(tr,12)
            mx=max((v[0] for v in sites),default=0)
            scores.append(mx)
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
        if new_curvature:
            aK=np.vstack((aK,np.array([v[0] for v in new_curvature])))
            qK=np.r_[qK,[v[1] for v in new_curvature]]
        reports.append([iteration+1,len(gram),nd,float(lp.fun),float(max(scores)*1e6),
                        float(max(curvature_peaks,default=0.)),len(qK)])
        progress('completed-unrestricted-exchange-round',report=reports[-1])
        if not new_curvature and (len(gram)==before or max(scores)*1e6<lp.fun*1.007):break
    return result,reports

