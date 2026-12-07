"""Equal-area closed tori and their two-mark-preserving area-form registration."""
import json,time
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.optimize import brentq
from flint import arb,ctx
import rolled as M
f=M.f;R=M.R;V=M.V;L=f.L
RHO=f.r0;AMP=(f.P-RHO)/f.mu

def side_derivatives(x):
    angles=np.pi*np.asarray(x)/f.SIDE
    out=[f.EPS*np.sin(angles)**6]
    for n in range(1,5):
        out.append(f.EPS*sum(a*(k*np.pi/f.SIDE)**n*np.cos(k*angles+n*np.pi/2) for k,a in [(2,-15),(4,6),(6,-1)])/32)
    return out

def smooth_side(x):
    h,p,q,k,j=side_derivatives(x);sig=np.hypot(1,p);sp=p*q/sig
    return h,p,sig,sp,q/sig**2,k/sig**2-2*q*sp/sig**3
f.fixed_side=smooth_side

def framejet(v):
    v=np.asarray(v);half=V/2;z=np.mod(v,V);sg=np.where(z<half,1.,-1.)
    z=np.mod(z,half);side=z<=f.SIDE;s=z-f.SIDE;end=half-f.SIDE;e=f.SMOOTH;R0=f.BEND
    h,p,q,k,b=side_derivatives(np.where(side,z,0.))
    sig=np.hypot(1,p);sp=p*q/sig;spp=(q*q+p*k-sp**2)/sig
    a=np.clip(np.minimum(s,end-s)/e,0,1);ct=a**3*(10-15*a+6*a*a)
    j0=ct/R0;j1=np.where(s<end/2,1.,-1.)*30*a*a*(1-a)**2/(R0*e)
    j2=60*a*(1-a)*(1-2*a)/(R0*e**2)
    j=np.where(side,-q/sig**2,j0);jp=np.where(side,-k/sig**2+2*q*sp/sig**3,j1)
    jpp=np.where(side,-b/sig**2+4*k*sp/sig**3+2*q*spp/sig**3-6*q*sp**2/sig**4,j2)
    small=e/R0*a**4*(2.5-3*a+a*a)
    theta=np.where(s<e,small,np.where(s>end-e,np.pi-small,(s-e/2)/R0))
    az=np.where(side,np.arctan(p),-theta);tx=sg*np.cos(az);nx=-sg*np.sin(az)
    return (sig,sp,spp),(j,jp,jpp),(nx,j*tx,jp*tx-j*j*nx)

class Jet:
    """Value, first and second derivatives along the spine."""
    def __init__(self,x,y=0.,z=0.):self.x=x;self.y=y;self.z=z
    def __add__(self,g):
        if not isinstance(g,Jet):g=Jet(g)
        return Jet(self.x+g.x,self.y+g.y,self.z+g.z)
    __radd__=__add__
    def __neg__(self):return Jet(-self.x,-self.y,-self.z)
    def __sub__(self,g):return self+(-g)
    def __mul__(self,g):
        if not isinstance(g,Jet):g=Jet(g)
        return Jet(self.x*g.x,self.y*g.x+self.x*g.y,self.z*g.x+2*self.y*g.y+self.x*g.z)
    __rmul__=__mul__
    def __pow__(self,p):
        return Jet(self.x**p,p*self.x**(p-1)*self.y,p*self.x**(p-1)*self.z+p*(p-1)*self.x**(p-2)*self.y**2)
    def row(self):return np.stack([self.x,self.y,self.z])

