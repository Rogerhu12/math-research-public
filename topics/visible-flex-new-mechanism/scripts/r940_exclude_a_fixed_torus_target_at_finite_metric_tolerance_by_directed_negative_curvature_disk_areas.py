"""Compare the true area of a certified negatively curved metric disk with
the largest possible area on any embedded surface attaining the initial
diameter tube requirement. All curvature and metric estimates in the final
certificate are directed. The numerical curvature grid only locates the disk.
"""
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
from math import floor,ceil
import numpy as np
from flint import arb,ctx
from complete_registered_tensor import spatial,denmat
from registered_period_return import extraction,patches,spline
from coupled_broad_physical_world_and_density import density_basis
from canonical_joint_normal import report

def a(x):
    f=x if isinstance(x,Q) else Q(float(x))
    return arb(f.numerator)/f.denominator

def hull(v):
    lo=min(x.lower() for x in v);hi=max(x.upper() for x in v)
    return lo+(hi-lo)*(arb(1,1)/2)

def cut(x,t,axis):
    x=np.moveaxis(x,axis,0);left=[];right=[];t=a(t)
    for unused in range(len(x)):
        left.append(x[0]);right.append(x[-1]);x=(1-t)*x[:-1]+t*x[1:]
    return [np.moveaxis(np.stack(v),0,axis) for v in (left,right[::-1])]

def restrict(x,l,r,axis):
    if r<1:x=cut(x,r,axis)[0]
    if l>0:x=cut(x,l/r,axis)[1]
    return x

DER=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
class Bezier:
    def __init__(self,C,degree):
        self.C=C;self.d=degree;self.n,self.m=C.shape[:2]
        self.E=extraction() if degree==5 else np.array([[1,4,1,0],[0,4,2,0],[0,2,4,0],[0,1,4,1]])
        self.offset=2 if degree==5 else 1
        self.den=120 if degree==5 else 6
    @lru_cache(maxsize=600)
    def patch(self,i,j):
        E=self.E;d=self.d
        V=self.C[np.ix_((i-self.offset+np.arange(d+1))%self.n,(j-self.offset+np.arange(d+1))%self.m)]
        net=np.stack([E@np.array([a(x) for x in u.flat],object).reshape(u.shape)@E.T/self.den**2 for u in V.transpose(2,0,1)],axis=2)
        out=[]
        for x,y in DER:
            u=net
            for k in range(x):u=np.diff(u,axis=0)*((d-k)*self.n)
            for k in range(y):u=np.diff(u,axis=1)*((d-k)*self.m)
            out.append(u)
        return out
    def jets(self,x0,x1,y0,y1):
        i=floor((x0+x1)*self.n/2);j=floor((y0+y1)*self.m/2)
        px,rx=x0*self.n-i,x1*self.n-i;py,ry=y0*self.m-j,y1*self.m-j
        if not(0<=px<=rx<=1 and 0<=py<=ry<=1):raise ArithmeticError('unpartitioned spline knot')
        res=[]
        for net in self.patch(i%self.n,j%self.m):
            z=restrict(restrict(net,px,rx,0),py,ry,1)
            res.append([hull(list(e.flat)) for e in z.transpose(2,0,1)])
        return np.array(res,object)

def roots(A):
    det=A[0,0]*A[1,1]-A[0,1]**2;I=np.array([[arb(1),arb(0)],[arb(0),arb(1)]],object)
    return (A+det.sqrt()*I)/(A[0,0]+A[1,1]+2*det.sqrt()).sqrt()

