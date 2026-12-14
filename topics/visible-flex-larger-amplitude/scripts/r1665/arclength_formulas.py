"""Common R1665 formulas with dependencies supplied by the original callers."""


def angular(np, rows, q, odd):
    z=None
    a=[];b=[];c=[]
    for k,h,hx,hxx in rows:
        co=np.cos(k*q);sn=-k*np.sin(k*q)
        a.append(h[:,None]*co);b.append(hx[:,None]*co);c.append(h[:,None]*sn)
        if k:
            si=np.sin(k*q);a.append(h[:,None]*si);b.append(hx[:,None]*si);c.append(h[:,None]*(k*co))
    return [np.array(a0).reshape(len(a0),-1).T.copy() for a0 in (a,b,c)]


def green_endpoint(np, phys, x, q, eps):
    F,U,V,*_=phys.world(x,q,eps)
    H=F[...,0]**2+F[...,1]**2
    rho=np.linalg.norm(F,axis=-1);Z=F[...,2]
    h=np.arcsinh(Z/np.sqrt(H))
    def partial(T):
        return (rho*T[...,2]-Z*phys.dot(F,T)/rho)/H,(F[...,0]*T[...,1]-F[...,1]*T[...,0])/H
    vx,tx=partial(U);vq,tq=partial(V)
    theta=q[None,:]+np.arctan2(F[...,1],F[...,0])
    return np.array([v.ravel() for v in [h,vx,vq,tq,-tx,theta]])


def differentiation(B, np, y, q, order):
    # Piecewise Gauss differentiation in y, cosine differentiation across both meridian mirrors.
    ny=len(y);dx=np.zeros((ny,ny))
    for a0 in range(0,ny,order):
        ys=y[a0:a0+order];dif=ys[:,None]-ys[None,:]
        np.fill_diagonal(dif,1);bw=1/np.prod(dif,axis=1)
        d=bw[None,:]/bw[:,None]/dif;np.fill_diagonal(d,0);d[np.diag_indices(len(ys))]=-d.sum(axis=1)
        dx[a0:a0+order,a0:a0+order]=-B*ys[:,None]*d
    freq=2*np.fft.fftfreq(len(q),1/len(q))
    dq=np.fft.ifft((1j*freq)[:,None]*np.fft.fft(np.eye(len(q)),axis=0),axis=0).real
    return dx,dq


def solve(np, self, c, z, jac):
    data=self.metric(c,z)
    r,rx,rq,gx,gq,pos,D,A,C,E,green=data;ww=self.quad
    hess=self.X.T@(ww[:,None]*(A[:,None]*self.X+C[:,None]*self.Q))
    hess+=self.Q.T@(ww[:,None]*(C[:,None]*self.X+E[:,None]*self.Q))
    hess=(hess+hess.T)/2
    size=np.sqrt(np.maximum(np.diag(hess),1e-300))
    ev,V=np.linalg.eigh(hess/(size[:,None]*size[None,:]))
    good=ev>1e-13*ev[-1]
    inv=(V[:,good]/ev[good])@V[:,good].T
    inv=inv/(size[:,None]*size[None,:])
    h0,x0,q0,fluxx,fluxq,theta0=green
    rhs=-(self.X.T@(ww*(A*x0+C*q0-fluxx))+self.Q.T@(ww*(C*x0+E*q0-fluxq)))
    w=inv@rhs
    h,vx,vq,ax,aq,val,lam=self.conformal(w,data)
    defect=lam-r;dif=defect-np.dot(self.gweight,defect)
    focal,focaljac=self.focal(z,data,jac)
    residual=np.r_[self.signal(dif[:,None]).ravel(),focal]
    if not jac:return residual,w,float(pos.min())
    lgD=-(gx[:,None]*(self.u[:,None]*self.U+self.v[:,None]*self.V)+gq[:,None]*self.w[:,None]*self.V)/pos[:,None]
    dA=-2*(rq/D)[:,None]*self.V-A[:,None]*lgD
    dC=(rx/D)[:,None]*self.V+(rq/D)[:,None]*self.U-C[:,None]*lgD
    dE=-2*(rx/D)[:,None]*self.U-E[:,None]*lgD
    rhs=-self.X.T@(ww[:,None]*(vx[:,None]*dA+vq[:,None]*dC))-self.Q.T@(ww[:,None]*(vx[:,None]*dC+vq[:,None]*dE))
    dw=inv@rhs
    dl=vx[:,None]**2*dA+2*(vx*vq)[:,None]*dC+vq[:,None]**2*dE
    dl+=2*(ax[:,None]*(self.X@dw)+aq[:,None]*(self.Q@dw))
    deriv=lam[:,None]*(np.tanh(h)[:,None]*(self.H@dw)-.5*(dl/val[:,None]-lgD))-self.O
    deriv-=self.gweight@deriv
    return residual,np.vstack((self.signal(deriv),focaljac)),w,float(pos.min())


