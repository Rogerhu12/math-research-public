"""Positive full material registration on the two unfilled wings, with every physical boundary jet."""
import numpy as np
from r859_material_two_jets_with_variations import lift,variable
from r888_displaced_oval_and_true_offset_cap import SIX
from r896_complete_coaxial_world_and_two_ended_spatial_columns import (
    Bridge,material_angle_map,shape_jets,clock_poly,WIDTH,HALF,OFFSET)
from r897_shared_periodic_cone_development_and_port_angles import Chart,M,T0,mode

E=2.**-15
LFT=.477
RGT=.503
END=RGT+.25

def clip(z):
    z=lift(z)
    return z.where((z.value>=0)&(z.value<=1),np.where(z.value<0,0.,1.))

def smooth(z):
    z=clip(z)
    return z**4*(35+z*(-84+z*(70-20*z)))

def smoothprime(z):
    z=clip(z);return 140*z**3*(1-z)**3

def primitive(z):
    z=clip(z)
    return z-z**4*(2.5+z*(-3.+z))

def moment(z):
    z=clip(z)
    return z**2/2-z**5*(2+z*(-2.5+6*z/7))

def jet_values(z,val,first,second):
    d=z-z.value;return val+first*d+.5*second*d*d

def ellipse_mark(z):
    k=z.value
    a,b,c=material_angle_map(np.zeros_like(k),k)
    return jet_values(z,a,b,c)

def make_labels(radial,angular,inherited=False):
    return (([('parent',0,0,0)] if inherited else [])+[('cone',0,0,k) for k in range(4)]+
            [(side,i,j,k) for side in ('left','right') for i in range(radial+1)
             for j in range(-angular,angular+1) for k in range(5)])

def geometry_controls(params):
    labels,q=params;v=np.zeros(4)
    for a,b in zip(labels,q,strict=True):
        if a[0]=='cone':v[a[3]]=b
    # These constraints hold globally for arbitrary finite parameters.
    # The ellipse holds strictly inside the rigorous R897 budgets.
    return (.0026*np.sin(v[0]),.0026*np.sin(v[1]),
            [(3,.001+.0005*np.sin(v[2]),.0008*np.sin(v[3]))])

