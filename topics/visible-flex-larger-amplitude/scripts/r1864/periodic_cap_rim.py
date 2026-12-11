"""Periodic Cartesian rim for a shoulder solver. Every q jet is obtained from one Fourier map."""
import numpy as np
from functools import lru_cache
from cap_rim import CapRim,cap

class PeriodicCapRim(CapRim):
    @lru_cache(maxsize=12)
    def _grid(self,t,gauge):
        d=self.rim;c=self.coeff(t);q=d.q;n=len(q)
        if n%2!=1:raise ValueError("choose odd nq for the Cartesian interpolant")
        base=d.base(t);Z,Zr,Zv,Hrr,Hrv,Hvv=d.fields(base,c)
        _,U,V,_,_,VV=[a[0] for a in d.p];E,F,G=d.E,d.F,d.G
        rt=np.sqrt(G);l=cap.R*rt;o=np.sqrt(E-F**2/G)
        D0=-(U-F[:,None]*V/G[:,None])/o[:,None]
        kg=cap.dot(VV-U/cap.R,D0)/G;zs=Zv/rt;zd=-(Zr-F*Zv/G)/o
        u=np.sqrt(1-zs**2-zd**2);v=np.sqrt(1-zs**2);zss=Hvv/G+kg*zd
        aq=l*(kg*v**2-zss*zd)/(u*v**2)
        # Correct the total half-turn by true material arclength. Both mirror axes then have their actual headings.
        az=aq+(1-aq.mean())*l/l.mean()
        theta=np.pi/2+q+cap.moments(az)
        co=np.cos(theta);si=np.sin(theta)
        T=cap.vec(v*co,v*si,zs);D=cap.vec((-zs*zd*co-u*si)/v,(-zs*zd*si+u*co)/v,zd);N=np.cross(T,D)
        Fv=rt[:,None]*T;Fr=F[:,None]/rt[:,None]*T-o[:,None]*D
        vxy=cap.R*Fv[:,:2];drift=vxy.mean(axis=0)
        xy=cap.moments(vxy-l[:,None]*drift/l.mean())
        if gauge=="pole":
            a=self.axis;_,ar,av,*_=a.fields(a.base(t),c)
            w=av/np.sqrt(a.G);o0=np.sqrt(a.E-a.F**2/a.G);y=-(ar-a.F*av/a.G)/o0
            xy[:,0]+=cap.R*np.dot(self.w,o0*np.sqrt(1-w**2-y**2)/np.sqrt(1-w**2))
        elif gauge!="rim":raise ValueError("choose pole or rim gauge")
        P=np.column_stack((xy,Z));u0,up,*_=cap.state(1.);rx=-u0*cap.R;rxx=(u0*u0-up)*cap.R
        Fx=rx*Fr
        Fxx=rx**2*(d.chr[0][:,None]*Fr+d.chv[0][:,None]*Fv+(Hrr/u)[:,None]*N)+rxx*Fr
        def ft(a):return np.fft.fft(a,axis=0)/n
        P,Fx,Fxx=map(ft,(P,Fx,Fxx));ik=1j*self.freq[:,None]
        # These are exact derivatives of the smooth x-collar P+(x-x*)Fx+(x-x*)²Fxx/2.
        fc=np.stack((P,Fx,ik*P,Fxx,ik*Fx,ik**2*P))
        return fc,dict(rawTurnMinus2Pi=float(2*np.pi*(aq.mean()-1)),
                       beforePositionCorrection=(2*np.pi*drift).tolist(),minVerticalNormal=float(u.min()))