def focal(np, self, z, data, jac):
    r,rx,rq,gx,gq,pos,D,A,C,E,green=data;l=(1-z)/2
    px,pq,d,d1,d2=self.shape_aux
    ny,nq=len(self.y),len(self.q);wt=.065*np.sqrt(self.gweight)
    use=self.x<3.8
    def X(a):return np.einsum('ij,jqc->iqc',self.Dx,a.reshape(ny,nq,-1)).reshape(a.shape)
    def Q(a):return np.einsum('ij,ajc->aic',self.Dq,a.reshape(ny,nq,-1)).reshape(a.shape)
    def H(x,q):
        v=np.array([X(x),.5*(Q(x)+X(q)),Q(q)])-self.gamma[:,0,:,None]*x-self.gamma[:,1,:,None]*q
        u,w,t=self.u[:,None],self.v[:,None],self.w[:,None]
        return np.array([u*u*v[0]+2*u*w*v[1]+w*w*v[2],t*(u*v[1]+w*v[2]),t*t*v[2]])
    sup=r*np.sqrt(pos)
    shape=((1-l)*self.eform[0]+l*self.eform[1]-H(px[:,None],pq[:,None])[:,:,0])/sup
    mean=(shape[0]+shape[2])/2;dif=(shape[0]-shape[2])/2;off=shape[1]
    rad=np.hypot(dif,off);lo,hi=mean-rad,mean+rad
    residual=np.r_[wt[use]*np.maximum(hi[use]-3.03,0),wt[use]*np.minimum(lo[use]+3.03,0)]
    if not jac:return residual,None
    dp=(d-(r*gx)[:,None]*(self.u[:,None]*d1+self.v[:,None]*d2)-(r*gq)[:,None]*self.w[:,None]*d2)/sup[:,None]
    ds=(-H(d1,d2)-shape[:,:,None]*dp[None,:,:])/sup[None,:,None]
    dm=(ds[0]+ds[2])/2
    dh=(dif[:,None]*(ds[0]-ds[2])/2+off[:,None]*ds[1])/np.maximum(rad,1e-10)[:,None]
    jhi=(wt*(hi>3.03))[:,None]*(dm+dh);jlo=(wt*(lo<(-3.03)))[:,None]*(dm-dh)
    return residual,np.vstack((jhi[use],jlo[use]))


def signal(np, self, a):
    ny,nq=len(self.y),len(self.q);v=a.reshape(ny,nq,-1)
    x=np.einsum('ij,jqc->iqc',self.Dx,v).reshape(a.shape)
    q=np.einsum('ij,ajc->aic',self.Dq,v).reshape(a.shape)
    wt=np.sqrt(self.gweight)[:,None]
    return np.vstack((.25*wt*a,wt*(self.u[:,None]*x+self.v[:,None]*q),wt*self.w[:,None]*q))


