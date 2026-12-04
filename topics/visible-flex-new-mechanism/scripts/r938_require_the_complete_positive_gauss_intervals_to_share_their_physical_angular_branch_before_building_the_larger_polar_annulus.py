"""Assign the Gaussian sign on whole meridian intervals before solving the continuous quarter-frame conditions."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from r938_construct_and_test_one_signed_meridian_radius_for_both_new_larger_waist_mirrors_and_their_quarter_frames import Target,G,W,Q
from r938_correct_the_active_quarter_frame_and_curvature_peaks_of_the_first_new_closed_polar_mirror_pair import regrid,points,stats,best

class Signed(Target):
    def gates(self,p,v,K):
        j=np.clip(np.searchsorted(self.knots,self.x,side="right")-1,0,len(self.plus)-1)
        good=self.plus[j];B=self.B
        a=np.where(good,np.sign(self.turn[0])*(B+K/B)/2,0.)
        d=np.where(good,(B-K/B)/2,B)
        om=np.stack((np.zeros_like(p),p*a,-v),axis=1)
        turn=Rotation.from_rotvec(Q*om).as_matrix()
        right=self.F1@np.swapaxes(turn,1,2);delta=right-self.F0
        speed=np.linalg.norm(om,axis=1);a1=np.array([1.,0.,0.]);v1=np.cross(om,a1)
        def U(t):
            w=speed[:,None]*t
            return (np.sinc(w/np.pi)*t)[:,:,None]*a1+(np.sinc(w/(2*np.pi))**2*t*t/2)[:,:,None]*v1[:,None,:]
        points=U((1+G)*Q/2);mean=np.einsum('j,ijk->ik',W/2,points)
        sd=np.sqrt(np.einsum('j,ij->i',W/2,np.sum((points-mean[:,None])**2,axis=2)))
        fourth=(self.DX/p[:,None]-(right@U(np.array([Q]))[:,0,:,None])[:,:,0]+(delta@mean[:,:,None])[:,:,0])/sd[:,None]
        ext=np.concatenate((delta,fourth[:,:,None]),axis=2);scalar=np.linalg.svd(ext,compute_uv=False)[:,0]
        norm=np.linalg.norm(self.DN-a[:,None]*self.DX,axis=1);tang=np.linalg.norm(self.DT-v[:,None]*self.DX/p[:,None],axis=1)
        err=Rotation.from_matrix(np.swapaxes(self.F0,1,2)@right).magnitude()
        return np.stack([norm/(Q*p)-d,tang/(Q*p)-d,err/(Q*p)-d,scalar/(Q*p)-d])

    def branch(self,threshold):
        mid=(self.knots[1:]+self.knots[:-1])/2
        n=-self.heading(mid,1).T/self.L;self.plus=(mid>threshold)&(n.min(axis=0)>0)
        self.lb[:]=-20.;self.ub[:]=20.
        for j in range(len(mid)):
            if self.plus[j] or n[0,j]*n[1,j]<0:self.lb[j:j+2]=np.maximum(self.lb[j:j+2],0.)
            else:self.ub[j:j+2]=np.minimum(self.ub[j:j+2],0.)
        if not self.lb[0]<=self.ends[0]<=self.ub[0] or not self.lb[-1]<=self.ends[1]<=self.ub[-1]:raise ValueError('Incompatible sign assignment at a physical terminal circle')
        self.lb[[0,-1]]=self.ends;self.ub[[0,-1]]=self.ends
    def initial(self,old):
        A,c,E,t=self.affine();n=len(old);eye=np.eye(n);ones=np.ones(len(c))
        M=np.vstack((np.column_stack((A,-ones,0*ones)),np.column_stack((eye,np.zeros(n),-np.ones(n))),
                     np.column_stack((-eye,np.zeros(n),-np.ones(n)))))
        sol=linprog(np.r_[np.zeros(n),1.,.00015],A_ub=M,b_ub=np.r_[-c,old,-old],
               A_eq=np.column_stack((E,np.zeros((2,2)))),b_eq=t,bounds=list(zip(self.lb,self.ub))+[(0,None),(0,None)],method='highs')
        return sol
def measured(C,w,o,sites):
    a=points(C,w,o['sign_check'],sites);regrid(C,a);R=best(C,w);return max(R['peaks']),R
def choose(input,previous,o):
    C=Signed(input,o,47);old=previous['weights'];sites=np.array([.00208197,.30319149,.31085271,.34806202])
    records=[];pool=[];seen=set()
    for theta in o['positive_start']:
        C.branch(theta);mask=tuple(C.plus)
        if mask in seen:continue
        seen.add(mask);regrid(C,points(C,old,o['sign_work'],sites));sol=C.initial(old)
        rr=dict(threshold=theta,positive_spans=np.flatnonzero(C.plus).tolist(),status=sol.message);records.append(rr)
        if sol.success:
            w=sol.x[:len(old)].copy();v,rep=measured(C,w,o,sites);rr.update(initial=rep,shape_slack=float(sol.x[-2]))
            pool.append((v,theta,w,rr))
    if not pool:return C,old,records,dict(feasible=False)
    winners=[]
    for _,theta,w,rr in sorted(pool,key=lambda q:q[0])[:o['sign_selected']]:
        C.branch(theta);trust=1.6;rr['steps']=[]
        for it in range(o['sign_steps']):
            value,rep=measured(C,w,o,sites)
            if value<-.008:break
            arr=stats(C,w);extra=C.x[np.concatenate([np.argsort(v)[-6:] for v in arr])]
            regrid(C,points(C,w,o['sign_work'],np.r_[sites,extra]))
            A,c,E,t=C.affine();p,v,K,ell=C.data(w);Y=stats(C,w);m=len(w)
            pick=[]
            for j,a in enumerate(Y):
                for ids in np.array_split(np.arange(len(a)),9):pick.extend((j,int(k)) for k in ids[np.argsort(a[ids])[-4:]])
            row,col=np.unique(pick,axis=0).T;F=Y[row,col];D=[];eps=4e-6
            for j in range(m):
                dp=C.dP[:,j];dv=C.dV[:,j];dk=(C.H[:,j]*np.prod(C.turn,axis=0)-K*dp)/p
                dg=(C.gates(p+eps*dp,v+eps*dv,K+eps*dk)-C.gates(p-eps*dp,v-eps*dv,K-eps*dk))/(2*eps)
                dl=(C.H[:,j]*C.turn[::-1]-ell*dp)/p
                D.append(np.vstack((np.sign(ell)*dl,dg))[row,col])
            M=np.vstack((np.column_stack((np.asarray(D).T,-np.ones(len(F)))),np.column_stack((A,-np.ones(len(c))))))
            sol=linprog(np.r_[np.zeros(m),1.],A_ub=M,b_ub=np.r_[-F,-c-A@w],A_eq=np.column_stack((E,[0.,0.])),b_eq=t-E@w,
                 bounds=list(zip(np.maximum(C.lb-w,-trust),np.minimum(C.ub-w,trust)))+[(-.03,None)],method='highs')
            if not sol.success:rr['steps'].append(dict(error=sol.message));break
            trials=[]
            for a in (1.,.68,.36,.16,.07):
                nw=w+a*sol.x[:m];val,rep=measured(C,nw,o,sites)
                trials.append((val,a,nw,rep))
            val,amp,q,ans=min(trials,key=lambda f:f[0])
            rr['steps'].append(dict(initial=value,returned=val,amplitude=amp,trust=trust))
            if val<value-2e-8:w=q;trust=min(2.3,trust*1.25)
            else:
                trust*=.4
                if trust<.016:break
        val,rep=measured(C,w,o,sites);rr['final']=rep;winners.append((val,theta,w.copy()))
    value,theta,w=min(winners,key=lambda e:e[0]);C.branch(theta);regrid(C,points(C,w,o['sign_held'],sites))
    return C,w,records,dict(feasible=True,threshold=theta,independent=best(C,w))
