"""Repair the true two-dimensional support and its mixed angular shape after the scalar sweep."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy import sparse
import r939_close_every_normal_angle_between_two_new_true_rolling_center_cuts_by_ordered_bounded_vertical_normal_components_and_one_periodic_support as slope

class Corrected(slope.SlopeWorld):
    def __init__(self,p,opt):
        super().__init__(p,opt)
        self.rk=np.r_[np.zeros(6),[.012,.035,.08,.15,.25,.38,.50,.62,.75,.85,.92,.965,.988],np.ones(6)]
        self.ac=np.arange(opt['repair_modes'])*2
        self.rad=BSpline(self.rk,np.eye(len(self.rk)-6),5)
        self.delta=np.zeros((len(self.rk)-12,len(self.ac)))
    def variation(self,z,u):
        x=(z-self.p.lo)/(self.p.hi-self.p.lo);L=self.p.hi-self.p.lo
        R=[self.rad(np.clip(x,0,1),nu=j)[:,3:-3]/L**j for j in range(3)]
        A=np.cos(u[:,None]*self.ac);A1=-self.ac*np.sin(u[:,None]*self.ac);AR=(1-self.ac**2)*A
        def outer(r,a):return (r[:,:,None]*a[:,None,:]).reshape(len(u),-1)
        return [outer(R[j],a) for j,a in ((0,A),(1,A),(2,A),(0,A1),(1,A1),(0,AR))]
    def support(self,z,u):
        V=super().support(z,u);inside=(z>self.p.lo)&(z<self.p.hi)
        if inside.any() and np.any(self.delta):
            A=self.variation(z[inside],u[inside])
            V[:,inside]+=np.stack([a@self.delta.ravel() for a in A])
        return V
    def repair(self,opt):
        base=self.p
        x=np.unique(np.r_[np.linspace(0,1,opt['repair_z']),(self.raw_breaks-base.lo)/(base.hi-base.lo),
                         self.rk,np.array([.10,.25,.58,.85,1.,1.05])*self.width/(base.hi-base.lo),
                         1-np.array([.10,.25,.58,.85,1.,1.05])*self.width/(base.hi-base.lo)])
        u=np.linspace(0,np.pi/2,opt['repair_angles']);x,u=np.meshgrid(x,u,indexing='ij')
        z=base.lo+(base.hi-base.lo)*x.ravel();u=u.ravel()
        V=slope.SlopeWorld.support(self,z,u)
        A=self.variation(z,u);n=A[0].shape[1]
        # LP slacks are in radius, height-turn, and support units.
        rr=opt['size0']*(1-base.t)+base.t*opt['size1']
        D=rr-base.r;rad=np.sqrt(np.maximum(.001,D*D-z*z))
        w=self.delta.ravel().copy();hist=[]
        for it in range(opt['repair_steps']):
            speed=V[1]+A[1]@w;g=np.hypot(1,speed);d=3*speed*g;B=opt['guard_turn']
            ar=[];br=[]
            def add(a,b,col):
                b=np.asarray(b);j=np.full(len(b),n+col)
                ar.append(sparse.hstack((sparse.csr_matrix(a),sparse.csr_matrix((-np.ones(len(b)),(np.arange(len(b)),j-n)),shape=(len(b),4)))))
                br.append(b)
            add(-A[5],V[5]-.006,0)
            add(A[2]-B*d[:,None]*A[1],B*(g**3-d*(speed-V[1]))-V[2],1)
            add(A[0],rad-V[0],2);add(-A[0],V[0]-.025,2)
            # Minimax displacement is measured on the same actual field while retaining both hard jets.
            add(A[0],np.zeros(len(z)),3);add(-A[0],np.zeros(len(z)),3)
            pobj=np.r_[np.zeros(n),40.,1.,16.,.11]
            limits=[(-.22,.22)]*n+[(0,None)]*4
            lp=linprog(pobj,A_ub=sparse.vstack(ar,format='csr'),b_ub=np.hstack(br),bounds=limits,method='highs')
            if not lp.success:raise ArithmeticError(lp.message)
            new=lp.x[:n]
            def quality(v):
                h=V[0]+A[0]@v;y=V[1]+A[1]@v;k=V[2]+A[2]@v;rho=V[5]+A[5]@v
                return (45*max(0,.006-rho.min())+8*max(0,(k/np.hypot(1,y)**3).max()-B)
                        +17*max(0,(h-rad).max())+.1*max(abs(A[0]@v)))
            choices=[(quality(w+a*(new-w)),a) for a in (0.,.2,.5,1.)]
            _,a=min(choices);w+=a*(new-w)
            hist.append(dict(iteration=it,rate=a,slacks=lp.x[n:].tolist(),quality=min(choices)[0]))
            if a==0:break
        self.delta=w.reshape(self.delta.shape);return hist
