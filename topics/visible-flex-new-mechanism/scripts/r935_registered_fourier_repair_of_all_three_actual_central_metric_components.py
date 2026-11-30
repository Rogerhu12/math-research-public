"""Produce a single Cartesian response to all three measured central metric components using two-jets of the actual shell."""
import numpy as np
from scipy.interpolate import BPoly,CubicHermiteSpline
from scipy.integrate import solve_ivp

from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import B,clock
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table,controls


def dot(a,b):
    return np.sum(a*b,axis=-1)


class CentralResidual:
    def __init__(self,heat):
        self.heat=heat;c=heat.cfg;W=heat.W;join=c['join']
        self.y=np.linspace(0.,join,c['radial_panels']+1);self.s,self.m,self.my=clock(self.y)
        self.k=np.arange(c['correct_modes']+1);p=heat.angles;self.p=p
        self.q=np.exp(1j*p[:,None]*self.k)
        self.j=1j*self.k;self.mult=np.where(self.k==0,1.,2.)
        y,pp=np.meshgrid(self.y,p,indexing='ij');Y=W.orbit(y,pp,0.)['six'];self.old=Y
        m=self.m[:,None,None];my=self.my[:,None,None]
        Xs=Y[:,:,1]/m;Xp=Y[:,:,2];Xss=(Y[:,:,3]-my*Xs)/m**2
        Xsp=Y[:,:,4]/m;Xpp=Y[:,:,5]
        D,d,dd,z,zs=np.asarray([heat.material(s) for s in self.s]).T
        def spec(f):
            return np.fft.rfft(f,axis=1)[:,:len(self.k)]/len(p)
        G=spec(.5*dot(Xp,Xp));Gs=spec(dot(Xp,Xsp))
        Gss=spec(dot(Xsp,Xsp)-dot(Xpp,Xss))+self.j*spec(dot(Xp,Xss))
        A=spec((1-dot(Xs,Xs))/2);As=spec(-dot(Xs,Xss))
        mix=spec(-dot(Xs,Xp));mixs=spec(-dot(Xss,Xp)-dot(Xs,Xsp))
        D,d,dd=D[:,None],d[:,None],dd[:,None]
        C=-G/D;C[:,0]+=D[:,0]/2
        Cs=-Gs/D+d*G/D**2;Cs[:,0]+=d[:,0]/2
        Css=-Gss/D+2*d*Gs/D**2+dd*G/D**2-2*d*d*G/D**3;Css[:,0]+=dd[:,0]/2
        self.A=CubicHermiteSpline(self.s,A,As)
        self.mix=CubicHermiteSpline(self.s,mix,mixs)
        self.C=BPoly.from_derivatives(self.s,[list(v) for v in zip(C,Cs,Css,strict=True)])
        a=p+heat.anchor;self.up=np.array([0.,0.,1.])
        self.N=np.column_stack((np.cos(a),np.sin(a),np.zeros_like(a)))
        self.T=np.column_stack((-np.sin(a),np.cos(a),np.zeros_like(a)))
        Ty=d[:,:,None]*self.N+z[:,None,None]*self.up
        Tp=np.broadcast_to(self.T,Ty.shape);self.ref=np.stack((Ty,Tp),axis=2)
        self.tangent=np.stack((Xs,Xp/D[:,:,None]),axis=2)
        weight=np.gradient(self.s)*D[:,0];self.weights=weight/weight.sum()
        Cmat=np.einsum('s,spki,spkj->ij',self.weights,self.ref,self.tangent)
        u,sig,vh=np.linalg.svd(Cmat);u[:,-1]*=np.sign(np.linalg.det(u@vh));self.rotation=u@vh
        self.initial_jets=dict(angular_source=np.max(abs(C[0])).item(),angular_first=np.max(abs(Cs[0])).item(),
                               angular_second=np.max(abs(Css[0])).item(),orthogonal_alignment_singular=sig.tolist())
        # The mean-angle equation enforces exact periodicity of the vertical component.
        v0=np.zeros(2*len(self.k),complex)
        self.sol=solve_ivp(self.rhs,(self.s[0],self.s[-1]),v0,t_eval=self.s,method='DOP853',
                            max_step=self.s[-1]/c['ode_panels'],rtol=c['rtol'],atol=c['atol'])
        if not self.sol.success:raise ArithmeticError(self.sol.message)

    def rhs(self,s,v):
        D,d,dd,b,bs=self.heat.material(s);n=len(self.k);A=self.A(s);B0=self.mix(s);Bs=self.mix(s,1)
        C=self.C(s);Cs=self.C(s,nu=1);V=v[:n];Vs=np.r_[(B0[0]+d*V[0])/D,v[n+1:]]
        h=(bs/b)*Vs-(self.k**2-1)*dd/(D*b*b)*V+(Bs-bs/b*B0-self.j*(dd*C/(b*b)+A))/D
        return np.r_[Vs,(A[0]-d*Cs[0])/b,h[1:]]

    def vector(self,u,v,w):
        def real(x):return np.real(self.q@(self.mult*x))
        return real(u)[:,None]*self.N+real(v)[:,None]*self.T+real(w)[:,None]*self.up

    def rows(self,i):
        s=self.s[i];D,d,dd,b,bs=self.heat.material(s);n=len(self.k);j=self.j
        state=self.sol.y[:,i];dv=self.rhs(s,state)
        V=state[:n];Vs=dv[:n];B0=self.mix(s);A=self.A(s);C=self.C(s);Cs=self.C(s,nu=1);Css=self.C(s,nu=2)
        Vss=np.r_[(self.mix(s,1)[0]+dd*V[0])/D,dv[n+1:]]
        U=C-j*V;Us=Cs-j*Vs;Uss=Css-j*Vss
        W=np.r_[state[n],(B0[1:]-D*Vs[1:]-d*j[1:]*C[1:]+d*(1-self.k[1:]**2)*V[1:])/(j[1:]*b)]
        Ws=(A-d*Cs+d*j*Vs)/b;Wss=(self.A(s,1)-dd*Cs-d*Css+j*(dd*Vs+d*Vss)-bs*Ws)/b
        f=self.vector
        return np.stack((f(U,V,W),f(Us,Vs,Ws),f(j*U-V,j*V+U,j*W),
                         f(Uss,Vss,Wss),f(j*Us-Vs,j*Vs+Us,j*Ws),f((j*j-1)*U-2*j*V,(j*j-1)*V+2*j*U,j*j*W)),axis=1)

    def stage(self,bent):
        W=self.heat.W;c=self.heat.cfg;p=self.p;join=self.y[-1]
        rot=self.rotation if bent else np.eye(3)
        field=np.stack([self.rows(i) for i in range(len(self.s))])@rot
        D=np.asarray([self.heat.material(s)[0] for s in self.s])[:,None,None]
        dT=np.stack((field[:,:,1],field[:,:,2]/D),axis=2)
        T=self.tangent;R=T@T.swapaxes(-1,-2)-np.eye(2)
        L=T@dT.swapaxes(-1,-2)+dT@T.swapaxes(-1,-2);Q=dT@dT.swapaxes(-1,-2)
        def inner(a,b):return float(np.einsum('s,spij,spij->',self.weights,a,b)/len(p))
        coeff=np.array([inner(R,L),inner(L,L)+2*inner(R,Q),3*inner(L,Q),2*inner(Q,Q)])
        roots=np.roots(coeff[::-1]);limit=c['maximum_response_scale']
        choices=[0.,-limit,limit,*[float(z.real) for z in roots if abs(z.imag)<1.e-9*(1+abs(z.real)) and abs(z.real)<=limit]]
        def actual(x):
            h=R+x*L+x*x*Q;return inner(h,h)
        scale=min(choices,key=actual)
        rate=np.max(np.linalg.norm(field[:,:,0],axis=-1))
        # This cap is a finite trust limit on the actual three-component displacement. All original inequalities are reread.
        if rate>0:scale=float(np.clip(scale,-c['response_displacement']/rate,c['response_displacement']/rate))
        ds=scale*field
        delta=np.stack((ds[:,:,0],self.m[:,None,None]*ds[:,:,1],
                        self.m[:,None,None]**2*ds[:,:,3]+self.my[:,None,None]*ds[:,:,1]),axis=1)
        z=float(ds[-1,:,0,2].mean());pose=np.zeros(W.basis.count);slot=c['pose_slot']
        pose[W.basis.n+slot]=np.clip(z,W.limits[0]-W.lift_end,W.limits[1]-W.lift_end)
        _,lift=W.basis.motions(self.y,pose)
        delta-=lift[:,:,None,None]*self.up
        start=np.max(abs(delta[0]),axis=(1,2)).tolist();delta[0]=0.
        a,ay,ayy=delta[-1];zero=np.zeros_like(a);hi=np.linspace(join,B,c['return_panels']+1)
        h=BPoly(np.asarray(controls([a,ay,ayy,zero,zero,zero],B-join))[:,None],[join,B])
        tail=np.stack([h(hi[1:],nu=i) for i in range(3)],axis=1);tail[-1]=0.
        tab=Table.from_grid(np.r_[self.y,hi[1:]],np.concatenate((delta,tail),axis=0))
        info=dict(method='actual three-Gram response '+('in the fitted circular frame' if bent else 'in the original circular frame'),
               actual_parent_sources=True,frozen_weight_quartic_derivative_half=coeff.tolist(),
               finite_scale_candidates=choices,selected_scale=scale,displacement_limit=c['response_displacement'],
               squared_gram_before_after=[actual(0.),actual(scale)],component_max_before=np.max(abs(R),axis=(0,1)).tolist(),
               component_max_after=np.max(abs(R+scale*L+scale**2*Q),axis=(0,1)).tolist(),
               actual_waist_derivative_debits=start,optimal_rigid_frame=rot.tolist(),initial_sources=self.initial_jets,
               ode_evaluations=int(self.sol.nfev),cap_lift_at_terminal=float(pose.sum()),full_shell_certified=False)
        return tab,pose,info
