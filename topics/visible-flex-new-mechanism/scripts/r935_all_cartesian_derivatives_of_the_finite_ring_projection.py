"""Differentiate the finite full-ring projector in every clamped Cartesian coefficient."""
import numpy as np
from scipy.interpolate import BPoly
from scipy import sparse as sp
from r885_complete_named_scientific_operands import aid
from r933_two_positive_area_inverses_and_physical_pullback import periodic_inverse
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import quotient,target,B
from numpy.polynomial.legendre import leggauss


def generator(basis,y,p,ridx,axis):
    radial,angular,indices=basis.factors(y,p);n=len(indices);k=basis.count
    H=np.zeros((n,6,3,k))
    I=np.arange(n)[:,None]
    for j,(r,a) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        H[I,j,axis,indices]=radial[r][:,ridx,None]*angular[a]
    return H.reshape(*np.broadcast_shapes(np.shape(y),np.shape(p)),6,3,k)


def analytic_ring(six,edge,weights,phi,D):
    # Cartesian dot products in this holomorphic extension are bilinear. The square root
    # is the continuation of the positive real speed at the actual shell.
    inner=lambda a,b:np.sum(a*b,axis=-2)
    ext=lambda a:a[...,None,:]
    X,U,P,V,M,Q=np.moveaxis(six,2,0)
    l=np.sqrt(inner(P,P));T=P/ext(l);ly=inner(T,M)
    Tp=(Q-T*ext(inner(T,Q)))/ext(l);normal=M-T*ext(ly)
    s2=inner(normal,normal)/l-inner(Tp,V)
    e=edge[:,2];boundary=inner(edge[:,3],e/ext(np.sqrt(inner(e,e))))
    def primitive(h):
        v=np.einsum('ngj,g->nj',h,weights)
        return np.concatenate((np.zeros_like(v[:1]),np.cumsum(v,axis=0)))
    length=primitive(l);dlength=primitive(ly)
    ddlength=primitive(s2)+np.concatenate((boundary,boundary[:1]))-boundary[0]
    m,my,myy=[v[-1]/(2*np.pi) for v in (length,dlength,ddlength)]
    angle,angley,angleyy=quotient(length[:-1],dlength[:-1],ddlength[:-1],m,my,myy)
    integ=lambda h:np.einsum('ngcj,g->cj',h,weights)
    J0=integ(X*ext(l));J1=integ(U*ext(l)+X*ext(ly))
    J2=integ(V*ext(l)+2*U*ext(ly)+X*ext(s2)-P*ext(inner(T,V)))
    C=quotient(J0,J1,J2,2*np.pi*m,2*np.pi*my,2*np.pi*myy)
    a,ay,ayy=quotient(*D,m,my,myy)
    return np.stack((angle-phi[:,None],angley,angleyy)),np.stack((np.log(a),ay/a,ayy/a-(ay/a)**2)),np.stack(C)


class ProjectorColumns:
    def __init__(self,W,basis):
        self.W=W;self.basis=basis;self.settings=W.settings
        self.nodes=W.tables['knots'];self.modes=W.tables['modes']
        self.n=W.settings['panels'];self.gauss=W.settings['gauss']
        self.p=2*np.pi*np.arange(self.n)/self.n;h=2*np.pi/self.n
        u,w=leggauss(self.gauss);self.w=w*h/2
        self.pall=np.r_[self.p,(self.p[:,None]+(1+u)*h/2).ravel()]
        self.D=np.array(target(W.base,self.nodes)).T
        self.full=[]
        for i in range(0,len(self.nodes),6):
            block=W.parent.orbit(self.nodes[i:i+6,None],self.pall[None,:],0.)['six']
            self.full.extend(block)
        self.epsilon=1e-26

    def block(self,ridx,axis):
        bas=self.basis;k=bas.count
        jets=[[],[],[]];eps=self.epsilon
        for i,y in enumerate(self.nodes):
            H=generator(bas,np.full_like(self.pall,y),self.pall,ridx,axis)
            if not np.any(H):
                h=np.zeros((3,self.modes,k),complex);l=np.zeros((3,k));c=np.zeros((3,3,k))
            else:
                A=self.full[i][...,None]+1j*eps*H
                f=A[self.n:].reshape(self.n,self.gauss,6,3,k)
                aa,ll,cc=analytic_ring(f,A[:self.n],self.w,self.p,self.D[i])
                h=np.fft.rfft(aa.imag/eps,axis=1)[:,1:self.modes+1,:]/self.n
                l=ll.imag/eps;c=cc.imag/eps
            if y==0. or y==1. or (self.settings.get('exact_flat') and y>=B):
                # The finite physical projector sets both of these coefficients to zero here.
                h[:]=0.;l[:]=0.
            jets[0].append(h);jets[1].append(l);jets[2].append(c)
        return tuple(BPoly.from_derivatives(self.nodes,z) for z in jets)