class Metric:
    def __init__(self,p):
        z=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
        f=np.load(p/'complete_three_component_common_field_and_positive_two_coordinate_registration_with_exact_terminal_anchor_elimination.npz')
        sm=np.load(p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz')
        br=np.load(p/'broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz')
        self.C=z['target_log_control'];self.L=Bezier(self.C,5);sh=list(f['target_shape']);ns=int(np.prod(sh))*3
        self.P=f['free_coefficients'][-ns:].reshape(*sh,3);self.M=Bezier(self.P,3)
        self.B=z['base_tensor'];B=np.array([[a(x) for x in q] for q in self.B],object)
        # The source eigensolver reads the lower triangular half.
        B[0,1]=B[1,0];self.S=roots(B)
        lam,V=np.linalg.eigh(self.B);self.R0=(V*np.sqrt(lam))@V.T
        self.S=np.array([[hull([self.S[i,j],a(self.R0[i,j])]) for j in (0,1)] for i in (0,1)],object);self.d=br['density']
        self.freq=[(i,j) for i in range(4) for j in range(-3,4) if 0<i*i+j*j<=10 and (i>0 or j>0)]
        self.alpha=float(sm['common_scale'])
    def rough_centers(self,n=251):
        x=np.indices((n,n)).reshape(2,-1).T/n;chunks=[]
        for u in np.array_split(x,20):
            ell=spline(u,patches(self.C)/14400,False)[:,0]+density_basis(u)@self.d
            B=spatial(u,self.P.shape[:2],False);J=denmat(B,self.P.reshape(-1,3))+np.eye(2)
            chunks.append(self.alpha*np.exp(ell)[:,None,None]*(self.R0@J@self.R0))
        G=np.concatenate(chunks).reshape(n,n,2,2);I=np.linalg.inv(G)
        diff=lambda f,i:n*(np.roll(f,-1,i)-np.roll(f,1,i))/2
        dd=lambda f,i:n*n*(np.roll(f,-1,i)+np.roll(f,1,i)-2*f)
        g=[diff(G,i) for i in (0,1)]
        def ga(i,j):return np.stack([(g[i][:,:,j,k]+g[j][:,:,i,k]-g[k][:,:,i,j])/2 for k in (0,1)],axis=-1)
        pair=lambda u,v:np.einsum('...i,...ij,...j->...',u,I,v)
        K=(diff(diff(G[:,:,0,1],0),1)-(dd(G[:,:,0,0],1)+dd(G[:,:,1,1],0))/2+
           pair(ga(0,1),ga(0,1))-pair(ga(0,0),ga(1,1)))/np.linalg.det(G)
        out=[]
        for ind in np.argsort(K.ravel()):
            i,j=np.unravel_index(ind,(n,n))
            if any(abs(i-a0)+abs(j-b0)<8 for a0,b0 in out):continue
            out.append((int(i),int(j)))
            if len(out)==5:break
        return [(Q(i,n),Q(j,n)) for i,j in out]
    def estimates(self,x0,x1,y0,y1):
        L=self.L.jets(x0,x1,y0,y1)[:,0];M=self.M.jets(x0,x1,y0,y1);X=hull([a(x0),a(x1)]);Y=hull([a(y0),a(y1)])
        L[0]+=a(self.d[0])+a(self.alpha).log();step=2*arb.pi();nf=len(self.freq)
        for k,(i,j) in enumerate(self.freq):
            freq=(step*i,step*j);angle=freq[0]*X+freq[1]*Y
            cc=a(self.d[k+1]);ss=a(self.d[k+1+nf]);co=angle.cos();si=angle.sin()
            val=cc*co+ss*si;first=-cc*si+ss*co
            for b,(v,w) in enumerate(DER):
                degree=v+w;der=(val,first,-val)[degree]
                L[b]+=der*freq[0]**v*freq[1]**w
        M[0,0]+=1;M[0,2]+=1
        arr=[self.S@np.array([[p[0],p[1]],[p[1],p[2]]],object)@self.S for p in M]
        A,Ax,Ay,Axx,Axy,Ayy=arr;det=A[0,0]*A[1,1]-A[0,1]**2
        if not det>0:return None
        iv=np.array([[A[1,1],-A[0,1]],[-A[0,1],A[0,0]]],object)/det
        d=[Ax,Ay]
        gamma=lambda i,j:np.array([(d[i][j,k]+d[j][i,k]-d[k][i,j])/2 for k in (0,1)],object)
        xx,xy,yy=gamma(0,0),gamma(0,1),gamma(1,1)
        K0=(Axy[0,1]-(Axx[1,1]+Ayy[0,0])/2+xy@iv@xy-xx@iv@yy)/det
        gL=iv@L[1:3]
        lap=iv[0,0]*(L[3]-xx@gL)+2*iv[0,1]*(L[4]-xy@gL)+iv[1,1]*(L[5]-yy@gL)
        K=(K0-lap/2)/L[0].exp()
        return det/(A[0,0]+A[1,1])*L[0].exp(),-K
    def patch_bound(self,c,h,sub):
        def coords(v,ns):
            l=v-h;r=v+h;points={l+2*h*i/sub for i in range(sub+1)}
            for n in ns:points|={Q(k,n) for k in range(floor(n*l)+1,ceil(n*r)) if l<Q(k,n)<r}
            return sorted(points)
        xx=coords(c[0],[self.L.n,self.M.n]);yy=coords(c[1],[self.L.m,self.M.m]);lo=[];kk=[]
        for x0,x1 in zip(xx,xx[1:]):
            for y0,y1 in zip(yy,yy[1:]):
                bound=self.estimates(x0,x1,y0,y1)
                if bound is None:return None
                lo.append(bound[0].lower());kk.append(bound[1].lower())
        return min(lo),min(kk),len(lo)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=160;metric=Metric(p)
    physical=(10/(arb(263131654)/10**8))**2
    probes=[];best=None
    for c in metric.rough_centers():
        for h in (Q(1,512),Q(1,256),Q(1,128),Q(1,64)):
            cert=metric.patch_bound(c,h,4)
            if cert is None:continue
            m,k,cells=cert
            if not(m>0 and k>physical):continue
            # All lengths use the same chosen metric. A smooth curve exiting
            # the coordinate square already costs at least sqrt(m)*h.
            s=m.sqrt()*a(h)*arb(999)/1000
            lower=(k.sqrt()*s/2).sinh()**2/k
            def passes(e):
                return (1-e)*lower>((physical*(1+e)).sqrt()*s/2).sinh()**2/physical
            il,iu=0,200000
            while iu-il>1:
                j=(il+iu)//2
                if passes(arb(j)/10**9):il=j
                else:iu=j
            rec=dict(center=list(map(str,c)),half_width=str(h),component_minimum_tentative=str(m),negative_curvature_minimum=str(k),
                     cells=cells,geodesic_radius=str(s.lower()),distortion_lower_ppb=il)
            probes.append(rec)
            if best is None or il>best['distortion_lower_ppb']:best=rec
    out=dict(physical_curvature_upper=str(physical.upper()),interval_patches=len(probes),best=best,
             rules='160-bit directed spline derivative and curvature ranges, exp conformal transform, exact coordinate square, Jacobi area comparison')
    report(o,'directed-negative-curvature-metric-ball-on-the-free-complete-registered-target.json',out)
    print('directed finite-error volume obstruction for the actual comparison torus',out,flush=True)
if __name__=='__main__':main()