class BridgeField(Bridge):
    def __init__(self,params,clock,table,inherited=None):
        super().__init__([],clock);self.chart=Chart(table)
        self.cone=geometry_controls(params);self.params=params
        self.inherited=inherited;self.transfer=0.
        self.terms={}
        for tag,val in zip(*params,strict=True):
            side,i,j,k=tag
            if side=='parent':self.transfer=float(val);continue
            if side=='cone' or val==0:continue
            self.terms.setdefault((side,k),[]).append((i,j,float(val)))
        for side in ('left','right'):
            for k in (3,4):
                factor=sum(.035*abs(v)*((6+2*i*i) if k==3 else abs(j))
                           for i,j,v in self.terms.get((side,k),[]))
                if not factor<.9:raise ValueError('triangular free material clock determinant budget exceeded')

    def base(self,u,z):
        c,s,h,hp=shape_jets(z);t=WIDTH*u
        old,incr=self.clock.row(t.value)
        lo,dlo=clock_poly(t,0,old),clock_poly(t,1,old)
        up,dup=clock_poly(t,0,incr),clock_poly(t,1,incr)
        # Both formulas represent the same true affine clock on this
        # interval. The smooth splice keeps the finite value and derivatives
        # together, and the exact affine evaluation covers both sewn edges.
        f=(t-T0)/M
        a=(f-.371)/.001;b=(.999-f)/.004
        eta=smooth(a)*smooth(b)
        deta=(smoothprime(a)*smooth(b)/.001-smooth(a)*smoothprime(b)/.004)/M
        v=up+eta*(f-up);dv=dup+deta*(f-up)+eta*(1/M-dup)
        vx,vy,pairs=self.cone;g,gp,rr=mode(z,pairs)
        g=g+vx*c+vy*s;gp=gp-vx*s+vy*c
        aa=(f-.372)/.070;bb=(.995-f)/.070
        w=smooth(aa)*smooth(bb)
        dw=(smoothprime(aa)*smooth(bb)-smooth(aa)*smoothprime(bb))/.070/M
        waist=.002+.21*c;wp=-.21*s
        H=waist+(h-waist)*lo+(.79-waist)*v+w*g
        Hp=wp+(hp-wp)*lo-wp*v+w*gp
        Ht=(h-waist)*dlo+(.79-waist)*dv+dw*g
        return H,Hp,Ht

    def free(self,side,k,x,p):
        out=lift(0.)
        for i,j,v in self.terms.get((side,k),[]):
            h=2*x-1;a=lift(1.);b=h
            for _ in range(1,i):a,b=b,2*h*b-a
            sn,cs=(abs(j)*p).sincos()
            out=out+v*(a if i==0 else b)*(sn if j<0 else cs)
        return (64*(x*(1-x))**3)*out

    def reg_angle(self,s,theta,side,raw=False):
        if side=='band':
            return self.chart.value_angle(s,theta) if raw else self.chart.section(s,theta)[3]
        left=side=='left';a,b=(0.,LFT) if left else (RGT,END);edge=b if left else a
        sign=-1 if left else 1
        if raw:
            distance=(s-edge)*sign/E
            z=np.clip(distance,0.,1.);extension=z-z**4*(2.5+z*(-3+z))
            radius=edge+sign*E*extension
            cone=self.chart.value_angle(radius,theta)
            hard=material_angle_map(np.zeros_like(theta),theta)[0] if left else theta
            x=(s-a)/(b-a);x=x if left else 1-x
            w=x**4*(35+x*(-84+x*(70-20*x)))
        else:
            radius=edge+sign*E*primitive((s-edge)*sign/E)
            cone=self.chart.section(radius,theta)[3];hard=ellipse_mark(theta) if left else theta
            x=(s-a)/(b-a);w=smooth(x if left else 1-x)
        return hard+w*(cone-hard)

    def inverse_angle(self,s,p,side):
        lo=p.value-np.pi;hi=p.value+np.pi
        for j in range(53):
            mid=(lo+hi)*.5
            m=self.reg_angle(s.value,mid,side,True)<p.value
            lo=np.where(m,mid,lo);hi=np.where(m,hi,mid)
        theta=(lo+hi)*.5
        err=np.max(abs(self.reg_angle(s.value,theta,side,True)-p.value))
        k=variable(theta,(0,1,0))
        slope=self.reg_angle(lift(s.value),k,side).at(0,1)
        if err>1.e-12 or np.any(slope<=0):raise ValueError('angular lift lost its numerical inverse')
        d=lift(np.zeros_like(theta))
        for _ in range(2):
            e=self.reg_angle(s,theta+d,side)-p
            d=d-(e-e.value)/slope
        return theta+d,err

    def height(self,s,theta,side):
        if side=='band':return self.chart.section(s,theta)[0]
        left=side=='left';a,b=(0.,LFT) if left else (RGT,END)
        tc,dc,ec,unused=self.chart.section(lift(b if left else a),theta)
        tl,l0,l1=(lift(0.),lift(1.),lift(0.)) if left else (tc,dc,ec)
        tr,r0,r1=(tc,dc,ec) if left else (lift(WIDTH),lift(1.),lift(0.))
        k=(tr-tl-E*(l0+r0)/2-E**2*(l1-r1)/7)/(b-a-E)
        if np.any(k.value<=0):raise ValueError('two-ended positive radial clock has no interior mass')
        x=(s-a)/E;y=(b-s)/E
        head=(l0-k)*E*primitive(x)+l1*E**2*moment(x)
        tail=(r0-k)*E*(.5-primitive(y))-r1*E**2*(1/7-moment(y))
        result=tl+k*(s-a)+head+tail
        # Restore the common terminal value without disturbing its jets.
        val=np.where(s.value==a,tl.value,np.where(s.value==b,tr.value,result.value))
        return val+(result-result.value)

    def single(self,s,p,side):
        if side=='band':
            x=s;az=p
        else:
            a,b=(0.,LFT) if side=='left' else (RGT,END);xx=(s-a)/(b-a)
            x=xx+.035*self.free(side,3,xx,p)
            az=p+.035*self.free(side,4,x,p)
            x=a+(b-a)*x
        theta,err=self.inverse_angle(x,az,side)
        t=self.height(x,theta,side);F=self.raw(t/WIDTH,theta)
        if side!='band':
            v=(x-a)/(b-a)
            if self.inherited is not None and self.transfer:
                old=self.inherited.raw(t/WIDTH,theta)
                ref=Bridge([],self.clock).raw(t/WIDTH,theta)
                gain=self.transfer*64*(v*(1-v))**3
                F=[f+gain*(o-r) for f,o,r in zip(F,old,ref,strict=True)]
            for k in range(3):F[k]=F[k]+.035*self.free(side,k,v,az)
        return F,t,theta,err

    def sample(self,s,p,forced=None):
        s,p=np.broadcast_arrays(np.asarray(s,float),np.asarray(p,float))
        shape=s.shape;s=s.ravel();p=p.ravel()
        if np.any(s<0) or np.any(s>END):raise ValueError('requested world outside complete registered cap')
        result=np.zeros((len(s),6,3));height=np.zeros(len(s));theta=np.zeros(len(s));err=0.
        for side,mask in [('left',s<LFT),('band',(s>=LFT)&(s<=RGT)),('right',s>RGT)]:
            if forced is not None:mask=np.ones(len(s),bool) if side==forced else np.zeros(len(s),bool)
            if not mask.any():continue
            x=variable(s[mask],(1,0,0));a=variable(p[mask],(0,1,0));F,t,z,e=self.single(x,a,side)
            result[mask]=np.stack([np.stack([y.at(i,j)+np.zeros_like(x.value) for y in F],axis=-1)
                                   for i,j in SIX],axis=-2)
            height[mask]=t.value;theta[mask]=z.value;err=max(err,float(e))
        result=result.reshape(shape+(6,3))
        area=np.linalg.norm(np.cross(result[...,1,:],result[...,2,:]),axis=-1)
        if np.any(area<=0) or not np.all(np.isfinite(result)):raise ValueError('world lost its immersion')
        return dict(six=result,height=height.reshape(shape),theta=theta.reshape(shape),area=area,inverse_error=err)
