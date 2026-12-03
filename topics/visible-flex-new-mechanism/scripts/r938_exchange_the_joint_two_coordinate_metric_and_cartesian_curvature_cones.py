"""Convex finite steps for two moving labels and one spatial field against an explicitly frozen metric."""
import numpy as np
from scipy.optimize import linprog
import r938_evaluate_both_material_coordinates_and_the_cartesian_field_on_the_same_sphere as warp

dot=warp.dot


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-25)


class Step:
    def __init__(self,F,ref,t,u,base,c,op,stage):
        self.f,self.ref,self.t,self.u,self.base,self.c,self.op=F,ref,t,u,base,c,op
        self.P=F.jets(c,t,u);self.X=base+self.P[:,:,:3]
        self.A,self.G,self.N,self.area,self.k,self.kr=warp.geometry(self.X)
        self.D=np.moveaxis(self.P[1:3,:,3:],0,-1)+np.eye(2)
        self.h0=t+self.P[0,:,3];self.h=ref.interior(self.h0);self.h1=ref.interior(self.h0,1)
        self.B=self.h[:,:,None]*self.D;self.inv=np.linalg.inv(self.B)
        Z=self.A@self.inv;e,ev=np.linalg.eigh(Z.swapaxes(-1,-2)@Z)
        er=float(abs(e-1).max());self.err=min(.97,max(.03,stage[0]*er))
        self.a=np.sqrt(1-self.err);self.b=np.sqrt(1+self.err)
        self.K=max(1/op['reach'],stage[1]*float(abs(self.k).max()))
        self.gamma=np.linalg.solve(self.G,self.A.swapaxes(-1,-2)@np.moveaxis(self.X[3:],0,-1))
        self.grid_dirs=np.stack((np.cos(np.arange(op['angular_rays'])*np.pi/op['angular_rays']),
                                 np.sin(np.arange(op['angular_rays'])*np.pi/op['angular_rays'])),axis=-1)
        self.metric_dirs=[self.inv@ev[:,:,i,None] for i in (0,1)]
        self.metric_dirs=[q[...,0] for q in self.metric_dirs]+[self.inv@v for v in self.grid_dirs]
        self.shape_dirs=[self.kr[:,:,j] for j in (0,1)]
        chol=np.linalg.inv(np.linalg.cholesky(self.G)).swapaxes(-1,-2)
        self.shape_dirs.extend(chol@v for v in self.grid_dirs)
        self.rows=[];self.rhs=[];self.count=F.nr*F.nm;self.cache={}
        self.step_limits=np.repeat(np.asarray(stage[2:7]),self.count)
        self.report=dict(working_sites=len(t),eps_target=self.err,curvature_target=self.K,
            original_sampled_metric=er,old_working_curvature=float(abs(self.k).max()))

    def part(self,axis,d,ids):
        key=(axis,d)
        if key not in self.cache:
            i,j=warp.ORD[d]
            self.cache[key]=self.f.tensor(self.t,self.u,axis,i,j)
        return self.cache[key][ids]

    def matrix(self,ids,coeff):
        # coeff = [row,jet,one of X,Y,Z,meridian,angle]
        return np.hstack([sum(self.part(a,j,ids)*coeff[:,j,a,None] for j in range(6) if np.any(coeff[:,j,a]))
                         if np.any(coeff[:,:,a]) else np.zeros((len(ids),self.count)) for a in range(5)])

    def add(self,category,ids,coeff,val,dx):
        A=self.matrix(ids,coeff);B=np.zeros((len(ids),self.f.size+4));B[:,:self.f.size]=A
        B[:,self.f.size+category]=-1.
        self.rows.append(B);self.rhs.append(A@dx-val)

    def pass_at(self,dx):
        P=self.f.jets(dx,self.t,self.u);J=self.X+P[:,:,:3];A=np.moveaxis(J[1:3],0,-1)
        V=P[0,:,3];dD=np.moveaxis(P[1:3,:,3:],0,-1)
        eta=self.op['young_weight'];M1,M2=self.ref.bounds
        groups=[[],[],[]]
        for z in self.metric_dirs:
            D0z=(self.D@z[...,None])[...,0];dDz=(dD@z[...,None])[...,0]
            B0=self.h*D0z;h=np.linalg.norm(B0,axis=1)
            Bt=B0+self.h*dDz+self.h1*V[:,None]*D0z
            R=(.5*M2*V[:,None]**2*abs(D0z)+.5*M1*(eta*V[:,None]**2*h[:,None]+dDz**2/(eta*h[:,None]))).sum(1)
            r0=(M2*V[:,None]*abs(D0z)+M1*eta*V[:,None]*h[:,None]).sum(1)
            rD=M1*dDz/(eta*h[:,None])
            P0=(self.A@z[...,None])[...,0];now=(A@z[...,None])[...,0]
            for side in (0,1):
                if side==0:
                    value=np.linalg.norm(now,axis=1)+self.b*R-self.b*dot(unit(B0),Bt)
                    cg=unit(now);cb=-self.b*unit(B0);fac=self.b
                else:
                    value=self.a*(np.linalg.norm(Bt,axis=1)+R)-dot(unit(P0),now)
                    cg=-unit(P0);cb=self.a*unit(Bt);fac=self.a
                keep=min(self.op['cuts_per_ray'],len(h));ids=np.argpartition(value/h,-keep)[-keep:]
                v=z[ids];co=np.zeros((len(ids),6,5));zr=cg[ids]
                co[:,1,:3]=v[:,0,None]*zr;co[:,2,:3]=v[:,1,None]*zr
                ctl=(cb*self.h+fac*rD)[ids]
                co[:,1,3:]=v[:,0,None]*ctl;co[:,2,3:]=v[:,1,None]*ctl
                co[:,0,3]=(np.sum(cb*self.h1*D0z,axis=1)+fac*r0)[ids]
                groups[side].append((ids,co/h[ids,None,None],value[ids]/h[ids]))
        for z in self.shape_dirs:
            a,b=z.T;zz=np.stack((a*a,2*a*b,b*b),axis=-1)
            ga=(self.gamma@zz[...,None])[...,0]
            W=(np.moveaxis(J[3:],0,-1)@zz[...,None])[...,0]-(A@ga[...,None])[...,0]
            old=(self.A@z[...,None])[...,0];now=(A@z[...,None])[...,0]
            den=dot(old,old);L=2*dot(old,now)-den
            val=np.linalg.norm(W,axis=1)/self.K-L
            keep=min(self.op['cuts_per_ray'],len(den));ids=np.argpartition(val/den,-keep)[-keep:]
            e=unit(W[ids])/self.K;co=np.zeros((len(ids),6,5))
            co[:,1,:3]=-ga[ids,0,None]*e-2*a[ids,None]*old[ids]
            co[:,2,:3]=-ga[ids,1,None]*e-2*b[ids,None]*old[ids]
            co[:,3:,:3]=zz[ids,:,None]*e[:,None,:]
            groups[2].append((ids,co/den[ids,None,None],val[ids]/den[ids]))
        stats=[]
        for category,grp in enumerate(groups):
            ids,C,V=(np.concatenate(a) for a in zip(*grp,strict=True))
            take=np.argsort(-V)[:self.op['cuts_each']]
            self.add(category,ids[take],C[take],V[take],dx);stats.append(float(V.max()))
        return stats

    def directions(self,checkpoint):
        out=[];dc=np.zeros(self.f.size)
        for exchange in range(self.op['exchanges']):
            violation=self.pass_at(dc);n=self.f.size
            T=np.zeros((2*n,n+4));T[:n,:n]=np.eye(n);T[n:,:n]=-np.eye(n)
            T[:,-1]=-np.tile(self.step_limits,2)
            res=linprog(np.r_[np.zeros(n),self.op['penalties']],A_ub=np.vstack((*self.rows,T)),
                        b_ub=np.r_[np.concatenate(self.rhs),np.zeros(2*n)],
                        bounds=list(zip(-self.step_limits,self.step_limits,strict=True))+[(0,None)]*3+[(0,1)],
                        method='highs',options={'time_limit':self.op['lp_seconds']})
            log=dict(exchange=exchange,code=int(res.status),message=res.message,violations_at_separator=violation,
                     rows=sum(len(x) for x in self.rows),working=self.report)
            if not res.success:checkpoint(None,log);break
            dc=res.x[:n];log.update(epigraph=res.x[n:n+3].tolist(),trust=float(res.x[-1]))
            checkpoint(dc,log);out.append(dc.copy())
        return out
