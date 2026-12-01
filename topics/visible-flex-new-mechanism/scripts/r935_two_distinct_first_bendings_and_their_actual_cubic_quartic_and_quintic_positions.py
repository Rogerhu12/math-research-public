"""Fit cubic, quartic and quintic Cartesian fields for two distinct first velocities on the same ellipse."""
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial.legendre import leggauss,Legendre
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import data,parts
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import charts as middle_charts,Body as Base,endpoint
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,trim,add,mul


from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import solve as lower,append,charts as lower_charts,Body as LowerBody

def fifth_source(model,axis,z,p,fs):
    m=3;ss,S,A,ap,R,Rp,T,B=data(model,z);b=model['b'];rho=ss*R;rhop=T/ss
    C=(12*z*R*A-S*(R*ap+8*Rp*A))/9
    app=Legendre(model['A']).deriv(2)(z);rpp=b*(1-b)/R**3
    cp=(12*(R*A+z*(Rp*A+R*ap))+2*z*(R*ap+8*Rp*A)-S*(R*app+9*Rp*ap+8*rpp*A))/9
    cc=np.cos(3*p);sn=np.sin(3*p);times=lambda v,t:v[:,None]*t
    Vz=np.stack((times(S*B,cc),times(-S*B/3,sn),times(ss*(-3*z*C+S*cp),cc)),axis=-1)
    Vp=np.stack((times(-(8/3)*S*S*A,sn),0.*Vz[:,:,0],times(-3*ss**3*C,sn)),axis=-1)
    a=1/np.square(axis);s=(a[0]+a[1])/2;q=(a[0]-a[1])/2
    def dot(v,w):
        return (s+q*np.cos(2*p))*v[:,:,0]*w[:,:,0]+(s-q*np.cos(2*p))*v[:,:,1]*w[:,:,1]+a[2]*v[:,:,2]*w[:,:,2]-q*np.sin(2*p)*(v[:,:,0]*w[:,:,1]+v[:,:,1]*w[:,:,0])
    uz,up=parts(fs[0],z,p,m);vz,vp=parts(fs[1],z,p,m);tz,tp=parts(fs[2],z,p,m)
    e=-2*(dot(Vz,tz)+dot(uz,vz));f=-(dot(Vz,tp)+dot(Vp,tz)+dot(uz,vp)+dot(up,vz));g=-2*(dot(Vp,tp)+dot(up,vp))
    return rho,rhop,(e,f,g)


def work(model,z,w,p,target):
    m=3;b=model['b'];s,S,A,ap,R,Rp,T,B=data(model,z);rho=s*R;rp=T/s;az=S*B;a=S*S*A
    pot=-1/S**2+b*(1-b)/R**4-2*(1-b)*z**2/(S*R**2)
    # Sign convention of the corrected H65 stress uses positive pair products. The solver target is their negative.
    e,f,g=(-u for u in target)
    def val(co,si):
        return float((2/len(p))*np.sum(w*(-9*a/(2*rho)*(e@co)+3*(az/rho-a*rp/rho**2)*(f@si)-9*a*pot/(2*rho)*(g@co))))
    return [val(np.cos(m*p),np.sin(m*p)),val(np.sin(m*p),-np.cos(m*p))]


class Jacobi:
    """An actual polynomial in the equal-parameter Jacobi basis with its two analytic derivatives."""
    def __init__(self,alpha,co):
        self.alpha=alpha;self.coef=np.asarray(co,dtype=float)
    def __call__(self,x):
        n=len(self.coef);a=self.alpha
        p=np.zeros_like(x);q=np.zeros_like(x)
        for j in range(n-1,-1,-1):
            A=(j+a+1)*(2*j+2*a+1)/((j+1)*(j+2*a+1))
            B=(j+1+a)*(j+2+a)/((j+2)*(j+2*a+2))
            v=self.coef[j]+A*x*p-B*q;q,p=p,v
        return p
    def deriv(self,order=1):
        if not order:return self
        a=self.alpha;d=[c*(j+2*a+1)/2 for j,c in enumerate(self.coef) if j]
        return Jacobi(a+1,d or [0.]).deriv(order-1)
    def polynomial(self):
        a=self.alpha;P=[[Q(1)]]
        for j in range(len(self.coef)-1):
            A=Q((j+a+1)*(2*j+2*a+1),(j+1)*(j+2*a+1))
            B=Q((j+a)*(j+a+1),(j+1)*(j+2*a+1))
            P.append(add([0]+mul(P[-1],A),mul(P[-2],-B) if j else [0]))
        return combine(map(F,self.coef),P)


