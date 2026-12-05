"""Additional full-field roundoff for the paired complex FFT in the original
strong kernel. This ledger uses the original per-slab nonnegative bounds.
It does not need to regenerate or identify a second floating trajectory.
"""
import math
import numpy as np

def augment(row,radial,Fjet,FE,M,N,p=8):
    row=np.array(row,dtype=np.longdouble,copy=True)
    f=.65;fm=f-FE[0];D=4*M+7
    R=row[8:14].reshape(2,3).copy();H=row[14:22].reshape(2,4).copy()
    rr=np.asarray(radial[7:]).reshape(4,-1,2)
    midpoint=(rr[...,0]+rr[...,1])/2
    sr=np.sum(abs(midpoint),axis=1)*(1+1e-12)
    a0,ak0,b0,bk0=abs(midpoint[:,0])*(1-1e-12)
    fjet=np.array(Fjet); kk=fjet+FE
    E=np.finfo(np.longdouble).eps
    eta=81*E*(1+np.log2(N))**2
    up=lambda x:np.abs(x)*(1+4e-12)+1e-280
    # G0,G1 enclose sup_theta sum_j |Y_j(theta)| and its raw
    # angular derivative counterpart, after a two-component leakage charge.
    G=np.array([H[:,0],f*H[:,1]]).T
    fac=1/(1-(np.pi*M/N)**2/2)
    leak=up(2*fac*eta*math.sqrt((p+1)*(2*M+1))*np.sum(G,axis=0))
    G=up(G+leak)
    dg0,dg1=leak
    h_extra=up([dg0,dg1/f,dg1*kk[1]/f**3,dg1*(3*kk[1]**2/f**5+kk[2]/f**4)])
    H=up(H+h_extra)
    # For the higher raw jets use the original compensated Wiener sums,
    # which are already nonnegative summands of H2 and H3.
    W0=[];W1=[]
    cuts=np.unique(np.clip(np.rint(np.geomspace(1,M,65)).astype(int),1,M))
    for i in range(2):
        w2=up(f*f*H[i,2]);w3=up(f**3*H[i,3]);x,y=G[i]
        r0=x+np.pi/math.sqrt(12)*math.sqrt(p+1)*y
        r0=min(r0,np.min(np.sqrt((2*cuts+1)*(p+1))*x+w2/(2*(cuts+1))**2))
        r1=np.min(np.sqrt(2*cuts*(p+1))*y+np.minimum(w2/(2*(cuts+1)),w3/(2*(cuts+1))**2))
        W0.append(up(r0));W1.append(up(r1))
    def physical(value):
        # A missed sample error in the numerator is a finite polynomial
        # in raw angle. Charge its first two Bernstein derivatives before
        # division by F_M, then differentiate in the true clock.
        v=up(value/(1-(np.pi*D/N)**2/2))*np.array([1,2*D,(2*D)**2])
        a=v[0]/fm;b=v[1]/fm+v[0]*kk[1]/fm**2
        c=v[2]/fm+2*v[1]*kk[1]/fm**2+v[0]*(kk[2]/fm**2+2*kk[1]**2/fm**3)
        return up([a,b/f,c/f**2+b*kk[1]/f**3])
    if int(row[0])==0:
        # Direct constant-waist formula in compose uses only the corrected H.
        row[14:22]=H.ravel()
        return row
    if min(a0,ak0,b0,bk0)<=0:raise ArithmeticError('positive-time Taylor leading coefficient vanishes')
    k1=sr[1]/a0;k2=sr[3]/b0
    k1inv=sr[0]/ak0;k2inv=sr[2]/bk0
    ku=up(max(1,(1+k1)/5,(3+2*k2)/5))
    kv=up(max(1,2*k1inv/5,(3+2*k2inv)/5))
    v0,v1=W0[1],W1[1];u0=W0[0];t0=sum(W0);t1=sum(W1);fj=fjet[0]
    missing=physical(2*eta*(sr[0]*v0*v1+fj*sr[2]*u0*v0**2))
    quadratic=physical(100*eta**2*((2*sr[0]+sr[1])*t0*t1+fj*(sr[2]+sr[3])*(t0+t0**3)))
    newu=up(R[0]+ku*R[1]+quadratic)
    newv=up(R[1]+R[0]+np.minimum(missing,up(kv-1)*R[0])+quadratic)
    row[8:14]=np.r_[newu,newv];row[14:22]=H.ravel()
    return row
