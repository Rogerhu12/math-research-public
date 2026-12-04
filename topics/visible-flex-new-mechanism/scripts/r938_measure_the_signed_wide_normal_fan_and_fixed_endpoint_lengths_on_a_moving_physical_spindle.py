"""Measure the true normal fan through a physical-height graph and vary curves with fixed material endpoints."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from r938_follow_the_true_perpendicular_meridians_and_their_jacobi_fields_between_both_wide_material_rims import Table,dot,length

class Physical(Table):
    def __init__(self,world,count):
        super().__init__(world,count);self.cached={}
    def single(self,x,ph):
        if x not in self.cached:self.cached[x]=[(self.world.base(np.array([x]),i)[0],self.world.B(np.array([x]),i)[0]) for i in range(3)]
        ph=np.mod(ph,2*np.pi);C=[self.poly(ph,nu=j) for j in range(3)]
        def radius(i,j):
            v,b=self.cached[x][i];return C[j][:,:-3]@v+b*C[j][:,-3]
        r,rx,ru,rxx,rxu,ruu=[radius(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        e=np.stack([np.cos(ph),np.sin(ph),np.zeros_like(ph)],axis=1);u=np.stack([-e[:,1],e[:,0],e[:,2]],axis=1)
        f=np.stack((r[:,None]*e,rx[:,None]*e,ru[:,None]*e+r[:,None]*u,rxx[:,None]*e,rxu[:,None]*e+rx[:,None]*u,(ruu-r)[:,None]*e+2*ru[:,None]*u))
        for i,j in ((0,0),(2,1),(5,2)):f[i,:,2]=C[j][:,-2]+x*C[j][:,-1]
        f[1,:,2]=C[0][:,-1];f[4,:,2]=C[1][:,-1]
        return f
    def rhs_x(self,x,y):
        f=self.single(x,y[:,0]);T,U=f[1:3];w=y[:,1]
        E,F,G=dot(T,T),dot(T,U),dot(U,U);det=E*G-F**2
        if min(det)<1e-10 or not np.isfinite(w).all() or max(abs(w))>18:raise ValueError('A normal meridian left the monotone physical height chart')
        V=T+w[:,None]*U;v=length(V)
        acc=f[3]+2*w[:,None]*f[4]+w[:,None]**2*f[5]
        a,b=dot(acc,T),dot(acc,U)
        xx=(G*a-F*b)/det;uu=(E*b-F*a)/det
        N=np.cross(U,T)/np.sqrt(det)[:,None]
        e,m,n=np.einsum('jni,ni->jn',f[3:],N);K=(e*n-m*m)/det
        return np.stack((w,w*xx-uu,v,v*y[:,4],-v*K*y[:,3]),axis=1)
    def fan(self,n,steps,phase,distances):
        u=(np.arange(n)+phase)*2*np.pi/n;s0,err=self.launch(u)
        y=np.column_stack((s0[:,1],s0[:,3]/s0[:,2],np.zeros(n),s0[:,4],s0[:,5]))
        hist=[y.copy()];reached=np.ones(n,bool);stop_x=np.ones(n)
        splits=np.unique(np.r_[np.linspace(0,1,steps+1),self.world.B.knots,self.world.family.knots,self.world.end_width,1-self.world.end_width])
        for x,b in zip(splits[:-1],splits[1:]):
            dt=b-x;mid=(b+x)/2
            def safe(z,state):
                ok=reached&np.all(np.isfinite(state),axis=1)&(abs(state[:,1])<16)
                out=np.zeros_like(state)
                if np.any(ok):out[ok]=self.rhs_x(z,state[ok])
                return out,ok
            a1,m1=safe(x,y);a2,m2=safe(mid,y+dt*a1/2);a3,m3=safe(mid,y+dt*a2/2);a4,m4=safe(b,y+dt*a3)
            nxt=y+dt*(a1+2*a2+2*a3+a4)/6
            good=m1&m2&m3&m4&np.all(np.isfinite(nxt),axis=1)&(abs(nxt[:,1])<16)
            stop_x[reached&~good]=x;reached=good
            y[good]=nxt[good];hist.append(y.copy())
        hist=np.array(hist);dist=np.asarray(distances);jj=np.stack([np.interp(dist,hist[:,i,2],hist[:,i,3]) for i in range(n)],axis=1)
        if not np.any(reached):raise ValueError('No through ray in this monotone-height chart')
        observed=dist[:,None]<=y[None,:,2]
        q,z=self.world.Q.material(u);de=np.angle(np.exp(1j*(y[:,0]-q[0,0])))
        f=self.single(1.,y[:,0]);V=f[1]+y[:,1,None]*f[2];inc=dot(V,f[2])/length(V)/length(f[2]);L=y[:,2]
        mean=np.sum(jj*observed,axis=1)/np.maximum(1,observed.sum(axis=1))
        centered=np.where(observed,jj-mean[:,None],0.)
        res=np.r_[centered.ravel(),.65*de*reached,.55*inc*reached,2.3*(L-L[reached].mean())*reached,np.where(reached,0.,.35+1.-stop_x)]
        report=dict(focal=int(sum(np.any(hist[:,:,3]<=0,axis=0))),rays=n,height_guard_stops=int(sum(~reached)),arrival_lengths=[float(min(L[reached])),float(max(L[reached]))],angular=float(max(abs(de[reached]))),incidence=float(max(abs(inc[reached]))),
                    minimum_signed_jacobi=float(np.min(hist[:,:,3])),equal_arcs=[dict(arc=float(t),observed=int(sum(keep)),minimum=float(min(v[keep])) if any(keep) else None,maximum=float(max(v[keep])) if any(keep) else None) for t,v,keep in zip(dist,jj,observed)],
                    rms=float(np.sqrt(np.mean(res**2))),maximum=float(max(abs(res))),start_hard_tangent_discrepancy=err)
        return report,res,dict(u=u,x=splits,state=hist,through=reached,stop_at_x=stop_x)
    
class Paths:
    def __init__(self,world,opt):
        count,offsets,nctrl,ncell,order,phase=opt;n=int(count)
        self.u=np.tile((np.arange(n)+phase)*2*np.pi/n,len(offsets));self.v=self.u+np.repeat(np.asarray(offsets)*2*np.pi,n);self.n=n
        spans=np.linspace(0,1,nctrl-2);self.bas=BSpline(np.r_[np.zeros(3),spans,np.ones(3)],np.eye(nctrl)[:,1:-1],3)
        b,w=np.polynomial.legendre.leggauss(order);br=np.unique(np.r_[np.linspace(0,1,ncell+1),spans,world.B.knots,world.family.knots,world.end_width,1-world.end_width]);dx=np.diff(br)
        self.x=(br[:-1,None]+dx[:,None]*(1+b)/2).ravel();self.w=(dx[:,None]*w/2).ravel()
        self.B,self.Bp=self.bas(self.x),self.bas(self.x,1);self.d=nctrl-2
    def measure(self,table,c,optimization=False):
        if not hasattr(table,'path_angles'):table.path_angles={}
        cachekey=(self.u.tobytes(),self.v.tobytes())
        if cachekey not in table.path_angles:
            left=table.world.P.material(self.u)[0][0,0];right=table.world.Q.material(self.v)[0][0,0]
            table.path_angles[cachekey]=left,np.angle(np.exp(1j*(right-left)))
        left,delta=table.path_angles[cachekey];c=c.reshape(len(left),self.d)
        ph=left[:,None]+delta[:,None]*self.x+c@self.B.T;du=delta[:,None]+c@self.Bp.T
        x=np.broadcast_to(self.x,ph.shape)
        f=table.field(x.ravel(),ph.ravel()).reshape(6,*ph.shape,3)
        v=f[1]+du[:,:,None]*f[2];spd=length(v);T=v/spd[:,:,None];ell=spd@self.w
        Ru=dot(T,f[4]+du[:,:,None]*f[5]);su=dot(T,f[2])
        grad=(Ru*self.w)@self.B+(su*self.w)@self.Bp
        if optimization:return float(sum(ell)),grad.ravel()
        diff=ell.reshape(-1,self.n);res=(diff-diff.mean(axis=1)[:,None])
        report=dict(ranges=[[float(min(g)),float(max(g))] for g in diff],maximum_spread=float(max(np.ptp(diff,axis=1))),gradient=float(np.max(abs(grad))))
        return report,res.ravel()
    def fit(self,table,initial,iterations):
        shape=(len(self.u),self.d);v=np.zeros(shape).ravel() if initial is None else initial.ravel()
        obj=lambda c:self.measure(table,c,True)
        fit=minimize(obj,v,jac=True,method='L-BFGS-B',bounds=[(-1.3,1.3)]*len(v),options=dict(maxiter=iterations,maxcor=12,ftol=2e-12,gtol=3e-7))
        c=fit.x.reshape(shape);report,res=self.measure(table,c);report.update(iterations=int(fit.nit),converged=bool(fit.success))
        return report,res,c
