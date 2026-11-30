"""Small material rectangles on the fixed six-fifths central metric and their observable vector areas."""
from fractions import Fraction as Q
import numpy as np

from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,CV,V0,WAIST


def dyadic(x):return Q.from_float(float(x))


def clock_s(y):
    a,v,c=map(dyadic,(A,V0,CV));L=Q(6,5);x=dyadic(y)/a;b=L/a-(v+c)/2
    return a*(v*x+(c-v)*x**4*(Q(5,2)-3*x+x*x)+b*x**4*(35+x*(-84+x*(70-20*x))))


def exact_rectangle(F,ys,ps,eta):
    """Rational moments and registered arc lengths for the mathematical descriptor on this rectangle."""
    if not 0<=ys[0]<ys[-1]<=A or np.any(np.diff(ys)<=0) or np.any(np.diff(ps)<=0) or ps[-1]-ps[0]>=2*np.pi:
        raise ValueError('expected a lifted central material rectangle')
    s=[clock_s(y) for y in ys];lo,hi=s[0],s[-1]
    if any(a>=b for a,b in zip(s,s[1:])):raise ValueError('not a positive material clock')
    p=list(map(dyadic,ps));width=p[-1]-p[0];L=Q(6,5);waist=dyadic(WAIST);dr=dyadic(F.r1)-waist
    if dr<=0:raise ValueError('this radius upper bound uses the increasing central branch')
    def coef():
        return ((0,waist),(3,10*dr/L**3),(4,-15*dr/L**4),(5,6*dr/L**5))
    def radius(x):return sum(c*x**k for k,c in coef())
    def moment(j):return sum(c*(hi**(k+j+1)-lo**(k+j+1))/(k+j+1) for k,c in coef())
    mass,first,second=[moment(j) for j in range(3)];left=radius(lo);right=radius(hi)
    var=second/mass-(first/mass)**2+(width*right)**2/12
    ds=[b-a for a,b in zip(s,s[1:])];dp=[b-a for a,b in zip(p,p[1:])]
    edge=[*ds,*[right*v for v in dp],*reversed(ds),*[left*v for v in reversed(dp)]]
    area=mass*width;error=(1+eta)*sum(v*v for v in edge)/4
    if not (area>0 and var>0 and error>0):raise ArithmeticError('invalid exact central area operands')
    return area,var,error,edge


