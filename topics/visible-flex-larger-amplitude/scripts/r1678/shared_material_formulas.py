"""Shared material formulas, with original caller dependencies passed explicitly."""


def step(expit, np, t):
    t=np.asarray(t,float)
    edge=np.where((t>0)&(t<1),t,.5)
    value=expit(1/(1-edge)-1/edge)
    speed=value*(1-value)*(1/(1-edge)**2+1/edge**2)
    return np.where(t<=0,0,np.where(t>=1,1,value)),np.where((t<=0)|(t>=1),0,speed)


def world(np, data, L, A, q, ratio):
    x,u,r,z,p,dp,h2,p2,h6,p6=data
    Q=dp/2-p*p
    du=-Q-u*u
    r1=-u*r;r2=(u*u-du)*r;z1=L*r*r;z2=-2*u*z1
    def frame(a,b,c):
        return np.stack(np.broadcast_arrays(a[:,None]+0*q,b[:,None]+0*q,c[:,None]+0*q),axis=-1)
    zero=0*r
    F=frame(r,zero,L*z);X=frame(r1,zero,z1);V=frame(zero,r,zero)
    XX=frame(r2,zero,z2);XV=frame(zero,r1,zero);VV=frame(-r,zero,zero)
    for m,h,dh,weight in [(2,h2,p2,A*(1-ratio)),(6,h6,p6,A*ratio)]:
        k=m-1/m
        a=r*h;da=r*(dh-u*h);dd=r*((u*u-du-m*m*Q)*h-2*u*dh)
        b=(u*h-dh/m**2)/L
        db=(u*dh-u*u*h)/L
        ddb=(-2*u*du*h+(du-u*u)*dh-u*m*m*Q*h)/L
        cc=np.cos(m*q)*weight;ss=np.sin(m*q)*weight
        def add(v,vr,vt,vz):
            v[...,0]+=vr;v[...,1]+=vt;v[...,2]+=vz
        for target,aa,bb in [(F,a,b),(X,da,db),(XX,dd,ddb)]:
            add(target,aa[:,None]*cc,-aa[:,None]*ss/m,bb[:,None]*cc)
        for target,aa,bb in [(V,a,b),(XV,da,db)]:
            add(target,-k*aa[:,None]*ss,0,-m*bb[:,None]*ss)
        add(VV,-m*k*a[:,None]*cc,-k*a[:,None]*ss,-m*m*b[:,None]*cc)
    return F,X,V,XX,XV,VV


def score(dot, np, world, body, data, L, A, nq, ratio):
    q=np.linspace(0,np.pi/2,nq)
    F,X,V,XX,XV,VV=world(data,L,A,q,ratio)
    norm=np.cross(V,X);det=dot(norm,norm)
    if det.min()<=0:
        raise ValueError("rank")
    N=norm/np.sqrt(det)[...,None]
    E,C,G=dot(X,X),dot(X,V),dot(V,V)
    i,j,k=-dot(N,XX),-dot(N,XV),-dot(N,VV)
    mean=(i*G+k*E-2*j*C)/(2*det)
    gauss=(i*k-j*j)/det
    curvature=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))
    index=np.unravel_index(np.argmax(curvature),curvature.shape)
    pole_k=abs(L/body.pe)+abs(3*A*(1-ratio)*body.pe*body.hp_ratio/L)
    maximum=max(float(curvature[index]),pole_k)
    radius=max(float(np.sqrt(dot(F,F).max())),L*body.zpole)
    D=2*radius
    t=np.array([.03,.06,.09,.12,.16,.21,.28,.38,.54,.75,1.0])
    supports=[]
    for vertical in t:
        extra=vertical-1
        val=(dot(F,N)+extra*F[...,2]*N[...,2])/(1+extra*N[...,2]**2)
        supports.append(min(float(val.min()),L*body.zpole))
    ib=int(np.argmax(supports))
    gminus=world(data,L,-A,q,ratio)
    E1=dot(gminus[1],gminus[1]);F1=dot(gminus[1],gminus[2]);G1=dot(gminus[2],gminus[2])
    gram=max(np.max(abs(E1/E-1)),np.max(abs(G1/G-1)),np.max(abs(F1-C)/np.sqrt(E*G)))
    return dict(L=L,A=A,c6_over_A=ratio,D=D,mark=2*A/D,curvature=maximum,
                curvature_x=float(data[0][index[0]]),curvature_q=float(q[index[1]]),
                pole_curvature=pole_k,focal_ratio=1/(maximum*D),
                support_ratio=float(supports[ib]/D),Wz=float(t[ib]),
                relative_endpoint_gram=float(gram))
