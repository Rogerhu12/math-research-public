"""Choose a common arclength from the actual two ends, then fix one complete rotational reference."""
from fractions import Fraction as Q
from itertools import product
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq, linprog
from scipy.special import comb as binomial
import r938_make_one_position_and_one_fixed_rotational_metric_for_two_moving_material_coordinates as donor


def bern(x,n):
    x=np.asarray(x)[...,None];j=np.arange(n+1)
    return binomial(n,j)*x**j*(1-x)**(n-j)


def unit(a):
    norm=np.linalg.norm(a,axis=-1)
    if np.any(norm<=1.e-13):raise ValueError('A required terminal tangent or displacement vanished')
    return a/norm[...,None]


def mirrors(rim,left,right,b):
    result=[]
    for u0,axis in ((0.,0),(np.pi/2,1)):
        j=int(np.argmin(abs(rim-u0)))
        if abs(rim[j]-u0)>1.e-10:raise ValueError('The actual mirror is missing')
        dr=right[0,j]-left[0,j];q=dr[[axis,2]]
        T=unit(np.stack((left[1,j],right[1,j])));tt=np.arctan2(T[:,axis],T[:,2])
        tt[1]=tt[0]+np.angle(np.exp(1j*(tt[1]-tt[0])))
        mn,mx=min(tt),max(tt);lows=mn-np.linspace(0,2.5,81);highs=mx+np.linspace(0,2.5,81)
        low,high=np.meshgrid(lows,highs,indexing='ij');good=(high-low<2*np.pi-.02)
        rows=[]
        for first,last in ((low,high),(high,low)):
            a=(tt[0],first,last);z=(first,last,tt[1])
            span=np.broadcast_to(sum(abs(y-x) for x,y in zip(a,z,strict=True))/b,low.shape)
            primitive=lambda u:np.stack((-np.cos(u),np.sin(u)),axis=-1)
            path=sum(primitive(np.maximum(x,y))-primitive(np.minimum(x,y)) for x,y in zip(a,z,strict=True))/b
            rem=q-path;theta=(low+high)/2;e=np.stack((np.sin(theta),np.cos(theta)),axis=-1)
            lb=span+np.linalg.norm(rem,axis=-1);cos=np.cos((high-low)/2)
            proj=np.sum(rem*e,axis=-1);lower=lb.copy();upper=np.full(low.shape,np.inf)
            positive=cos>1.e-8;negative=cos< -1.e-8
            upper[positive]=span[positive]+proj[positive]/cos[positive]
            lower[negative]=np.maximum(lower[negative],span[negative]+proj[negative]/cos[negative])
            for i,k in zip(*np.where(good&(upper>lower+2.e-5)&(positive|negative)),strict=True):
                rows.append((float(lower[i,k]),float(min(20.,upper[i,k])),float(low[i,k]),float(high[i,k]),
                             'minimum first' if first is low else 'maximum first'))
        result.append(dict(axis=axis,angle0=float(tt[0]),angle1=float(tt[1]),displacement=q.tolist(),windows=rows))
    return result


def all_labels(left,right,curvature):
    D=right[0]-left[0];dist=np.linalg.norm(D,axis=-1);n=unit(D)
    tang=[]
    for J in (left,right):
        e=unit(J[2]);t=J[1]-e*np.sum(e*J[1],axis=-1)[:,None];tang.append(unit(t))
    a,b=tang;norm=lambda y:np.linalg.norm(y,axis=-1)
    rays=[n,-n,a,-a,b,-b]
    for v in np.vstack((np.eye(3),-np.eye(3))):rays.append(np.broadcast_to(v,n.shape))
    force=[]
    angle=lambda x:np.arccos(np.clip(x,-1,1))
    for v in rays:force.append((angle(np.sum(v*a,axis=-1)),angle(np.sum(v*b,axis=-1)),np.sum(v*D,axis=-1)))
    def envelope(L):
        def integral(ang,s):
            return np.maximum(0.,s-ang/curvature)+(np.sin(ang)-np.sin(np.maximum(0.,ang-curvature*s)))/curvature
        deficit=float(max(dist)-L)
        for h,k,d in force:
            left=np.clip((h-k+curvature*L)/(2*curvature),0,L)
            deficit=max(deficit,float(max(d-integral(h,left)-integral(k,L-left))))
        return max(deficit,float(max(angle(np.sum(a*b,axis=-1)))/curvature-L))
    return dist,envelope


