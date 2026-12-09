"""Change the seven-step torus inside the full affine area/period constraint manifold, recorrecting the physical matrix at each queried time and pricing its focal and rolling constraints."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from affine_seven_step import W,ACTIONS,sqrtp,invariants,grid
from canonical_joint_normal import report
from repair_terminal_focal import principal
from coordinate_accepted_torus import contact
from saturated_two_endpoint_world import time_pair
from scipy.spatial import cKDTree


def rows(q):
    return np.einsum('pa,kab,pb->pk',q,ACTIONS,q)


class State:
    def __init__(self,W0,ts,shape):
        self.W=W0;self.ts=np.asarray(ts);self.shape=shape;self.tk=np.linspace(0.,1.,9)
        self.nodes,self.Q=W0.frames(self.ts,shape)
        self.info=[];self.reference=None
        for Y in self.nodes:
            T=Y[:,1:3].reshape(*shape,2,3);h,J=invariants(T,np.zeros(6),True)
            if self.reference is None:self.reference=h
            R=J.T@np.linalg.inv(J@J.T)
            sz=np.linalg.svd(J,compute_uv=False)[-1]
            if sz<.008:raise ArithmeticError(('affine constraint frame',sz))
            N=np.cross(Y[:,1],Y[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
            self.info.append((T,R,N))

    def evaluate(self,controls,jac=False):
        M=[];rhs=[];reporting=[];real=[];maps=[]
        for i,(t,Y,Q,info) in enumerate(zip(self.ts,self.nodes,self.Q,self.info)):
            T,R,N=info;k,a=time_pair(t,self.tk)
            p=(1-a)*controls[k]+a*controls[k+1];c=p.copy()
            for fixed_iteration in range(3):
                h,J=invariants(T,c,True)
                c-=R@np.linalg.solve(J@R,h-self.reference)
            h,J=invariants(T,c,True);err=float(np.max(abs(h-self.reference)))
            P=np.eye(3)+np.einsum('n,nij->ij',c,ACTIONS);S=sqrtp(c);Yp=Y@S
            if err>2e-7:raise ArithmeticError(('physical return failed',float(t),err))
            real.append(c);maps.append(S)
            T0=Y[:,1:3];TT=(Q@T0)@S;e,V=np.linalg.eigh(TT@TT.transpose(0,2,1))
            f,pr,bals=contact(Yp,self.W.r)
            reporting.append([max(np.max(e-1),np.max(1-e)),max(f),max(bals),err,
                              np.linalg.svd(J@R,compute_uv=False)[-1]])
            if not jac:continue
            Null=np.eye(6)-R@np.linalg.solve(J@R,J);m=[];v=[];flag=[]
            U=T0.transpose(0,2,1)
            for b,sg in ((0,-1.),(1,1.)):
                d=sg*(e[:,b]-1.);j=np.argsort(d)[-20:]
                u=np.einsum('pji,pj->pi',Q[j],V[j,:,b])
                uv=np.einsum('pdi,pi->pd',U[j],u)
                m.extend(sg*rows(uv));v.extend(-d[j]);flag.extend([-1.]*len(j))
            alpha=N@np.linalg.inv(P);den=(N*alpha).sum(axis=1)
            normal=.5*rows(alpha)/den[:,None]
            _,_,_,_,kap,Dp=principal(Yp)
            for b,sg in ((0,-1.),(1,1.)):
                d=self.W.r*sg*kap[:,b];j=np.argsort(d)[-12:]
                uv=np.einsum('pdi,pi->pd',U[j],Dp[j,:,b])
                m.extend(d[j,None]*(normal[j]-rows(uv)))
                v.extend(.99975-d[j]);flag.extend([0.]*len(j))
            use=np.argsort(bals)[-18:];ii,jj,_=pr[use].T;dv=Y[jj,0]-Y[ii,0]
            length=np.sum((dv@P)*dv,axis=1)
            m.extend(bals[use,None]*(normal[ii]-rows(dv)/length[:,None]))
            v.extend(.99975-bals[use]);flag.extend([0.]*len(use))
            m=np.array(m)@Null;Full=np.zeros((len(m),len(controls)*6+1))
            Full[:,k*6:(k+1)*6]=(1-a)*m;Full[:,(k+1)*6:(k+2)*6]=a*m
            Full[:,-1]=flag;M.append(Full);rhs.extend(v)
        return np.array(reporting),np.array(real),np.array(maps),M,rhs


def main():
    where=Path('previous');out=Path('world');out.mkdir(exist_ok=True);w=W(where)
    old=np.load(where/'area-and-period-affine-correction-of-the-current-two-ended-physical-torus.npz')
    ts=old['time'];shape=(41,49);ww=State(w,ts,shape);u=np.zeros((9,6));history=[];radius=.008
    if not np.max(abs(ww.reference-old['target']))<2e-10:raise ArithmeticError('different physical quadrature parent')
    from shared_covector import signed
    x=w.field(0.,w.markc)[:,0];y=w.field(1.,w.markc)[:,0]
    def motion(S):return np.asarray(signed(x,y@S,w.measures))/2.634864521179
    for it in range(6):
        v,c,S,M,b=ww.evaluate(u,True);peak=v[:,:3].max(axis=0)
        bounds=[(0,0)]*6+[(-radius,radius)]*(u.size-6)+[(0.,1.)]
        lp=linprog(np.r_[np.zeros(u.size),1.],A_ub=np.vstack(M),b_ub=b,bounds=bounds,method='highs')
        if not lp.success:
            history.append(dict(it=it,reason=lp.message,prior=peak.tolist()));break
        d=lp.x[:-1].reshape(u.shape);best=None
        for step in (1.,.5,.25,.125,.0625):
            trial=u+step*d
            try:
                a,co,scale,_,_=ww.evaluate(trial)
            except ArithmeticError:continue
            mv=motion(scale[-1]);wst=a[:,:3].max(axis=0)
            if min(mv)>.3007 and wst[0]<peak[0]-1e-6 and max(wst[1:])<=.99985:
                best=step,trial,wst,mv;break
        if best is None:radius*=.45;history.append(dict(it=it,accepted=False,prior=peak.tolist()));continue
        step,u,pe,mv=best;history.append(dict(it=it,step=step,measured=pe.tolist(),signed=mv.tolist()))
        print('physical affine tangent step after correcting both periods and area at every queried phase',history[-1],flush=True)
    # At independent phases evaluate the same implicit retraction definition; the earlier interpolation audit only interpolated matrix outputs.
    alt=np.unique(np.r_[ts,(np.arange(40)+.647)/40]);hold=State(w,alt,shape)
    hf,co,s,_,_=hold.evaluate(u)
    # Finer spatial integration tests the physical matrices actually emitted by the working retraction.
    fine=(71,79);st,wgt=w.frames(alt,fine);ref=invariants(st[0][:,1:3].reshape(*fine,2,3),np.zeros(6))
    aa=[]
    for yq,Q,B in zip(st,wgt,co):
        g=invariants(yq[:,1:3].reshape(*fine,2,3),B);yp=yq@sqrtp(B);tt=Q@yp[:,1:3]
        ev=np.linalg.eigvalsh(tt@tt.transpose(0,2,1));f,_,v=contact(yp,w.r)
        aa.append([*abs(g-ref),np.max(abs(ev-1)),max(f),max(v)])
    row=np.array(aa).max(axis=0)
    np.savez_compressed(out/'continuously-evaluated-affine-period-and-area-return-with-true-shape-kernel-controls.npz',
        controls=u,knots=ww.tk,reference=ww.reference,working_grid=shape,held=alt,actual_physical_strain=co,
        emitted_physical_checks=np.array(aa),work_retraction=hf,parent_ctrl=w.P)
    ans=dict(events=history,actual_time_return=hf.max(axis=0).tolist(),fine_spatial_period_area_gram_focal_ball=row.tolist(),
             lower_response=min(hf[:,-1]),signed_end=motion(s[-1]).tolist(),times=len(alt),
             first_reference=ww.reference.tolist(),fine_reference=ref.tolist())
    report(out,'physical-nullspace-of-the-in-time-recomputed-affine-area-and-period-retraction.json',ans)
    print('true queried-time affine retraction after constrained whole shape corrections',ans,flush=True)


if __name__=='__main__':main()