def prepare(W,y,p):
    y,p=np.broadcast_arrays(y,p);shape=y.shape;y=y.ravel();p=p.ravel();F=W.tables
    ik=1j*np.arange(1,F['modes']+1)
    h,hy=(W.angle*F['chart'](y,nu=i) for i in (0,1))
    val=lambda a,b:2*np.real(np.einsum('nk,nk->n',a,b))
    def forward(theta):return theta+val(h,np.expm1(theta[:,None]*ik))
    theta=periodic_inverse(forward,p)
    hard=(y==0.)|(y==1.)
    if W.settings.get('exact_flat'):hard|=y>=B
    theta[hard]=p[hard]
    e=np.exp(theta[:,None]*ik);em=np.expm1(theta[:,None]*ik)
    Ap=1+val(h,e*ik);Ay=val(hy,em);Ayp=val(hy,e*ik);App=val(h,e*ik**2)
    Ap[hard]=1.;Ay[hard]=Ayp[hard]=App[hard]=0.
    if not np.isfinite(Ap).all() or min(Ap)<=0:raise ArithmeticError('singular projected chart')
    uy=-Ay/Ap;up=1/Ap
    raw=W.parent.orbit(y,theta,0.)['six']
    log,ly,lyy=[W.scale*F['scale'](y,nu=i) for i in range(3)]
    log[hard]=ly[hard]=lyy[hard]=0.
    a=np.exp(log);ay=a*ly;ayy=a*(lyy+ly**2)
    C,Cy,Cyy=[F['centroid'](y,nu=i) for i in range(3)]
    X,t,q,tt,tq,qq=raw.swapaxes(0,1);P=X-C
    E=lambda v:v[:,None]
    scaled=np.stack((C+E(a)*P,Cy+E(a)*(t-Cy)+E(ay)*P,E(a)*q,
                     Cyy+E(a)*(tt-Cyy)+2*E(ay)*(t-Cy)+E(ayy)*P,E(a)*tq+E(ay)*q,E(a)*qq),axis=1)
    scaled[hard]=raw[hard]
    return dict(shape=shape,y=y,p=p,theta=theta,ik=ik,e=e,em=em,Ap=Ap,Ay=Ay,Ayp=Ayp,App=App,
        uy=uy,up=up,raw=raw,scaled=scaled,a=a,ay=ay,ayy=ayy,C=C,Cy=Cy,Cyy=Cyy,hard=hard)


