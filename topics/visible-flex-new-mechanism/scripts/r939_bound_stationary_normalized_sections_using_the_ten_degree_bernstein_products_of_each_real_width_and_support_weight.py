"""A fixed-angle radial polynomial for both Cartesian components of the center."""
from fractions import Fraction as Q
from math import comb
import numpy as np
import r939_enclose_the_complete_signed_center_curvature_of_the_initial_wide_bridge_in_a_normalized_planar_section_frame as f
I=f.I

def product(A,B):
    m=len(A.l)-1;n=len(B.l)-1;rows=[]
    for k in range(m+n+1):
        q=I(0.)
        for j in range(max(0,k-n),min(k,m)+1):
            q+=A[j]*B[k-j]*(comb(m,j)*comb(n,k-j))/comb(m+n,k)
        rows.append(q)
    return f.bits(rows,axis=0)

class Products:
    def __init__(self,rad,cell,weights,knots,L):
        self.rad=rad;self.cell=cell;self.poly=[]
        self.mass=[];t=[f.q(x) for x in knots]
        c=[sum(f.q(v) for v in row) for row in weights];length=f.q(L[1])-f.q(L[0])
        for j in range(3):
            self.mass.append(I(f.wrap(min(c)).l,f.wrap(max(c)).h))
            n=5-j
            c=[n*(y-x)/((t[i+n+1]-t[i+1])*length) for i,(x,y) in enumerate(zip(c,c[1:]))]
            t=t[1:-1]
        raw=rad.polys[cell]
        for axis in range(2):
            pm=[]
            for j in range(5):
                ds=[]
                for d in range(4):
                    ds.append(sum((comb(d,q)*product(raw[axis][q],raw[2+j][d-q]) for q in range(d+1)),I(0)))
                pm.append(ds)
            self.poly.append(pm)

    def table(self,n):
        rad=self.rad;cell=self.cell;j=np.arange(n);mid=(I(j)+.5)/n
        width=f.wrap(rad.bounds[cell+1]-rad.bounds[cell]);spread=width/(2*n)
        _,M,_=rad.box(cell,j,n)
        coeff=[]
        for ax in self.poly:
            du=[]
            for donor in ax:
                derivatives=[]
                for k in (1,2):
                    c=donor[k];q=f.casteljau([c[g] for g in range(len(c.l))],mid)
                    box=f.ar.inflate(q,I(donor[k+1].absup().max())*spread)
                    derivatives.append(I(np.maximum(c.l.min(),box.l),np.minimum(c.h.max(),box.h)))
                du.append(derivatives)
            coeff.append(du)
        sums=[]
        for m in M:
            v,p,k=m;w,d,dd=self.mass
            sums.append([p*w+v*d,k*w+2*p*d+v*dd])
        return M,coeff,sums

def projected(coeff,sums,j,angle,arc,n):
    # Only the z derivatives enter the second form. A fixed reference section
    # per angular box may therefore be subtracted with no phi differentiation.
    cp,sp,hs,ts,rho=arc
    cp=cp[angle];sp=sp[angle]
    ch=I(np.mean([q.mid()[angle] for q in hs],axis=0));ct=I(np.mean([q.mid()[angle] for q in ts],axis=0))
    h=[q[angle]-ch for q in hs];t=[q[angle]-ct for q in ts]
    y=[(cp*v-sp*w,sp*v+cp*w) for v,w in zip(h,t)]
    ref=[cp*ch-sp*ct,sp*ch+cp*ct]
    out=[]
    for k in (0,1):
        XY=[]
        for a in range(2):
            val=sums[a][k][j]*ref[a]
            for i in range(5):val+=coeff[a][i][k][j]*y[i][a]
            XY.append(val)
        out.append(f.dot(n,XY))
    return out

def margin(rad,cell,table,arc,j,index,nz):
    cp,sp,hs,ts,rho=arc;co,si=cp[index],sp[index]
    M,C,W=table
    mx,my=M[0][0][j],M[1][0][j]
    nx,ny=co/mx,si/my;nn=f.length([nx,ny]);n=[nx/nn,ny/nn]
    tx,ty=-mx*si,my*co;kt=f.length([tx,ty]);t=[tx/kt,ty/kt]
    p,k=projected(C,W,j,index,arc,n);v=projected(C,W,j,index,arc,t)[0]
    # The five positive curvature radii need only the original scalar weights.
    # Their closeness to a reference radius is retained when the weights vary.
    _,_,weights=rad.box(cell,np.arange(nz),nz)
    rr=I(0.)
    for i in range(5):
        wi=weights[i][0][j]
        rr+=I(np.maximum(wi.l,0.),wi.h)*rho[i][index]
    c=I(1)/(nn*rr*kt.sq())
    m=-co*si*(M[1][1][j]/my-M[0][1][j]/mx)/(nn*kt)
    a=(I(1)+p.sq()).sqrt();B=I(500)/299;A=a*B
    first=-k+A*(a.sq()+v.sq())-(m+A*v).sq()/(c+A)
    second=-k+A*a.sq()+(A*c*v.sq()-2*m*A*v-m.sq())/(c+A)
    lower=np.maximum(first.l,second.l);upper=np.minimum(first.h,second.h)
    return lower,upper
