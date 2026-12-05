"""Two regular positive-radius height graphs connect the true hard ends to the same exact tilted cylinder."""
import numpy as np
from scipy.interpolate import BPoly
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as graph
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as hard


def enclosure(f,n=0):
    p=f.p.derivative(n)
    if not isinstance(p,BPoly):p=BPoly.from_power_basis(p)
    return float(np.min(p.c)),float(np.max(p.c))


def rigid(w,c,forward):
    a=w.copy()
    if forward:
        a=a@c.R.T;a[0]+=c.center
    else:
        a[0]-=c.center;a=a@c.R
    return a


def widths(first,last,L,desired):
    if not 0<desired<.5:raise ValueError('The two density collars must have disjoint interiors')
    z0,z1=enclosure(first.z),enclosure(last.z)
    span=z1[0]-z0[1]
    v=[enclosure(x.z_s) for x in (first,last)]
    acc=[enclosure(x.z_ss) for x in (first,last)]
    phase=min(1+enclosure(x.phase,1)[0] for x in (first,last))
    m1=[max(abs(y) for y in enclosure(x.phase_s,1)) for x in (first,last)]
    m2=[max(abs(y) for y in enclosure(x.phase_ss,1)) for x in (first,last)]
    pbase=[item[0] for item in v]
    if min(span,phase,*pbase)<=0:raise ValueError('A proposed cylinder does not have a common ordered physical height chart')
    for j in range(35):
        w=desired*.82**j
        m=min(v[0][0]+w*L*min(0.,acc[0][0])/3,v[1][0]-w*L*max(0.,acc[1][1])/3)
        center=span-w*L*(v[0][1]+v[1][1])/2-w*w*L*L*(max(0.,acc[0][1])+max(0.,-acc[1][0]))/12
        phase_min=phase-max(w*L*k+.5*(w*L)**2*h for k,h in zip(m1,m2))
        if min(m,center,phase_min)>1e-5:
            return w,dict(minimum_gap=span,minimum_phase_slope=phase_min,
                          minimum_end_rate=m,minimum_middle_mass=center,width=w)
    raise ValueError('Positive radial-clock density and bearing margin could not be retained')


class Leg(graph.Cylinder):
    def __init__(self,left,right,L,option):
        width,certificate=widths(left,right,L,option['clock_width'])
        super().__init__(left,right,L,[option['radius_width']]*2,[width]*2,[width]*2)
        self.certificate=certificate
        self.kind=option['radius_basis']
        # A constant multiple of 2pi changes neither true rim and avoids an artificial full turn.
        self.wrap=2*np.pi*round(float(np.mean(left.phase(left.u)-right.phase(left.u)))/(2*np.pi))

    def material_chart(self,x,u):
        l,r=self.edges;L=self.L;q=graph.smooth(x)
        p=u+(1-q)*l.phase(u)+q*(r.phase(u)+self.wrap)
        for j,edge in enumerate(self.edges):
            g,h=graph.correction(x,self.phase_width[j],j)
            p=p+L*g*edge.phase_s(u)+L**2*h*edge.phase_ss(u)
        span=r.z(p)-l.z(p);a=L*l.z_s(p)/span;b=L*r.z_s(p)/span
        aa=L**2*l.z_ss(p)/span;bb=L**2*r.z_ss(p)/span
        wl,wr=self.density_width
        mid=(1-wl*a/2-wr*b/2-wl**2*aa/12+wr**2*bb/12)/(1-(wl+wr)/2)
        left,slopeL=graph.density_primitives(x,wl);right,slopeR=graph.density_primitives(1-x,wr)
        t=mid*x+left*(a-mid)+slopeL*aa+(wr/2-right)*(b-mid)-(wr**2/12-slopeR)*bb
        return t,p,np.stack([a.a[0],(a+wl*aa/3).a[0],mid.a[0],(b-wr*bb/3).a[0],b.a[0]])

    def radial_graph(self,t,p):
        if self.kind=='local':return super().radial_graph(t,p)
        l,r=self.edges;z0=l.z(p);span=r.z(p)-z0
        f,g=l.logR(p),r.logR(p)
        v,w=span*l.logR_z(p),span*r.logR_z(p)
        h,k=span*span*l.logR_zz(p),span*span*r.logR_zz(p)
        controls=[f,f+v/5,f+2*v/5+h/20,g-2*w/5+k/20,g-w/5,g]
        for i in range(5):controls=[(1-t)*a+t*b for a,b in zip(controls,controls[1:])]
        R=controls[0].exp();z=z0+span*t
        return np.stack([(R*p.cos()).a,(R*p.sin()).a,z.a],axis=-1)


def maskblend(A,B,s,L,t0,t1):
    w=hard.narrow_gate(s,L,[t0/L,t1/L])
    out=A+hard.multiply(w,B-A)
    out[:,s<=t0]=A[:,s<=t0];out[:,s>=t1]=B[:,s>=t1]
    return out


class World:
    def __init__(self,c,L,u,X0,X1,option):
        if not 0<option['seam']<.25:raise ValueError('The two true hard restores must be disjoint')
        self.c,self.L,self.options=c,L,option
        C0=c.jets(np.full_like(u,c.s0),u);C1=c.jets(np.full_like(u,c.s1),u)
        A,H,J,B=[graph.Edge(u,rigid(w,c,False)) for w in (X0,C0,C1,X1)]
        self.legs=[Leg(A,H,c.s0,option),Leg(J,B,L-c.s1,option)]
        self.axes=[(0.,c.s0),(c.s1,L)]

    def field(self,s,u,base):
        c=self.c;out=c.jets(s,u);logs=[]
        for j,(edge,(lo,hi)) in enumerate(zip(self.legs,self.axes)):
            select=(s<=hi) if j==0 else (s>=lo)
            sr=s[select];ur=u[select];d=hi-lo
            if not len(sr):continue
            raw,aux=edge.field((sr-lo)/d,ur)
            raw=raw*np.array([1.,1/d,1.,1/d**2,1/d,1.])[:,None,None]
            raw=rigid(raw,c,True);orig=base[:,select];cc=out[:,select]
            w=self.options['seam']*d
            before=orig if j==0 else cc
            after=cc if j==0 else orig
            # The literal old donor and literal cylinder each occupy a nonempty open collar.
            x=maskblend(before,raw,sr,self.L,lo+w,lo+2*w)
            y=maskblend(x,after,sr,self.L,hi-2*w,hi-w)
            out[:,select]=y
            local=rigid(y,c,False);h=local[...,0]+1j*local[...,1]
            az_s=(h[1]/h[0]).imag;az_u=(h[2]/h[0]).imag
            jac=local[1,:,2]*az_u-local[2,:,2]*az_s
            logs.append(dict(axis=j,final_physical_height_bearing_jacobian=float(jac.min()),
                final_minimum_horizontal_radius=float(np.min(abs(h[0]))),minimum_density=float(aux['density_controls'].min()),
                minimum_material_jacobian=float(aux['chart_jacobian'].min()),
                minimum_bearing_derivative=float(aux['phase'][2].min()),bernstein_width=edge.certificate))
        return out,logs
