"""Gauss--Newton tangent at a stress-free reference. Exact Hessian there.

Assemble the Koiter material stiffness in small radial batches. Away from a
stress-free reference the release_driver still uses an independent centered
difference of the analytic energy gradient for its final stability test.
"""
import numpy as np
from q151_ritz import NU,ORD,forms,dot


def reference_tangent(s,x,ind):
    ph,amp,angle=s.phase_fields(x[0])
    y=s.g.y0+ph+x[1]*amp+s.basis.apply(x[2:])
    a,b,n,jac=forms(y)
    ia=(a[2]/jac**2,-a[1]/jac**2,a[0]/jac**2)
    gp=ia[0][...,None]*y[1]+ia[1][...,None]*y[2]
    gu=ia[1][...,None]*y[1]+ia[2][...,None]*y[2]
    # Co- and contravariant tangent vectors define the Christoffel symbols.
    gamma=[(dot(gp,v),dot(gu,v)) for v in y[3:]]
    extra=[(1+x[1])*angle,amp]+s.basis.extra
    ids=[0,1]+list(range(2+s.basis.size,s.size))
    basis=s.basis
    H=np.zeros((len(ind),len(ind)))
    tcomp=lambda v:v.reshape(-1,3)
    vcomp=lambda v:v.reshape(-1)
    count=2 # peak storage proportional to two meridian rings per matrix
    for first in range(0,len(s.g.q),count):
        sl=slice(first,first+count)
        nr=len(s.g.q[sl]);nt=s.g.nt
        deriv=[]
        for i,j in ORD[1:]:
            f=np.einsum('rmk,um->rumk',basis.B[i][sl],basis.H[j])
            deriv.append(f.reshape(nr*nt,-1))
        p,q,nn=tcomp(y[1,sl]),tcomp(y[2,sl]),tcomp(n[sl])
        ww=(2*s.weights[sl]).ravel()
        ai=[vcomp(v[sl]) for v in s.ai]
        deti=vcomp(s.detai[sl])
        def pack(scalar,vec):
            return (scalar[:,:,None]*vec[:,None,:]).reshape(nr*nt,-1)
        def component(template):
            out=np.zeros((nr*nt,s.size))
            out[:,2:2+basis.size]=template
            return out
        dp,du,drr,dru,duu=deriv
        mem=[component(pack(dp,p)),component((pack(du,p)+pack(dp,q))/2),component(pack(du,q))]
        bend=[]
        for h,(cq,cu) in zip(deriv[2:],gamma):
            lap=h-vcomp(cq[sl])[:,None]*dp-vcomp(cu[sl])[:,None]*du
            bend.append(component(pack(lap,nn)))
        for j,field in zip(ids,extra):
            fp,fu,frr,fru,fuu=[tcomp(v[sl]) for v in field[1:]]
            for arr,v in zip(mem,(dot(p,fp),.5*(dot(p,fu)+dot(q,fp)),dot(q,fu))):arr[:,j]=v
            for arr,h,(cq,cu) in zip(bend,(frr,fru,fuu),gamma):
                arr[:,j]=dot(nn,h-vcomp(cq[sl])[:,None]*fp-vcomp(cu[sl])[:,None]*fu)
        # Factor the isotropic quadratic form in a reference orthonormal
        # frame to accumulate one symmetric BLAS product per component batch.
        # a^{-1}=L L^T, transformed strain is L^T eps L.
        l11=np.sqrt(ai[0]);l21=ai[1]/l11;l22=np.sqrt(deti)/l11
        for fields,C in [(mem,s.Cm),(bend,s.Cb)]:
            d,e,f=[m[:,ind] for m in fields]
            h11=l11[:,None]**2*d+2*(l11*l21)[:,None]*e+l21[:,None]**2*f
            h22=l22[:,None]**2*f
            h12=(l11*l22)[:,None]*e+(l21*l22)[:,None]*f
            isot=np.sqrt(.5*(1+NU)*ww*C)[:,None]*(h11+h22)
            dev=np.sqrt(.5*(1-NU)*ww*C)[:,None]*(h11-h22)
            shear=np.sqrt(2*(1-NU)*ww*C)[:,None]*h12
            A=np.vstack((isot,dev,shear))
            H+=A.T@A
    return (H+H.T)/2
