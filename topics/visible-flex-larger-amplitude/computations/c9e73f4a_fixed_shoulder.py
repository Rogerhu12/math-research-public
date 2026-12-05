"""Refine the physical whole-shoulder H space and fourth-order SE(3) development with frozen radial metric and rolled cap."""
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.linalg import null_space
from scipy.spatial.transform import Rotation
from c9e73f4a_true_volterra import Scalar,box,parity,odd
from c9e73f4a_volterra_physical_fit import Directional
from c9e73f4a_volterra_joint import Physical

def fourth_order(self,aa,bb,bound,reverse,links):
    s=self.s;o,x=bound;N=len(s);n=len(x);O=np.empty((N,n,3,3));X=np.empty((N,n,3));d=-1 if reverse else 1
    first=N-1 if reverse else 0;O[first],X[first]=o,x
    interp=CubicSpline(s,np.stack([bb,-aa,0*aa],axis=-1),axis=0)
    m=np.sqrt(3)/6;nodes=np.arange(N-2,-1,-1) if reverse else np.arange(N-1)
    ii=nodes+int(reverse);dt=s[ii+d]-s[ii];p=interp(s[ii]+(.5-m)*dt);q=interp(s[ii]+(.5+m)*dt[:,None].ravel())
    for k,i in enumerate(ii):
        for a,b in ((.25+m,.25-m),(.25-m,.25+m)):
            v=dt[k]*(a*p[k]+b*q[k]);norm=np.linalg.norm(v,axis=-1);c=np.where(norm<.001,1/6-norm**2/120,(1-np.sinc(norm/np.pi))/np.maximum(norm**2,1e-25))
            e=np.zeros_like(v);e[:,0]=.5*dt[k];v0=np.cross(v,e)
            tr=e+(.5*np.sinc(norm/(2*np.pi))**2)[:,None]*v0+c[:,None]*np.cross(v,v0)
            x=x+(o@tr[:,:,None])[:,:,0];o=o@Rotation.from_rotvec(v).as_matrix()
        O[i+d],X[i+d]=o,x
    return O,X,[]

def unique(z):
    x=np.sort(np.asarray(z));return x[np.r_[True,np.diff(x)>3e-13]]

class Nested(Scalar):
    def __init__(self,body,archive,oldrad,add,ns,tail,active,gauss=9):
        self.body=b=body;S=b.S;ko=np.array(archive['H_knots']) if 'H_knots' in archive else unique(np.r_[np.linspace(0,S,oldrad),np.linspace(0,S,13)])
        knots=ko
        for _ in range(add):knots=unique(np.r_[knots,(knots[:-1]+knots[1:])/2])
        self.H_knots=knots.copy();self.s=s=unique(np.r_[np.linspace(0,S,ns),knots,.8*S,.02,.075,S-.055,S-.02])
        self.r=r=b.radial(s);self.rpp=b.radial(s,2);self.ks=2*np.arange(tail+1);self.ix=[];self.W=[];self.C=[];self.length=0
        big=np.linspace(0,np.pi/2,max(769,tail*8+1));p0,cap,*_=b.ends(big)
        self.endc=np.array([parity(cap[0]),odd(cap[1]),parity(cap[2])]);p0=parity(p0)
        def design(z,edges,anti=False):
            t=np.r_[[0.]*3,edges,[S]*3];n=len(t)-4;B=BSpline(t,np.eye(n)[:,1:-1],3);zz=z/S
            if anti:
                def prim(x):q=np.clip(x,0,1);return q**4*(2.5-3*q+q*q)+np.maximum(x-1,0.)
                a=S*prim(zz);h=.2*S*prim((zz-.8)/.2);B=B.antiderivative()
            else:a=box(zz);h=box((zz-.8)/.2)
            return np.column_stack([a,h-a,B(z)])
        old_s=archive['radial_grid'];source=archive['source_field'][0];oc=source.shape[1]
        # The original H contains precisely the native cubic and 13-knot repair spaces plus the separate degree-five rim weight.
        Z=design(old_s,ko);coef=np.linalg.lstsq(Z,source,rcond=1e-12)[0]
        self.transfer_error=float(np.max(abs(Z@coef-source)))
        old=design(s,ko)@coef
        if self.transfer_error>2e-8:raise ValueError('archived nonzero H is outside transfer spaces')
        H=design(s,knots);I=design(s,knots,True)
        # All source r spline and H knots are included in the quadrature partition. The discrete boundary values are never refit to a different r.
        edges=unique(np.r_[s,b.spline.x,np.linspace(.014,S-.014,archive['metric_and_cap'].size+4),.014,S-.014])
        # Free radial controls use their own spline in the caller; its interior knots must be included verbatim.
        if hasattr(b,'fixed_free_knots'):edges=unique(np.r_[edges,b.fixed_free_knots])
        nodes,w=np.polynomial.legendre.leggauss(gauss);mid=(edges[1:]+edges[:-1])/2;hal=np.diff(edges)/2;nodes=(mid[:,None]+hal[:,None]*nodes).ravel()
        V=design(nodes,knots);A=design(nodes,knots,True);rr=b.radial(nodes);dd=b.radial(nodes,1)/rr
        def acc(Y):
            y=Y.reshape(len(hal),gauss,-1);v=hal[:,None]*np.einsum('i,kij->kj',w,y);out=np.vstack([np.zeros(v.shape[1]),np.cumsum(v,axis=0)])
            j=np.clip(np.searchsorted(edges,s),1,len(edges)-1);j-=abs(edges[j-1]-s)<abs(edges[j]-s);return out[j]
        M=acc(dd[:,None]*V);J=acc(A/(rr[:,None]**2))
        shell=box((s/S-.8)/.2);self.projected_H_change=0.
        for n,k in enumerate(self.ks):
            B=-k*I;P=M-k*k*J;hc=self.endc[0,n]
            goal=old[:,n]+shell*(hc-source[-1,n]) if n<oc else hc*shell
            base=np.array([H[:,0]*hc,B[:,0]*hc,p0[n]+P[:,0]*hc]);D=np.stack([H[:,1:],B[:,1:],P[:,1:]])
            L=D[1+int(k==0):,-1];rhs=self.endc[1+int(k==0):,n]-base[1+int(k==0):,-1];sc=np.linalg.norm(L,axis=1);T=L/sc[:,None]
            v=np.linalg.lstsq(T,rhs/sc,rcond=1e-12)[0];W=D@null_space(T);base+=D@v
            u=np.linalg.lstsq(W[0],goal-base[0],rcond=1e-11)[0];base+=W@u;self.C.append(base)
            self.projected_H_change=max(self.projected_H_change,float(abs(base[0]-goal).max()))
            if n<=active:
                ww=np.array([1/r,1/r**2,1/r]);norm=np.sqrt(np.mean((W*ww[:,:,None])**2,axis=(0,1)));self.W.append(W/np.maximum(.35,norm))
                self.ix.append(slice(self.length,self.length+len(norm)));self.length+=len(norm)
        self.C=np.stack(self.C,axis=-1)

