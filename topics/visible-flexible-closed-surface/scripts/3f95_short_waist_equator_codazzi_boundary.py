"""A radial boundary-value solve for the two Codazzi components of the original R395 metric."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.sparse import bmat, block_diag, csr_matrix, eye, vstack
from scipy.sparse.linalg import spsolve

s=importlib.util.spec_from_file_location('cauchy',Path(__file__).with_name('3f95_short_waist_equator_codazzi_front.py'))
C=importlib.util.module_from_spec(s);s.loader.exec_module(C)


class Boundary:
    def __init__(self,body,end,count,modes,order=4,tail=0.):
        self.tail=tail
        self.integration_order=order
        self.grid=np.linspace(1.,end,count+1)
        self.step=self.grid[1]-1.
        self.order=3*np.arange(1,modes+1)
        self.width=2*modes+1
        self.d=modes
        self.u=2*np.pi*np.arange(6*modes+3)/(3*(6*modes+3))
        self.cos=np.column_stack((np.ones_like(self.u),np.cos(np.outer(self.u,self.order))))
        self.sin=np.sin(np.outer(self.u,self.order))
        self.pc=self.cos.T*2/len(self.u);self.pc[0]/=2
        self.ps=self.sin.T*2/len(self.u)
        self.high=3*np.arange(modes+1,3*modes+2)
        self.phigh=2*np.cos(np.outer(self.high,self.u))/len(self.u)
        self.dc=np.vstack((np.zeros(modes),np.diag(self.order)))
        self.ds=np.column_stack((np.zeros(modes),-np.diag(self.order)))
        self.cn=np.pad(self.cos,((0,0),(0,modes)))
        self.sm=np.pad(self.sin,((0,0),(modes+1,0)))
        self.eye=np.eye(self.width)
        flow=C.equator.Flow(body,72,21)
        def local(v):
            e,ev,f,fv,fvv=flow.metric(v)
            kg=-(fvv-fv*ev/(2*e))/(f*e)
            return (np.sqrt(e)/f,fv/f,kg,f,fv/np.sqrt(e))
        self.coeff=[local(v) for v in self.grid]
        self.mid=[local((v+w)/2) for v,w in zip(self.grid,self.grid[1:])]
        x,w=np.polynomial.legendre.leggauss(48)
        self.t=(x+1)*np.pi/6;self.w=w*np.pi/6
        self.shape=self.grid.size,self.width

    def flattened(self,x):
        return np.asarray(x,dtype=float).reshape(self.shape)

    def initial(self):
        v=np.array(self.coeff)
        z=np.zeros(self.shape)
        z[:,0]=np.sqrt(np.maximum(.16,1-v[:,4]**2))/v[:,3]
        z[:,1]=.52/z.shape[0]*np.linspace(0,z.shape[0],z.shape[0])[::-1]/v[:,3]
        return z

    def dynamics(self,x,coeff):
        a,p,kg,_,_=coeff
        n,m=self.cn@x,self.sm@x
        if n.min()<.075:
            raise ArithmeticError("normal curvature lost positivity")
        l=(kg+m*m)/n
        jl=(-l/n)[:,None]*self.cn+(2*m/n)[:,None]*self.sm
        fl=self.pc@l
        jfl=self.pc@jl
        k=self.d
        right=np.r_[a*self.dc@x[k+1:]+p*(fl-x[:k+1]),a*self.ds@fl-2*p*x[k+1:]]
        jright=np.vstack((a*self.dc@self.eye[k+1:]+p*(jfl-self.eye[:k+1]),
                          a*self.ds@jfl-2*p*self.eye[k+1:]))
        tr=l+n
        disc=np.hypot(l-n,2*m)
        maxk=.5*(np.abs(tr)+disc)
        jac_k=.5*(np.sign(tr)[:,None]*(jl+self.cn)+
                  ((l-n)[:,None]*(jl-self.cn)+(4*m)[:,None]*self.sm)/np.maximum(disc[:,None],1e-13))
        return right,jright,maxk,jac_k

    def angle(self,first):
        f=self.coeff[0][3]
        H=np.sin(np.outer(self.t,self.order))/self.order
        theta=self.t+H@(f*first[1:self.d+1])
        gain=np.sin(theta)-np.cos(theta)/np.sqrt(3.)
        gainp=np.cos(theta)+np.sin(theta)/np.sqrt(3.)
        return (f*self.w@gain,np.r_[0,f*f*(self.w*gainp)@H,np.zeros(self.d)])

    def equations(self,X,material,penalty,smooth):
        states=[self.dynamics(x,g) for x,g in zip(X,self.coeff)]
        h=self.step;d=self.width
        blocks=[];rows=[]
        # Trapezoidal residual. Both radial boundaries participate in the solve.
        for i,((a,A,_,_),(b,B,_,_)) in enumerate(zip(states,states[1:])):
            if self.integration_order==2:
                rhs=(a+b)/2;left,right=A/2,B/2
            else:
                y=(X[i]+X[i+1])/2+(h/8)*(a-b)
                f,D,_,_=self.dynamics(y,self.mid[i])
                rhs=(a+4*f+b)/6
                left=(A+4*D@(.5*self.eye+h*A/8))/6
                right=(B+4*D@(.5*self.eye-h*B/8))/6
            rows.append((X[i+1]-X[i])/h-rhs)
            blocks.append((csr_matrix(-self.eye/h-left),csr_matrix(self.eye/h-right)))
        diag=block_diag([a for a,b in blocks],format='csr')
        sub=block_diag([b for a,b in blocks],format='csr')
        from scipy.sparse import hstack
        empty=csr_matrix((diag.shape[0],d))
        J=[hstack([diag,empty])+hstack([empty,sub])]
        f=self.coeff[0][3]
        value,grad=self.angle(X[0])
        r0=np.r_[X[0,0]-1/f,X[0,self.d+1:],value-material]
        j0=np.vstack((self.eye[0],self.eye[self.d+1:],grad))
        rows.append(20*r0);J.append(hstack((csr_matrix(20*j0),csr_matrix((len(r0),X[1:].size)))))
        # Numerical selection terms. The full fixed-metric immersion is assessed independently.
        kk=[];reg=[]
        order=np.r_[0,self.order,self.order]
        cost=smooth*(order/self.order[-1])**3
        for x,(_,_,k,jk),coef in zip(X,states,self.coeff):
            fac=penalty/np.sqrt(len(k))
            active=k>2.47
            kk.append(fac*np.maximum(0,k-2.47))
            penalty_rows=[np.diag(cost),fac*jk*active[:,None]]
            rows.extend((cost*x,kk[-1]))
            if self.tail:
                # Only l=(K+m^2)/n contributes angular frequencies above the
                # trial space. Price the two actual unprojected Codazzi residuals.
                n,m=self.cn@x,self.sm@x
                a,p,kg,_,_=coef
                l=(kg+m*m)/n
                jl=(-l/n)[:,None]*self.cn+(2*m/n)[:,None]*self.sm
                mult=self.tail*np.hypot(p,a*self.high)
                rows.append(mult*(self.phigh@l))
                penalty_rows.append(mult[:,None]*(self.phigh@jl))
            reg.append(csr_matrix(np.vstack(penalty_rows)))
        J.append(block_diag(reg,format='csr'))
        return np.concatenate(rows),vstack(J,format='csr'),max(max(row[2]) for row in states),value

    def solve(self,X,material,steps):
        for penalty,smooth in ((.06,.001),(.012,.00025),(.002,.00006)):
            damp=1e-3
            for i in range(steps):
                y,J,k,mat=self.equations(X,material,penalty,smooth)
                S=J.T@J
                dx=spsolve(S+damp*eye(S.shape[0]),-J.T@y).reshape(X.shape)
                improved=False
                for a in (1.,.5,.25,.125,.0625,.02,.005):
                    try:
                        z,_,K,M=self.equations(X+a*dx,material,penalty,smooth)
                    except ArithmeticError:
                        continue
                    if z@z<y@y:
                        X+=a*dx
                        damp=max(1e-11,damp*(.25 if a>=.5 else 2))
                        improved=True
                        if i%4==0 or i==steps-1:
                            print('step',penalty,i+1,a,np.linalg.norm(z),K,M,flush=True)
                        break
                if not improved:
                    damp*=8
                    if damp>1e3: break
        return X


def main(o):
    with np.load(o.parent,allow_pickle=False) as p:
        co=p['c'].copy()
        if C.F.R.sha(co)!=o.expected or str(p['basis'])!=C.F.LAYOUT:raise ValueError('physical/metric identity')
        body=C.F.Outer(int(p['spans']),co)
    model=Boundary(body,o.end,o.panels,o.modes,o.order,o.tail)
    X=model.initial()
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as f:
            if str(f['field'])!=o.expected:raise ValueError('different fixed reference')
            old=f['shape'];v=f['v'];k=(old.shape[1]-1)//2
        m=min(k,model.d)
        for j in range(m+1):X[:,j]=np.interp(model.grid,v[::-1],old[::-1,j])
        for j in range(m):X[:,model.d+1+j]=np.interp(model.grid,v[::-1],old[::-1,k+1+j])
    X=model.solve(X,o.material,o.steps)
    y,J,k,mat=model.equations(X,o.material,.002,.00006)
    ode=(X.shape[0]-1)*model.width
    print('boundary',json.dumps(dict(K=k,material=mat,raw_pde=np.max(np.abs(y[:ode])),clamp=np.max(np.abs(y[ode:ode+model.d+2]))/20)),flush=True)
    np.savez(o.out,v=model.grid,shape=X,field=o.expected,order=model.order,
             target='R395-original-angular-mean-and-original-inner-marks',material=mat,radial_quadrature=o.order,tail=o.tail)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--end',type=float,default=.56)
    p.add_argument('--modes',type=int,default=6);p.add_argument('--panels',type=int,default=45)
    p.add_argument('--steps',type=int,default=30);p.add_argument('--material',type=float,default=.1905)
    p.add_argument('--tail',type=float,default=0.);p.add_argument('--order',type=int,choices=(2,4),default=4);p.add_argument('--warm',type=Path);main(p.parse_args())