class HardData:
    def __init__(self,field,op):
        self.A,self.B,self.T=op['A'],op['B'],op['T'];self.neg=donor.NegativeRadius(*op['negative_controls'])
        self.w=field['series'].copy();self.dw=np.polynomial.polynomial.polyder(self.w)
        self.c=float(field['c']);self.P=float(field['P']);self.W=float(field['W'])
        if not (.18<self.W<.20 and .57<self.c<.60 and self.P==.37):raise ValueError('Different Smyth shooting data')
        self.k=self.c/self.P;self.z,self.ww=leggauss(48)
        pA=self.neg.at(self.A);x=self.A/self.neg.T;j=min(np.searchsorted(self.neg.edges[1:],x,side='right'),3)
        z=(x-self.neg.edges[j])/self.neg.dx[j];v=self.neg.vel(j,z)
        y=self.neg.peak*(self.neg.sum[j]+self.neg.dx[j]*self.neg.integr[j](z))/self.neg.sum[-1]
        h0=.21*np.cos(y)*self.neg.peak*self.neg.law[j](z)/(self.neg.T*self.neg.sum[-1])
        p,vb,hb=self.disk(self.T-self.B)
        self.ends=np.array((pA,v,h0,p,-vb,hb),float)

    def disk(self,r):
        def w(q):return np.polynomial.polynomial.polyval(q*q/4.5,self.w)
        def arc(q):return q*np.dot(self.ww,np.exp(.5*w(q*(1+self.z)/2)))/(4*self.k)
        q=0. if r==0 else brentq(lambda v:arc(v)-r,0.,1.9,xtol=1.e-14)
        W=w(q);p=q*np.exp(W/2)/(2*self.k)
        v=1+q*q/4.5*np.polynomial.polynomial.polyval(q*q/4.5,self.dw)
        return p,v,-self.k**2*(1-np.exp(-2*W))*p


def elevate(B,n):
    d=len(B)-1;return [sum((Q(comb(d,i)*comb(n-d,j-i),comb(n,j))*B[i]
                               for i in range(max(0,j-n+d),min(d,j)+1)),Q(0)) for j in range(n+1)]


def controls(E,L):
    p,v,h,P,V,H=E
    return [p,p+L*v/5,p+2*L*v/5+L*L*h/20,P-2*L*V/5+L*L*H/20,P-L*V/5,P]


def base_margins(L,n,K):
    intervals=[(1,Q(1063,1000)),(0,Q(205,1000)),(0,Q(76,100)),
               (Q(43,100),Q(1,2)),(-1,Q(-83,100)),(Q(-45,100),0)]
    best=None
    for E in product(*intervals):
        V=controls(list(map(Q,E)),L);B=elevate(V,n)
        D=elevate([20*(V[j+2]-2*V[j+1]+V[j])/L**2 for j in range(4)],n)
        A=np.array([B,[K*b+d for b,d in zip(B,D,strict=True)],[K*b-d for b,d in zip(B,D,strict=True)]],object)
        best=A if best is None else np.minimum(best,A)
    return best


class Reference:
    def __init__(self,hard,L,radial_paces,extra):
        self.h=hard;self.L=L;self.extra=np.asarray(extra)
        self.basic=np.asarray(controls(hard.ends,L))
        # The exact antiderivative coefficients below, together with the actual analytic
        # endpoint jets, define the reference. The arrays only evaluate it in binary64.
        self.pace_exact=tuple(map(Q,radial_paces))
        D=Q.from_float(float(hard.B))-Q.from_float(float(hard.A))
        accum=[Q(0)]
        for c in self.pace_exact:accum.append(accum[-1]+c/len(self.pace_exact))
        if D*accum[-1]!=Q.from_float(float(L)):raise ArithmeticError('Incorrect exact meridian length')
        self.accum_exact=tuple(c/accum[-1] for c in accum)
        self.pace=np.array(self.pace_exact,float);self.accum=np.array(self.accum_exact,float)
        self.length=L
        self.Kcap=8.

    def middle(self,t):
        x=(np.asarray(t)-self.h.A)/(self.h.B-self.h.A)
        lam=bern(x,len(self.pace)-1)@self.pace
        s=bern(x,len(self.accum)-1)@self.accum
        p=bern(s,5)@self.basic+bern(s,len(self.extra)-1)@self.extra
        return lam,p,s

    def at(self,t):
        t=np.asarray(t);v=np.empty((len(t),2));h=self.h
        l=t<=h.A;r=t>=h.B;m=~(l|r)
        v[:,0]=1
        if l.any():v[l,1]=h.neg.at(t[l])
        if r.any():v[r,1]=[h.disk(h.T-s)[0] for s in t[r]]
        if m.any():v[m,0],v[m,1],_=self.middle(t[m])
        return v


