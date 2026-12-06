"""Integrate a physical cylindrical world map without differentiating the evolving angles in its radial ODE.

For h=g-dr^2=(a dy+b ds)^2+(c ds)^2, the two target one-forms are the rotation
by theta of this orthonormal coframe: theta1=dH and theta2=r dbeta.
The radial component of their joint closure is a scalar ODE; the tangential
component is the scalar tested residual. Actual derivatives of the integrated
world field are measured independently, including on the other angular grid.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import cumulative_simpson
from sweep import Sweep,verify_world
from physical import dot,J2,rotation,diff
import cap

def lift(v,h):
    return np.stack((v[...,0],h,v[...,1]),axis=-1)

class Coframe:
    def __init__(self,t,n,fine,prior):
        self.source=w=Sweep(t,n,fine,prior);self.y=y=w.W.y;self.n=n;self.s=w.s;self.phase=t
        # Half-steps are new radial metric data for the simultaneous closure.
        self.grid=np.empty(2*len(y)-1);self.grid[::2]=y;self.grid[1::2]=(y[:-1]+y[1:])/2
        data=[w.data(float(h)) for h in self.grid]
        self.radial=np.stack([a for a,b in data],axis=1)
        self.ref=np.asarray([b for a,b in data]);X,Q,P,QQ,PQ,PP=self.ref.transpose(2,0,1,3)
        self.metric_parts=np.stack((dot(Q,Q),dot(Q,P),dot(P,P),dot(Q,QQ),dot(Q,PQ),dot(P,QQ),dot(P,PQ)))
        T=np.stack((Q,P),axis=2);d2=np.stack((QQ,PQ,PP),axis=2)
        inv=np.linalg.inv(T@T.swapaxes(-1,-2))
        self.gamma=(d2@T.swapaxes(-1,-2))@inv
        N=np.cross(Q,P);N/=np.linalg.norm(N,axis=-1)[...,None]
        II=dot(d2,N[:,:,None,:]);G,F,E=self.metric_parts[:3]
        self.K=(II[:,:,0]*II[:,:,2]-II[:,:,1]**2)/(G*E-F*F)
        knots=np.r_[[.30]*6,[.49,.70,.88,.99,1.13],[1.34]*6]
        count=len(knots)-6
        # Dropping the first five coordinates keeps the radial correction O((y-.30)^5).
        sp=BSpline(knots,np.eye(count)[:,5:],5,axis=0)
        self.basis=np.array([sp(self.grid,nu=d) for d in range(3)])
        self.m=sp.c.shape[1]
        th=self.s*(2*np.pi/cap.PERIOD)
        self.angular=[]
        for d in range(3):
            freqs=(1,2,3,4,6)
            self.angular.append(np.array([np.ones_like(th) if d==0 else np.zeros_like(th)]+
              [(k*2*np.pi/cap.PERIOD)**d*f(k*th+d*np.pi/2) for k in freqs for f in (np.cos,np.sin)]))
        self.nm=self.m*len(self.angular[0])
        low=w.low;self.hard=np.stack([low[i][0] for i in (0,2,1,5,4,3)],axis=1)
        self.unit=w.start_unit
        self.theta0=np.arctan2(-dot(J2(self.unit),self.hard[:,1][:,[0,2]]),self.hard[:,1,1])
    def solve(self,coef,record=False,tag=''):
        mat=coef.reshape(self.m,-1)
        f=[]
        for i,(dy,ds) in enumerate(((0,0),(0,1),(1,0),(0,2),(1,1),(2,0))):
            f.append(self.radial[i]+self.basis[dy]@mat@self.angular[ds])
        r,rs,ry,rss,rsy,ryy=f
        G,F,E,QY,QS,PY,PS=self.metric_parts
        a2=G-ry**2
        if np.min(a2)<=1.e-9 or np.min(r)<=.05:
            raise ValueError(('radial chart',float(np.min(a2)),float(np.min(r))))
        a=np.sqrt(a2);b=(F-ry*rs)/a;c2=E-rs*rs-b*b
        if np.min(c2)<=1.e-9:raise ValueError(('coframe degenerates',float(np.min(c2))))
        c=np.sqrt(c2);ay=(QY-ry*ryy)/a;ass=(QS-ry*rsy)/a
        by=(PY+QS-ryy*rs-ry*rsy-b*ay)/a;cy=(PS-rs*rsy-b*by)/c
        alpha_y=(by-ass)/c;alpha_s=(alpha_y*b+cy)/a
        A=ry/a/r;B=(rs-b*ry/a)/c/r
        def rate(i,th):
            cs=np.cos(th);sn=np.sin(th)
            return -alpha_y[i]-(A[i]*cs+B[i]*sn)*a[i]*sn
        y=self.y;theta=np.zeros_like(a);theta[0]=self.theta0
        # Each of the s trajectories has its own scalar ODE; no spatial
        # differentiation, filtering or transport of the evolving angles.
        for i,dt in enumerate(np.diff(y)):
            j=2*i;x=theta[j];k1=rate(j,x);k2=rate(j+1,x+dt*k1/2)
            k3=rate(j+1,x+dt*k2/2);k4=rate(j+2,x+dt*k3)
            theta[j+2]=x+dt*(k1+2*k2+2*k3+k4)/6
            # Hermite midpoint from both actual endpoint velocities.
            theta[j+1]=(x+theta[j+2])/2+dt*(k1-rate(j+2,theta[j+2]))/8
        sn=np.sin(theta);cs=np.cos(theta);D=A*cs+B*sn
        th_y=-alpha_y-D*a*sn
        th_s=diff(theta);two_s=-b*sn+c*cs
        defect=th_s+alpha_s-D*two_s
        yy,ys,ss=(np.stack((ryy,rsy,rss),axis=2)-self.gamma[...,0]*ry[...,None]-self.gamma[...,1]*rs[...,None]).transpose(2,0,1)
        lam=a2*c2/(G*E-F**2);vy=cs/a-b*sn/(a*c);vs=sn/c
        compat=(self.K-(yy*ss-ys**2)/((G*E-F**2)*lam)+(yy*vy*vy+2*ys*vy*vs+ss*vs*vs)/r)/lam
        # q_y + Aq = -ac*compat. Compare the independent transport and
        # curl evaluations; neither uses differing sampled reference metrics.
        factor=a*(sn*(-A*sn+B*cs)+cs*D)
        hy=a*cs;beta_y=-a*sn/r
        H=cumulative_simpson(hy,x=self.grid,axis=0,initial=0.)
        psi=cumulative_simpson(beta_y,x=self.grid,axis=0,initial=0.)
        w=self.source
        hs=w.hs+diff(H);beta_s=w.start_betas+diff(psi)
        Es=rs**2+(r*beta_s)**2+hs**2;Fs=rs*ry+r**2*beta_s*beta_y+hs*hy
        # Full signed angular-form mismatch and physically realized two
        # unconstrained Gram errors, all read on the visible material circle.
        dr1=hs-(b*cs+c*sn);dr2=r*beta_s-two_s
        g0=np.sqrt(E);g1=np.sqrt(G)
        block=lambda U:U[::6,::4].ravel()
        residual=np.concatenate([block(x) for x in (dr1/g0,dr2/g0,(Es-E)/E,(Fs-F)/(g0*g1),.08*defect)])
        if not record:return residual
        hsy=diff(hy);hss=w.hss+diff(H,2);hyy=ay*cs-a*sn*th_y
        beta_yy=(-ay*sn-a*cs*th_y-ry*beta_y)/r
        beta_sy=diff(beta_y);beta_ss=w.start_betass+diff(psi,2)
        e=rotation(psi,w.start_unit);perp=J2(e)
        plane=lambda a,b:a[...,None]*e+b[...,None]*perp
        x=lift(r[...,None]*e,H+w.H0);Q=lift(plane(ry,r*beta_y),hy);P=lift(plane(rs,r*beta_s),hs)
        QQ=lift(plane(ryy-r*beta_y**2,2*ry*beta_y+r*beta_yy),hyy)
        PQ=lift(plane(rsy-r*beta_y*beta_s,rs*beta_y+ry*beta_s+r*beta_sy),hsy)
        PP=lift(plane(rss-r*beta_s**2,2*rs*beta_s+r*beta_ss),hss)
        J=np.stack((x,Q,P,QQ,PQ,PP),axis=2)[::2]
        native=self.ref[::2];T=J[:,:,1:3];T0=native[:,:,1:3]
        G0=T0@T0.swapaxes(-1,-2);Gact=T@T.swapaxes(-1,-2)
        L=np.linalg.inv(np.linalg.cholesky(G0));err=L@(Gact-G0)@L.swapaxes(-1,-2)
        N=np.cross(J[:,:,1],J[:,:,2]);N/=np.linalg.norm(N,axis=2)[...,None]
        II=(J[:,:,[3,4,4,5]]@N[...,None]).reshape(*Gact.shape)
        M=np.linalg.inv(np.linalg.cholesky(Gact));curv=np.linalg.eigvalsh(M@II@M.swapaxes(-1,-2))
        obj=verify_world(J,native,y,w);out=x[-1];n=self.n
        pred_h=cumulative_simpson(-a*sn*defect,x=self.grid,axis=0,initial=0.)
        pred_b=cumulative_simpson(-a*cs*defect/r,x=self.grid,axis=0,initial=0.)
        jac=np.sqrt(G/(G*E-F*F))
        z=jac*np.hypot(pred_h,r*pred_b)
        integrating=np.exp(cumulative_simpson(factor,x=self.grid,axis=0,initial=0.))
        reconstructed_q=(defect[0]+cumulative_simpson(-integrating*a*c*compat,x=self.grid,axis=0,initial=0.))/integrating
        rec=dict(intrinsic_hessian_compatibility=float(np.max(abs(compat))),q_transport_discrepancy=float(np.max(abs(defect-reconstructed_q))),
            predicted_gram_envelope=float(np.max(2*z+z*z)),
            flux_primitive_discrepancy=float(np.max(np.hypot(dr1-pred_h,dr2-r*pred_b))),
            phase=self.phase,n=n,y_nodes=len(y),gram=float(np.max(abs(np.linalg.eigvalsh(err)))),
            entries=np.max(abs(err),axis=(0,1)).tolist(),principal=float(np.max(abs(curv))),
            hard_six=float(np.max(abs(J[0]-self.hard))),intrinsic_closure=float(np.max(abs(defect))),
            gradient_margin=float(np.min(a2*c2/(G*E-F**2))), receiving_heights=[float(np.min(out[:,1])),float(np.max(out[:,1]))],
            receiving_chords=[float(np.linalg.norm(out[i]-out[i+n//2])) for i in (0,n//4)],
            support=float(np.min(dot(J[:,:,0],N))),independent_world=obj,rms=float(np.linalg.norm(residual)/np.sqrt(len(residual))))
        if tag:
            np.savez_compressed('out/coframe-'+tag+'-'+str(n)+'.npz',s=self.s,y=y,six=J,N=N,relative_gram=err,curvatures=curv,
               input_coefficients=coef,independent_closure=defect[::2],hessian_closure=compat[::2],transported_q=reconstructed_q[::2],theta=theta[::2],
               radius=r[::2],actual_end=out,measured_closure_error=np.stack((dr1,dr2))[:,::2])
        return rec

def main():
    p=Path('out');p.mkdir(exist_ok=True)
    t=float(sys.argv[1]);prior=np.load('prior-height.npz')['coefficients']
    work=Coframe(t,192,False,prior);held=Coframe(t,384,True,prior)
    coeff=np.zeros(work.nm);rows=[]
    for step in range(4):
        a=work.solve(coeff,True,str(step));h=held.solve(coeff,True,str(step));rows.append(dict(working=a,held=h))
        print('SCALAR_COFRAME_WORLD',json.dumps(rows[-1]),flush=True)
        (p/'coframe.json').write_text(json.dumps(rows,indent=2))
        if step==3:break
        base=work.solve(coeff);eps=1.e-6
        cols=[]
        for v in np.eye(work.nm):
            cols.append((work.solve(coeff+eps*v)-work.solve(coeff-eps*v))/(2*eps))
        C=np.stack(cols,axis=1);reg=np.maximum(1.e-3,.0003*np.sum(C*C,axis=0))
        dc=np.linalg.solve(C.T@C+np.diag(reg),-C.T@base);accept=False
        for fac in (1.,.5,.25,.125,.0625,.03125):
            test=coeff+fac*dc
            try:
                u=work.solve(test,True);v=held.solve(test,True)
            except (ValueError,np.linalg.LinAlgError):continue
            if (u['rms']<a['rms'] and v['independent_world']['gram']<h['independent_world']['gram']
                and v['independent_world']['peak']<max(1.049,h['independent_world']['peak']+.0001)):
                coeff=test;accept=True;break
        if not accept:break
if __name__=='__main__':main()
