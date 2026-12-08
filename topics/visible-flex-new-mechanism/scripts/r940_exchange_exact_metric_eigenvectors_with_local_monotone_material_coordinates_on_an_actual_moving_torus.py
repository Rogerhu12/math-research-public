"""Sparse variations of a complete moving material chart for an actual two-jet torus oracle."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,kron,hstack,vstack
from fixed_mark_charts import clock
from primal_cones import MaterialCones
from complete_primal import price_all
from local_monotone import LocalCardinal


def sparse_time(local,node,nt):
    nr,nc=local.shape
    return hstack([csr_matrix((nr,node*nc)),local,csr_matrix((nr,(nt-1-node)*nc))],format='csr')


class LocalCoordinates:
    def __init__(self,world,base,anchors,shape=(17,19),nt=11):
        self.world=world;self.base=base;self.anchors=anchors
        self.local=LocalCardinal(shape,anchors);self.nt=nt;self.n=2*self.local.n*nt
        self.layers=[]

    def chart(self,t,z,extra=None):
        q,J=self.base(t,z)
        for a,C,order in self.layers+([] if extra is None else [extra]):
            q,J=self.local.apply(q,J,C,t,a,order)
        return q,J

    def prices(self,t,z,extra=None):
        q,J=self.chart(t,z,extra);W=self.world(t,q)
        B=J.swapaxes(1,2)@W[:,1:3]
        return B@B.swapaxes(1,2)

    def rows(self,t,z,v):
        q,J=self.chart(t,z);W=self.world(t,q);e=np.einsum('pij,pj->pi',J,v)
        T=W[:,1:3];H=W[:,[3,4,4,5]].reshape(-1,2,2,3);ray=np.einsum('pa,pai->pi',e,T)
        f=np.einsum('pa,pabi,pi->pb',e,H,ray);g=np.einsum('pi,pbi->pb',ray,T)
        res=csr_matrix((len(q),self.n))
        for i,w in clock(t,self.nt):
            P,X,Y=self.local.tables(q,i in (0,self.nt-1))
            d=X.multiply(e[:,0,None])+Y.multiply(e[:,1,None])
            mat=hstack([P.multiply(f[:,j,None])+d.multiply(g[:,j,None]) for j in range(2)],format='csr')
            res+=sparse_time(2*w*mat,i,self.nt)
        return res

    def direction(self,t,z,C):
        q,J=self.chart(t,z);W=self.world(t,q);T=W[:,1:3];H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        v=[];grad=[]
        for axis in (0,1):
            f,d=self.local.scalar(q,C,t,axis);v.append(f);grad.append(d)
        v=np.stack(v,1);grad=np.stack(grad,1)
        B=J.swapaxes(1,2)@T
        dB=J.swapaxes(1,2)@(np.einsum('pabi,pb->pai',H,v)+grad.swapaxes(1,2)@T)
        d=B@dB.swapaxes(1,2)
        return d+d.swapaxes(1,2)

    def coefficient_conditions(self,trust):
        l=self.local;nt=self.nt;n=l.n
        ids=np.arange(n).reshape(l.nx,l.ny);I=eye(n,format='csr')
        def difference(axis):
            index=np.roll(ids,1,axis=axis).ravel();return [l.nx,l.ny][axis]*(I[index]-I)
        z=csr_matrix((n,n))
        mono=kron(eye(nt),vstack([hstack([difference(0),z]),hstack([z,difference(1)])]),format='csr')
        lines=[]
        for node in (0,nt-1):
            A=l.anchor_matrix
            empty=csr_matrix(A.shape)
            lines.append(sparse_time(vstack([hstack([A,empty]),hstack([empty,A])]),node,nt))
        eq=vstack(lines,format='csr')
        return mono,eq

    def step(self,times,z,iteration=0,trust=.014,band=.017):
        times=np.asarray(times);G=np.array([self.prices(t,z) for t in times]);cone=MaterialCones(G,band,20,True)
        N=self.n;R=len(cone.ids)*3
        mono,eq=self.coefficient_conditions(trust);mg=hstack([mono,csr_matrix((mono.shape[0],R+1))]);mgval=np.full(mono.shape[0],.83)
        eq=hstack([eq,csr_matrix((eq.shape[0],R+1))],format='csr')
        rows=[];bound=[];freed=np.zeros(len(cone.ids),bool);parts=cone.initial();hist=[]
        def jvp(i,ix,v):return self.rows(times[i],z[ix],v)
        for it in range(6):
            for i,sg,ix,v in parts:freed[cone.local[ix]]=True
            A,y=cone.generate(parts,jvp,N);rows.append(A);bound.append(y)
            width=np.r_[np.full(N,trust),np.repeat(.04*freed,3)]
            lp=linprog(np.r_[np.zeros(N+R),1.],A_ub=vstack([mg,*rows],format='csr'),b_ub=np.r_[mgval,np.concatenate(bound)],
                A_eq=eq,b_eq=np.zeros(eq.shape[0]),bounds=[(-a,a) for a in width]+[(-.055,0.)],method='highs')
            if not lp.success:return dict(accepted=False,reason=lp.message,cut=hist,prior=cone.base)
            C=lp.x[:N].reshape(self.nt,2,self.local.nx,self.local.ny)
            D=np.array([self.direction(t,z[cone.ids],C) for t in times])
            excess,parts=cone.separate(D,lp.x[N:-1],lp.x[-1],tolerance=2e-5,max_each=80)
            hist.append([it,A.shape[0],lp.fun,excess])
            if not parts:break
        cuts=self.local.slope_floor(C);order=(0,1) if iteration%2==0 else (1,0)
        pre=self.prices(times[len(times)//2],z[:15]);ep=3e-5
        plus=self.prices(times[len(times)//2],z[:15],(ep,C,order));minus=self.prices(times[len(times)//2],z[:15],(-ep,C,order))
        fd=abs((plus-minus)/(2*ep)-self.direction(times[len(times)//2],z[:15],C)).max()
        if fd>3e-5:raise ArithmeticError(('actual sequential chart Jacobian',fd))
        trial=[]
        for a in [1.,.5,.25,.125,.0625,.03125,.015625]:
            slack=[1+a*float(v) for v in cuts]
            if min(slack)<.08:continue
            rational=self.local.certify(C,a);desc=(a,C,order)
            gp=np.array([self.prices(t,z,desc) for t in times]);new,H=price_all(gp,20)
            trial.append([a,new['whole_table_primal_epsilon'],min(float(x) for x in rational)])
            if new['whole_table_primal_epsilon']<cone.base['pairwise_or_crossing_lower_epsilon']-6e-6:
                self.layers.append(desc)
                return dict(accepted=True,prior=cone.base,updated=new,step=a,order=order,certificate=list(map(str,rational)),fd=fd,cut=hist,trials=trial)
        return dict(accepted=False,prior=cone.base,fd=fd,cut=hist,trials=trial)

    def save(self,path):
        np.savez_compressed(path,steps=[float(a) for a,_,_ in self.layers],controls=np.array([C for _,C,_ in self.layers]),
            order=np.asarray([list(v) for _,_,v in self.layers],int),shape=[self.local.nx,self.local.ny],knots=self.nt,
            anchors=self.anchors.z)
