"""Solve the true third and fourth metric equations on each whole polar Cartesian harmonic."""
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial.legendre import leggauss,Legendre
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import data,parts
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import charts as middle_charts,Body as Base,endpoint
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,trim,add,mul


def source(model,axis,z,p,W2,W3=None):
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
    uz,up=parts(W2,z,p,m);vz,vp=(uz,up) if W3 is None else parts(W3,z,p,m)
    e=-2*dot(Vz,vz);f=-dot(Vz,vp)-dot(Vp,vz);g=-2*dot(Vp,vp)
    if W3 is not None:e-=dot(uz,uz);f-=dot(uz,up);g-=dot(up,up)
    return rho,rhop,(e,f,g)


def solve(model,axis,second,cfg,third=None):
    deg=cfg['meridional_degree'];quad=cfg['gauss_nodes'];z,w=leggauss(quad);p=np.arange(79)*2*np.pi/79
    rho,rp,(e,f,g)=source(model,axis,z,p,second,third);s=np.sqrt(1-z*z);M=np.sqrt(1+rp*rp);wt=np.sqrt(w)
    fields={};report=[]
    ks=range(1,14,2) if third is None else range(0,19,2)
    for k in ks:
        mode=1 if k==0 else 2;co=np.cos(k*p)*mode/len(p);si=np.sin(k*p)*mode/len(p)
        target=np.r_[wt*(e@co)/M**2,np.sqrt(2.)*wt*(f@si)/(M*rho),wt*(g@co)/rho**2]
        nfields=2 if k==0 else 3;labels=[];columns=[]
        for j in range(nfields):
            vertical=(j==nfields-1);exp=k if vertical else (1 if k==0 else k+1-2*j)
            for h in range(int(vertical),deg+1,2):
                if h==0 and k==1 and j==1:continue  # remove the constant transverse translation
                poly=Chebyshev.basis(h);a=poly(z);da=poly.deriv()(z)
                b=s**exp*a;db=s**exp*da
                if exp:db-=exp*z*s**(exp-2)*a
                if vertical:E=2*db;F=-k*b;G=0*b
                else:
                    sign=0 if k==0 else 1-2*j
                    E=2*rp*db;F=rho*sign*db-rp*(k+sign)*b;G=2*rho*(k*sign+1)*b
                columns.append(np.r_[wt*E/M**2,np.sqrt(2.)*wt*F/(M*rho),wt*G/rho**2]);labels.append((j,h))
        matrix=np.column_stack(columns);sc=np.maximum(np.linalg.norm(matrix,axis=0),1e-12)
        u,sv,vh=np.linalg.svd(matrix/sc,full_matrices=False)
        keep=sv>cfg['relative_svd']*sv[0];x=(vh[keep].T@((u[:,keep].T@target)/sv[keep]))/sc
        coefs=np.zeros((nfields,deg+1))
        for (j,h),v in zip(labels,x):coefs[j,h]=v
        fields[k]=[Chebyshev(q) for q in coefs]
        report.append(dict(k=k,rank=int(keep.sum()),singular_values=sv.tolist(),weighted_forcing=float(np.linalg.norm(target)),
                           weighted_residual=float(np.linalg.norm(target-matrix@x)),peak_angular_coefficient=float(np.max(abs(target-matrix@x)))))
    return fields,report


def append(C,fields,axis):
    n=C.labels;u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*(u*n).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
    x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
    one=np.zeros_like(z);one[:,0]=1.;power=[one+0j]
    for j in range(max(fields)+1):power.append(jd(power[-1],x+1j*y))
    def at(p):return unary(z,p(z[:,0]),p.deriv()(z[:,0]),p.deriv(2)(z[:,0]))
    h=np.zeros_like(z)+0j;v=np.zeros_like(z)
    for k,ps in fields.items():
        if k==0:h+=jd(at(ps[0]),power[1]);v+=at(ps[1]);continue
        h+=jd(at(ps[0]),power[k+1])+jd(at(ps[1]),power[k-1].conj());v+=jd(at(ps[2]),power[k].real)
    Y=np.stack((h.real,h.imag,v),axis=-1)/np.array(axis)
    C.P=np.concatenate((C.P,Y),axis=2);C.dim+=9;return Y


def charts(model,grid,modes,fields,axis,higher):
    c,b,R=middle_charts(model,grid,modes,fields,axis)
    for ch in (c,b):
        W2=ch.P[:,:,-3:].copy();W3,W4=[append(ch,f,axis) for f in higher]
        T,V,W,Z,K=[ch.L@x[:,1:3] for x in (ch.X,ch.V,W2,W3,W4)]
        mm=lambda a,b:a@b.swapaxes(1,2)
        sym=lambda a:a+a.swapaxes(1,2)
        residual=[sym(mm(T,V)),sym(mm(T,W))+mm(V,V),sym(mm(T,Z)+mm(V,W)),sym(mm(T,K)+mm(V,Z))+mm(W,W)]
        ch.order_report=[]
        for i,row in enumerate(residual):
            eig=np.linalg.eigvalsh(row);tag=np.argmax(np.max(abs(eig),axis=1))
            ch.order_report.append(dict(order=i+1,max_spectral=float(np.max(abs(eig))),label=ch.labels[tag],
                gram_coefficient=row[tag],at_poles=row[-2:]))
    return c,b,R


class Body(Base):
    def __init__(self,model,modes,poly,fields,axis,higher):
        super().__init__(model,modes,[v[:-18] for v in poly],fields,axis)
        q=[sum(F(v[i]) for v in poly) for i in range(len(poly[0])-18,len(poly[0]))]
        term=lambda key,p:self.rad.__setitem__(key,trim(add(self.rad.get(key,[0]),p)))
        for n,field in enumerate(higher):
            basis_=basis(max(len(f.coef) for ps in field.values() for f in ps),'C')
            for k,ps in field.items():
                fp=[combine(map(F,f.coef),basis_) for f in ps]
                for i in range(3):
                    a,b,c=[q[9*n+3*j+i]/self.ax[j] for j in range(3)]
                    if k==0:
                        term((i,1,0),mul(fp[0],a));term((i,1,1),mul(fp[0],b));term((i,0,0),mul(fp[1],c))
                    else:
                        term((i,k+1,0),mul(fp[0],a));term((i,k+1,1),mul(fp[0],b))
                        term((i,k-1,0),mul(fp[1],a));term((i,k-1,1),mul(fp[1],-b));term((i,k,0),mul(fp[2],c))
        self.maxk=max(k for i,k,t in self.rad)
