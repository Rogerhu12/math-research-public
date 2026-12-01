"""Signed full-meridian projection on a newly calibrated even sextic surface of revolution."""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.linalg import null_space
from scipy.special import eval_jacobi
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import spectral
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import parts
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi


def ground(a,cfg):
    z,w=leggauss(cfg['ground_nodes']);left,right=cfg['b_range']
    def spec(b):
        U=Polynomial([b,0,1-b+a,0,-a])
        return spectral(U,3,z,w,cfg['ground_degree'])
    l=float(spec(left)[0][0]);r=float(spec(right)[0][0])
    if not l<0<r:raise ValueError(('ground bracket',a,l,r))
    for _ in range(cfg['bisect']):
        center=(left+right)/2
        if spec(center)[0][0]<0:left=center
        else:right=center
    b=(left+right)/2;ev,F,*_=spec(b)
    co=np.zeros(2*len(F)-1);co[::2]=F[:,0];co/=Legendre(co)(0.)
    return dict(b=b,a=a,m=3,aspect=1.,A=co.tolist(),root_bracket=[left,right],end_signs=[l,r],
                numerical_ground=float(ev[0]),definition='U=b+(1-b)v+a*v*(1-v), v=z^2')


def meridian(model,z):
    b=model['b'];a=model['a'];v=z*z;S=1-v;s=np.sqrt(S)
    U=b+(1-b)*v+a*v*S;Up=2*z*((1-b)+a*(1-2*v));Upp=2*(1-b+a)-12*a*v
    if 'secondary_bias' in model:
        d=model['secondary_bias']
        U=U+d*v*S*(2*v-1)
        Up=Up+2*d*z*(-1+6*v-6*v*v)
        Upp=Upp+d*(-2+36*v-60*v*v)
    R=np.sqrt(U);Rp=Up/(2*R);Rpp=Upp/(2*R)-Up**2/(4*R**3)
    rho=s*R;rp=(-z*R+S*Rp)/s;pot=-1/S**2-2*z*Rp/(S*R)+Rpp/R
    f=Legendre(model['A']);A=f(z);Ap=f.deriv()(z);App=f.deriv(2)(z);B=-4*z*A+S*Ap
    C=(12*z*R*A-S*(R*Ap+8*Rp*A))/9
    Cp=(12*(R*A+z*Rp*A+z*R*Ap)+2*z*(R*Ap+8*Rp*A)-S*(R*App+9*Rp*Ap+8*Rpp*A))/9
    return s,S,R,Rp,rho,rp,pot,A,Ap,B,C,Cp


def first(model,z,p):
    s,S,R,Rp,rho,rp,pot,A,Ap,B,C,Cp=meridian(model,z)
    co=np.cos(3*p);si=np.sin(3*p);v=lambda a,f:a[:,None]*f
    return (np.stack((v(S*B,co),v(-S*B/3,si),v(s*(-3*z*C+S*Cp),co)),axis=-1),
            np.stack((v(-8*S*S*A/3,si),np.zeros((len(z),len(p))),v(-3*s**3*C,si)),axis=-1))


def targets(derivatives,p,P):
    h,q,u=P
    xx=h+q*np.cos(2*p);yy=h-q*np.cos(2*p);xy=-q*np.sin(2*p)
    def dot(X,Y):
        return xx*X[:,:,0]*Y[:,:,0]+yy*X[:,:,1]*Y[:,:,1]+xy*(X[:,:,0]*Y[:,:,1]+X[:,:,1]*Y[:,:,0])+u*X[:,:,2]*Y[:,:,2]
    Z=[d[0] for d in derivatives];V=[d[1] for d in derivatives]
    return (-sum(dot(v,w) for v,w in zip(Z,Z[::-1])),
            -sum(dot(v,w) for v,w in zip(Z,V[::-1])),
            -sum(dot(v,w) for v,w in zip(V,V[::-1])))


def works(model,z,w,p,eg):
    s,S,R,Rp,rho,rp,pot,A,Ap,B,C,Cp=meridian(model,z);a=S*S*A;az=S*B
    e,f,g=(-u for u in eg)
    def row(co,si):
        return float((2/len(p))*np.sum(w*(-9*a/(2*rho)*(e@co)+3*(az/rho-a*rp/rho**2)*(f@si)-9*a*pot/(2*rho)*(g@co))))
    return [row(np.cos(3*p),np.sin(3*p)),row(np.sin(3*p),-np.cos(3*p))]


