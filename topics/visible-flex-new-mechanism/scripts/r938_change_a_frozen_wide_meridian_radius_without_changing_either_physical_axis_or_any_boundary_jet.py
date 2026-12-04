"""One affine family of exact radius profiles retaining the physical meridian turns and the four hard end data."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.linalg import null_space
import r938_read_the_two_coupled_frames_and_the_registered_spin_from_the_saved_wide_mirror_boxes as spin


def product(a,b):
    d,e=len(a)-1,len(b)-1
    return [sum(Q(comb(d,i)*comb(e,k-i),comb(d+e,k))*a[i]*b[k-i]
                for i in range(max(0,k-e),min(d,k)+1)) for k in range(d+e+1)]


def primitive(a,initial,span):
    row=[initial]
    for v in a:row.append(row[-1]+span*v/len(a))
    return row


def split(co):
    left=[];right=[];row=list(co)
    while row:
        left.append(row[0]);right.append(row[-1])
        row=[(a+b)/2 for a,b in zip(row[:-1],row[1:],strict=True)]
    return left,right[::-1]


def parts(co,depth):
    if depth==0:return [co]
    l,r=split(co);return parts(l,depth-1)+parts(r,depth-1)


def bern_cubic(a,b,k,c):
    q0,q1,q2,q3=[spin.deboor(k,c,a+(b-a)*i/3) for i in range(4)]
    v=27*q1-8*q0-q3;w=27*q2-q0-8*q3
    return [q0,(2*v-w)/18,(2*w-v)/18,q3]


class Radius:
    def __init__(self,data,ngr,check,curve_fields):
        L=Q(data['exact_length']);self.L=L;self.ng=ngr
        knots=list(map(Q,data['original_knots']));zknots=list(map(Q,data['z_knots']))
        fdata=[list(map(Q,f)) for f in data['original_f']]
        old=list(map(Q,data['rational_z']));end=list(map(Q,data['radius_jets']))
        nd=[Q(i,ngr) for i in range(ngr+1)]
        if not set(knots+zknots).issubset(nd):raise ValueError('Every original knot must belong to the new physical partition')
        self.knots=knew=[nd[0]]*3+nd+[nd[-1]]*3
        n=len(knew)-4;one=np.array([Q(1)]+[Q(0)]*(n-2),object)
        unit=np.array([[Q(i==j) for j in range(n-1)] for i in range(n-1)],dtype=object)
        basis=[0*one,*unit[1:],0*one]
        self.stages=[];self.hard=[];self.tags=[]
        def bound(name,co):self.tags.extend([name]*len(co));self.hard.extend(co)
        p=end[0]*one;v=end[1]*one;self.fixed_ends=end
        nphys=len(curve_fields)
        if nphys%ngr:raise ValueError('The saved physical cell grid must refine this partition')
        nper=nphys//ngr
        if 1<<check!=nper:raise ValueError('Check the hard span refinement')
        self.station=[]
        money=Q(data['bound']);orientation=int(data['orientation_product'])
        for j,(a,b) in enumerate(zip(nd[:-1],nd[1:],strict=True)):
            f0,f1=[bern_cubic(a,b,knots,f) for f in fdata]
            fprod=product(f0,f1);zol=bern_cubic(a,b,zknots,old)
            z=[u+t*one for u,t in zip(bern_cubic(a,b,knew,basis),zol,strict=True)]
            A=product(fprod,z);V=primitive(A,v,(b-a)*L);P=primitive(V,p,(b-a)*L)
            if j==0 and (A[0][0]!=end[2] or any(A[0][1:])):raise ArithmeticError('Left hard acceleration changed')
            self.stages.append((P,V,A,z,f0,f1));p=P[-1];v=V[-1]
            pp,vv,aa,zz,ff,wa,wb=[parts(row,check) for row in
                (P,V,A,z,fprod,product(product(f0,z),[Q(1)]*6),product(product(f1,z),[Q(1)]*6))]
            for k in range(nper):
                pc=pp[k];cell=curve_fields[j*nper+k]
                self.station.append([pc[0],vv[k][0],aa[k][0]])
                for tag,rfc in (('transverse_0',wa[k]),('transverse_1',wb[k])):
                    for sig in (-1,1):bound(tag,[money*u+sig*t for u,t in zip(pc,rfc,strict=True)])
                bound('positive_radius',[v-Q(41,100)*one for v in pc])
                if min(orientation*y for y in ff[k])<0:bound('elliptic_turn_sign',[-orientation*y for y in zz[k]])
                # The cell floor for a sufficient quarter-chord check uses
                # an UPPER bound on the distance. The all-p reachability box
                # independently uses its lower bound for a necessary test.
                chord=spin.norm(cell['D'])*2/spin.arb.pi()
                from r938_propagate_the_two_frozen_wide_mirrors_against_every_positive_meridian_radius import upper
                bound('whole_cell_quarter_chord',[v-upper(chord)*one for v in pc])
        self.station.append([p,v,A[-1]])
        if A[-1][0]!=end[5] or any(A[-1][1:]) or p[0]!=end[3] or v[0]!=end[4]:
            raise ArithmeticError('The constant member does not restore the paid end data')
        self.eq=np.array([p[1:],v[1:]],dtype=object)
        eq=np.asarray(self.eq,dtype=float);self.kernel=null_space(eq/np.linalg.norm(eq,axis=1)[:,None])
        if self.kernel.shape[1]!=n-4:raise ArithmeticError('The two exact endpoint moment constraints have lost rank')
        station=np.asarray(self.station,dtype=float)
        self.anchor=station[:,:,0]
        self.D=station[:,:,1:]@self.kernel
        h=np.asarray(self.hard,dtype=float)
        self.hard0=h[:,0];self.hardM=h[:,1:]@self.kernel
        self.total_unknowns=self.D.shape[-1]

    def decode(self,y):
        w=[Q.from_float(float(t)) for t in self.kernel@y]
        e1,e2=self.eq
        v1=sum(a*b for a,b in zip(e1,w,strict=True));v2=sum(a*b for a,b in zip(e2,w,strict=True))
        _,i,j=max((abs(e1[i]*e2[j]-e1[j]*e2[i]),i,j) for i in range(len(w)) for j in range(i))
        det=e1[i]*e2[j]-e1[j]*e2[i]
        w[i]+=(-v1*e2[j]+v2*e1[j])/det;w[j]+=(v1*e2[i]-v2*e1[i])/det
        if any(sum(a*b for a,b in zip(row,w,strict=True)) for row in self.eq):raise ArithmeticError('Two exact corrections failed')
        co=[Q(1),*w]
        dot=lambda row:sum(a*b for a,b in zip(co,row,strict=True))
        groups={}
        for k,row in zip(self.tags,self.hard,strict=True):
            val=dot(row)
            if k not in groups or val<groups[k]:groups[k]=val
        return dict(correction=[str(Q(0)),*map(str,w),str(Q(0))],correction_knots=list(map(str,self.knots)),
            physical_length=str(self.L),exact_p_and_slope_end_moments=True,hard_minimum={k:str(v) for k,v in groups.items()},
            all_hard_nonnegative=all(v>=0 for v in groups.values()),
            degree_eleven_p_controls=[[str(dot(q)) for q in stage[0]] for stage in self.stages],
            directed_station_p_v_a=[[str(dot(q)) for q in st] for st in self.station])
