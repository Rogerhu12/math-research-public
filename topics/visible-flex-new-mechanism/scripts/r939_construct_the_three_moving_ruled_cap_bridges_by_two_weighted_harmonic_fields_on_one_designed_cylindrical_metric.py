"""Two weighted harmonic fields on the actual three cap-to-waist annuli and their held material layout."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial import cKDTree
import r939_restore_the_three_ruled_polar_belts_and_fit_their_complete_joining_surfaces_to_local_curvature_and_cross_time_registered_chords as original
g=original.join.g
ord_jet=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def cylindrical(W):
    a=W[...,0]+1j*W[...,1];first=a[1:3]/a[0]
    th=np.stack((np.angle(a[0]),first[0].imag,first[1].imag,
                 (a[3]/a[0]-first[0]**2).imag,(a[4]/a[0]-first[0]*first[1]).imag,
                 (a[5]/a[0]-first[1]**2).imag))
    h=g.Jet.array(W[...,0]);j=g.Jet.array(W[...,1]);rad=(h*h+j*j).power(.5)
    return rad,g.Jet.array(th),g.Jet.array(W[...,2])


class Basis:
    def __init__(self,s,u,L,ctl,modes,clamp):
        x0=.021 if clamp else 0.;x1=1.-x0
        q=(s[:,0]/L-x0)/(x1-x0);v=np.clip(q,0,1)
        knots=np.r_[np.zeros(5),np.linspace(0,1,ctl-4),np.ones(5)]
        trim=3 if clamp else 1
        spl=BSpline(knots,np.eye(ctl)[:,trim:-trim],5)
        ds=[spl(v,nu=k)/(L*(x1-x0))**k for k in range(3)]
        for a in ds:a[(q<0)|(q>1)]=0.
        phi=u[0]
        ang=[]
        for n in range(3):
            col=[np.ones(len(phi)) if n==0 else np.zeros(len(phi))]
            for m in range(1,modes+1):
                col.extend((m**n*np.cos(m*phi+n*np.pi/2),m**n*np.sin(m*phi+n*np.pi/2)))
            ang.append(np.asarray(col).T)
        self.shape=s.shape
        self.data=[np.einsum('ia,jb->ijab',ds[k],ang[j]).reshape(s.size,-1) for k,j in ord_jet]
        spacing=np.diff(s[:,0]);wt=np.r_[spacing[0],spacing[1:]+spacing[:-1],spacing[-1]]/2
        self.w=(np.broadcast_to(wt[:,None],s.shape)*2*np.pi/s.shape[1]).ravel()

    def solve(self,Q,f,vertical):
        a,b=self.data[1:3];W=self.w
        y=f.a[1:3].reshape(2,-1);M=Q.reshape(-1,2,2)
        v=M[:,0,0,None]*a+M[:,0,1,None]*b;w=M[:,1,0,None]*a+M[:,1,1,None]*b
        K=a.T@(W[:,None]*v)+b.T@(W[:,None]*w)
        rhs=-(v.T@(W*y[0])+w.T@(W*y[1]))
        fac=cho_factor((K+K.T)/2,check_finite=True)
        coeff=cho_solve(fac,rhs)
        extra={}
        if vertical:
            # Strictly unit Dirichlet height on the upper rim, zero below.
            height=np.ones(len(W))/vertical
            q0=cho_solve(fac,-v.T@(W*height))
            u=height+a@q0;du=b@q0
            cap=float(np.dot(W,u*(M[:,0,0]*u+M[:,0,1]*du)+du*(M[:,0,1]*u+M[:,1,1]*du)))
            z=y[0]+a@coeff;zu=y[1]+b@coeff
            flux=float(W@(u*(M[:,0,0]*z+M[:,0,1]*zu)+du*(M[:,0,1]*z+M[:,1,1]*zu)))
            extra=dict(capacity=cap,total_flux=flux,free_height_period_shift=float((2*np.pi-flux)/cap))
        return coeff,extra

    def field(self,c):
        return g.Jet.array(np.stack([(d@c).reshape(self.shape) for d in self.data]))


def nonnegative_majorant(x,width):
    # Compact smoothing of max(x,0) by the normalized even density 3(1-t^2)/4 on [-1,1].
    safe=np.maximum(width,1e-30);u=np.clip(x/safe,-1.,1.)
    v=safe*(.1875+.5*u+.375*u*u-.0625*u**4)
    return np.where(x<=-width,0.,np.where(x>=width,x,v))


def data(worlds,s,u,L,bend):
    rr=[];th=[];zz=[]
    for W in worlds:
        a,b,c=cylindrical(W);rr.append(a);th.append(b);zz.append(c)
    avg=(rr[0]+rr[1]+rr[2])*(1/3)
    B=original.preceding.bump(s,L)
    rr=[x+B*bend*(avg-x) for x in rr]
    G=(original.metric(worlds[0])+original.metric(worlds[-1]))/2
    scale=np.linalg.inv(G);inflation=1.+np.zeros(s.shape)
    for radius in rr:
        v=np.moveaxis(radius.a[1:3],0,-1)
        e=np.einsum('...i,...ij,...j->...',v,scale,v)
        inflation+=nonnegative_majorant((1.+.055*B.a[0])*e-1.,.008*B.a[0])
    G=G*inflation[...,None,None]
    K=[];forms=[];minimum=[]
    for R in rr:
        d=np.moveaxis(R.a[1:3],0,-1);k=G-d[...,None]*d[...,None,:]
        val=np.linalg.eigvalsh(k)[...,0]
        minimum.append(float(val.min()))
        if min(val.ravel())<1e-10:raise ValueError('A radial covector saturated the observed metric')
        Q=np.linalg.inv(k)*np.sqrt(np.linalg.det(k))[...,None,None]
        K.append(k);forms.append((Q/R.a[0,...,None,None],Q*R.a[0,...,None,None]))
    return rr,th,zz,G,K,forms,dict(maximum_metric_inflation=float(inflation.max()),minimum_remainder_eigenvalues=minimum,
               boundary_inflation=float(max(inflation[0].max(),inflation[-1].max())-1))


def harmonic_diagnostics(R,T,Z,k,A,xyz,G):
    y=np.moveaxis(Z.a[1:3],0,-1);omega=np.einsum('...ij,...j->...i',A,y)
    o=np.stack((-omega[...,1],omega[...,0]),axis=-1)
    dd=np.moveaxis(T.a[1:3],0,-1)-o
    ki=np.linalg.inv(k);norm=np.einsum('...i,...ij,...j->...',y,ki,y)
    C=np.linalg.inv(np.linalg.cholesky(G));v=np.linalg.eigvalsh(C@original.metric(xyz)@np.swapaxes(C,-1,-2))
    curl_norm=R.a[0]*np.sqrt(np.maximum(0,np.einsum('...i,...ij,...j->...',dd,ki,dd)))
    return dict(unit_height_density=[float(norm.min()),float(norm.max())],
       conjugacy_peak=float(curl_norm.max()),conjugacy_rms=float(np.sqrt(np.mean(curl_norm**2))),
       marked_boundary_flux_error=[float(abs(dd[j,:,1]).max()) for j in (0,-1)],
       full_relative_spectrum=[float(v[...,0].min()),float(v[...,1].max())],
       full_relative_peak=float(abs(v-1).max()))


def cart(R,T,Z):
    return np.stack(((R*T.cos()).a,(R*T.sin()).a,Z.a),axis=-1)


def metrics(W,h,rad):
    F=W.reshape(6,-1,3);budget=original.S.parent.diam.Budget(F,None,h,0)
    a=abs(budget.k);n=int(np.argmax(a))//2
    return dict(diameter=budget.D,peak=float(a.max()),peak_site=int(n),
                balls=budget.balls(rad)[0],actual_R=float(np.linalg.norm(F[0],axis=1).max()))
