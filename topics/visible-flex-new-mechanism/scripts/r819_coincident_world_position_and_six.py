"""One finite world position from coincident velocity increments and both actual cap jets.

The two canonical angular end traces are callable on the same physical phi as
the old surface. Optional cap corrections expect extra true angular derivatives
of its radial jets; the code does not infer these from a table of six values.
"""
import numpy as np
from scipy.interpolate import CubicHermiteSpline


def cut(r,left,right,reverse=False):
    if not right>left:raise ValueError('Positive physical support is required.')
    x=np.clip((np.asarray(r)-left)/(right-left),0.,1.);v=x*x*x*(10+x*(-15+6*x))
    d=30*x*x*(1-x)**2/(right-left);e=60*x*(1-x)*(1-2*x)/(right-left)**2
    return (1-v,-d,-e) if reverse else (v,d,e)


class Development:
    def __init__(self,r,dx,dxr):
        self.r=np.asarray(r,float);x=np.asarray(dx);v=np.asarray(dxr)
        if (self.r.ndim!=1 or len(self.r)<2 or np.any(np.diff(self.r)<=0)
            or x.shape!=v.shape or x.ndim!=3 or x.shape[0]!=len(self.r) or x.shape[1]%2!=1
            or x.shape[2]!=3 or x.shape[1]<3 or not np.isfinite(x).all() or not np.isfinite(v).all()):
            raise ValueError('Need actual ordered radii, an odd complete angular grid and both real velocity jets.')
        if np.iscomplexobj(x) or np.iscomplexobj(v):raise ValueError('World velocity jets must be real.')
        self.n=x.shape[1];self.f=np.fft.fftfreq(self.n,1/self.n)
        coeff=lambda z:np.fft.fft(z,axis=1)/self.n
        self.spline=CubicHermiteSpline(self.r,coeff(x),coeff(v),axis=0,extrapolate=False)
        self.primitive=self.spline.antiderivative()
        self.a,self.b=float(self.r[0]),float(self.r[-1])

    def evaluate(self,c,phi,order):
        angles=np.asarray(phi,float)
        if angles.ndim!=1:raise ValueError('One common vector of genuine material labels is required.')
        modes=np.exp(1j*self.f[:,None]*angles[None,:])*(1j*self.f[:,None])**order
        return np.einsum('...kc,kp->...pc',c,modes,optimize=True).real

    def read(self,r,phi,old_six,positions,cap_derivatives=None,widths=None):
        """Return unscaled and normalized complete six jets of ONE position.

        positions[s](phi) gives three angular jets of installed cap minus donor
        position on edge s. cap_derivatives[s](phi) returns (2,3,Nphi,3):
        installed cap Fr/ Frr minus donor Fr/ Frr, each at angular order 0,1,2.
        The actual position and both positive cuts can be read at any phi.
        """
        r=np.atleast_1d(np.asarray(r,float));phi=np.asarray(phi,float)
        if np.any((r<self.a)|(r>self.b)) or r.ndim!=1:
            raise ValueError('The ordinary surface must be evaluated on its original radial material interval.')
        shape=(6,len(r),len(phi),3);base=np.asarray(old_six)
        if base.shape!=shape:raise ValueError('The donor six must be unscaled at the same material points.')
        a,b=self.a,self.b;L=b-a
        blend,first,second=[v[:,None,None] for v in cut(r,a+.2*L,b-.2*L,True)]
        ai,ao=[np.asarray(z(phi)) for z in positions]
        if ai.shape!=ao.shape or ai.shape!=(3,len(phi),3):raise ValueError('Missing the true cap position angular jets.')
        top=self.primitive(b);bot=self.primitive(a)
        integ=self.primitive(r)-top;total=top-bot;spl=self.spline(r)
        jump=np.stack([ai[j]-ao[j]+self.evaluate(total,phi,j) for j in range(3)])
        df=ao[0]+self.evaluate(integ,phi,0)+blend*jump[0]
        dfr=self.evaluate(spl,phi,0)+first*jump[0]
        dfp=ao[1]+self.evaluate(integ,phi,1)+blend*jump[1]
        dfrr=self.evaluate(self.spline(r,1),phi,0)+second*jump[0]
        dfrp=self.evaluate(spl,phi,1)+first*jump[1]
        dfpp=ao[2]+self.evaluate(integ,phi,2)+blend*jump[2]
        inc=np.stack((df,dfr,dfp,dfrr,dfrp,dfpp));debits=[]
        if cap_derivatives is not None:
            if widths is None or len(widths)!=2 or min(widths)<=0 or sum(widths)>=L:
                raise ValueError('Both actual disjoint end-window widths are required.')
            for side,(k,h,fun) in enumerate(zip((a,b),widths,cap_derivatives,strict=True)):
                true=np.asarray(fun(phi))
                if true.shape!=(2,3,len(phi),3):raise ValueError('Need complete installed cap radial jets through two phi derivatives.')
                residual=true-np.stack([[self.evaluate(self.spline(k,j),phi,i) for i in range(3)] for j in range(2)])
                debits.append(residual)
                B,C=residual;dist=(r-k)[:,None,None]
                lo,hi,rev=(k+.2*h,k+h,True) if side==0 else (k-h,k-.2*h,False)
                w,wr,wrr=[v[:,None,None] for v in cut(r,lo,hi,rev)]
                for n,(rd,ad) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    z=dist*B[ad]+.5*dist**2*C[ad];v=B[ad]+dist*C[ad]
                    if rd==0:inc[n]+=w*z
                    elif rd==1:inc[n]+=wr*z+w*v
                    else:inc[n]+=wrr*z+2*wr*v+w*C[ad]
        actual=np.where(inc==0.,base,base+inc);rad=r[:,None,None]
        return dict(unscaled=actual,six=(actual[0],actual[1],actual[2]/rad,actual[3],actual[4]/rad,actual[5]/rad**2),
                    all_angle_end_displacement=jump[0],end_displacement_first=jump[1],end_displacement_second=jump[2],
                    radial_seam_corrections=debits,has_native_end_radial_correction=cap_derivatives is not None)
