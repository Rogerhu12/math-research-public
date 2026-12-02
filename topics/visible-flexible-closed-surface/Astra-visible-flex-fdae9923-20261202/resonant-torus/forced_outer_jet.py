"""Physical outer rim third-jet correction for the fourth fixed-g iterate."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import BSpline
from numpy.polynomial import Polynomial

class OuterJet:
    def __init__(self,field,raw,order=3072):
        from window_fixed_fit import angular,dot,rot
        self.rot=rot
        desc=raw['desc'];modes=int(desc[:,0].max()//3);self.sp=BSpline(raw['knots'],np.pad(raw['coeff'],((3,3),(0,0))),5)
        u=2*np.pi*np.arange(order)/order;desc1,ang=angular(u,modes)
        assert np.array_equal(desc1,desc)
        # The inner-window cutoff is exactly zero at the outer seam. Bypass
        # its thousands of unrelated numerical planar curve quadratures.
        from reference_audit import Field
        actual=Field.jets(field,np.array([1.]),u)
        w=actual[2][0];w2=actual[5][0];speed=np.linalg.norm(w,axis=-1)
        T=w/speed[:,None];normal=np.column_stack((T[:,1],-T[:,0],np.zeros_like(u)))
        curv=dot(w2,normal)/speed**2
        assert curv.max()<0
        cf=field.sp(1.,nu=3);q=9/20000;rz3=6*np.pi*.65
        def ref3(der):
            ans=np.zeros((len(u),3))
            if der==0:ans[:,0]=rz3  # common vertical third derivative cancels below
            for m in (1,2):
                k=3*m;v=k*u+der*np.pi/2;s=q**m*k**der
                cs=[np.cos(v),np.sin(v),np.cos(v)]
                for j in range(3):ans[:,j]+=s*cf[3*m-3+j]*cs[j]
            return ans
        base=ref3(0);w3=ref3(1)+rot(base)
        speed3=dot(T,w3);rho=speed.mean();rho3=speed3.mean()
        v=speed3/rho-speed*rho3/rho**2
        # The primitive is anchored at the same material origin as the target.
        fr=np.fft.rfft(v);fr[0]=0.;fr[1:]/=1j*np.arange(1,len(fr));fr[-1]=0.
        U3=np.fft.irfft(fr,n=order);U3-=U3[0]
        desired=(-rho3/(rho*curv))[:,None]*normal+rho*U3[:,None]*T
        desired[:,2]=np.mean(base[:,2]*speed/rho)
        cc=base+np.einsum('k,ukc->uc',self.sp(1.,nu=3),ang[0])
        delta=desired-cc
        self.F=np.fft.rfft(delta,axis=0)/order;self.F[-1]=0.
        self.base_F=np.fft.rfft(desired-base,axis=0)/order;self.base_F[-1]=0.;self.base_F[1:]*=2
        self.normal_patch_F=np.fft.rfft(delta+normal*dot(cc-base,normal)[:,None],axis=0)/order
        self.normal_F=np.fft.rfft(normal,axis=0)/order
        for f in (self.normal_patch_F,self.normal_F):f[-1]=0.;f[1:]*=2
        self.stats=dict(rho=float(rho),rho_yyy=float(rho3),kappa=[float(curv.min()),float(curv.max())],
                        delta_max=float(np.linalg.norm(delta,axis=1).max()),base_delta_max=float(np.linalg.norm(desired-base,axis=1).max()),U_yyy=float(abs(U3).max()))
        # Trigonometric representation evaluates the exact-integral seam data.
        self.F[1:]*=2
    def delta(self,u,base=False,choice=None):
        coeff={'normal':self.normal_F,'normal_patch':self.normal_patch_F}.get(choice,self.base_F if base else self.F)
        k=np.arange(len(coeff));use=np.any(abs(coeff)>1e-13,axis=1);k=k[use];F=coeff[use]
        e=np.exp(1j*u[:,None]*k)
        a=[np.real(e@((1j*k)**j)[:,None].__mul__(F)) for j in range(3)]
        return a[0],a[1]+self.rot(a[0]),a[2]+2*self.rot(a[1])+self.rot(self.rot(a[0]))

    @staticmethod
    def physical_scale(y,width):
        t=(1-y)/width
        poly=Polynomial([0.,0.,0.,1.,0.,0.,-10.,15.,-6.])
        return [np.where((t>=0)&(t<1),-(width**3)/6*(-1/width)**j*poly.deriv(j)(np.clip(t,0,1)),0.) for j in range(3)]

def screening(source,optimizer,archive,ny,nu,widths):
    sys.path.insert(0,str(source));sys.path.insert(0,str(optimizer))
    from reference_audit import dot,radial_metric
    from window_fixed_fit import WindowField,FixedReference,angular
    field=WindowField(source);ref=FixedReference(field,768);raw=np.load(archive)
    outer=OuterJet(field,raw);print('seam',json.dumps(outer.stats),flush=True)
    u=2*np.pi*(np.arange(nu)+.287)/(3*nu)
    d=outer.delta(u)
    desc,ang=angular(u,int(raw['desc'][:,0].max()//3));assert np.array_equal(desc,raw['desc'])
    y=np.unique(np.r_[0.,(np.arange(ny)+.417)/ny,.4,.5,1.])
    out={key:[] for key in ['original','fourth']+[str(w) for w in widths]}
    for yy in np.array_split(y,max(1,len(y)//8)):
        base,e,g,uu,t=ref.evaluate(yy,u);K0=radial_metric(field.jets(yy,ref.u),True)[0][5][:,0]
        hj=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        fourth=[base[i]+np.einsum('yk,ukc->yuc',outer.sp(yy,nu=sy),ang[su],optimize=True) for i,(sy,su) in enumerate(hj)]
        def analyze(jets):
            x,v,w,a,b,c=jets[:6]
            P=(v-w*t[:,:,None])/np.sqrt(e)[:,:,None];Q=w/(uu*np.sqrt(g))[:,:,None]
            re=dot(P,P)-1;rf=dot(P,Q);rg=dot(Q,Q)-1
            er=abs(re+rg)/2+np.hypot((re-rg)/2,rf)
            cr=np.cross(v,w);ar=dot(cr,cr);no=cr/np.sqrt(ar)[:,:,None]
            A=dot(no,a);B=dot(no,b);C=dot(no,c)
            K=(A*C-B*B)/ar;II=(A-2*t*B+t*t*C)/e
            return [(yy[i],K0[i],float(er[i].max()),float(K[i].min()),float(K[i].max()),float(II[i].min()),float(II[i].max())) for i in range(len(yy))]
        out['original']+=analyze(base);out['fourth']+=analyze(fourth)
        for width in widths:
            f=outer.physical_scale(yy,width)
            trial=[fd+f[sy][:,None,None]*d[su][None,:,:] for fd,(sy,su) in zip(fourth,hj)]
            out[str(width)]+=analyze(trial)
    for key,records in out.items():
        a=np.array(records);bad=(a[:,1]>1e-8)&(a[:,5]<-1e-8)&(a[:,6]>1e-8)
        last=(a[:,0]>.96)&(a[:,0]<1)
        maxg=np.maximum(abs(a[:,1]-a[:,3]),abs(a[:,1]-a[:,4]))
        print(key,json.dumps(dict(maxgram=float(a[:,2].max()),max_location=float(a[a[:,2].argmax(),0]),
             outer_gram=float(a[last,2].max()),outer_abs_gauss=float(maxg[last].max()),
             mixed_rings=int(bad.sum()),mixed_outer=int((bad&last).sum()),
             last_mixed=float(a[bad,0].max()) if bad.any() else None,
             last_bad_ys=list(a[bad&last,0]))),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('source','optimizer','archive'):p.add_argument(k,type=Path)
    p.add_argument('--ny',default=501,type=int);p.add_argument('--nu',default=192,type=int)
    p.add_argument('--widths',default='.015,.025,.04,.06,.09,.12')
    a=p.parse_args();screening(a.source.resolve(),a.optimizer.resolve(),a.archive,a.ny,a.nu,[float(w) for w in a.widths.split(',')])