def conformal(np, self, w, data):
    r,rx,rq,gx,gq,pos,D,A,C,E,green=data
    h=green[0]+self.H@w;vx=green[1]+self.X@w;vq=green[2]+self.Q@w
    ax=A*vx+C*vq;aq=C*vx+E*vq;val=vx*ax+vq*aq
    if val.min()<=0:raise ValueError('Green coordinate critical point')
    return h,vx,vq,ax,aq,val,np.cosh(h)*np.sqrt(D/val)


def world(B, np, self, c, z, w, twist):
    data=self.metric(c,z)
    h,vx,vq,ax,aq,val,lam=self.conformal(w,data)
    shape=(len(self.y),len(self.q));h=h.reshape(shape);lam=lam.reshape(shape)
    f=ax.reshape(shape);means=f.mean(axis=1)
    if means.min()<=0:raise ValueError('nonpositive ring period')
    f=f-data[-1][3].reshape(shape);nt=len(self.q);freq=np.fft.fftfreq(nt,1/nt)
    cp=np.fft.fft(f,axis=1);cp[:,0]=0;freq[0]=1
    ang=np.fft.ifft(cp/(1j*freq[None,:]),axis=1).real
    xx=-np.log(self.y)/B
    ang=ang+data[-1][5].reshape(shape)+(twist(xx)-twist(0.))[:,None]
    sech=1/np.cosh(h);u=np.stack([sech*np.cos(ang),sech*np.sin(ang),np.tanh(h)],axis=-1)
    return lam[...,None]*u,means,float(data[5].min()),lam


def twist_map(B, Chart, np, c, z, w, ns, m, ng, mg, nn):
    from scipy.interpolate import CubicSpline
    x=np.linspace(0,13.,195);q=2*np.pi*np.arange(nn)/nn;slopes=[]
    for j in range(0,len(x),10):
        grid=Chart(np.exp(-B*x[j:j+10]),q,ns,m,ng,mg)
        data=grid.metric(c,z)
        h,vx,vq,ax,aq,val,lam=grid.conformal(w,data)
        # dtheta_x is -aq, while the reference fifth row is -theta_ref,x.
        slopes.extend((-aq+data[-1][4]).reshape(-1,nn).mean(axis=1).tolist())
    return CubicSpline(x,slopes).antiderivative()


