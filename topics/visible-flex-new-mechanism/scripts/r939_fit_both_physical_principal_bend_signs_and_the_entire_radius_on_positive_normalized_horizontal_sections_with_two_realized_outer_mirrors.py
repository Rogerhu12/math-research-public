"""Vary whole positive horizontal sections at true outer height and preserve the two realized mirror curves."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r939_build_strictly_convex_horizontal_sections_with_two_prescribed_rolling_center_meridians_by_normalizing_both_true_donors_and_varying_their_minkowski_weights as source
import r939_move_all_five_restored_ordered_slope_worlds_and_both_outer_material_labels_against_their_moving_true_initial_tensor_and_actual_principal_bends as old

class SymmetricEllipses:
    def __init__(self,angle,minor):
        matrices=[]
        for phi in (angle,-angle):
            c,s=np.cos(phi),np.sin(phi);R=np.array([[c,-s],[s,c]])
            matrices.append(R@np.diag([1.,minor**2])@R.T)
        A=np.diag(1/np.sqrt(np.stack([np.diag(M) for M in matrices])).sum(axis=0))
        self.matrices=[A@M@A for M in matrices]
    def section(self,z,phi):
        n=np.stack((np.cos(phi),np.sin(phi)));t=np.stack((-n[1],n[0]))
        h=np.zeros_like(z);hp=h.copy();rho=h.copy()
        for M in self.matrices:
            Mn=M@n;v=np.sqrt(np.sum(n*Mn,axis=0));h+=v
            hp+=np.sum(t*Mn,axis=0)/v;rho+=np.linalg.det(M)/v**3
        return np.stack((h,0*z,0*z,hp,0*z,rho))

class World(source.Normalized):
    def __init__(self,b,opt,saved):
        super().__init__(b,opt);W=self.weights
        self.profiles.extend(SymmetricEllipses(phi,m) for phi,m in opt['ellipses'])
        self.weights=np.zeros((len(W),2+len(self.profiles)));self.weights[:,:5]=W
        ids=self.variable()
        if saved.shape==W.shape:self.weights[ids,:5]=saved[ids]
        floor=opt['min_weight'];self.weights[ids]=(1-self.weights.shape[1]*floor)*self.weights[ids]+floor
    def variation(self,z,u):
        C=self.design(z,u);ii=self.variable();wt=self.weights[ii];out=[]
        for V in C:
            g=V.reshape(len(z),*self.weights.shape)[:,ii];base=np.sum(g*wt[None,:,:],axis=2,keepdims=True)
            out.append(((g[:,:,1:]-base)*wt[None,:,1:]).reshape(len(z),-1))
        return out
    def bending_fit(self,opt):
        ids=self.variable();nw,nd=self.weights.shape
        cols=(ids[:,None]*nd+np.arange(nd)).ravel()
        xs=np.unique(np.clip(np.r_[np.linspace(0,1,opt['fit_z']),self.knots,
                       [0,.001,.003,.006,.012,.022,.042,.075,.925,.971,.991,.997,1]],0,1))
        az=np.unique(np.r_[np.linspace(0,np.pi/2,opt['fit_angles']),np.pi/2-np.array([.008,.018,.032,.058,.081,.110])])
        Z,U=np.meshgrid(self.p.lo+(self.p.hi-self.p.lo)*xs,az,indexing='ij');z=Z.ravel();u=U.ravel()
        A=self.design(z,u);F=[v[:,cols] for v in A]
        radius=opt['r0']*(1-self.p.t)+opt['r1']*self.p.t
        wall=np.sqrt(np.maximum(0.,radius**2-z*z))
        B=opt['bending_target'];d=opt['slope_trust'];history=[]
        def measure(co):
            h,p,k,_,b,rho=[v@co for v in A];a=np.hypot(1,p);m=-b/a;c=1/(a*rho)
            S=np.zeros((len(z),2,2));S[:,0,0]=c;S[:,0,1]=S[:,1,0]=c*m;S[:,1,1]=c*m*m-k/a**3
            ev,O=np.linalg.eigh(S);peak=abs(ev).max(axis=1)
            return peak,h-wall,(h,p,k,b,rho),O
        def score(co):
            k,v,_,_=measure(co)
            return float(max(0.,k.max()-B)+.5*np.mean(np.maximum(0.,k-B)**2)**.5+opt['size_cost']*max(0.,v.max()))
        for j in range(opt['passes']):
            current=self.weights.ravel().copy();peak,wallerr,fields,O=measure(current);h,p,k,b,rho=fields;a=np.hypot(1.,p)
            # Representative worst points in every height/angle cell, plus the absolute peaks.
            key=np.minimum(16,(17*(z-z.min())/np.ptp(z)).astype(int))*11+np.minimum(10,(22*u/np.pi).astype(int))
            pos=np.lexsort((-peak,key));top=pos[np.r_[True,np.diff(key[pos])!=0]]
            use=np.unique(np.r_[top,np.argsort(peak)[-opt['fit_hot']:]])
            nv=len(cols);Aeq=np.repeat(np.eye(len(ids)),nd,axis=1)
            rows=[];rhs=[]
            def add(mat,ub,slack):
                tail=np.zeros((len(ub),3))
                if slack is not None:tail[:,slack]=-1
                rows.append(sparse.hstack((sparse.csr_matrix(mat),sparse.csr_matrix(tail)),format='csr'));rhs.extend(ub)
            f=[k0[use] for k0 in F];g=a[use];pp=p[use];bb=b[use];rr=rho[use];kk=k[use]
            for eig in (0,1):
                e=O[use,:,eig]
                for angle in (0.,np.pi/7):
                    ct=np.cos(angle)*e[:,0]-np.sin(angle)*e[:,1]
                    st=np.sin(angle)*e[:,0]+np.cos(angle)*e[:,1]
                    xi=st/g;eta=(ct-bb*xi)/rr
                    # At the base Jv=(ct,p xi,xi) has unit norm. Freeze C=a0 J0v.
                    dgram=2*(ct[:,None]*(eta[:,None]*f[5]+xi[:,None]*f[4])+(pp*xi*xi)[:,None]*f[1])
                    dgram+=(pp/g**2)[:,None]*f[1]
                    D=(rr*eta**2-kk*xi**2)/g
                    dD=(eta**2/g)[:,None]*f[5]-(xi**2/g)[:,None]*f[2]
                    for sg in (-1,1):
                        for slope_sign in (-1,1):
                            expr=sg*dD-B*dgram+B*slope_sign*(g*d/8)[:,None]*f[1]
                            add(expr,B-sg*D,0)
            add(F[0],-wallerr,1)
            # Global support radius is a separate constraint from curvature.
            for sign in (-1,1):add(sign*F[1],np.zeros(len(z))+d,None)
            for sign in (-1,1):add(sign*np.eye(nv),np.zeros(nv),2)
            lower=opt['min_weight']-current[cols];upper=1-current[cols]
            dx=opt['weight_trust'];bounds=list(zip(np.maximum(-dx,lower),np.minimum(dx,upper)))+[(0,None)]*3
            sol=linprog(np.r_[np.zeros(nv),1.,opt['size_cost'],.003],A_ub=sparse.vstack(rows),b_ub=rhs,
                   A_eq=np.c_[Aeq,np.zeros((len(ids),3))],b_eq=np.zeros(len(ids)),bounds=bounds,method='highs')
            if not sol.success:
                history.append(dict(iteration=j,reason=sol.message));break
            v=0*current;v[cols]=sol.x[:nv]
            choices=[(score(current+t*v),t) for t in (0.,.1,.3,.65,1.)];val,t=min(choices)
            self.weights[:]=(current+t*v).reshape(nw,nd)
            history.append(dict(iteration=j,selected=t,merit=val,peak=peak.max(),wall=wallerr.max(),
                                slacks=sol.x[-3:].tolist(),sites=len(use),all_stations=len(z)))
            if t==0:break
        return history

class Outer(old.direct.Outer):
    def normal(self,t,u,seed):
        H=self.w.support(t,u)
        return H,H,t
