"""Keep the actual monotone height/bearing inverses bracketed and only reevaluate unresolved physical points."""
import numpy as np
import r939_invert_a_center_bridge_and_evaluate_its_outer_parallel_as_one_physical_height_and_bearing_surface as old

class Bridge(old.Bridge):
    def section(self,Z,t):
        B=self.B;r=self.r;out=np.empty((6,len(Z)))
        def cutoff(z,donor):
            p=donor.section(np.full_like(Z,z),t)[1]
            return z-r*p/np.hypot(1.,p)
        az=cutoff(B.z0,self.left);bz=cutoff(B.z1,self.right)
        l=Z<=az;h=Z>=bz
        if (l&h).any():raise ArithmeticError('Nonseparated true hard height cuts')
        if l.any():out[:,l]=self.body.wide.section(Z[l],t[l])
        if h.any():out[:,h]=self.body.sp.section(Z[h],t[h])
        ids=np.nonzero(~(l|h))[0]
        lo=np.full(len(Z),B.z0);hi=np.full(len(Z),B.z1)
        z=np.clip(B.z0+B.span*(Z-az)/(bz-az),lo,hi)
        for i in range(80):
            if len(ids)==0:return out
            A=self.center(z[ids],t[ids]);Q,q,E=old.parallel.offset_data(A,r)
            residual=z[ids]-r*q-Z[ids];okay=abs(residual)<1.5e-10
            if okay.any():out[:,ids[okay]]=Q[:,okay]
            bad=~okay;j=ids[bad];d=residual[bad]
            lo[j]=np.where(d<0,z[j],lo[j]);hi[j]=np.where(d>=0,z[j],hi[j])
            n=z[j]-d/E[bad];use=(n>lo[j])&(n<hi[j])&(i<20)
            z[j]=np.where(use,n,(lo[j]+hi[j])/2);ids=j
        raise ArithmeticError(f'Actual monotone height failed at {len(ids)} points: {max(abs(d))}')
    def field(self,x,u):
        dims=x.shape;x=x.ravel();u=u.ravel();z,t=self.body.chart(x,u);Z=z.a[0];beta=t.a[0]
        det=z.a[1]*t.a[2]-z.a[2]*t.a[1]
        if det.min()<=0:raise ArithmeticError('Nonpositive material coordinate Jacobian')
        a=beta.copy();lo=beta-np.pi/2;hi=beta+np.pi/2;ids=np.arange(len(x));S=np.empty((6,len(x)))
        errmax=0.
        for i in range(78):
            if not len(ids):break
            Q=self.section(Z[ids],a[ids]);h,p,k,g,b,rho=Q
            if min(h.min(),rho.min())<=0:raise ArithmeticError('Nonpositive actual outer section')
            d=a[ids]-beta[ids]+np.arctan2(g,h);good=abs(d)<1.e-9
            if good.any():
                S[:,ids[good]]=Q[:,good];errmax=max(errmax,float(abs(d[good]).max()))
            bad=~good;j=ids[bad];d=d[bad];lo[j]=np.where(d<0,a[j],lo[j]);hi[j]=np.where(d>=0,a[j],hi[j])
            n=a[j]-d*(h[bad]**2+g[bad]**2)/(h[bad]*rho[bad]);sel=(n>lo[j])&(n<hi[j])&(i<20)
            a[j]=np.where(sel,n,(lo[j]+hi[j])/2);ids=j
        if len(ids):raise ArithmeticError('Actual outer bearing did not converge')
        h,p,k,g,b,rho=S;rr=h*h+g*g;v=b/h-p*g/h**2;y=-rr/h**2;c=h/rho
        R=old.w.pull(.5*np.log(rr),p/h,g/h,k/h-(p/h)**2-c*v*v,-c*v*y,rr/h**2-c*y*y,z,t).exp()
        X=np.stack(((R*t.cos()).a,(R*t.sin()).a,z.a),axis=-1).reshape((6,)+dims+(3,))
        return X,dict(jacobian=float(det.min()),normal_bearing_error=errmax,minimum_radius=float(rho.min()))
