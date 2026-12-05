"""A second directed Schur evaluation at the physical horizontal normal.

The world widths compose with each donor's normalization before any height
differentiation. Fixed-height physical normals depend only on the supplied
normalized section angle and the two complete world widths.
"""
import numpy as np
import r939_enclose_the_complete_signed_center_curvature_of_the_initial_wide_bridge_in_a_normalized_planar_section_frame as f
I=f.I

def ratio(width,axis):
    h,p,k=width;y,v,a=axis
    t=h/y;d=(p-t*v)/y
    return t,d,(k-2*d*v-t*a)/y

def push(raw,frame,scale,ss,d,dd):
    # Homogeneous support of a positive diagonal affine image. The shape
    # (h,h_z,h_zz,h_phi,h_zphi,rho) before the image is evaluated at ss.
    n,t=frame;u,v=ss;tu=[-v,u];sc,sp,sk=zip(*scale)
    def diag(x,y):return [x[j]*y[j] for j in range(2)]
    def dot(a,b):return a[0]*b[0]+a[1]*b[1]
    q=diag(sc,n);ell=f.length(q);qz=diag(sp,n);qzz=diag(sk,n)
    qu=diag(sc,t);qzu=diag(sp,t)
    h,p,k,hw,b,rho=raw
    def val(q):return dot(ss,q)*h+dot(tu,q)*hw
    az=dot(tu,qz)/ell;au=dot(tu,qu)/ell
    return [ell*h,val(qz)+ell*p*d,
            val(qzz)+ell*rho*az.sq()+2*d*(dot(ss,qz)*p+ell*b*az)+ell*(k*d.sq()+p*dd),
            val(qu),val(qzu)+ell*rho*az*au+d*(dot(ss,qu)*p+ell*b*au),
            (sc[0]*sc[1]).sq()*rho/(ell.sq()*ell)]

def physical(width,w,bottom,upper,z,cp,sp,zl,zr,stop,B):
    V=[cp/width[0][0],sp/width[1][0]];mag=f.length(V)
    normal=[q/mag for q in V];frame=(normal,[-normal[1],normal[0]])
    items=[]
    for table,edge,sg in ((bottom,zl,1),(upper,zr,-1)):
        dt,d,dd=f.step((z-edge)*sg,stop);zz=edge+sg*dt;dd=sg*dd
        hv=[];morph=[]
        for i in (0,1):
            ax=table.tight_axis(zz,i);y,p,k=[ax[...,j] for j in (0,1,2)]
            hv.append(y);morph.append(ratio(width[i],[y,p*d,k*d.sq()+p*dd]))
        raw_n=[cp/hv[0],sp/hv[1]];nmag=f.length(raw_n);ss=[q/nmag for q in raw_n]
        raw=table(zz,*ss)
        items.append(push([raw[...,j] for j in range(6)],frame,morph,ss,d,dd))
    for j in range(3):
        items.append(push(f.rounded(cp,sp,j),frame,width,[cp,sp],I(0),I(0)))
    p=k=b=r=f.iv(0)
    for (v,d,dd),(h,hz,hzz,t,m,rho) in zip(w,items):
        p=p+d*h+v*hz;k=k+dd*h+2*d*hz+v*hzz
        b=b+d*t+v*m;r=r+v*rho
    a=(I(1)+p.sq()).sqrt()
    D=B*(a.sq()*a+b.sq()/(I(1)/a+B*r))-k
    return D,r