def fit_fixed(m,z,angles,steps,seed=20261205):
    rng=np.random.default_rng(seed);f=Physical(m,angles)
    guard=Physical(m,max(angles*2+1,2*int(m.ks[-1])+1));history=[];damping=.003
    def check(z):
        o=guard.build(z,False);K,D,_=guard.real(o);return np.sqrt(np.mean(o['op']**2))+.18*o['op'].max()+.08*max(0,K.max()*D.max()-10),float(o['op'].max())
    for it in range(steps):
        o=f.build(z,False);op=o['op'];weight=1+np.minimum(3.,op[f.id]/max(1e-6,np.quantile(op,.8)))*.65
        v,o,K,D=f.residual(z,weight);cols=np.sort(rng.choice(m.length,min(44,m.length),replace=False));mat=[]
        for i in cols:
            zz=z.copy();zz[i]+=.00002;val,*_=f.residual(zz,weight);mat.append((val-v)/.00002)
        A=np.array(mat).T;G=A.T@A;d=np.maximum(np.diag(G),1e-7)
        delta=np.linalg.solve(G+np.diag(d*damping+1e-6),-A.T@v)
        merit=lambda o,k,d:np.sqrt(np.mean(o['op']**2))+.18*o['op'].max()+.08*max(0,k.max()*d.max()-10)
        before=merit(o,K,D);accepted=0.;g0,guard_peak=check(z)
        for a in [1.,.6,.32,.16,.07,.025]:
            zz=z.copy();zz[cols]+=delta*a;vn,on,kn,dn=f.residual(zz,weight)
            if vn@vn>=v@v or merit(on,kn,dn)>=before:continue
            gtrial,ptrial=check(zz)
            if gtrial<g0 and ptrial<=1.002*guard_peak:z=zz;accepted=a;break
        damping=max(.0001,damping*.7) if accepted else damping*4
        history.append([it,float(op.max()),float(K.max()*D.max()),float(accepted)])
    return z,history

def global_area(model,z):
    """Signed whole-annulus area balance evaluated on the resolved Codazzi spectrum."""
    s=model.s;r=model.r;rp=model.body.radial(s,1);h=rp/r;n=model.ks[1:]
    H,B,P=model.fields(z);b=(-P[:,1:]*n-h[:,None]*B[:,1:])/(1-n*n)
    shear=-np.pi*(1+r*model.rpp-rp*rp)/r**2*np.sum(b*B[:,1:],axis=1)
    F0=H[:,0]*P[:,0]+.5*np.sum(H[:,1:]*P[:,1:]-(B[:,1:]/r[:,None])**2,axis=1)+r*model.rpp
    from scipy.integrate import cumulative_simpson
    W=cumulative_simpson(shear,x=s,initial=0.);meanflux=float(cumulative_simpson(2*np.pi*h*F0,x=s,initial=0.)[-1])
    gap=float(np.pi/2*np.sum(P[0,1:]**2/(n*n-1)))
    return dict(waist_area_gap=gap,signed_shear=float(W[-1]),integrated_mean_Gauss=meanflux,
                balance_residual=float(gap-W[-1]-meanflux),quarter_cumulative_W=np.interp(np.linspace(0,s[-1],5),s,W).tolist())