def audit(B, Chart, np, phys, twist_map, c, z, w, ns, m, ng, mg, ny, nq):
    # Five actual latitude evaluations per location retain independent physical derivatives.
    ys=np.r_[np.linspace(.001,.95,ny,endpoint=False),np.linspace(.95,1.,10)]
    x=-np.log(ys)/B;q=np.arange(nq)*2*np.pi/nq
    step=2e-4
    fields=[];Y=None;twist=twist_map(c,z,w,ns,m,ng,mg,nq)
    for j in [-2,-1,0,1,2]:
        xx=x+j*step
        # Reflection in the waist gives signed north/south positions.
        yy=np.exp(-B*np.abs(xx));grid=Chart(yy,q,ns,m,ng,mg)
        pos,period,ps,lam=grid.world(c,z,w,twist)
        pos[:,:,2]*=np.sign(xx)[:,None]
        fields.append(pos)
        if j==0:
            Y=pos;gap=float(np.max(abs(period-1)));pmin=ps
            a=grid.metric(c,z)[0].reshape(ny+10,nq)
            d=lam-a;drange=float(np.ptp(d))
            E,F,G=grid.E.reshape(ny+10,nq),grid.F.reshape(ny+10,nq),grid.G.reshape(ny+10,nq)
            density=grid.dA.reshape(ny+10,nq)
    X=(fields[0]-8*fields[1]+8*fields[3]-fields[4])/(12*step)
    freq=np.fft.fftfreq(nq,1/nq)
    Q=np.fft.ifft((1j*freq)[None,:,None]*np.fft.fft(Y,axis=1),axis=1).real
    u=np.sqrt(G)/density;v=-F*u/G
    tx=u[...,None]*X+v[...,None]*Q;tq=Q/np.sqrt(G)[...,None]
    A=phys.dot(tx,tx)-1;C=phys.dot(tx,tq);E2=phys.dot(tq,tq)-1
    eig=.5*abs(A+E2)+np.hypot(.5*(A-E2),C)
    idx=np.unravel_index(np.argmax(eig),eig.shape)
    cr=np.cross(Q,X);orient=phys.dot(cr,Y)
    speed=np.linalg.norm(cr,axis=2)
    ex=phys.dot(X,X);fx=phys.dot(X,Q);gx=phys.dot(Q,Q)
    N=cr/np.maximum(speed,1e-100)[...,None]
    XX=(-fields[0]+16*fields[1]-30*Y+16*fields[3]-fields[4])/(12*step*step)
    XQ=np.fft.ifft((1j*freq)[None,:,None]*np.fft.fft(X,axis=1),axis=1).real
    QQ=np.fft.ifft((-freq*freq)[None,:,None]*np.fft.fft(Y,axis=1),axis=1).real
    b0=-phys.dot(XX,N);b1=-phys.dot(XQ,N);b2=-phys.dot(QQ,N)
    det=np.maximum(speed**2,1e-200);tr=(b0*gx-2*b1*fx+b2*ex)/det
    kk=(b0*b2-b1*b1)/det;curv=.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr*tr-kk))
    radius=np.linalg.norm(Y[-1],axis=1);waist=np.array([Y[-1,a] for a in [0,nq//4,nq//2,3*nq//4]])
    reach_support=phys.dot(Y,N)
    centres=np.r_[np.arange(-.6,-.009,.01),np.arange(.01,.611,.01)]
    margin=np.array([np.min(reach_support-b*N[:,:,2]) for b in centres]);wi=np.argmax(margin)
    rz=np.divide(Y[:,:,2],np.abs(N[:,:,2]),out=np.full_like(reach_support,np.inf),where=np.abs(N[:,:,2])>1e-10)
    hz=float(np.min(rz[x>1e-8]))
    return dict(mean_twist=float(twist(x.max())-twist(0.)),gram=float(eig.max()),row=[float(np.max(abs(k))) for k in (A,C,E2)],where=[float(x[idx[0]]),float(q[idx[1]])],
        fixedpoint_range=drange,positive_metric=pmin,period=gap,positive_jacobian=float(np.min(orient/density)),
        upper_centre=float(centres[wi]),upper_support=float(margin[wi]),upper_separation_ratio=hz,curvature_max=float(np.max(curv)),curvature_x_le_8=float(np.max(curv[x<=8])),
        support_min=float(np.min(reach_support)),waist_span=(np.ptp(waist,axis=0)).tolist(),
        waist_radial_range=[float(radius.min()),float(radius.max())])


def fit(np, chart, z, co, active, limit):
    prev=None;history=[]
    for it in range(limit):
        f,J,w,p=chart.solve(co,z,True)
        norm=np.linalg.norm(f);history.append(float(norm))
        if norm<1e-10:break
        JJ=J[:,active];size=np.maximum(np.linalg.norm(JJ,axis=0),1e-6)
        ds=np.linalg.lstsq(JJ/size,-f,rcond=1e-7)[0]/size
        accepted=False
        for j in range(12):
            trial=co.copy();trial[active]+=ds*.5**j
            try:f1,_,_=chart.solve(trial,z)
            except (ValueError,np.linalg.LinAlgError):continue
            if np.linalg.norm(f1)<norm*(1-1e-7):
                co=trial;accepted=True;break
        if not accepted:break
    f,w,p=chart.solve(co,z)
    return co,w,dict(evaluations=len(history),first=history[0],last=float(np.linalg.norm(f)),positive_metric=p)
