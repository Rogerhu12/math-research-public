"""One fixed circular Fourier--Jacobi inverse for every static elliptic tensor in the fifth-order selection."""
import numpy as np
from scipy.special import eval_jacobi
from scipy.linalg import null_space
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import data,pack,parts
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi,work
from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import source
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import fifth_source


class FixedInverse:
    def __init__(self,model,cfg):
        self.model=model;self.cfg=cfg;self.p=2*np.pi*np.arange(103)/103
        n=cfg['quadrature'];z,w=leggauss(n);z=np.r_[z,np.cos((np.arange(n)+.5)*np.pi/n)];w=np.r_[w/2,np.full(n,1/n)]
        self.z=z;self.w=w;ss,S,A,ap,R,rp,T,B=data(model,z);self.rho=ss*R
        deriv=T/ss;self.speed=np.sqrt(1+deriv**2);self.blocks={}
        self.check_z,self.check_w=leggauss(cfg['signed_quadrature'])
        C=(12*z*R*A-S*(R*ap+8*rp*A))/9;self.weights=np.sqrt(np.tile(w,3))
        for k in set(range(1,14,2))|set(range(0,19,2)):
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

    def solve(self,axis,fs,third=None):
        z=self.z;p=self.p;rho,rp,(e,f,g)=source(self.model,axis,z,p,fs,third)
        out={};audit=[]
        for k in (range(1,14,2) if third is None else range(0,19,2)):
            sc=2 if k else 1;co=sc*np.cos(k*p)/len(p);si=sc*np.sin(k*p)/len(p)
            rhs=np.r_[(e@co)/self.speed**2,np.sqrt(2)*(f@si)/(self.speed*rho),(g@co)/rho**2]
            inv,labels,exps,D,rank=self.blocks[k];x=inv@(self.weights*rhs)
            cm=np.zeros((len(exps),self.cfg['degree']+1))
            for (j,h),v in zip(labels,x):cm[j,h]=v
            out[k]=[Jacobi(max(a-1,0),b) for a,b in zip(exps,cm)]
            audit.append((k,rank,float(np.max(abs(D@x-rhs)))))
        return out,audit

    def trial(self,s,q,fields):
        axis=1/np.sqrt([s+q,s-q,1.]);v,r3=self.solve(axis,fields);w,r4=self.solve(axis,fields,v)
        rho,der,t=fifth_source(self.model,axis,self.check_z,self.p,[fields,v,w])
        f=work(self.model,self.check_z,self.check_w,self.p,t)
        return f,[fields,v,w],[r3,r4]


def choose(inv,hh,vv,diff,cubic,cfg):
    ch,cz,cv,ce=cubic
    if not ce:raise ValueError('zero measured traceless cubic coefficient')
    Q2=-Polynomial([cv,cz,ch])/ce;cache={};payments=[]
    def work(s,q):
        key=(float(s),float(q))
        if key not in cache:
            v,_,r=inv.trial(s,q,pack(hh,vv,diff,s,q,1.,3));cache[key]=v
            payments.append(dict(s=float(s),q=float(q),work=v,degree=inv.cfg['degree']))
        return cache[key][0]
    means=np.asarray(cfg['interpolation_means']);u,v=cfg['interpolation_anisotropies'];anchor=means[2]
    def interp(x,y):return Polynomial.fit(x,y,len(x)-1).convert()
    A0=interp(means,[work(s,0.) for s in means])
    nodes=means[[0,2,4]]
    ev=[];odd=[]
    for s in nodes:
        pp=work(s,u);nn=work(s,-u)
        ev.append(((pp+nn)/2-A0(s))/u**2);odd.append((pp-nn)/(2*u**3))
    E=interp(nodes,ev);D1=interp(nodes[[0,2]],np.array(odd)[[0,2]])
    ev2=((work(anchor,v)+work(anchor,-v))/2-A0(anchor))/v**2
    A4=(ev2-E(anchor))/(v*v-u*u);A2=E-u*u*A4
    P=A0+Q2*A2+(Q2*Q2)*A4
    poly=P*P-D1*D1*Q2**3
    def real(f):return [r.real for r in f.roots() if abs(r.imag)<1e-7*(1+abs(r.real))]
    lo,hi=cfg['sigma_interval'];ss=list(np.linspace(lo,hi,cfg['scan']))
    roots=real(poly);ss+=roots+real(poly.deriv())
    # Stationary points of the unsquared two-sign works; retain their sign by direct evaluation below.
    D=2*Q2*D1.deriv()+3*D1*Q2.deriv();ss+=real(4*P.deriv()**2-Q2*D**2)
    candidates=[];skipped=[]
    for s in sorted(set(float(t) for t in ss if lo<=t<=hi and abs(t-.84)>1e-7)):
        if Q2(s)<=0:continue
        q=float(np.sqrt(Q2(s)))
        if s<=q:continue
        thickness=.299*min(s-q,1)/(2*max(s+q,1))
        for sign in (-1,1):
            val=P(s)+sign*q**3*D1(s)
            row=dict(s=s,q=sign*q,predicted=float(val),screen=thickness,near_squared_root=any(abs(r-s)<1e-8 for r in roots))
            (candidates if thickness>.1 else skipped).append(row)
    if not candidates:raise ValueError('no positive elliptic pair with the requested analytic thickness margin on this scan')
    order=sorted(candidates,key=lambda r:abs(r['predicted']))
    selected=[]
    for row in order:
        if any(np.sign(row['q'])==np.sign(v['q']) and abs(row['s']-v['s'])<cfg['separation'] for v in selected):continue
        actual=work(row['s'],row['q']);row['direct_signed']=actual;row['interpolation_debt']=actual-row['predicted']
        selected.append(row)
        if len(selected)>=cfg['finalists']:break
    return selected,dict(cubic=cubic,Q2=Q2.coef.tolist(),A0=A0.coef.tolist(),A2=A2.coef.tolist(),A4=float(A4),
        odd_polynomial=D1.coef.tolist(),odd_independent_mismatch=float(D1(anchor)-odd[1]),even_reduced=P.coef.tolist(),
        eliminated=poly.coef.tolist(),real_roots=roots,measurements=payments,candidates=candidates,rejected_by_middle_lower_bound=skipped)
