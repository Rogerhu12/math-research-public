"""Metric, all ordered material angles, both curvatures and the two signed contact clouds in one affine field."""
import numpy as np
from scipy.optimize import linprog

import r938_move_the_accepted_whole_sphere_across_the_left_curvature_peak_and_both_signed_normal_balls as phys
import r938_join_a_circle_orbit_tail_to_the_actual_wide_sphere_and_solve_its_physical_acceleration as old


def unit(x):
    return x/np.maximum(np.linalg.norm(x,axis=-1),1e-20)[:,None]


class Cone:
    def __init__(self,S,t,u,anchor,H,cloud,cloud_anchor,c,report,op,factor):
        self.S,self.t,self.u,self.anchor,self.H=S,t,u,anchor,H
        self.cloud,self.ca,self.c=cloud,cloud_anchor,c;self.op=op
        self.J=S.field(t,u,anchor,c);self.C=S.field(*cloud,cloud_anchor,c)
        self.A,self.G,self.N,_,self.curv,self.dirs=phys.geom(self.J)
        self.Gamma=np.linalg.solve(self.G,self.A.swapaxes(-1,-2)@np.moveaxis(self.J[3:],0,-1))
        g=self.G/self.H[:,None,:]/self.H[:,:,None]
        # A severe metric mismatch still has positive smallest stretch. Control the lower and
        # upper singular values separately when one symmetric epsilon>=1 would remove the lower gate.
        eig=np.linalg.eigvalsh(g)
        self.lo=min(.999,max(.04,np.sqrt(eig.min())+factor*(1-np.sqrt(eig.min()))))
        self.hi=max(1.001,np.sqrt(eig.max())-factor*(np.sqrt(eig.max())-1))
        self.ph=np.sqrt(1+max(.008,(1-factor)*report['ordered_phase'][0]))
        self.K=max(1/op['reach'],(1-factor)*report['curvature'][0]);self.r=op['reach']
        self.limits=S.step_limits(op)
        self.rays=np.c_[np.cos(np.pi*np.arange(op['angles'])/op['angles']),np.sin(np.pi*np.arange(op['angles'])/op['angles'])]
        self.blocks=[];self.bounds=[];self.working=[];self.stations=np.unique(t)
        self.index=[np.flatnonzero(t==v) for v in self.stations]

    def store(self,kind,A,val,dx):
        M=np.zeros((len(val),self.S.size+7));M[:,:self.S.size]=A;M[:,self.S.size+kind]=-1
        self.blocks.append(M);self.bounds.append(A@dx-val)

    def rows(self,ids,q):
        return phys.position_rows(self.S,self.t,self.u,self.anchor,ids,q)

    def separate(self,dx,keep):
        S=self.S;n=len(self.t);z=self.c+dx
        J=S.field(self.t,self.u,self.anchor,z);A,G,_,_,k,ev=phys.geom(J)
        g=G/self.H[:,None,:]/self.H[:,:,None];_,vr=np.linalg.eigh(g)
        dirs=[vr[:,:,i]/self.H for i in (0,1)]+[v/self.H for v in self.rays]
        groups=[[],[],[]]
        def collect(cat,values,vectors,coeff,den):
            a=values/den;keep=min(self.op['per_ray'],len(a));ids=np.argpartition(a,-keep)[-keep:]
            co=np.zeros((len(ids),6,3));v=vectors[ids];e=coeff[ids]
            co[:,1]=v[:,0,None]*e/den[ids,None];co[:,2]=v[:,1,None]*e/den[ids,None]
            groups[cat].append((a[ids],ids,co))
        for v in dirs:
            X=(A@v[...,None])[...,0];X0=(self.A@v[...,None])[...,0]
            az=np.linalg.norm(v*self.H,axis=-1)
            collect(0,np.linalg.norm(X,axis=-1)-self.hi*az,v,unit(X),az)
            collect(1,self.lo*az-phys.dot(unit(X0),X),v,-unit(X0),az)
        inv=np.linalg.inv(np.linalg.cholesky(self.G)).swapaxes(-1,-2)
        shape=[self.dirs[:,:,i] for i in (0,1)]+[ev[:,:,i] for i in (0,1)]+[inv@v for v in self.rays]
        for v in shape:
            a,b=v.T;zz=np.c_[a*a,2*a*b,b*b];gamma=(self.Gamma@zz[...,None])[...,0]
            W=(np.moveaxis(J[3:],0,-1)@zz[...,None])[...,0]-(A@gamma[...,None])[...,0]
            oldv=(self.A@v[...,None])[...,0];newv=(A@v[...,None])[...,0]
            den=phys.dot(oldv,oldv);val=(np.linalg.norm(W,axis=-1)/self.K-2*phys.dot(oldv,newv)+den)/den
            count=min(self.op['per_ray'],len(val));ids=np.argpartition(val,-count)[-count:]
            e=unit(W[ids])/self.K;co=np.zeros((len(ids),6,3))
            co[:,1]=-gamma[ids,0,None]*e-2*a[ids,None]*oldv[ids]
            co[:,2]=-gamma[ids,1,None]*e-2*b[ids,None]*oldv[ids]
            co[:,3:]=zz[ids,:,None]*e[:,None,:]
            groups[2].append((val[ids],ids,co/den[ids,None,None]))
        maxima=[]
        for kind,rr in enumerate(groups):
            v,idx,co=(np.concatenate(z) for z in zip(*rr,strict=True));chosen=np.argsort(-v)[:self.op['cuts']]
            if keep:self.store(kind,self.rows(idx[chosen],co[chosen]),v[chosen],dx)
            maxima.append(float(max(v)))
        # Find actual ordered witnesses on each full working circle at this candidate. The numerator
        # norm is convex and the denominator uses its original supporting unit tangent.
        posa=[];posb=[];rowsa=[];rowsb=[];vals=[]
        for ids in self.index:
            E,Q,U=g[ids,0,0],g[ids,0,1],g[ids,1,1]
            _,a,b=old.ordered(E,Q,U);a=int(ids[a]);b=int(ids[b])
            I=np.linalg.inv(np.linalg.cholesky(G[a]));_,e=np.linalg.eigh(I@G[b]@I.T)
            v=I.T@e[:,-1];ax=A[a]@v;bx=A[b]@v;zero=self.A[a]@v
            e1=bx/max(1.e-20,np.linalg.norm(bx));e0=zero/max(1.e-20,np.linalg.norm(zero))
            den=np.linalg.norm(zero);vv=(np.linalg.norm(bx)-self.ph*(e0@ax))/den
            aa=np.zeros((6,3));bb=aa.copy()
            aa[1:3]=-self.ph*v[:,None]*e0[None,:]/den;bb[1:3]=v[:,None]*e1[None,:]/den
            posa.append(a);posb.append(b);rowsa.append(aa);rowsb.append(bb);vals.append(vv)
        vals=np.asarray(vals);ix=np.argsort(-vals)[:self.op['phase_cuts']]
        if keep:self.store(3,self.rows(np.asarray(posa)[ix],np.asarray(rowsa)[ix])+self.rows(np.asarray(posb)[ix],np.asarray(rowsb)[ix]),vals[ix],dx)
        maxima.append(float(max(vals)))
        cj=S.field(*self.cloud,self.ca,z);measured,pairs=phys.signed_pairs(cj,self.r,self.op['ball_cuts'],self.op['short'])
        for i,ps in enumerate(pairs):
            if ps:
                vals,rows=phys.pair_cuts(S,self.cloud,self.ca,self.C,cj,ps,self.r)
                if keep:self.store(4+i,rows,vals,dx)
                maxima.append(float(max(vals)))
            else:maxima.append(None)
        return dict(violations=maxima,signed_balls=measured,maximum_work_curvature=float(abs(k).max()),
                    upper_length=self.hi,lower_length=self.lo,phase_factor=self.ph,curvature_goal=self.K,rows=sum(len(x) for x in self.blocks))

    def directions(self,save):
        out=[];n=self.S.size;d=np.zeros(n)
        T=np.zeros((2*n,n+7));T[:n,:n]=np.eye(n);T[n:,:n]=-np.eye(n);T[:,-1]=-np.tile(self.limits,2)
        for i in range(self.op['exchanges']):
            v=self.separate(d,True)
            res=linprog(np.r_[np.zeros(n),self.op['weights']],A_ub=np.vstack((*self.blocks,T)),
                b_ub=np.r_[np.concatenate(self.bounds),np.zeros(2*n)],
                bounds=list(zip(-self.limits,self.limits,strict=True))+[(0,None)]*6+[(0,1)],method='highs',
                options={'time_limit':self.op['lp_seconds']})
            rec=dict(exchange=i,status=int(res.status),message=res.message,separation=v)
            if not res.success:save(None,rec);break
            d=res.x[:n];rec['master_epigraph']=res.x[n:].tolist()
            if i==self.op['exchanges']-1:rec['postsolve_separator']=self.separate(d,False)
            save(d,rec);out.append(d.copy())
        return out