def fit_order(model,axis,fields,cfg,order):
    from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import source
    from scipy.special import eval_jacobi
    from scipy.linalg import null_space
    deg=cfg['degree'];n=cfg['quadrature'];z,w=leggauss(n)
    extra=np.cos((np.arange(n)+.5)*np.pi/n);z=np.r_[z,extra];w=np.r_[w/2,np.full(n,1/n)]
    p=np.arange(103)*2*np.pi/103;s=np.sqrt(1-z*z)
    rho,rp,target=(fifth_source(model,axis,z,p,fields) if order==5 else source(model,axis,z,p,fields[0],fields[1] if order==4 else None))
    e,f,g=target;M=np.sqrt(1+rp*rp)
    ks=range(1,24,2) if order==5 else range(0,19,2) if order==4 else range(1,14,2)
    result={};report=[]
    for k in ks:
        m=2 if k else 1;ca=m*np.cos(k*p)/len(p);si=m*np.sin(k*p)/len(p)
        rhs=np.r_[(e@ca)/M**2,np.sqrt(2)*(f@si)/(M*rho),(g@ca)/rho**2]
        labels=[];cols=[];exps=[k+1,k-1,k] if k else [1,0]
        for j,exp in enumerate(exps):
            a=max(exp-1,0);vertical=j==len(exps)-1
            for h in range(int(vertical),deg+1,2):
                if h==0 and k==1 and j==1:continue
                t=eval_jacobi(h,a,a,z)
                u=((h+2*a+1)/2)*eval_jacobi(h-1,a+1,a+1,z) if h else np.zeros_like(z)
                b=s**exp*t;db=s**exp*u
                if exp:db-=exp*z*s**(exp-2)*t
                if vertical:E=2*db;A=-k*b;G=0*b
                else:
                    sign=(1-2*j) if k else 0;E=2*rp*db;A=rho*sign*db-rp*(k+sign)*b;G=2*rho*(k*sign+1)*b
                cols.append(np.r_[E/M**2,np.sqrt(2)*A/(M*rho),G/rho**2]);labels.append((j,h))
        D=np.column_stack(cols);base=np.tile(w,3);weight=base.copy();trials=[]
        # At the calibrated resonant k=3, fix the field's L2 pairing with the true trial
        # first speed.  This prevents an arbitrary large homogeneous W3 from driving W4.
        Z=None
        if k==3:
            _,S,A,ap,R,Rp,T,B=data(model,z)
            C=(12*z*R*A-S*(R*ap+8*Rp*A))/9
            sv0=[A*s**4/3,2*A*s**4/3,C*s**3]
            gauge=[]
            for j,h in labels:
                exp=exps[j];P=eval_jacobi(h,max(exp-1,0),max(exp-1,0),z)
                gauge.append(np.dot(w,P*s**exp*sv0[j])*(2 if j<2 else 1))
            Z=null_space(np.asarray(gauge)[None,:])
        dz=D if Z is None else D@Z
        for _ in range(cfg['robust_loops']):
            wt=np.sqrt(weight);A0=wt[:,None]*dz;sc=np.maximum(np.linalg.norm(A0,axis=0),1e-14)
            u,sv,vh=np.linalg.svd(A0/sc,full_matrices=False);keep=sv>cfg['svd']*sv[0]
            y=(vh[keep].T@((u[:,keep].T@(wt*rhs))/sv[keep]))/sc;x=y if Z is None else Z@y;err=abs(rhs-D@x)
            v=float(max(err));trials.append((v,x.copy(),int(keep.sum()),float(np.linalg.norm(np.sqrt(base)*err))))
            weight=base*(1+cfg['peak_multiplier']*(err/max(1e-20,v))**2)
        loss,x,rank,l2=min(trials,key=lambda a:a[0]);co=np.zeros((len(exps),deg+1))
        for (j,h),val in zip(labels,x):co[j,h]=val
        result[k]=[Jacobi(max(exp-1,0),v) for exp,v in zip(exps,co)]
        report.append(dict(k=k,raw_peak=loss,normalized_L2=l2,rank=rank,forcing_peak=float(np.max(abs(rhs)))))
    # Recompute the signed work on a separate Gauss rule since the fit uses extra polar nodes.
    signed=None
    if order==5:
        z,w=leggauss(cfg['check']);rho,rp,src=fifth_source(model,axis,z,p,fields);signed=work(model,z,w,p,src)
    return result,report,signed


def serialize(fields):
    return {str(k):[dict(alpha=p.alpha,co=p.coef.tolist()) if isinstance(p,Jacobi) else dict(co=p.coef.tolist()) for p in fs] for k,fs in fields.items()}


