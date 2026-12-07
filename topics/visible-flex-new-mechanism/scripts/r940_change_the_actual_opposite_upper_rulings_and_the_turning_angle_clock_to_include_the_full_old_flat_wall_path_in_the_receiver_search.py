"""A different upper geodesic: antipodal material points have independent physical horizontal rulings.

The material arclength period is fixed. The numerical search also tests every
parameter on its complete extensive real flat wall and the path across its
upper convex section; both restrictions were absent in the earlier terminal
ray-only screen.
"""
import numpy as np,json
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
import cap
import receiver as old
L=cap.PERIOD
R=old.R
def norm(x):return np.linalg.norm(x,axis=-1)
def smooth0(x):return np.maximum(x,0)
def per(a,values):return CubicSpline(np.r_[a,2*np.pi],np.concatenate((values,values[:1])),bc_type='periodic')
def dif(x):return (x+L/2)%L-L/2
def cum(y,t):return cumulative_simpson(y,x=t,axis=0,initial=0.)

class Ramp:
    def __init__(self,n):
        self.n=n;self.t=np.linspace(0,2*np.pi,n+1);self.h=self.t[:-1]
        self.cc=np.cos(self.t);self.ss=np.sin(self.t)
        fr=2*np.arange(1,5)
        self.sin=np.sin(self.t[:,None]*fr);self.cos=np.cos(self.t[:,None]*fr)
        self.fr=fr
        s=np.linspace(0,L,4097);x,z,c,a,_,_=cap.circle(s,0.)
        dx=x-.996*a;dz=z+.996*c
        self.s=s;self.wall=np.minimum(np.sqrt(3.72**2*(1.-1e-5)-dx**2),3.77*(1.-.002)-.4*dx-.2*dz)-1.34
    def W(self,s):
        return np.interp(s%L,self.s,self.wall)
    def field(self,c):
        # b is odd in theta and pi-periodic; the density is even and
        # pi-periodic. All three position components therefore close.
        t=self.t;co,si=self.cc,self.ss;fr=self.fr
        B=c[:4];v=c[4:8];p=c[8]
        raw=self.sin@B;z0=np.tanh(raw);der=1-z0*z0;b=.80*z0
        r1=self.cos@(fr*B);r2=-self.sin@(fr**2*B);r3=-self.cos@(fr**3*B)
        p1=.80*der*r1;p2=.80*der*(r2-2*z0*r1*r1)
        p3=.80*der*(r3-6*z0*r1*r2-2*(1-3*z0*z0)*r1**3)
        rho=(1+22*((1-p)*co**64+p*si**64))*np.exp(self.cos@v)
        rho*=L/cum(rho,t)[-1];clock=cum(rho,t)
        m=1-b*b;A=np.sqrt(m);sg2=m+p1*p1/m;sg=np.sqrt(sg2)
        T=np.c_[A*co,b,A*si]
        N=np.c_[(-b*p1/A)*co-A*si,p1,(-b*p1/A)*si+A*co]/sg[:,None]
        V=np.cross(N,T)
        num=p2+b*m+3*b*p1**2/m
        num1=p3+p1*(1-3*b*b)+3*(p1**3+2*b*p1*p2)/m+6*b*b*p1**3/m**2
        sp=-2*b*p1+2*p1*p2/m+2*b*p1**3/m**2
        q=num/sg**3;qs=(num1/sg**3-1.5*num*sp/sg**5)/rho;k=sg/rho
        x=cum(T*rho[:,None],t);x[:,[0,2]]-=x[self.n//2,[0,2]]/2
        x[:,1]+=1.34-np.mean(x[:-1,1]);D=V+q[:,None]*T
        closed=np.r_[x[-1,[0,2]]-x[0,[0,2]],x[-1,1]-x[0,1]]
        values=np.c_[x,T,-N,V,q,qs,k,D][:-1]
        # Invert the positive scalar clock once; source s=0 is the same
        # reference station before the new material phase shift.
        inverse=CubicSpline(clock,t);basis=per(t[:-1],values)
        def sample(s):
            a=basis(inverse((s+c[9])%L))
            return dict(X=a[...,:3],T=a[...,3:6],N=a[...,6:9],V=a[...,9:12],q=a[...,12],qs=a[...,13],k=a[...,14],D=a[...,15:18])
        return sample,float(max(abs(closed)))
    def wall_end(self,s,q):
        d=np.linspace(0.,2.39,41)
        val=self.W(s[:,None]+q[:,None]*d)-d
        j=np.argmax(val<=0,axis=1);j=np.where(j==0,len(d)-1,j);i=np.arange(len(s));vl=val[i,j-1];vr=val[i,j]
        return d[j-1]+(d[j]-d[j-1])*vl/np.maximum(vl-vr,1.e-10)
    def test(self,c,feet,s,held=False):
        sample,closure=self.field(c);can=sample(s);pose=c[10:]
        g=old.price(can,feet,pose);last=self.wall_end(s,can['q']);jac=1+last*can['qs'];minj=np.minimum(jac,1.)
        base=can['k']*(1+can['q']**2)
        # The positive necessary focal inequality is represented without
        # division by a possibly negative material Jacobian.
        focal=R*base-minj
        offsets=np.array([-.65,-.34,0.,.34,.65])
        s1=offsets%L;s2=(L/2+offsets)%L
        a,b=sample(s1),sample(s2)
        last2=np.minimum(self.wall_end(s1,a['q']),self.wall_end(s2,b['q']))
        d=last2[:,None]*np.linspace(.15,.997,9)
        p=a['X'][:,None]+d[:,:,None]*a['D'][:,None];q=b['X'][:,None]+d[:,:,None]*b['D'][:,None]
        dist=norm(p-q);path=2*(1+22/65)+2*(4.716-1.34-d)
        for st,c0,h in ((s1,0.,a),(s2,L/2,b)):
            off=dif(st[:,None]+d*h['q'][:,None]-c0)
            arcs=c0+off[:,:,None]*np.linspace(0,1,17)
            low=self.W(arcs).min(2)
            # Go down the exact cylindrical wall before a horizontal transfer
            # if that transfer crosses a lower part of its upper boundary.
            path+=np.abs(off)+2*np.maximum(d-low,0.)
        hi=dist-path
        if held:return can,g,focal,hi,last,jac,closure
        return np.r_[g.ravel()/np.sqrt(len(s)/48),1.5*focal/np.sqrt(len(s)/48),1.5*hi.ravel()]

def main():
    f=np.load('feet.npz');sf=f['upper_s'];F=[f[k] for k in ('terminal_hard_position','terminal_hard_forward','terminal_hard_normal','U','hard_hinge_angle','cap_hinge_angle')]
    for i in (1,2):F[i]=F[i]/norm(F[i])[:,None]
    t=Ramp(256);held=Ramp(1536);ids=np.arange(0,len(sf),16);ss=sf[ids];work=[x[ids] for x in F]
    out=Path('out');out.mkdir(exist_ok=True);rows=[]
    lo=np.r_[np.full(4,-1.25),np.full(4,-2.),.45,-.8,np.full(3,-.85),np.full(3,-1.6)]
    up=np.r_[np.full(4,1.25),np.full(4,2.),.995,.85,np.full(3,.85),np.full(3,1.6)]
    for idx,a in enumerate((-.23,-.52,-.78,.30)):
        c=np.zeros(16);c[0]=a;c[4]=.10;c[8]=.93;c[9]=.32;c[14]=-.09
        best=None
        for step in range(3):
            def residual(x):
                r=t.test(x,work,ss)
                # Both lower and high-wall violations participate on every step.
                v=np.maximum(r,0)
                if step:return np.r_[v,.7*np.maximum(r-.72*limit,0),.00015*(x-c)]
                return np.r_[v,.00015*(x-c)]
            sol=least_squares(residual,c,bounds=(lo,up),max_nfev=(55,38,32)[step],ftol=2e-8,xtol=2e-8)
            c=sol.x.copy();rr=t.test(c,work,ss);limit=max(rr.max(),0.)
            if best is None or limit<best[0]:best=limit,c.copy()
        c=best[1];can,g,focal,hi,last,jac,cl=held.test(c,F,sf,True)
        rec=dict(c=c.tolist(),max_full_ray=float(g.max()),max_full_wall_focal=float(focal.max()),
                 max_upper_cap_path=float(hi.max()),min_wall_J=float(jac.min()),maximum_wall_depth=float(last.max()),
                 maximum_twist=float(max(abs(can['q']))),closure=cl,each_ray=np.max(g,axis=1).tolist())
        rows.append(rec);np.savez_compressed(out/f'actual-flexible-ruling-upper-collar-{idx}.npz',
            params=c,material_s=sf,complete_nine_ray_gates=g,complete_wall_focal=focal,complete_wall_J=jac,
            true_wall_height=last,upper_opposite_chords_minus_checked_paths=hi,**can)
        (out/'full-moving-wall-splines.json').write_text(json.dumps(rows,indent=2))
        print('OPPOSITE_RULINGS_AND_FULL_INITIAL_CAP_PATH',idx,json.dumps(rec),flush=True)
if __name__=='__main__':main()
