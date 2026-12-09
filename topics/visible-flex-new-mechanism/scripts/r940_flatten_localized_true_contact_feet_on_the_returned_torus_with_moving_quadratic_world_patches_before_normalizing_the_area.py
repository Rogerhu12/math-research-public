"""Recover actual curvature and ordered-ball reserve with moving ambient quadratic patches. Normalize the physical area after changing the world surface."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from geometry import Basis
from physical_ridge_work import signed
from period_return_before_conformal_area import ReturnedWorld
from period_focal_repair import CAP,RAD,mix
from affine_seven_step import invariants
from conformal_equal_area_physical_family import qval
from wide_physical_endpoints import time_pair
from registered_wide_world import gfield
from coordinate_accepted_torus import fullchart
from canonical_joint_normal import material,report


def mobjet(W,b):
    X=W[:,0];T=W[:,1:3];H=W[:,3:];tij=np.sum(T[:,[0,0,1]]*T[:,[0,1,1]],axis=2)
    xt=np.einsum('pd,pid->pi',X,T);xh=np.einsum('pd,pid->pi',X,H)+tij
    b2=b@b;q=qval(X,b)[0];dq=-2*(T@b)+2*b2*xt;ddq=-2*(H@b)+2*b2*xh
    Y=(X-np.sum(X*X,axis=1)[:,None]*b)/q[:,None]
    S=(T-2*xt[:,:,None]*b-Y[:,None]*dq[:,:,None])/q[:,None,None]
    D=(H-2*xh[:,:,None]*b-Y[:,None]*ddq[:,:,None]-S[:,[0,0,1]]*dq[:,[0,1,1],None]-S[:,[0,1,1]]*dq[:,[0,0,1],None])/q[:,None,None]
    return np.concatenate((Y[:,None],S,D),axis=1)

def frame(W):
    T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(N,axis=1);N/=rho[:,None];g=T@T.transpose(0,2,1)
    Q=np.linalg.inv(np.linalg.cholesky(g))
    B=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    k,U=np.linalg.eigh(Q@B@Q.transpose(0,2,1));U=Q.transpose(0,2,1)@U
    return N,rho,g,k,U

def bowl(W,A,e,h):
    X=W[:,0]-A;T=W[:,1:3];H=W[:,3:];d=X@e;v=T@e;u=H@e
    z=np.maximum(0.,1-np.sum(X*X,axis=1)/h**2);z1=-2*np.einsum('pd,pid->pi',X,T)/h**2
    z2=-2*(np.einsum('pd,pid->pi',X,H)+np.sum(T[:,[0,0,1]]*T[:,[0,1,1]],axis=2))/h**2
    f=.5*d*d*z**4
    g=(d*z**4)[:,None]*v+2*(d*d*z**3)[:,None]*z1
    a,c=[0,0,1],[0,1,1]
    K=(v[:,a]*v[:,c]+d[:,None]*u)*z[:,None]**4+4*(d*z**3)[:,None]*(v[:,a]*z1[:,c]+z1[:,a]*v[:,c])
    K+=6*(d*d*z**2)[:,None]*z1[:,a]*z1[:,c]+2*(d*d*z**3)[:,None]*z2
    return np.column_stack((f,g,K))

def centers(rows):
    out=[]
    for row in sorted(rows,key=lambda x:-x[1]):
        q=np.asarray(row[2:4]);d=np.array([np.linalg.norm((q-p+.5)%1-.5) for p in out])
        if not len(d) or d.min()>.027:out.append(q)
        if len(out)==24:break
    return np.asarray(out)

class Slice:
    def __init__(self,w,t,base,cache,marks,points,labels,control):
        self.t=t;self.q=points;self.n=len(base);b=mix(t,control['knots'],control['mob'])
        self.W=mobjet(w.physical(t,points,cache),b)
        y,J,_=w.yjet(t,points);target,_=gfield(y,w.target['deviation'],w.gpar,False)
        self.Q=np.linalg.inv(np.linalg.cholesky(J.transpose(0,2,1)@target@J))
        self.tree=cKDTree(self.W[:,0]);anchor=mobjet(w.physical(t,labels),b)
        U=anchor[:,1];U=U/np.linalg.norm(U,axis=1)[:,None];N=np.cross(anchor[:,1],anchor[:,2]);N/=np.linalg.norm(N,axis=1)[:,None];E=np.cross(N,U)
        self.dr=[];self.weights=[]
        for j in range(len(labels)):
            for h,e in ((.135,U[j]),(.135,E[j]),(.135,(U[j]+E[j])/np.sqrt(2)),(.255,U[j]),(.255,E[j])):
                ids=np.asarray(self.tree.query_ball_point(anchor[j,0],h),int)
                f=bowl(self.W[ids],anchor[j,0],e,h);self.dr.append((ids,f,N[j]))
        self.mark_ids=np.arange(len(points)-len(marks),len(points))
    def value(self,c):
        W=self.W.copy()
        for a,(ids,f,n) in zip(c,self.dr):
            if a:W[ids]+=a*f[:,:,None]*n
        return W
    def eval(self,c,A0,active=False,return_active_indices=False):
        W=self.value(c);X=W[:,0];T=W[:,1:3];N,rho,g,k,U=frame(W)
        ar=rho[:self.n].mean();s=np.sqrt(A0/ar);F=k*RAD/s
        S=self.Q@T;eut,vec=np.linalg.eigh(S@S.transpose(0,2,1));mg=eut*s*s
        tree=cKDTree(X);ball=[];pairs=[]
        for sign in (-1,1):
            _,near=tree.query(X+sign*RAD/s*N,k=18)
            d=X[near]-X[:,None];d2=np.sum(d*d,axis=2)
            val=sign*2*np.sum(d*N[:,None],axis=2)/np.maximum(d2,1e-21)*RAD/s
            val[d2<1e-11]=-np.inf;j=np.argmax(val,axis=1);ball.append(val[np.arange(len(X)),j]);pairs.append(near[np.arange(len(X)),j])
        ball=np.stack(ball,axis=1);pairs=np.stack(pairs,axis=1)
        met=float(np.max(abs(mg-1)));stats=[s,met,float(np.max(abs(F))),float(np.max(ball))]
        im=np.unravel_index(np.argmax(abs(F)),F.shape);ib=np.unravel_index(np.argmax(ball),ball.shape)
        feet=[*self.q[im[0]],*self.q[ib[0]],*self.q[pairs[ib]]]
        if not active:return stats,s*X[self.mark_ids],feet
        rows=[];types=[];values=[];dof=len(c)
        for branch,sg in ((0,-1),(1,1)):
            for kind,v in (('focal',sg*F[:,branch]),('ball',ball[:,branch]),('metric',sg*(mg[:,branch]-1))):
                ids=np.argsort(v)[-8:]
                rows.extend(zip([kind]*len(ids),ids,[branch]*len(ids),[sg]*len(ids)))
                types.extend([kind]*len(ids));values.extend(v[ids])
        part=np.zeros((len(rows),dof));allids=np.asarray([r[1] for r in rows]);alljs=np.array([pairs[i,k] if v=='ball' else i for v,i,k,sg in rows])
        keep=np.unique(np.r_[allids,alljs]);pos={k:j for j,k in enumerate(keep)}
        iv=np.linalg.inv(g);dual=iv@T
        for l,(ids,f,n) in enumerate(self.dr):
            ii=ids[ids<self.n];ff=f[ids<self.n]
            radial=(np.einsum('nik,k->ni',dual[ii],n)*ff[:,1:3]).sum(axis=1)
            ds=-.5*np.sum(rho[ii]*radial)/(self.n*ar)
            dW=np.zeros((len(keep),6,3));a,si,sj=np.intersect1d(keep,ids,return_indices=True)
            dW[si]=f[sj,:,None]*n
            for j,(kind,i,k0,sg) in enumerate(rows):
                dW0=dW[pos[i]];dT=dW0[1:3];dN=-(dT@N[i])@dual[i]
                if kind=='focal':
                    v=U[i,:,k0];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    dcur=h@(dW0[3:]@N[i]+W[i,3:]@dN)-k[i,k0]*2*((v@dT)@(v@T[i]))
                    part[j,l]=sg*RAD/s*dcur-values[j]*ds
                elif kind=='ball':
                    j0=pairs[i,k0];dx=X[j0]-X[i];dy=dW[pos[j0],0]-dW0[0];d2=dx@dx
                    kval=2*(N[i]@dx)/d2
                    part[j,l]=sg*2*RAD/(s*d2)*(dN@dx+N[i]@dy-kval*(dx@dy))-values[j]*ds
                else:
                    v=vec[i,:,k0]@self.Q[i]
                    part[j,l]=sg*(2*s*s*((v@dT)@(v@T[i]))+2*mg[i,k0]*ds)
        answer=(stats,s*X[self.mark_ids],feet,part,np.asarray(values),np.asarray(types))
        return (*answer,rows) if return_active_indices else answer

class Bank:
    def __init__(self,w,tset,shape,off,add,marks,labels,control):
        base=material(shape,off);points=list(base);tree=cKDTree(base,boxsize=1);extra=[]
        for q in add:
            if tree.query(q)[0]>5e-5 and all(np.linalg.norm((q-r+.5)%1-.5)>5e-5 for r in extra):extra.append(q)
        pts=np.vstack((base,np.array(extra).reshape(-1,2),marks));cache=w.chart(pts),[m.toarray() for m in Basis(pts,*w.shape,2).b]
        self.st=[Slice(w,float(t),base,cache,marks,pts,labels,control) for t in tset]
        self.A0=frame(self.st[0].W)[1][:len(base)].mean()
        self.tk=np.linspace(0,1,9)
    def evaluate(self,C,metriccap,active=False):
        rows=[];rhs=[];summary=[];ends=[];feet=[]
        for st in self.st:
            t=st.t;i,h=time_pair(t,self.tk);x=(1-h)*C[i]+h*C[i+1]
            val=st.eval(x,self.A0,active);summary.append([t,*val[0]]);feet.append([t,*val[2]])
            if t in (0.,1.):ends.append(val[1])
            if active:
                grad,y,k=val[3:];M=np.zeros((len(y),C.size+1));nc=C.shape[1]
                M[:,i*nc:(i+1)*nc]=(1-h)*grad;M[:,(i+1)*nc:(i+2)*nc]=h*grad;M[k!='metric',-1]=-1
                rows.extend(M);rhs.extend(np.where(k=='metric',metriccap-y,-y))
        return np.asarray(summary),ends,np.asarray(feet),np.array(rows),np.array(rhs)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    w=ReturnedWorld(p);z=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    w.saved.update({float(t):c.copy() for t,c in zip(z['tref'],z['affine'])});ht=z['independent_focal_feet']
    old=np.load(p/'between-grid-focal-and-ordered-ball-foot-search-on-the-five-step-physical-world.npz')['rows']
    rows=np.vstack((ht,z['original_focal_feet'],z['work_focal_feet'],old[np.argsort(old[:,1])[-20:],:4]))
    labels=centers(rows);add=np.vstack((rows[:,2:4],old[np.argsort(old[:,4])[-20:],5:7],old[np.argsort(old[:,4])[-20:],7:9]))
    marks=fullchart(np.array(w.base.f.raw_marks),w.base.f.layers)[0];rec=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    tk=np.linspace(0,1,9);ch=np.unique(ht[:,0]);tc=np.unique(np.clip(np.r_[0,1,ch,z['knots'],ch+.003,ch-.003,(np.arange(27)+.611)/27],0,1))
    tr=Bank(w,tc,(61,67),.362,add,marks,labels,z)
    C=np.zeros((9,5*len(labels)));history=[];trust=.075
    def ratios(end):return np.array([signed(end[0],end[1],r)[0]/CAP for r in rec])
    before,_,_,_,_=tr.evaluate(C,.421);oldcap=max(.417,float(before[:,2].max())+.0025)
    for it in range(9):
        tb,en,ft,M,v=tr.evaluate(C,oldcap,True);mx=tb[:,2:].max(axis=0)
        dmax=np.minimum(trust,.27-C.ravel());dmin=np.minimum(trust,.27+C.ravel())
        dmax[:C.shape[1]]=0;dmin[:C.shape[1]]=0
        from scipy.sparse import csr_matrix,hstack
        physical=csr_matrix(M[:,:-1]);system=hstack((physical,-physical,csr_matrix(M[:,-1:])),format='csr')
        fit=linprog(np.r_[np.full(2*C.size,2e-5),1.],A_ub=system,b_ub=v,
            bounds=[(0,u) for u in np.r_[dmax,dmin]]+[(.94,max(mx[1:])+.002)],method='highs')
        if not fit.success:history.append(dict(step=it,error=fit.message));break
        accepted=False
        for h in (1,.5,.25,.125,.0625):
            y=np.rint((C+h*(fit.x[:C.size]-fit.x[C.size:-1]).reshape(C.shape))*2**40)/2**40
            d,en,ft,_,_=tr.evaluate(y,oldcap);peak=d[:,2:].max(axis=0);sig=ratios(en)
            if max(peak[1:])<max(mx[1:])-2e-6 and peak[0]<oldcap and min(sig)>.3004:
                C=y;history.append(dict(step=it,fraction=h,peak=peak.tolist(),signed=sig.tolist()));accepted=True;break
        if not accepted:trust*=.43
        if accepted and max(peak[1:])<.997:break
    final,ends,ft,_,_=tr.evaluate(C,oldcap);marks0=ratios(ends);del tr
    times=np.unique(np.r_[0,1,ht[:,0],(np.arange(52)+.292)/52]);add=np.vstack((add,ft[:,1:3],ft[:,3:5],ft[:,5:7]))
    held=Bank(w,times,(83,97),.839,add,marks,labels,z)
    raw,_,_,_,_=held.evaluate(0*C,oldcap);d,en,ft,_,_=held.evaluate(C,oldcap)
    # Independently sample actual marked H after the local changes.
    hsh=(45,51);grid=np.indices(hsh).reshape(2,-1).T/np.array(hsh)
    cache=w.chart(grid),[v.toarray() for v in Basis(grid,*w.shape,2).b];ps=[];oldp=[]
    for t in times[::4].tolist()+[1.]:
        st=Slice(w,float(t),grid,cache,marks,grid,labels,z);T=st.value(mix(t,tk,C))[:,1:3].reshape(*hsh,2,3)
        ps.append(invariants(T,np.zeros(6))[:2]);oldp.append(invariants(st.W[:,1:3].reshape(*hsh,2,3),np.zeros(6))[:2])
    ps=np.array(ps);oldp=np.array(oldp)
    np.savez_compressed(o/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz',centers=labels,times=tk,coefficients=C,working=final,held=d,held_feet=ft,periods=ps,parent_periods=oldp)
    res=dict(physical_centers=labels.tolist(),time_knots=len(tk),physical_unknowns=int(C.size),accepted=history,starting_work=before[:,2:].max(axis=0).tolist(),final_work=final[:,2:].max(axis=0).tolist(),
        direct_full_probe_parent=raw[:,2:].max(axis=0).tolist(),direct_full_probe_new=d[:,2:].max(axis=0).tolist(),held_signed=ratios(en).tolist(),marked_period_spread=np.ptp(ps,axis=0).tolist(),parent_period_spread=np.ptp(oldp,axis=0).tolist(),
        working_times=len(tc),independent_times=len(times),points_per_held_surface=len(held.st[0].q),initial_coefficients_exactly_zero=bool(np.all(C[0]==0)),initial_diameter_upper=CAP)
    report(o,'world-normal-quadratic-contact-corrections-repriced-on-the-whole-moving-torus.json',res);print('complete local physical focal recovery',res,flush=True)
if __name__=='__main__':main()