class Cover:
    def __init__(self,F,rects,eta,subdivisions):
        n=int(subdivisions);e=Q(str(eta))
        if n<2 or not 0<=e<1:raise ValueError('invalid polygon test')
        self.records=[];raw=[];edge=[];area=[];var=[];err=[]
        for yl,yh,pl,ph in rects:
            ys=np.linspace(yl,yh,n+1);ps=np.linspace(pl,ph,n+1)
            a,v,b,el=exact_rectangle(F,ys,ps,e)
            y=np.r_[ys[:-1],np.full(n,ys[-1]),ys[:0:-1],np.full(n,ys[0])]
            p=np.r_[np.full(n,ps[0]),ps[:-1],np.full(n,ps[-1]),ps[:0:-1]]
            raw.extend(zip(y,p,strict=True));area.append(float(a));var.append(float(v));err.append(float(b));edge.append([float(t) for t in el])
            self.records.append([float(ys[0]),float(ys[-1]),float(ps[0]),float(ps[-1])])
        if not raw:raise ValueError('empty area test')
        nodes,inv=np.unique(np.asarray(raw),axis=0,return_inverse=True)
        self.y,self.p=nodes.T;self.index=inv.reshape(len(rects),4*n)
        self.mass=np.asarray(area);self.var=np.asarray(var);self.error=np.asarray(err);self.edge=np.asarray(edge)
        # Keep the four sets of short edge chords and both diagonal families from the same physical vertices.
        # A transversely opposite pair changes both intrinsic coordinates and resolves shear.
        left=np.concatenate((self.index.ravel(),self.index[:,:n].ravel(),self.index[:,n:2*n].ravel(),
                             self.index[:,::n].ravel()))
        right=np.concatenate((np.roll(self.index,-1,axis=1).ravel(),self.index[:,2*n:3*n].ravel(),
                              self.index[:,3*n:].ravel(),np.roll(self.index[:,::n],-2,axis=1).ravel()))
        self.ends=np.unique(np.sort(np.stack((left,right),axis=1),axis=1),axis=0)
        sy,sinv=np.unique(self.y,return_inverse=True);ss=np.array([float(clock_s(t)) for t in sy])[sinv]
        i,j=self.ends.T;dp=np.abs(self.p[i]-self.p[j]);dp=np.minimum(dp,2*np.pi-dp)
        if np.any(dp<0):
            dp=np.abs((self.p[i]-self.p[j]+np.pi)%(2*np.pi)-np.pi)
        s0=np.minimum(ss[i],ss[j]);s1=np.maximum(ss[i],ss[j]);L=float(Q(6,5));waist=float(WAIST);dr=float(F.r1)-waist
        def rd(z):
            t=z/L;return waist+dr*t**3*(10+t*(-15+6*t))
        self.chord_upper=np.hypot(s1-s0,rd(s1)*dp)
        # The two complementary components of the central annulus are disjoint. The clipped radial coordinate
        # extends constantly across each component, and remains 1-Lipschitz in the fixed metric.
        self.intrinsic_lower=s1-s0
        for depth in (0.,.04,.09,.16,.26,.42,.7,L):
            l=np.maximum(0.,s0-depth);h=np.minimum(L,s1+depth)
            stay=np.hypot(s1-s0,rd(l)*dp)
            leave=np.minimum(s0-l,h-s0)+np.minimum(s1-l,h-s1)
            self.intrinsic_lower=np.maximum(self.intrinsic_lower,np.minimum(stay,leave))
        if np.any(self.chord_upper<=0):raise ValueError('coincident material labels in the selected edge set')
        self.eta=float(e);self.desc=['lifted six-fifths coordinate rectangles',self.records,str(e),n]
    def bounds(self,tau):
        if tau<=0:raise ValueError('nonpositive reach for a necessary bound')
        e=self.eta;remaining=1-(1+e)**2*self.var/((1-e)*tau*tau)
        safe=np.sqrt(np.maximum(remaining,0.));low=(1-e)*safe-self.error/self.mass
        high=1+e+self.error/self.mass
        return low,high
    def chord_bounds(self,tau):
        return 2*tau*np.sin(np.minimum(np.pi/2,np.sqrt(1-self.eta)*self.intrinsic_lower/(2*tau))),np.sqrt(1+self.eta)*self.chord_upper
    def shape(self,W):
        X=W.orbit(self.y,self.p,0.)['six'][:,0];P=X[self.index]
        # Translating each polygon by its first point leaves the exact vector area unchanged.
        Z=P-P[:,:1,:];A=.5*np.sum(np.cross(Z,np.roll(Z,-1,axis=1)),axis=1)
        return P,A
    def chord_data(self,P):
        points=np.empty((len(self.y),3));points[self.index.ravel()]=P.reshape(-1,3)
        i,j=self.ends.T;return points[j]-points[i]
    def observation(self,P,av,tau,common=None):
        lo,hi=self.bounds(tau);measured=np.linalg.norm(av,axis=1)/self.mass
        a=lo-measured;b=measured-hi
        actual=np.linalg.norm(np.roll(P,-1,axis=1)-P,axis=2)
        debit=actual/(np.sqrt(1+self.eta)*self.edge)-1
        i=int(np.argmax(np.maximum(a,b)));ie,side=np.unravel_index(np.argmax(debit),debit.shape)
        displacement={}
        if common is not None:
            l0,h0=self.bounds(common);gap=self.mass*np.maximum(0,np.maximum(l0-measured,measured-h0))
            floor=2*gap/(actual.sum(axis=1)+np.sqrt(1+self.eta)*self.edge.sum(axis=1));j=int(np.argmax(floor))
            chord=10*tau;den=(actual.sum(axis=1)+np.sqrt(1+self.eta)*self.edge.sum(axis=1))/2.
            left=np.zeros_like(self.mass);right=np.maximum(1.,2*self.mass/den+chord)
            for _ in range(45):
                mid=(left+right)/2;radius=np.maximum(common,(chord-2*mid)/10)
                h=1-(1+self.eta)**2*self.var/((1-self.eta)*radius**2)
                min_ratio=(1-self.eta)*np.sqrt(np.maximum(h,0))-self.error/self.mass
                deficit=self.mass*np.maximum(min_ratio-measured,measured-h0)
                bad=deficit>den*mid
                left=np.where(bad,mid,left);right=np.where(bad,right,mid)
            k=int(np.argmax(left))
            displacement=dict(valid_common_radius=float(common),point_motion_lower_if_exactly_registered=float(floor[j]),
                              polygon=self.records[j],including_initial_diameter_endpoints=float(left[k]),
                              diameter_and_polygon=self.records[k],initial_diameter_chord=float(chord),actual_vertex_enclosure=False)
        dl,du=self.chord_bounds(tau);dx=self.chord_data(P);dc=np.linalg.norm(dx,axis=1)
        both=np.maximum((dl-dc)/du,dc/du-1);worst=int(np.argmax(both));ia,ib=self.ends[worst]
        return dict(displacement=displacement,actual_intrinsic_chord_row=float(both[worst]),
              limiting_material_chord=dict(labels=[[float(self.y[i]),float(self.p[i])] for i in (ia,ib)],
                   range=[float(dl[worst]),float(du[worst])],length=float(dc[worst])),
              max_lower=float(a.max()),max_upper=float(b.max()),largest_edge_row=float(debit[ie,side]),
              active_edges=dict(rectangle=self.records[ie],edge=int(side),chord=float(actual[ie,side]),target_length=float(self.edge[ie,side])),
              worst_rectangle=self.records[i],witness=dict(vector=av[i].tolist(),actual_ratio=float(measured[i]),
                      allowed_ratio=[float(lo[i]),float(hi[i])],frozen_g_area=float(self.mass[i]),variance=float(self.var[i]),
                      polygon_error=float(self.error[i])),all_ratios=measured.tolist(),lower=lo.tolist(),upper=hi.tolist(),
              phase_zero_required_radius=float(tau),finite_parent_positions=True,actual_position_roundoff_included=False)
    def linear_areas(self,P,mat,axis):
        if abs(np.linalg.norm(axis)-1)>1.e-10:raise ValueError('expected a fixed unit physical displacement axis')
        t=np.roll(P,-1,axis=1)-np.roll(P,1,axis=1);d=.5*np.cross(axis,t)
        return np.stack([mat[i].T@v for i,v in zip(self.index,d,strict=True)])


def make_rectangles(ybounds,angles,width,locations):
    a,b=ybounds;dy,dp=width
    rects=[(float(y-dy),float(y+dy),float(p-dp),float(p+dp)) for y,p in locations if dy<y-a and dy<b-y]
    for y in np.linspace(a+dy,b-dy,5):
        if not a<y<b:continue
        for p in angles:rects.append((float(y-dy),float(y+dy),float(p-dp),float(p+dp)))
    return list(dict.fromkeys(rects))