def quarter_seed(model,grid,modes,field,axis,extra):
    # Rotate the source material by +pi/2 and the actual Euclidean vector by -pi/2.
    # The static metric returns exactly to the original horizontal axis convention.
    a=np.array(axis)[[1,0,2]]
    n=grid.labels;Q=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
    from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import seed
    # seed needs nonempty scalar modes in its original chart constructor.
    c=seed(model,n@Q.T,grid.weights,[(0,0,0)],field,a)
    def frame(labels):
        t=np.eye(3)[np.argmin(abs(labels),axis=1)];t-=labels*(labels*t).sum(axis=1)[:,None]
        t/=np.linalg.norm(t,axis=1)[:,None];return np.stack((t,np.cross(labels,t)),axis=1)
    J=(frame(n)@Q.T)@frame(c.labels).swapaxes(1,2)
    def back(Y):
        R=Y@Q;T=J@R[:,1:3]
        H=R[:,[3,4,4,5]].reshape(-1,2,2,3)
        H=np.einsum('nai,nbj,nijd->nabd',J,J,H)
        return np.stack((R[:,0],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]),axis=1)
    out=[back(c.V),back(c.P[:,:,-3:])]
    for v in extra:out.append(back(append(c,v,a)))
    return out

def charts(model,grid,modes,fields,axis,old_higher,improved,other):
    c,b,R=lower_charts(model,grid,modes,fields,axis,old_higher)
    for ch in (c,b):
        W2=ch.P[:,:,-9:-6];W3,W4,W5=[append(ch,f,axis) for f in improved]
        comp=quarter_seed(model,ch,modes,other[0],axis,other[1:])
        ch.P=np.concatenate((ch.P,*comp),axis=2);ch.dim+=9*len(comp)
        def report(d):
            A=[ch.L@y[:,1:3] for y in [ch.X,*d]]
            rows=[]
            for n in range(1,len(A)):
                v=sum(A[i]@A[n-i].swapaxes(1,2) for i in range(n+1))
                eig=np.linalg.eigvalsh(v);i=np.argmax(np.max(abs(eig),axis=1))
                rows.append(dict(order=n,peak=float(np.max(abs(eig))),label=ch.labels[i],matrix=v[i],poles=v[-2:]))
            return rows
        ch.first_phase_checks=[report([ch.V,W2,W3,W4,W5]),report(comp)]
    return c,b,R


class Body(LowerBody):
    def __init__(self,model,modes,p,fields,axis,old_higher,improved,other):
        super().__init__(model,modes,[a[:-72] for a in p],fields,axis,old_higher)
        co=[[sum(F(v[len(v)-72+9*g+i]) for v in p) for i in range(9)] for g in range(8)]
        self.vertical_extra=[[],[],[]]
        def term(d,k,t,poly):self.rad[d,k,t]=trim(add(self.rad.get((d,k,t),[0]),poly))
        def hfield(k,positive,negative,vertical,block,angle):
            c,d=(1,0) if not angle else ((1,0),(0,1),(-1,0),(0,-1))[k%4]
            for a in range(3):
                x,y,z=[block[3*j+a]/self.ax[j] for j in range(3)]
                for h0,n,sign in ((positive,k+1,1),(negative,k-1,-1)):
                    if h0 is None:continue
                    term(a,n,0,mul(h0,c*x+sign*d*y));term(a,n,1,mul(h0,-d*x+sign*c*y))
                if vertical is not None:
                    term(a,k,0,mul(vertical,c*z));term(a,k,1,mul(vertical,-d*z))
                elif angle:self.vertical_extra[a]=[c*z,-d*z]
        for j,field in (*enumerate(improved),*[(j+4,ff) for j,ff in enumerate(other)]):
            base=basis(max(len(f.coef) for rr in field.values() for f in rr),'C')
            for k,fs in field.items():
                vals=[f.polynomial() if isinstance(f,Jacobi) else combine(map(F,f.coef),base) for f in fs]
                if k==0:
                    hfield(k,vals[0],None,vals[1],co[j],j>=4)
                else:hfield(k,*vals,co[j],j>=4)
        SA=add(self.A,[0,0]+mul(self.A,-1));m=self.m
        hfield(m,mul(self.A,Q(m-1,2*m)),mul(SA,Q(m+1,2*m)),None,co[3],True)
        self.maxk=max(k for d,k,t in self.rad)
    def radial(self,l,r):
        from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,prange,box
        ans={(j,k,t):v for j,k,t,v in super().radial(l,r)}
        z=I(l,r);S=1-z.sq();s=S.sqrt();R=(self.b+(1-self.b)*z.sq()).sqrt();ri=I(1/R.b,1/R.a)
        m=self.m;A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*(1-self.b)*z*ri*A))*Q(1,m*m)
        for _ in range(m):C*=s
        for j in range(3):
            for t,coef in enumerate(self.vertical_extra[j]):
                key=(j,m,t);v=ans.get(key,I(0))+coef*C;ans[key]=box(v.a,v.b)
        return [(j,k,t,v) for (j,k,t),v in ans.items()]