def choose(groups,original_labels,left,right,hard,op):
    b=op['endpoint_b'];dist,envelope=all_labels(left,right,1/op['reach'])
    axes=mirrors(original_labels,left,right,b)
    d={}
    for g in groups:
        for i,t in enumerate(g['t']):
            if hard.A<=t<=hard.B:
                a=g['J'][:,i];a0=float(np.sqrt(np.mean(np.sum(a[1]**2,axis=-1))))
                p=float(np.sqrt(np.mean(np.sum(a[2]**2,axis=-1))))
                if t not in d or len(a[0])>d[t][2]:d[t]=a0,p,len(a[0])
    ts=np.array(sorted(d));A=np.array([d[t][0] for t in ts]);P=np.array([d[t][1] for t in ts])
    ideal=float(np.trapezoid(A,ts));D=hard.B-hard.A
    lengths=np.unique(np.r_[D,np.arange(op['L_min'],op['L_max']+.001,op['L_step'])])
    candidates=[];diagnostics=[]
    for L in lengths:
        gap=envelope(L);arms=[]
        for a in axes:
            wins=[z for z in a['windows'] if z[0]+.0001<L<z[1]-.0001]
            if wins:arms.append(max(wins,key=lambda z:min(L-z[0],z[1]-L)))
        diagnostics.append(dict(length=float(L),label_deficit=gap,strict_axes=len(arms)))
        if gap<=1.e-7 and len(arms)==2:
            candidates.append((abs(L-ideal),L,arms))
    report=dict(label_count=len(original_labels),necessary_directional_b=1/op['reach'],constructed_axis_b=b,
                terminal_meridian_speed_ranges=[[float(np.linalg.norm(J[1],axis=-1).min()),float(np.linalg.norm(J[1],axis=-1).max())] for J in (left,right)],
                terminal_mixed_max=[float(np.max(abs(np.sum(J[1]*J[2],axis=-1)))) for J in (left,right)],
                largest_actual_chord=float(max(dist)),
                largest_chord_angle=float(original_labels[int(np.argmax(dist))]),original_span=D,ideal_integrated_rms_speed=ideal,
                spans=diagnostics,actual_two_mirror_poses=[{k:v for k,v in a.items() if k!='windows'} for a in axes])
    if not candidates:return None,report
    # One metric, chosen before any spatial update. A slack test on the rigorous intrinsic
    # row margins can choose another feasible arclength without solving another spatial program.
    n=op['radius_degree'];selected=None
    for _,L,arms in sorted(candidates,key=lambda q:q[0]):
        margins=base_margins(Q.from_float(float(L)),n,Q(8))
        if min(margins.flat)>0:selected=float(L),arms,margins;break
    if selected is None:return None,report
    L,arms,margins=selected
    # Degree-eight radial pace; the three end coefficients on both sides are 1.
    # All three interior coefficients here share one exact value fixed by the total length.
    Dr=Q.from_float(float(hard.B))-Q.from_float(float(hard.A));Lq=Q.from_float(L)
    mid=(9*Lq/Dr-6)/3
    if mid<=0:raise ValueError('Chosen material pace loses positivity')
    pace=[Q(1)]*3+[mid]*3+[Q(1)]*3
    ref=Reference(hard,L,pace,np.zeros(n+1));_,p,s=ref.middle(ts);B=bern(s,n)[:,3:-3]
    basis=np.eye(n+1)[:,3:-3];v=basis.shape[1]
    E=np.eye(n-1);elev=np.asarray([elevate([Q(int(z)) for z in row],n) for row in E],float).T
    d2=elev@(n*(n-1)*np.diff(basis,2,axis=0)/L**2)
    mats=[basis,8*basis+d2,8*basis-d2]
    Arows=[np.c_[B,-np.ones(len(ts))],np.c_[-B,-np.ones(len(ts))]]
    rhs=[P-p,p-P]
    for j,M in enumerate(mats):
        Arows.append(np.c_[-M,np.zeros(len(M))]);rhs.append(np.asarray(margins[j],float)-.015)
    sol=linprog(np.r_[np.zeros(v),1.],A_ub=np.vstack(Arows),b_ub=np.concatenate(rhs),
            bounds=[(-.3,.3)]*v+[(0,None)],method='highs')
    extra=np.zeros(n+1)
    if sol.success:extra[3:-3]=sol.x[:-1]
    # Convert each accepted floating coefficient into a dyadic and recheck all radius/curvature signs exactly.
    def certify(y):
        c=list(map(lambda x:Q.from_float(float(x)),y));dc=elevate([n*(n-1)*(c[i+2]-2*c[i+1]+c[i])/Lq**2
                                                              for i in range(n-1)],n)
        return [min(margins[0,j]+c[j] for j in range(n+1)),
                min(margins[1,j]+8*c[j]+dc[j] for j in range(n+1)),
                min(margins[2,j]+8*c[j]-dc[j] for j in range(n+1))]
    proof=certify(extra)
    if min(proof)<=0:extra[:]=0;proof=certify(extra)
    ref=Reference(hard,L,pace,extra)
    report.update(selected_length=L,selected_mirror_windows=arms,exact_positive_middle_pace=str(mid),
        exact_K_budget=8,exact_control_margins=list(map(str,proof)),numeric_analytic_terminal_jets=hard.ends.tolist(),
        radius_correction=extra.tolist(),pace_coefficients_float=ref.pace.tolist(),profile_LP_status=int(sol.status),
        exact_pace_coefficients=list(map(str,ref.pace_exact)),exact_normalized_arclength_coefficients=list(map(str,ref.accum_exact)),
        exact_arclength=str(Lq),intrinsic_scope='The continuous metric uses these rational pace coefficients and the true analytic endpoint jets in the six previous certified intervals. Numerical values use archived series, a root and quadrature. The curvature certificate covers the entire endpoint interval box independently of these evaluations.',
        support_hypothesis='Finite registered ends at matching true labels, unit meridian headings and curvature-bounded spherical tangent travel; mirror paths use curvature-bounded planar arcs and positive dwell times. This does not construct the full bridge.')
    return ref,report
