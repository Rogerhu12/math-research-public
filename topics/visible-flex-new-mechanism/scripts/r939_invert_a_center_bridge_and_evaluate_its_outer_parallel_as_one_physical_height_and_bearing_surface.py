"""Recover the actual outer surface in physical height and bearing and differentiate the two original material labels."""
import numpy as np
import r939_fit_the_complete_splice_curvature_of_both_center_donors_together_with_the_shape_of_the_entire_widening_bridge as solve
import r939_transform_all_six_horizontal_support_traces_between_a_physical_surface_and_its_rolling_center_at_the_true_offset_height as parallel
p=solve.ports
w=p.world

class Bridge:
    def __init__(self,B,C,left,right,body,r,widths):
        self.B=B;self.C=C;self.left=left;self.right=right;self.body=body;self.r=r;self.widths=widths
    def center(self,z,t):
        B=self.B;v=np.empty((6,len(z)));l=z<=B.z0;r=z>=B.z1;m=~(l|r)
        if l.any():v[:,l]=self.left.section(z[l],t[l])
        if r.any():v[:,r]=self.right.section(z[r],t[r])
        if m.any():v[:,m]=B.evaluate(self.C,z[m],t[m])
        for sg,s,hard,width in ((1,B.z0,self.left,self.widths[0]),(-1,B.z1,self.right,self.widths[1])):
            a=sg*(z-s);j=(a>0)&(a<width)
            if not j.any():continue
            f,d,dd=p.graft(z[j],B.z0,B.z1,self.widths)
            orig=hard.section(z[j],t[j]);diff=v[:,j]-orig
            mixed=orig+f*diff;mixed[1]+=d*diff[0];mixed[2]+=2*d*diff[1]+dd*diff[0];mixed[4]+=d*diff[3]
            v[:,j]=mixed
        return v
    def section(self,Z,t):
        B=self.B
        def cutoff(z,donor):
            a=donor.section(np.full_like(Z,z),t)
            return z-self.r*a[1]/np.hypot(1.,a[1])
        l=Z<=cutoff(B.z0,self.left);r=Z>=cutoff(B.z1,self.right);m=~(r|l)
        if (l&r).any():raise ArithmeticError('The two exterior hard height cuts cross')
        A=np.empty((6,len(Z)))
        if l.any():A[:,l]=self.body.wide.section(Z[l],t[l])
        if r.any():A[:,r]=self.body.sp.section(Z[r],t[r])
        if m.any():
            target=Z[m];arg=t[m];lo=np.full_like(target,B.z0);hi=np.full_like(target,B.z1)
            z=np.clip(target,lo,hi)
            for step in range(48):
                V=self.center(z,arg);Q,q,E=parallel.offset_data(V,self.r);dif=z-self.r*q-target
                live=abs(dif)>1.5e-10
                if not live.any():break
                lo=np.where(live&(dif<0),z,lo);hi=np.where(live&(dif>=0),z,hi)
                v=z-dif/E
                z=np.where(live,np.where((v>lo)&(v<hi)&(step<19),v,(lo+hi)/2),z)
            else:raise ArithmeticError(f'Physical height residual {abs(dif).max()}')
            A[:,m]=Q
        return A

    def field(self,x,u):
        dims=x.shape;x=x.ravel();u=u.ravel();z,t=self.body.chart(x,u);Z=z.a[0];beta=t.a[0]
        det=z.a[1]*t.a[2]-z.a[2]*t.a[1]
        if det.min()<=0:raise ArithmeticError('Nonpositive material coordinate Jacobian')
        ang=beta.copy();lo=beta-np.pi/2;hi=beta+np.pi/2
        for step in range(48):
            h,hz,hzz,g,b,rho=self.section(Z,ang);rr=h*h+g*g
            if min(h.min(),rho.min())<=0:raise ArithmeticError('Outer physical section loses strict convexity')
            err=ang-beta+np.arctan2(g,h);live=abs(err)>1.5e-9
            if not live.any():break
            lo=np.where(live&(err<0),ang,lo);hi=np.where(live&(err>=0),ang,hi)
            a=ang-err*rr/(h*rho);ang=np.where(live,np.where((a>lo)&(a<hi)&(step<19),a,(lo+hi)/2),ang)
        else:raise ArithmeticError(f'Physical bearing residual {abs(err).max()}')
        v=b/h-hz*g/h**2;wt=-rr/h**2;c=h/rho
        R=w.pull(.5*np.log(rr),hz/h,g/h,hzz/h-(hz/h)**2-c*v*v,-c*v*wt,rr/h**2-c*wt*wt,z,t).exp()
        X=np.stack(((R*t.cos()).a,(R*t.sin()).a,z.a),axis=-1).reshape((6,)+dims+(3,))
        return X,dict(jacobian=float(det.min()),normal_bearing_error=float(abs(err).max()),minimum_radius=float(rho.min()))
