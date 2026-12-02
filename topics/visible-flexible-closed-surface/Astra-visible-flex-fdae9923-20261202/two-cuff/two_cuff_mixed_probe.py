"""Probe the full off-diagonal rotational metric for a genuinely two-polarization shell."""
import sys
import numpy as np
from two_cuff_open_field import OpenField,OpenKernel,open_angular
from two_cuff_moments import quadrature

def audit(path):
    data=np.load(path);keys=data['keys'];x=data['coeff'];j,m=keys[:,:2].max(0);j+=1
    L,w,b=[float(data[k]) for k in ('length','width','b')]
    u,weights=quadrature(32)
    W,W1,_=open_angular(m,L,w,b,tuple(u))
    h=np.einsum('u,uci,ucj->ij',weights,W,W1,optimize=True)
    y=np.linspace(0,1,401)
    model=OpenField(j,m,y,np.array([0]),L,w,b)
    a=[]
    for rs,base in zip(model.rs,model.base):
        z=base.copy();z[:,:model.nc]+=rs@x.reshape(j,model.nc);a.append(z)
    F=np.einsum('yi,ij,yj->y',a[1],h,a[0],optimize=True)
    Fp=np.einsum('yi,ij,yj->y',a[2],h,a[0],optimize=True)+np.einsum('yi,ij,yj->y',a[1],h,a[1],optimize=True)
    kernel=OpenKernel((j,m),L,w,b,32)
    E,G,Ep,Gp,Gpp=[q[:,0] for q in kernel.radial(y,x)[0]]
    eff=E-F*F/G;effp=Ep-2*F*Fp/G+F*F*Gp/G**2
    K=lambda e,ep:-Gpp/(2*e*G)+Gp**2/(4*e*G**2)+ep*Gp/(4*e**2*G)
    print('max |F|/sqrt(EG)',np.max(abs(F)/np.sqrt(E*G)),'max |Kfull-Kdiag|',max(abs(K(eff,effp)-K(E,Ep))),
          'total upper angular shear',np.trapezoid(F/G,y),'angular skew error',np.max(abs(h+h.T)),flush=True)
if __name__=='__main__':audit(sys.argv[1])
