"""A bounded hard-rim B-spline corrected on angular collars that close at the two radial ends."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from scipy.interpolate import BSpline
import r938_lift_the_admissible_two_mirror_radius_in_a_positive_longitude_chart_and_restore_all_three_rim_traces as graph

old=graph.old


def split_spline(L,h):
    # The first and second genuine interior knot distances are h and 2h.
    L=Q.from_float(float(L));h=Q.from_float(float(h))
    cuts=[h,2*h,L*Q(35,100),L/2,L*Q(65,100),L-2*h,L-h]
    k=[Q(0)]*6+cuts+[L]*6
    if any(b<a for a,b in zip(k[:-1],k[1:],strict=True)):raise ValueError('Radial control knots overlap')
    G=[sum(k[i+1:i+6],Q())/5 for i in range(len(k)-6)]
    basis=[[Q(int(i==j)) for j in range(6)] for i in range(6)]
    add=lambda v,w,a:[y+a*z for y,z in zip(v,w,strict=True)]
    front=[basis[0],add(basis[0],basis[1],h/5),add(add(basis[0],basis[1],3*h/5),basis[2],h*h/10)]
    end=[basis[3],add(basis[3],basis[4],-h/5),add(add(basis[3],basis[4],-3*h/5),basis[5],h*h/10)]
    rows=front.copy()
    for x in G[3:-3]:
        a=(x-G[2])/(G[-3]-G[2]);rows.append([u*(1-a)+v*a for u,v in zip(front[-1],end[-1],strict=True)])
    rows.extend(end[::-1])
    return k,rows


def control_enclosure(coeff,rows,N=128):
    from flint import acb,arb,ctx
    ctx.prec=112
    def ar(q):return arb(q.numerator)/q.denominator
    def norm_upper(vector):
        return sum(abs(x).upper()**2 for x in vector).sqrt().upper()
    def millionths(x):
        if not x.is_finite():raise ArithmeticError('Nonfinite norm in explicit finite Fourier sum')
        out=int(float(x.upper())*10**6)+2
        if not x<arb(out)/10**6:raise ArithmeticError('Failed upward rounding of physical radius')
        return out
    if type(N)!=int or N<4:raise ValueError('At least four circle nodes required')
    J=[[[acb(float(z.real),float(z.imag)) for z in p[:,d]] for d in range(3)] for p in coeff]
    # Work entirely on the unit circle. Each (j,k) uses its original node
    # modulo N. No interval rectangle is iterated through a complex polynomial.
    circle=[acb(0,2*arb.pi()*i/N).exp() for i in range(N)]
    step=2*arb.pi()/N
    bounds=[]
    for a in rows[:3]+rows[-3:]:
        cols=[[sum((ar(q)*J[i][d][k] for i,q in enumerate(a) if q),acb(0))
               for k in range(len(J[0][d]))] for d in range(3)]
        sec=norm_upper([sum(k*k*abs(z).upper() for k,z in enumerate(c)) for c in cols])
        scores=[]
        for j in range(N):
            xyz=[]
            for c in cols:
                # Exact real part of the product, including both signs of the Fourier data.
                xyz.append(sum((z.real*circle[(k*j)%N].real-z.imag*circle[(k*j)%N].imag
                                for k,z in enumerate(c)),arb(0)))
            scores.append(millionths(norm_upper(xyz)+sec*step**2/8))
        bounds.append(max(scores))
    # Every rational interior row is a convex combination of the two inner
    # endpoint controls. Cover also its binary64 representation, used by BSpline.
    sup=[norm_upper([sum(abs(z).upper() for z in c) for c in trace]) for trace in J]
    roundoff=max(sum(ar(abs(Q.from_float(float(w))-w))*v for w,v in zip(row,sup,strict=True)).upper()
                 for row in rows)
    work=millionths(arb(max(bounds))/10**6+roundoff)
    return bounds,work,str(roundoff)


def cutoff(t):
    # Constant through order three at zero, vanishes through order two at the unit edge.
    t=np.asarray(t);v=np.clip(t,-1.,1.);k=1-v**4
    return np.stack((k**3,-12*v**3*k**2,-36*v**2*k**2+96*v**6*k))


class Primary:
    def __init__(self,Z,left,right,op,precertified=None):
        self.axis=Z;self.L=L=Z.L;self.cut=op['corner_radius'];self.width=op['angular_width']
        self.modes=Z.modes;self.fft_errors=Z.fft_errors
        if not 0<self.width<np.pi/4 or 2*self.cut>=L:raise ValueError('Collar widths must leave an open middle and disjoint mirrors')
        C=np.concatenate((old.unique_rims(left,Z.labels,False),old.unique_rims(right,Z.labels,False)))
        self.C=C;self.region={}
        if precertified is None:
            for h in op['edge_knot_lengths']:
                k,weights=split_spline(L,h)
                bounds,work,roundoff=control_enclosure(C,weights,op['control_circle_nodes'])
                self.region[str(h)]=dict(canonical_control_bounds=bounds,
                                         working_weight_radius_millionths=work,working_weight_error=roundoff)
                if Q(work,10**6)<Q(op['D_upper'])/2:break
            else:raise ArithmeticError('None of the hard-rim bases fits the required origin-radius ball')
            self.base_radius=work/10**6
            self.k=np.array(list(map(float,k)))
            self.W=BSpline(self.k,np.array(weights,dtype=float),5,extrapolate=False)
            self.chart_certificate=dict(canonical_radius_upper_millionths=max(bounds),
                working_primary_upper_millionths=work,working_weight_error=roundoff,radial_support=float(h),
                tested_hard_control_bounds=self.region,positive_ball_radius_rational=op['D_upper']+' / 2')
        else:
            if (Z is not precertified.axis or not np.array_equal(C,precertified.C) or
                precertified.chart_certificate['positive_ball_radius_rational']!=op['D_upper']+' / 2'):
                raise ValueError('A different hard-rim primary cannot share this bound')
            self.base_radius=precertified.base_radius;self.W=precertified.W
            self.k=precertified.k;self.chart_certificate=precertified.chart_certificate
        self.knots=np.unique(np.r_[self.k,Z.knots,0.,self.cut,L-self.cut,L])
        self.rimdiff=[]
        for end in (0.,L):
            self.rimdiff.append([self.axis_delta(np.array([end]),i)[:, :,0,:] for i in range(4)])

    def base(self,s,u):
        phase=np.exp(1j*np.outer(u,self.modes));C=self.C
        fm=[np.einsum('um,jmc->juc',phase*(1j*self.modes)**b,C,optimize=True).real for b in range(3)]
        return np.stack([[np.einsum('sj,juc->suc',self.W(s,nu=a),fm[b],optimize=True)
                          for b in range(3)] for a in range(3)])

    def axis_delta(self,s,idx):
        i=idx%2;sign=1 if idx<2 else -1;d=1-i;Z=self.axis;c=idx*np.pi/2
        # Use the integrals at the stored knots and their one radial quintic extension.
        # Axis data and the entire base share the same arclength coordinate.
        T=np.zeros((3,3,len(s),3))
        for a in range(3):
            T[a,0,:,i]=sign*Z.M[i][0](s,nu=a);T[a,0,:,2]=Z.M[i][1](s,nu=a)
            T[a,1,:,d]=sign*(1 if i==0 else -1)*Z.p(s,nu=a)
            T[a,2,:,i]=sign*Z.Auu[i][0](s,nu=a);T[a,2,:,2]=Z.Auu[i][1](s,nu=a)
        return T-self.base(s,np.array([c]))[:,:,:,0,:]

    def correction(self,s,idx):
        E=self.axis_delta(s,idx)
        # Remove only the incompatible corner jets, through radial order 2-b for
        # angular order b. Higher radial jets of angular curvature never seed a radial collar.
        for side,sign in ((0,1),(1,-1)):
            d=s if not side else self.L-s;m=d<self.cut
            if not np.any(m):continue
            w=cutoff(d[m]/self.cut)
            for b in range(3):
                C=self.rimdiff[side][idx][:,b]
                for a in range(3):
                    for j in range(3-b):
                        for e in range(min(a,j)+1):
                            from math import comb
                            factor=(comb(a,e)*w[a-e]/self.cut**(a-e)*sign**(a-e)*
                                    (sign*d[m])**(j-e)/factorial(j-e))
                            E[a,b,m]-=factor[:,None]*C[j]
        return E

    def jets(self,s,u):
        s=np.atleast_1d(s);u=np.atleast_1d(u);N=len(s);L=self.L
        full=self.base(s,u);ab=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        Y=np.stack([full[a,b] for a,b in ab]);X=Y.copy()
        w=4*self.width*(s/L)*(1-s/L);wp=4*self.width/L*(1-2*s/L);wpp=-8*self.width/L**2
        peak=np.zeros(6)
        for i in range(4):
            h=(u-i*np.pi/2+np.pi)%(2*np.pi)-np.pi
            I,J=np.nonzero((w[:,None]>0)&(np.abs(h)[None,:]<w[:,None]))
            if not len(I):continue
            E=self.correction(s,i);v=h[J]/w[I]
            g,g1,g2=cutoff(v);t_s=-v*wp[I]/w[I];t_u=1/w[I]
            t_ss=v*(2*(wp[I]/w[I])**2-wpp/w[I]);t_su=-wp[I]/w[I]**2
            cut=[g,g1*t_s,g1*t_u,g2*t_s*t_s+g1*t_ss,g2*t_s*t_u+g1*t_su,g2*t_u*t_u]
            A=np.zeros((6,len(I),3))
            for k in range(3):
                for j,(a,b) in enumerate(ab):
                    if b<=k:A[j]+=h[J,None]**(k-b)/factorial(k-b)*E[a,k,I]
            P=[cut[0][:,None]*A[j] for j in range(6)]
            for j in (1,2,3,4,5):P[j]+=cut[j][:,None]*A[0]
            P[3]+=2*cut[1][:,None]*A[1]
            P[4]+=cut[1][:,None]*A[2]+cut[2][:,None]*A[1]
            P[5]+=2*cut[2][:,None]*A[2]
            for j in range(6):
                Y[j,I,J]+=P[j];peak[j]=max(peak[j],np.max(np.linalg.norm(P[j],axis=-1)))
        if N>1:
            self.readout=dict(maximum_mirror_correction_six=peak.tolist(),corner_primary_discrepancies=
                [[np.max(np.abs(a),axis=-1).tolist() for a in side] for side in self.rimdiff],
                bounded_primary=self.chart_certificate)
            self.last_base=X
        return Y