def variations(W,bas,state,idx,axis,tab,include_raw_gram=False):
    y=state['y'];u=state['theta'];ik=state['ik'];e=state['e'];em=state['em'];hard=state['hard']
    h,l,c=tab
    raw=state['raw'];X,t,q,tt,tq,qq=raw.swapaxes(0,1)
    C,Cy,Cyy=state['C'],state['Cy'],state['Cyy']
    a,ay,ayy=state['a'],state['ay'],state['ayy']
    Z,Zy,Zp,Zyy,Zyp,Zpp=generator(bas,y,u,idx,axis).swapaxes(0,1)
    dC,dCy,dCyy=[c(y,nu=j) for j in range(3)]
    dl,dly,dlyy=[W.scale*l(y,nu=j) for j in range(3)]
    dl[hard]=dly[hard]=dlyy[hard]=0.
    is2=lambda x:x[:,None,None]
    vec=lambda x:x[:,:,None]
    scl=lambda x:x[:,None,:]
    da=a[:,None]*dl;day=ay[:,None]*dl+a[:,None]*dly
    dayy=ayy[:,None]*dl+2*ay[:,None]*dly+a[:,None]*dlyy
    dz=dC+is2(a)*(Z-dC)+scl(da)*vec(X-C)
    dt=dCy+is2(a)*(Zy-dCy)+scl(da)*vec(t-Cy)+is2(ay)*(Z-dC)+scl(day)*vec(X-C)
    dq=is2(a)*Zp+scl(da)*vec(q)
    dtt=(dCyy+is2(a)*(Zyy-dCyy)+scl(da)*vec(tt-Cyy)+2*is2(ay)*(Zy-dCy)+
        2*scl(day)*vec(t-Cy)+is2(ayy)*(Z-dC)+scl(dayy)*vec(X-C))
    dtq=is2(a)*Zyp+scl(da)*vec(tq)+is2(ay)*Zp+scl(day)*vec(q)
    dqq=is2(a)*Zpp+scl(da)*vec(qq)
    physical=np.stack((dz,dt,dq,dtt,dtq,dqq),axis=1)
    if hard.any():physical[hard]=generator(bas,y[hard],u[hard],idx,axis)
    hh,hy=[W.angle*h(y,nu=i) for i in (0,1)]
    prod=lambda z,w:2*np.real(np.einsum('nmk,nm->nk',z,w))
    dA=prod(hh,em);dAy=prod(hy,em);dAp=prod(hh,e*ik)
    dA[hard]=dAy[hard]=dAp[hard]=0.
    Ap=state['Ap'][:,None];uy=state['uy'][:,None];up=state['up'][:,None]
    du=-dA/Ap
    dap=dAp+state['App'][:,None]*du
    duy=-(dAy+state['Ayp'][:,None]*du+uy*dap)/Ap
    dup=-up*dap/Ap
    Q=state['scaled'][:,2];tq=state['scaled'][:,4];qq=state['scaled'][:,5]
    pos=physical[:,0]+vec(Q)*scl(du)
    tang_theta=physical[:,2]+vec(qq)*scl(du)
    dt_fixed=physical[:,1]+vec(tq)*scl(du)+scl(uy)*tang_theta+vec(Q)*scl(duy)
    dp_fixed=scl(up)*tang_theta+vec(Q)*scl(dup)
    fixed=np.stack((pos,dt_fixed,dp_fixed),axis=1)
    if not include_raw_gram:return fixed,physical
    # The moving final angle is exactly A_q(y,theta). Its target still depends only on y.
    duy_raw=-(dAy+uy*dAp)/Ap;dup_raw=-up*dAp/Ap
    raw_t=physical[:,1]+scl(uy)*physical[:,2]+vec(Q)*scl(duy_raw)
    raw_p=scl(up)*physical[:,2]+vec(Q)*scl(dup_raw)
    return fixed,physical,np.stack((raw_t,raw_p),axis=1)


def geometry(s):
    t=s[:,1:3];h=s[:,3:];g=t@t.swapaxes(1,2)
    lg=np.linalg.inv(np.linalg.cholesky(g));gamma=np.linalg.solve(g,t@h.swapaxes(1,2)).swapaxes(1,2)
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    second=np.einsum('nac,nc->na',h,n)[:,[0,1,1,2]].reshape(-1,2,2)
    lam,U=np.linalg.eigh(lg@second@lg.swapaxes(1,2))
    return lam,np.einsum('nki,nkj->nij',U,lg),n,gamma


def curvature_column(state,geo,physical,j):
    k,V,N,gamma=geo;t=state['scaled'][:,1:3];v=V[:,j,:]
    a,b=v.T;w=np.stack((a*a,2*a*b,b*b),axis=1)
    th=np.einsum('ni,nic->nc',v,t)
    dh=physical[:,3:]-np.einsum('nha,nacj->nhcj',gamma,physical[:,1:3])
    return (np.einsum('nh,nhcj,nc->nj',w,dh,N)-
            2*k[:,j,None]*np.einsum('nc,na,nacj->nj',th,v,physical[:,1:3]))


def base_states(W,grids):
    states=[]
    for g in grids:
        s=prepare(W,g.y,g.p);s['geometry']=geometry(s['scaled'])
        s['g']=g
        states.append(s)
    return states
