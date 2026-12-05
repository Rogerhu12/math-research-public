"""Select full proper rigid poses for the entire positive disk, with one dual quaternion moment matrix for all fixed lower and moving upper anchors. Reconstruct actual bridges and check their two moving reflected caps separately."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog,least_squares
from scipy.spatial.transform import Rotation

import r939_move_the_entire_intrinsically_positive_polar_disk_rigidly_and_rebuild_the_shortened_mixed_curvature_bridge_from_its_two_actual_material_frames as body
base=body.base;arc=body.arc;g=body.g;TAU=body.TAU
r=.2875;R=body.R

def skew(p):
    x,y,z=p.T;n=0*x
    return np.stack((n,-z,y,z,n,-x,-y,x,n),axis=1).reshape(len(x),3,3)

def quat(q,p):
    return np.r_[q[0]*p[0]-q[1:]@p[1:],q[0]*p[1:]+p[0]*q[1:]+np.cross(q[1:],p[1:])]
def conjugate(q):return q*np.array([1.,-1.,-1.,-1.])
def pose_quat(q,b):
    Q=Rotation.from_quat(np.roll(q,-1)).as_matrix()
    return np.r_[Rotation.from_matrix(Q).as_rotvec(),b]
def real_pose(v):
    return Rotation.from_rotvec(v[:3]).as_matrix(),v[3:]

def read_pose(W,par):
    q,b=real_pose(par);Y=W@q.T;Y[0]+=b
    return Y

class Physical(body.Rims):
    def get(self,right,t,p,u):
        if not right or t==0.:return super().get(right,t,p,u)
        x=self.lo+self.span*p;return body.signs(self.span)*read_pose(self.src.read(x,u),self.par)
    def read(self,blend,x,u,W):
        out=np.empty_like(W);v=(x-self.lo)/self.span;lo=v<=0.;hi=v>=1.;inside=~(lo|hi)
        if lo.any():out[:,lo]=self.lower(x[lo],u,W[:,lo])
        if hi.any():out[:,hi]=read_pose(W[:,hi],self.par)
        if inside.any():out[:,inside]=body.signs(1/self.span)*blend.eval(v[inside],u,body.signs(self.span)*W[:,inside])
        return out


class Anchors:
    def __init__(self,net,lower):
        U,L,_,_,_,P,M=net;Y=lower[0].reshape(-1,3);N=body.g.unit(np.cross(lower[2],lower[1])).reshape(-1,3)
        row,col=np.indices(U.shape);i=row.ravel();j=col.ravel();flags=j>=len(P);j=j%len(P)
        self.U=U.ravel();self.L=L.ravel()
        self.Y=Y[i].copy();self.N=N[i].copy();self.Y[flags]*=body.MIRROR;self.N[flags]*=body.MIRROR
        self.P=P[j];self.M=M[j];self.p0=P.mean(axis=0);self.y0=self.Y.mean(axis=0)
    def margins(self,v,radius=r):
        Q,b=real_pose(v);d=self.P@Q.T+b-self.Y;m=self.M@Q.T;n=self.N
        sq=np.sum(d*d,axis=1);l=np.sqrt(sq);norm=.2+2*l
        a=np.sum(d*m,axis=1);c=np.sum(d*n,axis=1)
        meet=np.linalg.norm(m+n,axis=1)**2
        return np.stack((self.U-l,l-self.L,(sq-2*radius*abs(a))/norm,
               (sq-2*radius*abs(c))/norm,(sq+radius**2*(meet-4)-2*radius*abs(a+c))/norm))
    def polish(self,seeds):
        # Every solve is on the physical SO(3), with no assumption on a yaw axis.
        seeds=sorted(seeds,key=lambda v:-float(np.min(self.margins(v))))
        out=[]
        for v in seeds:
            if any(np.linalg.norm(v-s)<.055 for s in out):continue
            out.append(v)
            if len(out)>=5:break
        best=None;history=[]
        for v in out:
            for it in range(3):
                A=self.margins(v);ids=np.unique(np.argpartition(A, min(175,A.shape[1]-1),axis=1)[:,:175])
                # A smooth residual handles both reflected comparisons with the same quaternion.
                def cost(w):
                    raw=self.margins(w)[:,ids]
                    return np.r_[np.minimum(0.,raw-.004).ravel(),.013*w]
                fit=least_squares(cost,v,max_nfev=30,ftol=2.e-8,xtol=2.e-8,gtol=2.e-8)
                v=fit.x
            margins=self.margins(v);p=margins.min(axis=1)
            score=float(max(0.,-p.min())+.004*np.linalg.norm(np.minimum(0.,margins),ord='fro'))
            history.append(dict(pose=v.tolist(),minimums=p.tolist(),cost=score))
            if best is None or score<best[0]:best=score,v.copy()
        return best[1],history


class Moment:
    def __init__(self,S):
        self.S=S;self.i,self.j=np.triu_indices(8);self.w=1+(self.i!=self.j).astype(float)
        self.fixed=[];self.bound=[];self.bins=[]
        self.eq=np.stack((self.coeff(np.diag([1.,1.,1.,1.,0.,0.,0.,0.])),self.coeff(np.block([[np.zeros((4,4)),.5*np.eye(4)],[.5*np.eye(4),np.zeros((4,4))]]))))
        # A single fixed-to-moving pair and the triangle inequality bound the translation of this chosen origin.
        B=float(np.min(S.U+np.linalg.norm(S.P-S.p0,axis=1)+np.linalg.norm(S.Y-S.y0,axis=1)))+.001
        self.limit=B;Rho=np.r_[np.ones(4),np.ones(4)*B/2];lim=Rho[self.i]*Rho[self.j]
        self.bounds=[(0. if i==j else -z,z) for i,j,z in zip(self.i,self.j,lim)]+[(0.,None)]
        self.inequality=[]
        for h in range(8):
            n=np.zeros(8);n[h]=1.;self.inequality.append(self.coeff(np.outer(n,n)))
    def coeff(self,Q):return Q[...,self.i,self.j]*self.w
    def build(self,P,Y):
        n=len(P);A=np.zeros((n,4,8));d=P-Y
        A[:,0,1:4]=-d;A[:,1:4,0]=d;A[:,1:4,1:4]=-skew(P+Y);A[:,:,4:]=2*np.eye(4)
        return self.coeff(A.transpose(0,2,1)@A)
    def matrices(self,ids):
        S=self.S;p=S.P[ids]-S.p0;y=S.Y[ids]-S.y0;m=S.M[ids];n=S.N[ids]
        q=self.build(p,y);J=[-q,q];v=[-S.U[ids]**2,S.L[ids]**2]
        for t in (-1.,1.):
            J.extend((self.build(p+t*r*m,y),self.build(p,y+t*r*n),self.build(p+t*r*m,y-t*r*n)))
            v.extend((np.full(len(ids),r*r),np.full(len(ids),r*r),np.full(len(ids),4*r*r)))
        return np.concatenate(J),np.concatenate(v)
    def solve(self,start):
        S=self.S;worst=S.margins(start)
        ids=np.unique(np.argpartition(worst,70,axis=1)[:,:70]);J,v=self.matrices(ids)
        # The SE(3) seed also verifies every sign of the quaternion polynomial.
        R0,b=real_pose(start);q=np.roll(Rotation.from_matrix(R0).as_quat(),1)
        t=R0@S.p0+b-S.y0;dq=.5*quat(np.r_[0.,t],q);m=np.r_[q,dq]
        vals=self.build(S.P[ids]-S.p0,S.Y[ids]-S.y0)@(np.outer(m,m)[self.i,self.j])
        fd=float(np.max(abs(vals-np.sum((S.P[ids]@R0.T+b-S.Y[ids])**2,axis=1))))
        if fd>1e-9:raise ArithmeticError(('Rigid quaternion identity',fd))
        history=[];allids=[ids];D=np.r_[np.zeros(36),1.]
        batches=[]
        for k in range(0,len(S.U),1600):
            sel=np.arange(k,min(k+1600,len(S.U)));P,h=self.matrices(sel);batches.append((sel,P,h))
        for it in range(42):
            ps=np.array(self.inequality);rows=np.vstack((J,ps));rhs=np.r_[v,np.zeros(len(ps))]
            result=linprog(D,A_ub=np.c_[-rows,-np.ones(len(rows))],b_ub=-rhs,A_eq=np.c_[self.eq,np.zeros(2)],b_eq=[1.,0.],
                           bounds=self.bounds,method='highs')
            if not result.success:raise ArithmeticError(result.message)
            m=result.x[:-1];Z=np.zeros((8,8));Z[self.i,self.j]=m;Z[self.j,self.i]=m
            eig,V=np.linalg.eigh(Z);new_e=V[:,eig< -1.e-8].T
            for e in new_e:self.inequality.append(self.coeff(np.outer(e,e)))
            proposed=[];minimum=1.e5
            for sel,P,h in batches:
                vv=np.min((P@m-h).reshape(-1,len(sel)),axis=0);minimum=min(minimum,float(vv.min()))
                choose=np.argsort(vv)[:12];proposed.extend(sel[choose[vv[choose]<-result.x[-1]-.00001]].tolist())
            prev=np.concatenate(allids);new=np.setdiff1d(np.unique(proposed),prev)
            history.append([len(J),int(len(ps)),float(result.x[-1]),float(eig.min()),minimum,int(len(new))])
            if len(new):
                M,h=self.matrices(new);J=np.vstack((J,M));v=np.r_[v,h];allids.append(new)
            if not len(new) and not len(new_e):break
        Q=Z[:4,:4];eig,V=np.linalg.eigh(Q);dc=Z[4:,:4]@np.linalg.pinv(Q,rcond=1.e-4)
        candidates=[V[:,j] for j in range(4)];rng=np.random.default_rng(938)
        factor=V*np.sqrt(np.maximum(0.,eig))
        candidates.extend(factor@a for a in rng.normal(size=(32,4)));seeds=[start,np.zeros(6)]
        for q in candidates:
            if np.linalg.norm(q)<1e-8:continue
            q=q/np.linalg.norm(q);d=dc@q;d-=q*(q@d)
            T=2*quat(d,conjugate(q))[1:];Q=Rotation.from_quat(np.roll(q,-1)).as_matrix()
            seeds.append(pose_quat(q,T+self.S.y0-Q@self.S.p0))
        return seeds,history,Z,fd


def cap_to_image(P,N,q):
    Q,b=real_pose(q);p=P@Q.T+b;m=N@Q.T;D=p[:,None]-p[None]*body.MIRROR
    d=np.linalg.norm(D,axis=2)
    h=np.stack([np.linalg.norm(D+s*R*m[:,None],axis=2)-R for s in (-1.,1.)])
    return dict(minimum_cross_chord=float(d.min()),minimum_ordered_ball_clearance=float(h.min()))


def main(a,c):
    start=time.perf_counter();cfg=c['dual_quaternion'];src=base.Cache(base.collar.Native(base.collar.original.Source(a,c)));hard=base.transport.CachedHard(a,c)
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as f:x,u,W=f['x'],f['u'],f['W']
    net=body.network(x,u,W,cfg['cut'],4);_,_,lo,_,up,P,N=net
    output=dict(cut=cfg['cut'],times=[])
    def save():
        output['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(output,allow_nan=False)+'\n')
    for row in cfg['cases']:
        t=row['t'];lower=hard.get(False,t,x[lo],u)[:,:,up];S=Anchors(net,lower)
        d0=row['parameters'];seed=np.r_[0.,0.,d0[0],d0[1:]]
        problem=Moment(S);seeds,h,Z,e=problem.solve(seed)
        rec=dict(t=t,rank_relaxation=h,rank_one_replay_error=e,saved_matrix=arc.spec.save_npz(a.out/f'full-SE3-gram-{t}.npz',Z=Z))
        output['times'].append(rec);save()
        best,history=S.polish(seeds);rec.update(candidates=history,cross_caps=cap_to_image(P,N,best),design_radius_margins=S.margins(best,R).min(axis=1).tolist());save()
        rims=Physical(src,hard,a,c,t,cfg['cut'],best)
        b=base.transport.World(rims,t,TAU*(np.arange(640)+.281)/640,0.,*row['widths'])
        Y=rims.read(b,x,u,W)
        full=base.transport.graph.full(Y,W,x,u);full['file']=arc.spec.save_npz(a.out/f'real-positive-disk-bridge-after-SE3-selection-{t}.npz',x=x,u=u,W=Y)
        cap=x>=rims.hi
        full['upper']=g.report(np.stack((W[:,cap],Y[:,cap])))
        full['candidate_width']=body.hull_width(np.concatenate((Y[0,0],Y[0,np.flatnonzero(cap)[::3]].reshape(-1,3))))
        rec.update(selected_pose=best.tolist(),field=full);save()
    output['status']='complete';save()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
