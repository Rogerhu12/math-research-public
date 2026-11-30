"""Solve the radial and mixed metric equations on the entire circular comparison, including the horizontal end."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq

from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,B
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table


def product(a,b):
    return np.sum(a*b,axis=-1)


def radial_basis(y,edges):
    # Three open-end coefficients are omitted at each side. All retained cubic fields are genuinely C2 there.
    knots=np.r_[np.repeat(edges[0],3),edges,np.repeat(edges[-1],3)]
    n=len(knots)-4
    S=BSpline(knots,np.eye(n)[:,3:-3],3,extrapolate=False)
    return [S(y,nu=d) for d in (0,1,2)]


def metric_frame(F,y):
    D,Dy,Dyy,m,my=F.radial_data(y)
    d=Dy/m
    b=np.zeros_like(y)
    waist=y<=A
    b[waist]=np.sqrt(1-d[waist]**2)
    turn=(y>A)&(y<B)
    u=(B-y[turn])/(B-A)
    b[turn]=-F.metric_turn(u,1)[:,1]/((B-A)*m[turn])
    if not np.isfinite(b).all() or np.max(abs(d*d+b*b-1))>1.e-8:
        raise ValueError('circular comparison and the actual frozen signed turn disagree')
    return D,Dy,Dyy,m,my,d,b


def quartic(T,Z,weights,maximum):
    R=T@T.swapaxes(-1,-2)-np.eye(2)
    L=T@Z.swapaxes(-1,-2)+Z@T.swapaxes(-1,-2)
    Q=Z@Z.swapaxes(-1,-2)
    def pairing(P,Q):return float(np.einsum('s,spij,spij->',weights,P,Q)/T.shape[1])
    coefficient=[pairing(R,L),pairing(L,L)+2*pairing(R,Q),3*pairing(L,Q),2*pairing(Q,Q)]
    root=np.roots(coefficient[::-1]);choices=[0.,-maximum,maximum]
    choices.extend(float(z.real) for z in root if abs(z.imag)<1.e-8*(1+abs(z.real)) and abs(z.real)<=maximum)
    def energy(a):
        H=R+a*L+a*a*Q;return pairing(H,H)
    a=min(choices,key=energy)
    return a,dict(half_stationarity_ascending=coefficient,scales=choices,before=energy(0.),after=energy(a),
                  max_component_before=np.max(abs(R),axis=(0,1)).tolist(),
                  max_component_after=np.max(abs(R+a*L+a*a*Q),axis=(0,1)).tolist())


class ShoulderResponse:
    def __init__(self,W,cfg):
        self.W=W;self.cfg=cfg;F=W.base;self._solutions={}
        p=2*np.pi*np.arange(cfg['angles'])/cfg['angles']
        if len(p)%2!=1 or 2*cfg['modes']+3>len(p):raise ValueError('insufficient registered longitude resolution')
        # Include actual turn boundaries as integration knots of the frozen metric.
        e=np.unique(np.r_[np.linspace(0.,A,cfg['core_knots']),np.linspace(A,B,cfg['shoulder_knots'])])
        turnnodes=np.array(B-(B-A)*F.metric_turn.u,copy=True)
        turnnodes[0],turnnodes[-1]=B,A
        anchored=list(turnnodes)+[0.]
        for point in np.r_[np.linspace(0.,A,cfg['radial_nodes']),e,cfg.get('witness_radii',[])]:
            if 0<point<B and all(abs(point-r)>1.e-12 for r in anchored):anchored.append(float(point))
        self.y=y=np.array(sorted(anchored));self.p=p
        self.rb=radial_basis(y,e)
        self.D,Dy,Dyy,self.m,self.my,self.d,self.b=metric_frame(F,y)
        D=self.D[:,None];self.weights=np.gradient(y)*self.m*self.D;self.weights/=self.weights.sum()
        py,pp=np.meshgrid(y,p,indexing='ij')
        X=W.orbit(py,pp,0.)['six'];self.X=X
        Xy,Xp,Xyy,Xyp,Xpp=[X[:,:,i] for i in (1,2,3,4,5)]
        Xs=Xy/self.m[:,None,None]
        self.T=np.stack((Xs,Xp/D[:,:,None]),axis=2)
        self.j=1j*np.arange(cfg['modes']+1);self.z=np.array([0.,0.,1.])
        Q=np.exp(p[:,None]*self.j)
        self.Q=Q*np.where(self.j==0,1.,2.)[None,:]
        self.n=np.column_stack((np.cos(p),np.sin(p),np.zeros_like(p)))
        self.t=np.column_stack((-np.sin(p),np.cos(p),np.zeros_like(p)))
        def modes(v):return np.fft.rfft(v,axis=1)[:,:len(self.j)]/len(p)
        G=modes(product(Xp,Xp)/2);Gy=modes(product(Xp,Xyp))
        Gyy=modes(product(Xyp,Xyp)-product(Xpp,Xyy))+self.j*modes(product(Xp,Xyy))
        self.A=modes((1-product(Xs,Xs))/2)
        self.B=modes(-product(Xs,Xp))
        d=Dy[:,None];dd=Dyy[:,None]
        C=-G/D;C[:,0]+=D[:,0]/2
        Cy=-Gy/D+d*G/D**2;Cy[:,0]+=d[:,0]/2
        Cyy=-Gyy/D+2*d*Gy/D**2+dd*G/D**2-2*d*d*G/D**3;Cyy[:,0]+=dd[:,0]/2
        # The admissible clamped input uses the two common nodal jets at its physical endpoints.
        # Record the finite endpoint replacement separately from the metric forcing at the other nodes.
        self.C=np.stack((C,Cy,Cyy),axis=1)
        self.edge_sources=np.max(abs(self.C[[0,-1]]),axis=2).tolist()
        self.C[[0,-1]]=0.
        R1=self.d[:,None,None]*self.n+self.b[:,None,None]*self.z
        R2=np.broadcast_to(self.t,R1.shape);self.ft=np.stack((R1,R2),axis=2)
        cov=np.einsum('i,ipjk,ipjh->kh',self.weights,self.ft,self.T)
        u,sv,vh=np.linalg.svd(cov);u[:,-1]*=np.sign(np.linalg.det(u@vh))
        self.R=u@vh;self.sv=sv

    def coefficients(self,ridge):
        if ridge in self._solutions:return self._solutions[ridge]
        N,Ny,Nyy=self.rb;sN=Ny/self.m[:,None]
        sqrtw=np.sqrt(self.weights)
        reg=np.sqrt(ridge)*sqrtw[:,None]*(Nyy-self.my[:,None]*sN)/self.m[:,None]**2
        reg0=np.sqrt(ridge)*sqrtw[:,None]*N
        C,Cy,Cyy=self.C.transpose(1,0,2);d=self.d[:,None];b=self.b[:,None];D=self.D[:,None]
        nv=N.shape[1];v=[];w=[];res=[]
        zero=np.zeros_like(N)
        for jj,j in enumerate(self.j):
            # Both rows remain polynomial in the signed vertical speed where it tends to zero at the horizontal end.
            E=2*np.concatenate((-j*d*sN,b*sN),axis=1)
            mix=np.sqrt(2)*np.concatenate((sN-d*(j*j+1)*N/D,j*b*N/D),axis=1)
            M=np.concatenate((sqrtw[:,None]*E,sqrtw[:,None]*mix,
                              np.hstack((reg,zero)),np.hstack((zero,reg)),
                              np.hstack((reg0,zero)),np.hstack((zero,reg0))))
            rhs=np.r_[2*sqrtw*(self.A[:,jj]-self.d*Cy[:,jj]/self.m),
                      np.sqrt(2)*sqrtw*(self.B[:,jj]-self.d*j*C[:,jj])/self.D,np.zeros(4*len(N))]
            a,_,rank,singular=lstsq(M,rhs,lapack_driver='gelsd')
            v.append(a[:nv]);w.append(a[nv:])
            ev=E@a-rhs[:len(N)]/sqrtw
            fv=mix@a-rhs[len(N):2*len(N)]/sqrtw
            res.append(dict(j=jj,radial_row_max=float(np.max(abs(ev))),mixed_row_max=float(np.max(abs(fv))),
                       rank=int(rank),number_columns=len(a),smallest_singular=float(singular[-1])))
        V=np.stack(v,axis=1);W=np.stack(w,axis=1)
        result=np.stack([r@V for r in self.rb],axis=1),np.stack([r@W for r in self.rb],axis=1),res
        self._solutions[ridge]=result
        return result

    def vector(self,u,v,w):
        return ((u@self.Q.T).real[:,:,None]*self.n+(v@self.Q.T).real[:,:,None]*self.t+
                (w@self.Q.T).real[:,:,None]*self.z)

    def stage(self,ridge,aligned=True):
        v,w,res=self.coefficients(ridge);u=self.C-self.j*v
        displacement=np.stack([self.vector(u[:,i],v[:,i],w[:,i]) for i in (0,1,2)],axis=1)
        pp=self.vector(self.j*u[:,0]-v[:,0],self.j*v[:,0]+u[:,0],self.j*w[:,0])
        rot=self.R if aligned else np.eye(3);displacement=displacement@rot;pp=pp@rot
        Z=np.stack((displacement[:,1]/self.m[:,None,None],pp/self.D[:,None,None]),axis=2)
        cap=min(self.cfg['maximum_scale'],self.cfg['maximum_motion']/max(1.e-14,float(np.max(np.linalg.norm(displacement[:,0],axis=-1)))))
        scale,finite=quartic(self.T,Z,self.weights,cap)
        table=Table.from_grid(self.y,scale*displacement)
        return table,np.zeros(self.W.basis.count),dict(method='entire shoulder coupled Fourier boundary equations '+str(ridge)+' '+str(aligned),
                finite_actual=finite,full_signed_speed_range=[float(self.b.min()),float(self.b.max())],
                zero_vertical_speed_nodes=int(np.count_nonzero(self.b==0)),hard_source_trace_debit=self.edge_sources,
                initial_and_terminal_all_xyz_radial_debits=np.max(abs(displacement[[0,-1]]),axis=(2,3)).tolist(),
                singular_modes=res,spatial_scale=scale,rotation=rot.tolist(),frame_singular_values=self.sv.tolist(),
                shell_reach_checked_in_this_unit=False)