def raw(v,u,a,angle):
    v,u=np.broadcast_arrays(v,u);grid=v.shape;v=v.ravel();u=u.ravel()
    c,T,A,Z,sig,sp,j,jp=M.spine(v);nx=np.cos(u);ny=np.sin(u);ex,ey=-ny,nx
    x=RHO*nx+AMP*nx**769/769;y=np.sign(ny)*(RHO*abs(ny)+AMP*f.integ(np.arctan2(abs(ny),abs(nx)),769))
    rho=RHO+AMP*nx**768;rtheta=-768*AMP*ny*nx**767
    k=1/rho;kp=-rtheta/rho**3;ct,st=np.cos(angle),np.sin(angle)
    x=x+a-R*nx;y=y-R*ny;B=1-R*k;pu=B*ex;qu=B*ey
    p2=-R*kp*ex-B*k*nx;q2=-R*kp*ey-B*k*ny;sc=lambda z,B:z[:,None]*B
    speed=sig+j*x
    core=np.stack([c+sc(x,A)+sc(y,Z),sc(speed,T),sc(pu,A)+sc(qu,Z),
                   sc(sp+jp*x,T)-sc(j*speed,A),sc(j*pu,T),sc(p2,A)+sc(q2,Z)],axis=1)
    norm=np.stack([sc(nx,A)+sc(ny,Z),sc(nx*j,T),sc(k*ex,A)+sc(k*ey,Z),
                   sc(nx*jp,T)-sc(nx*j*j,A),sc(k*ex*j,T),sc(kp*ex-k*k*nx,A)+sc(kp*ey-k*k*ny,Z)],axis=1)
    core[...,0]+=st*core[...,2];core[...,2]*=ct
    norm[...,2]=(norm[...,2]-st*norm[...,0])/ct
    d=np.linalg.norm(norm[:,0],axis=-1);N=norm[:,0]/d[:,None];W=np.empty_like(norm);W[:,0]=N
    dot=lambda a,b:np.sum(a*b,axis=-1)
    d1,d2=dot(N,norm[:,1]),dot(N,norm[:,2])
    W[:,1]=(norm[:,1]-sc(d1,N))/d[:,None];W[:,2]=(norm[:,2]-sc(d2,N))/d[:,None]
    for z,i,jj,di,dj in [(3,1,1,d1,d1),(4,1,2,d1,d2),(5,2,2,d2,d2)]:
        dij=dot(W[:,i],norm[:,jj])+dot(N,norm[:,z])
        W[:,z]=(norm[:,z]-sc(di,W[:,jj])-sc(dj,W[:,i])-sc(dij,N))/d[:,None]
    Y=core+R*W
    Y[:,5]=Y[:,5]*rho[:,None]**2+Y[:,2]*rtheta[:,None];Y[:,2]*=rho[:,None];Y[:,4]*=rho[:,None]
    return Y.reshape(grid+(6,3)),N.reshape(grid+(3,))

def density(v,u,a,beta):
    g,k,n=[Jet(*h) for h in framejet(v)]
    sn,cs=np.sin(u),np.cos(u);sb=np.sin(beta);cb=np.cos(beta)
    rbar=RHO-R+AMP*cs**768;xc=(RHO-R)*cs+AMP*cs**769/769
    h=Jet(1.)+n*(-2*sb*sn*cs)+(n*n+(-1.))*(sb*sb*cs*cs)
    weight=h**.5*rbar+h**(-1.)*(R*cb)
    delta=(Jet(1.)+n*(-2*sb*sn*cs))*h**(-1.)*(R*cb*rbar*cs)+h**(-1.5)*(R**2*cb**2*cs)
    return weight*(g+k*(xc+a))+k*delta

class Mass:
    def __init__(self,t,res):
        self.t=t;self.beta=.075*t;self.res=res
        angles=np.arange(res)*2*np.pi/res
        cs=np.cos(angles);sn=np.sin(angles)
        def ring_weight(eta):
            h=1-2*np.sin(self.beta)*eta[:,None]*cs*sn-np.sin(self.beta)**2*(1-eta[:,None]**2)*cs**2
            return 2*np.pi*np.mean((RHO-R+AMP*cs**768)*np.sqrt(h)+R*np.cos(self.beta)/h,axis=1)
        degree=20
        self.weight=Chebyshev.interpolate(ring_weight,degree)
        e=f.SMOOTH;half=V/2
        cuts=[0.,f.SIDE,f.SIDE+e,half-e,half]
        cuts=np.unique(np.r_[cuts,np.array(cuts)+half,np.linspace(0,V,49)])
        x,w=np.polynomial.legendre.leggauss(26)
        length=area=circ=0.
        for aa,bb in zip(cuts[:-1],cuts[1:]):
            p=aa+(x+1)*(bb-aa)/2;g,j,n=framejet(p);weight=self.weight(n[0]);factor=(bb-aa)/2
            length+=factor*w@g[0];area+=factor*w@(g[0]*weight);circ+=factor*w@(j[0]*weight)
        self.a=(L*length-area)/circ if t>0 else 0.;self.A=L*length;self.cuts=cuts
        self.coe=[];self.prefix=[0.]
        for aa,bb in zip(cuts[:-1],cuts[1:]):
            pol=Chebyshev.interpolate(lambda p:self.state(p)[0],28,[aa,bb]).integ(lbnd=aa)
            self.coe.append(pol);self.prefix.append(self.prefix[-1]+pol(bb))
        self.prefix=np.asarray(self.prefix)
        # Raw material labels advance from the initial top by exactly t*L/4.
        nx,ny=f.ring(0.,np.array([(1+t)*L/4]))[6:8];self.anchor=np.pi/2 if t==0 else (np.pi if t==1 else float(np.arctan2(ny[0],nx[0])%(2*np.pi)))
    def state(self,v):
        g,k,n=framejet(v);a=g[0]+self.a*k[0];b=self.weight(n[0])
        return a*b,(g[1]+self.a*k[1])*b+a*self.weight.deriv()(n[0])*n[1]
    def val(self,v):
        ix=np.clip(np.searchsorted(self.cuts,v,side='right')-1,0,len(self.coe)-1)
        return self.prefix[ix]+self.coe[ix](v)
    def inverse(self,m):
        ix=int(np.clip(np.searchsorted(self.prefix,m,side='right')-1,0,len(self.coe)-1))
        lo,hi=self.cuts[ix:ix+2];x=self.prefix[ix];p=self.coe[ix]
        if m<=x+2e-13:return lo
        if m>=self.prefix[ix+1]-2e-13:return hi
        return brentq(lambda v:x+p(v)-m,lo,hi,xtol=2e-14)

