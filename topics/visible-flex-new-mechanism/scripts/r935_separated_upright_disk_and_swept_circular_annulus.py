"""Embedded concentric tilted circles followed by a truly planar ring return, with free 3D annulus columns."""
import numpy as np
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import Rotor as Original,design,meridian


def decreasing(u,lo,hi):
    span=hi-lo;t=np.clip((u-lo)/span,0.,1.)
    return (1-t**3*(10-15*t+6*t*t),-30*t*t*(1-t)**2/span,
            -60*t*(1-t)*(1-2*t)/span**2)


class Rotor(Original):
    def base(self,u,p,q):
        r=self.a+self.gap*u;d=self.gap;co,si=np.cos(p),np.sin(p)
        wa,waa,waaa=decreasing(u,*self.cfg['angular_turn'])
        wz,wzz,wzzz=decreasing(u,*self.cfg['height_return'])
        alpha=q[0]*wa;rate=q[0]*waa;acc=q[0]*waaa
        c,s=np.cos(alpha),np.sin(alpha)
        zz=np.zeros_like(c)
        A=np.stack((c,zz,-s),axis=1);At=np.stack((-s,zz,-c),axis=1)
        B=np.zeros_like(A);B[:,1]=1.
        U=A*co[:,None]+B*si[:,None];V=-A*si[:,None]+B*co[:,None]
        Uu=(rate*co)[:,None]*At;Vu=(-rate*si)[:,None]*At
        Uuu=(acc*co)[:,None]*At-(rate**2*co)[:,None]*A
        C=np.stack((wz,wz,wz),axis=1)*q[1:4];Cy=np.stack((wzz,wzz,wzz),axis=1)*q[1:4]
        Cyy=np.stack((wzzz,wzzz,wzzz),axis=1)*q[1:4]
        return np.stack((C+r[:,None]*U,Cy+d*U+r[:,None]*Uu,r[:,None]*V,
            Cyy+2*d*Uu+r[:,None]*Uuu,d*V+r[:,None]*Vu,-r[:,None]*U),axis=1)
    def field(self,kind,x,p,q,columns=False):
        if kind=='disk':return super().field(kind,x,p,q,columns)
        x,p=np.broadcast_arrays(x,p);x=x.ravel();p=p.ravel()
        Y=self.base(x,p,q);_,Z=design(x,p,self.cfg)
        Y+=Z@q[4:].reshape(self.n,3)
        if not columns:return Y
        J=np.zeros((*Y.shape,len(q)))
        for j in range(4):
            m=q[:4].astype(complex);m[j]+=1e-24j
            J[:,:,:,j]=self.base(x,p,m).imag/1e-24
        for j in range(3):J[:,:,j,4+j::3]=Z
        return Y,J


def hard(R,q):
    a,b=R.a,R.b
    angle=float(q[0]);h=float(q[3]);off=np.linalg.norm(q[1:3])
    if not 0<angle<np.pi/2:raise ValueError('hard-pair observer requires the prescribed acute inclination')
    # The opposite vectors in each material disk eliminate every translation, including the disk-centre displacement.
    proper=2*a*b*np.sin(angle)/np.sqrt(a*a+b*b+2*a*b*np.cos(angle))
    zb=meridian(np.array([1.]),b,R.cfg['side_arclength'],R.cfg['side_ramp'])[1][0]
    # At pi the average of the two inner centre positions is on the vertical axis, even for a translated disk.
    improper=min(b,h-zb)
    inner=a+R.gap*R.cfg['open_fraction'];outer=b-R.gap*R.cfg['open_fraction']
    sep=min(np.hypot(max(0.,outer-off),max(0.,h))-inner,h-inner-zb-max(m[3] for m in R.cfg['marks']))
    return dict(proper_lower=float(proper),improper_lower=float(improper),
                hard_registered_absolute_lower=float(min(proper,improper)),
                cross_hard_absolute_clearance_lower=float(sep),cap_offset=float(off),cap_height=h)
