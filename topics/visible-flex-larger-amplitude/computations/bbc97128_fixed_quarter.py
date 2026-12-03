"""Eliminate a true waist-mean coefficient at fixed rotational metric and fixed endpoint gap."""
import numpy as np
from scipy.integrate import simpson


def positive_speed(P,Pu,r):
    S=2*P
    if np.min(S)<=0:raise ValueError("nonpositive waist potential")
    radicand=r*r/S-Pu**2/S**2
    if np.min(radicand)<=0:raise ValueError("waist angular coframe is singular")
    return np.sqrt(radicand)


class FixedQuarter:
    def __init__(self,model,polar_lift):
        self.b=model;self.k=2*np.arange(model.K+1)
        self.native=np.linalg.pinv(np.cos(model.u[:,None]*self.k))
        candidates=np.arange(model.nf)*(model.K+1)
        self.pivot=int(candidates[np.argmax(abs(model.even[candidates]))])
        self.gain=float(model.even[self.pivot])
        if abs(self.gain)<1.e-8:raise ArithmeticError("there is no effective waist mean variable")
        self.r=float(model.old.rs(0.))
        count=max(32,2*model.K);gn,gw=np.polynomial.legendre.leggauss(20)
        width=np.pi/(2*count);u=((np.arange(count)[:,None]+.5*(gn+1))*width).ravel()
        self.weights=np.tile(.5*width*gw,count);self.C=np.cos(u[:,None]*self.k);self.S=-self.k*np.sin(u[:,None]*self.k)

        def lifting(nodes):
            at0=polar_lift(model.cap,0.,model.old.L,[0.],nodes)
            at1=polar_lift(model.cap,1.,model.old.L,[0.],nodes)
            return at0,at1-at0
        self.native0,self.native1=lifting(model.u)
        self.rule0,self.rule1=lifting(u)

    def length(self,c,pole):
        lift=self.rule0+pole*self.rule1
        p=self.C@c+lift[0];pu=self.S@c+lift[2];S=2*p
        v=positive_speed(p,pu,self.r)
        dp=self.weights*(-self.r**2/S**2+2*pu**2/S**3)/v
        du=-self.weights*pu/(S**2*v)
        pole_gradient=float(dp@self.rule1[0]+du@self.rule1[2])
        return float(self.weights@v),dp@self.C+du@self.S,pole_gradient

    def project(self,z,base):
        b=self.b
        pole=z[b.pindex] if b.free_pole else b.p
        native_lift=self.native0[0]+pole*self.native1[0]
        vals=base[0,:b.nu]+b.D[0][:b.nu]@z[:b.np]
        c=self.native@(vals-native_lift)
        a0=.5*(vals[0]+vals[-1]);odd0=.5*(vals[0]-vals[-1]);d=b.args.amplitude
        anchor=getattr(b.args,"hard_amplitude",False)
        def trial(h):
            cf=c.copy();cf[0]+=h;df=0.;delta=0.
            if anchor:
                sq=2*(a0+h)-d*d/4
                if sq<=0:raise ValueError("waist mean crossed the chord singularity")
                desired=b.asign*d/2*np.sqrt(sq);delta=desired-odd0
                cf[1]+=delta;df=b.asign*d/(2*np.sqrt(sq))
            length,g,_=self.length(cf,pole)
            return length-np.pi/2,g[0]+df*g[1],delta
        h=0.
        for it in range(20):
            err,rate,delta=trial(h)
            if abs(err)<3e-14:break
            if abs(rate)<1e-10:raise ValueError("quarter period is stationary in the gap-preserving mean direction")
            step=-err/rate
            for j in range(17):
                new=h+step*2.**(-j)
                try:newerr=trial(new)[0]
                except ValueError:continue
                if abs(newerr)<abs(err):h=new;break
            else:raise ValueError("no regular decreasing quarter projection")
        else:raise ValueError("quarter projection did not converge")
        z[self.pivot]+=h/self.gain
        if anchor:z[b.apivot]+=delta/b.odd[b.apivot]
        return z

    def derivative(self,P,dP,pole):
        b=self.b;native_lift=self.native0[0]+pole*self.native1[0]
        c=self.native@(P[0,:b.nu]-native_lift);_,df,dpole=self.length(c,pole)
        native_gradient=df@self.native
        row=native_gradient@dP[0,:b.nu]
        if b.free_pole:row[b.pindex]+=dpole-native_gradient@self.native1[0]
        denom=row[self.pivot]
        if abs(denom)<1e-10:raise ValueError("singular post-amplitude quarter derivative")
        correction=-row/denom
        for i in range(6):
            # Copy the pivot: this update also sets its own column to zero.
            col=dP[i,:,self.pivot].copy();dP[i]+=col[:,None]*correction


def clock_edges(state,edges,order=20):
    gn,gw=np.polynomial.legendre.leggauss(order)
    width=np.diff(edges);u=(edges[:-1,None]+.5*width[:,None]*(gn+1)).ravel()
    P=state.fields([0.],u)
    v=positive_speed(P[0],P[2],float(state.rs(0.))).reshape(-1,order)
    return np.r_[0.,np.cumsum(.5*width*(v@gw))]


def independent(state):
    u=np.linspace(0,np.pi/2,8193);P=state.fields([0.],u);v=positive_speed(P[0],P[2],float(state.rs(0.)))
    length=float(simpson(v,x=u));other=float(clock_edges(state,np.linspace(0,np.pi/2,100),24)[-1])
    return dict(simpson_length=length,gauss_length=other,simpson_error=length-np.pi/2,gauss_error=other-np.pi/2,
                gauss_minus_simpson=other-length,minimum_round_speed=float(v.min()))


def projection_audit(b,z):
    b.fixed_quarter_active=False
    try:old=b.state(z)
    finally:b.fixed_quarter_active=True
    new=b.state(z);t=np.unique(np.r_[np.linspace(0,1,145),b.t]);u=np.linspace(.003,np.pi/2-.002,97)
    val=lambda s:s.fields(t,u)
    before=val(old);ref=val(b.old);after=val(new)
    report=dict(before=independent(old),after=independent(new),
                original_reconstruction_six=np.max(abs(before-ref),axis=1).tolist(),
                true_projection_six_change=np.max(abs(after-before),axis=1).tolist(),
                r_coefficients_unchanged=np.array_equal(new.rc,b.old.rc),L_unchanged=new.L==b.old.L,
                metric_id=b.old.metric_id,even_pivot=b.fixed_quarter.pivot,odd_pivot=b.apivot,
                L_minus_lift_width=float(b.old.L-b.cap.width),
                actual_dense_polar_lift_six_peak=float(abs(b.fixed_quarter.rule0+b.old.p*b.fixed_quarter.rule1).max()))
    same_dimension=old.J==b.old.J and old.K>=b.old.K
    if (same_dimension and max(report["original_reconstruction_six"])>1e-8) or not report["r_coefficients_unchanged"] or not report["L_unchanged"]:
        raise ArithmeticError("full original sphere was not recovered before fixed-metric projection")
    if max(abs(report["after"][k]) for k in ("simpson_error","gauss_error"))>2e-11:
        raise ArithmeticError("actual independent waist periods disagree with the fixed-metric projection")
    return report