class FixedInverse:
    def __init__(self,model,cfg):
        self.model=model;self.cfg=cfg;self.p=2*np.pi*np.arange(103)/103
        n=cfg['quadrature'];z,w=leggauss(n);z=np.r_[z,np.cos((np.arange(n)+.5)*np.pi/n)];w=np.r_[w/2,np.full(n,1/n)]
        self.z=z;self.w=w;ss,S,R,Rp,rho,deriv,pot,A,ap,B,C,Cp=meridian(model,z);self.rho=rho
        self.speed=np.sqrt(1+deriv**2);self.blocks={}
        self.check_z,self.check_w=leggauss(cfg['signed_quadrature'])
        self.weights=np.sqrt(np.tile(w,3))
        for k in range(24):
            exps=[k+1,k-1,k] if k else [1,0];cols=[];labels=[];gauge=[]
            for j,e in enumerate(exps):
                a=max(e-1,0);vert=j==len(exps)-1
                for h in range(int(vert),cfg['degree']+1,2):
                    if h==0 and k==1 and j==1:continue
                    f=eval_jacobi(h,a,a,z);df=((h+2*a+1)/2)*eval_jacobi(h-1,a+1,a+1,z) if h else 0.
                    v=ss**e*f;d=ss**e*df-e*z*ss**(e-2)*f if e else df+0.*z
                    if vert:E=2*d;F=-k*v;G=0*v
                    else:
                        sign=(1-2*j) if k else 0
                        E=2*deriv*d;F=self.rho*sign*d-deriv*(k+sign)*v;G=2*self.rho*(k*sign+1)*v
                    cols.append(np.r_[E/self.speed**2,np.sqrt(2)*F/(self.speed*self.rho),G/self.rho**2])
                    labels.append((j,h))
                    if k==3:gauge.append(w@(v*[A*ss**4/3,2*A*ss**4/3,C*ss**3][j])*(1 if vert else 2))
            Z=null_space(np.array(gauge)[None,:]) if k==3 else np.eye(len(labels))
            mat=np.column_stack(cols);D=self.weights[:,None]*(mat@Z);sc=np.maximum(1e-15,np.linalg.norm(D,axis=0))
            U,sv,V=np.linalg.svd(D/sc,full_matrices=False);ok=sv>cfg['svd']*sv[0]
            inverse=(Z@(V[ok].T/sc[:,None]))@(U[:,ok].T/sv[ok,None])
            self.blocks[k]=(inverse,labels,exps,mat,int(ok.sum()))

    def solve(self,rows,order):
        e,f,g=rows;rho=self.rho;p=self.p
        modes={2:(0,2,4,6,8),3:range(1,14,2),4:range(0,19,2),5:range(1,24,2)}[order]
        out={};audit=[]
        for k in modes:
            sc=2 if k else 1;co=sc*np.cos(k*p)/len(p);si=sc*np.sin(k*p)/len(p)
            rhs=np.r_[(e@co)/self.speed**2,np.sqrt(2)*(f@si)/(self.speed*rho),(g@co)/rho**2]
            inv,labels,exps,D,rank=self.blocks[k];x=inv@(self.weights*rhs)
            cm=np.zeros((len(exps),self.cfg['degree']+1))
            for (j,h),v in zip(labels,x):cm[j,h]=v
            out[k]=[Jacobi(max(a-1,0),b) for a,b in zip(exps,cm)]
            audit.append((k,rank,float(np.max(abs(D@x-rhs)))))
        return out,audit

    def series(self,P,top,finish=True):
        local=[first(self.model,self.z,self.p)];other=[first(self.model,self.check_z,self.p)]
        fields=[];work={};defects={}
        for j in range(2,top+1):
            if j%2:work[j]=works(self.model,self.check_z,self.check_w,self.p,targets(other,self.p,P))
            if j==top and not finish:break
            U,d=self.solve(targets(local,self.p,P),j);fields.append(U);defects[j]=d
            local.append(parts(U,self.z,self.p,3));other.append(parts(U,self.check_z,self.p,3))
        return fields,work,defects