class Conditional:
    def __init__(self,mass,v):
        self.anchor=mass.anchor;self.n=mass.res;self.k=np.arange(1,self.n//2)
        self.angles=2*np.pi*np.arange(self.n)/self.n
        h=density(v,self.angles,mass.a,mass.beta)
        hm=Jet(np.mean(h.x)*2*np.pi,np.mean(h.y)*2*np.pi,np.mean(h.z)*2*np.pi)
        self.ft=np.fft.rfft((h*(hm**(-1))).row(),axis=-1)/self.n
        self.base=self.ft[:,0].real
        self.phase=np.exp(1j*self.k*self.anchor)
        self.antider=self.ft[:,1:-1]/(1j*self.k)
        self.agrid=self.anchor+np.arange(self.n+1)*2*np.pi/self.n
        # Sample the spectral primitive for a safe table-based starting bracket.
        sp=np.zeros(self.n//2+1,complex);sp[1:-1]=self.antider[0]*self.phase
        vals=np.fft.irfft(sp,n=self.n)*self.n
        self.lookup=self.base[0]*(self.agrid-self.anchor)+np.r_[vals,vals[0]]-vals[0]
        assert np.min(np.diff(self.lookup))>0
    def eval(self,x):
        dx=np.asarray(x)-self.anchor
        ph=np.exp(1j*np.outer(self.k,x))
        h=self.base[:,None]+2*(self.ft[:,1:-1]@ph).real
        H=self.base[:,None]*dx+2*(self.antider@(ph-self.phase[:,None])).real
        hp=2*((self.ft[0,1:-1]*(1j*self.k))@ph).real
        return H,h,hp
    def inverse(self,z):
        x=np.interp(z,self.lookup,self.agrid)
        for i in range(4):
            H,h,hp=self.eval(x);x+=(z-H[0])/h[0]
        H,h,hp=self.eval(x)
        assert np.max(abs(H[0]-z))<2e-11
        return x,H,h,hp

def registered(zero,cur,v,theta):
    theta=zero.anchor+np.mod(np.asarray(theta)-zero.anchor,2*np.pi)
    Vv=cur.inverse(zero.val(v))
    m0,d0=zero.state(v);mt,dt=cur.state(Vv);vp=m0/mt;vpp=(d0-dt*vp**2)/mt
    c0=Conditional(zero,v);c1=Conditional(cur,Vv);H0,h0,hp0=c0.eval(theta)
    th,H,h,hp=c1.inverse(H0[0]);us=(H0[1]-H[1]*vp)/h[0];ut=h0[0]/h[0]
    uss=(H0[2]-H[2]*vp**2-H[1]*vpp-2*h[1]*vp*us-hp*us**2)/h[0]
    ust=(h0[1]-h[1]*vp*ut-hp*us*ut)/h[0]
    utt=(hp0-hp*ut**2)/h[0]
    W,N=raw(np.full_like(th,Vv),th,cur.a,cur.beta);Y=W.copy()
    def scale(s,z):return np.asarray(s)[...,None]*z
    Y[:,1]=vp*W[:,1]+scale(us,W[:,2]);Y[:,2]=scale(ut,W[:,2])
    Y[:,3]=vp**2*W[:,3]+scale(2*vp*us,W[:,4])+scale(us**2,W[:,5])+vpp*W[:,1]+scale(uss,W[:,2])
    Y[:,4]=scale(vp*ut,W[:,4])+scale(us*ut,W[:,5])+scale(ust,W[:,2]);Y[:,5]=scale(ut**2,W[:,5])+scale(utt,W[:,2])
    return Y,N,th,Vv

def proof():
    ctx.prec=144;a=arb;pi=a.pi();rad=a(994)/1000;eye=a(1);S=a(36)/100;e=a(3)/100000;rr=a(2148)/1000
    old=f.proof();eps=a(75)/1000;sb=eps.sin();cb=eps.cos();sb2=sb**2
    # New sin^6 ripple: |6 sin^5 cos| <= 3, signed and absolute second derivatives <=6.
    dn=3*pi*e/S;kc=6*e*(pi/S)**2
    assert dn<4*pi*e/S and kc<1/rr
    assert 4*e/a('.4')**2+2*dn*(1+2*e/a('.4'))/a('.4')<1/a(40)
    ell=a('.401');assert kc*(ell/(2*rr*(ell/(2*rr)).sin()))**2<1/a(40)
    # H=1-b+h with signs paired. b+h^2<=sin(beta)^2, |h|<=sin(beta).
    # sqrt pair is at most 1 and at least 1-b/2-(b^2+h^2)/(8(1-s-s²)^(3/2)).
    sq=eye/2+(eye+sb2)/(8*(eye-sb-sb2)**(a(3)/2))
    # c/H pair averaged equals c/(1-b-h²/(1-b)).
    # c/(1-s²/(1-s²))-1 <= .53 s² follows from c<=1-s²/2.
    invlo=1/(1+cb);invhi=(eye/(1-sb2)-eye/2)/(1-sb2/(1-sb2))
    D=a('.66');assert max(sq.upper(),invlo.upper(),invhi.upper())<D
    Lc=2*(pi*rr+a('.0001')+S)*(1+dn**2).sqrt()
    shift=Lc*D*sb2/(2*pi*(1-D*sb2))
    ri=a('2.1201');xc=a('1.10340111')-rad
    core=(ri-shift-xc)*cb**2
    peak=a('4.18765550')-rad
    capx=rr+S/2-a('.0002')-shift
    end=2*((capx+sb*peak)**2+(cb*peak)**2).sqrt()+2*rad
    mat=a('4.18765550')-a('1.10340111');image=(end-a('9.903370'))/2
    assert core>2*rad and image>a('.127') and mat>a('3.084')
    return dict(sqrt_const_upper=float(sq.upper()),reciprocal_lower_const=float(invlo.upper()),reciprocal_upper_const=float(invhi.upper()),
               shift_abs_upper=float(shift.upper()),source_exterior_reach_lower=float(core.lower()),reach=.994,initial_diameter_upper=old['initial_diameter_upper'],
               terminal_diameter_lower=float(end.lower()),terminal_image_lower=float(image.lower()),terminal_marks_lower=float(mat.lower()))

def run(nres,nv,nu,compare=False):
    v0=np.unique(M.layout(nv,8,.237)[0][:,0])
    theta=np.pi/2+2*np.pi*(np.arange(nu)+.249)/nu;theta=np.unique(np.r_[theta,np.pi/2,3*np.pi/2])
    zero=Mass(0.,nres);base=np.array([raw(np.full_like(theta,v),theta,0,0)[0] for v in v0])
    T0=base[:,:,1:3];G0=T0@T0.swapaxes(-1,-2);iv=np.linalg.inv(np.linalg.cholesky(G0))
    rows=[];fields=[];norms=[];anchors=[]
    phases=[0.,.37,1.] if compare else np.linspace(0,1,9)
    for t in phases:
        cur=Mass(float(t),nres);out=[registered(zero,cur,v,theta) for v in v0]
        Y=np.array([x[0] for x in out]);N=np.array([x[1] for x in out]);T=Y[:,:,1:3];G=T@T.swapaxes(-1,-2)
        relative=iv@G@iv.swapaxes(-1,-2);E=np.linalg.eigvalsh(relative);ratio=np.linalg.det(relative)
        ii=-np.einsum('...j,...ij->...i',N,Y[:,:,3:]);II=ii[:,:,[0,1,1,2]].reshape(G.shape)
        kk=np.linalg.eigvals(np.linalg.solve(G,II)).real
        mi=[np.argmin(abs(theta-z)) for z in (np.pi/2,3*np.pi/2)]
        rows.append(dict(t=float(t),shift=cur.a,total=cur.A,area_quadrature_error=float(cur.prefix[-1]-zero.prefix[-1]),
                     det_rel_error=float(np.max(abs(ratio-1))),eig_min=float(E.min()),eig_max=float(E.max()),max_curvature=float(abs(kk).max()),
                     marked_chord=float(np.linalg.norm(Y[0,mi[0],0]-Y[0,mi[1],0])),anchor_errors=[float(out[0][3]),float(np.max(abs(out[0][2][mi]-cur.anchor-np.array([0,np.pi]))))]))
        fields.append(Y);norms.append(N);anchors.append(np.stack([x[2] for x in out]))
        print('ACTUAL_EQUAL_AREA_TORUS',nres,rows[-1],flush=True)
    return v0,theta,np.array(fields),np.array(norms),np.array(anchors),rows

def common_center(W):
    """Exact candidate enumeration for the finite time set in the determinant-one SPD hyperbolic plane."""
    from itertools import combinations
    T=W[...,1:3,:];G=T@T.swapaxes(-1,-2);iv=np.linalg.inv(np.linalg.cholesky(G[0]))
    G=iv[None]@G@iv.swapaxes(-1,-2)[None];det=np.linalg.det(G)
    G=G/np.sqrt(det)[...,None,None]
    B=np.stack([(G[...,0,0]+G[...,1,1])/2,(G[...,0,0]-G[...,1,1])/2,G[...,0,1]],axis=-1)
    shape=B.shape[1:-1];B=B.reshape(len(B),-1,3);J=np.array([1.,-1.,-1.]);best=np.full(B.shape[1],np.inf);cent=np.zeros_like(B[0]);pairbest=np.full_like(best,np.inf)
    def test(q):
        norm=np.sum(q*q*J,axis=-1);valid=norm>1e-16
        q=q/np.sqrt(np.maximum(norm,1e-16))[:,None]
        q*=np.where(q[:,0]<0.,-1.,1.)[:,None]
        radius=np.max(np.einsum('tpi,pi->tp',B,q*J),axis=0)
        active=valid&(radius<best);best[active]=radius[active];cent[active]=q[active]
    for a,b in combinations(B,2):test(a+b)
    pairbest[:]=best
    for a,b,c in combinations(B,3):test(np.cross(a-b,a-c)*J)
    radius=np.arccosh(np.maximum(1.,best))
    return dict(max_log=float(radius.max()),max_relative=float(np.tanh(radius).max()),largest_timepair_candidate_improvement=float((pairbest-best).max())),cent.reshape(shape+(3,))
def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    directed=proof()
    print('ALL_PHASES_EQUAL_AREA_TORUS_DIRECTED',json.dumps(directed),flush=True)
    v,th,W,N,A,rows=run(768,55,84)
    zero=Mass(0.,768);cur=Mass(.37,768);fds=[]
    for p in (.031,.171,.271,.745,3.41):
        t=np.array([1.72,2.38,3.65,5.17,6.44,7.45]);h=8e-6
        w=registered(zero,cur,p,t)[0]
        for i,(dp,du) in enumerate(((h,0),(0,h))):
            a=registered(zero,cur,p+dp,t+du)[0];b=registered(zero,cur,p-dp,t-du)[0]
            inds=([(0,1),(1,3),(2,4)] if i==0 else [(0,2),(1,4),(2,5)])
            for l,j in inds:fds.append(float(np.max(abs((a[:,l]-b[:,l])/(2*h)-w[:,j]))))
    comp=[]
    for ph in (0.,.37,1.):
        ca=Mass(ph,384);cb=Mass(ph,1024);za=Mass(0.,384);zb=Mass(0.,1024)
        held=np.array([1.577,2.17,2.89,4.04,5.71,7.55]);err=[]
        for p in (.091,.219,.35997,.360038,1.1,7.329,10.2):
            a=registered(za,ca,p,held)[0];b=registered(zb,cb,p,held)[0];err.append(np.max(abs(a-b),axis=(0,2)))
        comp.append(dict(t=ph,six=np.max(err,axis=0).tolist(),a_change=abs(ca.a-cb.a)))
    assert max(row['det_rel_error'] for row in rows)<1e-7
    print('EQUAL_AREA_TORUS_FINAL',json.dumps(dict(directed=directed,terminal=rows[-1],FD=max(fds),cross=comp,seconds=time.monotonic()-tic)),flush=True)
    common,C=common_center(W);print('FINITE_OPTIMAL_COMMON_GRAM',json.dumps(common),flush=True)
    np.savez_compressed(out/'complete-pointwise-equal-area-thick-visible-torus.npz',v=v,theta=th,six=W,outward=N,physical_normal_angle=A,common_lorentz=C,t=np.linspace(0,1,9))
    (out/'summary.json').write_text(json.dumps(dict(directed=directed,rows=rows,common=common,fd=fds,cross=comp,seconds=time.monotonic()-tic),indent=2)+'\n')
if __name__=='__main__':main()
