"""A fourth-degree extension of the reduced physical fifth work, tested only at the compatible square root."""
from fractions import Fraction as Q
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import (
    add,mul,dot,cross,traced,dfield,shrink)


def reduced_work(plan,V,W,U,i,P):
    # Auxiliary map LX+L^-T Z carries circular position X+PZ. Recover the rotation before multiplication by L/det L.
    j=i+1;r=plan.rs[j];out=plan.rs[j+1]
    R,Ri,Rp,T,L=plan.G(j);K=plan.Ki(j);one=r.g.scalar(1)
    er=(r.term(-1,1,0,one),r.term(-1,1,1,one),r.zero())
    ep=(-er[1],er[0],r.zero());ez=(r.zero(),r.zero(),r.radial(1))
    def sf(v,n):return tuple(x.radial_power(n) for x in v)
    normal=add(sf(er,1),mul(ez,-T))
    ell=[mul(add(mul(sf(er,1),T),sf(ez,2)),K),mul(sf(ep,-1),Ri)]
    t=[dfield(x,r) for x in (V,W,U)]
    def rotation(v):
        y=add(cross(ell[0],v[0]),cross(ell[1],v[1]))
        return add(y,mul(normal,-dot(normal,y)*K*Q(1,2)))
    Y=[rotation(t[0])]
    pT=[[traced(v,P) for v in T] for T in t[:2]]
    for k in (1,2):
        v=[add(mul(t[k][l],k+1),*[mul(cross(Y[m],pT[k-m-1][l]),-1) for m in range(k)]) for l in (0,1)]
        Y.append(rotation(v))
    def metric(a,b):
        return [[dot(traced(t[a][l],P),t[b][k]) for k in (0,1)] for l in (0,1)]
    v,w=metric(0,1),metric(1,0);vw=[[a+b for a,b in zip(u,v)] for u,v in zip(v,w)]
    def cols(v):return add(mul(ell[0],v[0]),mul(ell[1],v[1]))
    def stress(k,M):
        C=[[cols(row) for row in M]]
        for power in range(1,k+1):
            arr=[]
            for a in (0,1):
                row=[-sum(dot(C[m][a],pT[power-m-1][b]) for m in range(power)) for b in (0,1)]
                arr.append(cols(row))
            C.append(arr)
        integrals=[]
        for m in range(k+1):
            c0,c1=C[k-m]
            curl=tuple(x.dz(out)-y.dp().shrink(out) for x,y in zip(c1,c0))
            integrals.append(dot(shrink(Y[m],out),curl).angle_mean())
        lo,hi=sum(integrals).absmean()
        # Full z integral is twice absmean and the k=3 angular cosine column is twice its circular mean.
        return -Q(9,4)*hi,-Q(9,4)*lo
    a=stress(1,metric(1,1));b=stress(2,vw)
    return a[0]+b[0],a[1]+b[1]


def compute(plan,sig,q,A):
    V,start=A
    P=(sig+q,sig-q,Q(1))
    W,j=plan.responses([V],start,P,2)
    U,j=plan.responses([V,W],j,P,3)
    return reduced_work(plan,V,W,U,j,P)
