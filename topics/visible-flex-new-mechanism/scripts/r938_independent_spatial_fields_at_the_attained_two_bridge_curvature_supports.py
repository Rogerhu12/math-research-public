"""Independent Cartesian displacements applied after the actual two-bridge projected position field."""
import numpy as np
from scipy.interpolate import BSpline
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r938_six_derivative_channels_before_warped_bridge_radial_selection import Candidate as Warped
from r938_one_warped_projection_across_both_complete_physical_shoulders import key,EXTENSION,RING_END,L1,L2,EPS
from r938_common_descent_for_both_complete_registered_meshes import real_array

VERSION='R938-affine-registered-XYZ-on-the-retained-two-buffered-projection-world-v1'
RAD=6
ANG=5
PER=RAD*ANG
NC=2*PER*3
SPLINE=BSpline.basis_element(np.arange(5,dtype=float),extrapolate=False)
SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def angles(p,order):
    p=np.asarray(p,float)
    cols=[np.full(len(p),float(order==0))]
    for n in (1,2):
        co=np.cos(n*p);sn=np.sin(n*p)
        scalar=((co,sn),(-sn,co),(-co,-sn))[order]
        cols.extend(n**order*x for x in scalar)
    return np.column_stack(cols)


class Candidate(Warped):
    ncolumns=NC

    def initialize(self,c,patches,h,anchors):
        self.anchors=np.asarray(anchors,float).reshape(2,3)
        self.cart=np.zeros((2,PER,3))
        self.active_space='Cartesian'
        self.set_projected(c,patches,h)
        self.radial_layout=[]
        for arm,(start,length) in enumerate(((float(EXTENSION),float(L1)),(float(RING_END),float(L2)))):
            span=length-2*EPS
            wanted=np.asarray(self.clock.at(variable(self.anchors[arm,:,None],(1,0,0))).value,float).reshape(3)-start-EPS
            if not np.isfinite(wanted).all():raise ValueError('nonfinite material clock on a selected radial label')
            centre=np.clip(wanted,span/512,span*(1-1/512))
            local=np.minimum(span*np.array([.012,.035,.08]),.49*np.minimum(centre,span-centre))
            coarse=np.full(3,span/6)
            self.radial_layout.append(dict(wanted=wanted.tolist(),centre=centre.tolist(),
                steps=np.r_[coarse,local].tolist(),left=np.r_[coarse*np.arange(3),centre-2*local].tolist()))

    def set_projected(self,c,patches,h):
        super().set_shape(c,patches,h)
        self.projected_source=self.port_id
        self.set_cart(self.cart)

    def direction_space(self,space):
        self.active_space=space
        self.ncolumns=NC if space=='Cartesian' else self.polar.size
        if space not in ('Cartesian','projected'):raise ValueError('unknown spatial coordinates')

    def set_cart(self,v):
        q=np.asarray(v,dtype=float).reshape(2,PER,3)
        if not np.isfinite(q).all():raise ValueError('nonfinite independent Cartesian coefficients')
        self.cart=q.copy()
        self.port_id=[VERSION,self.projected_source,aid(self.anchors),aid(self.cart)]

    def operands(self,t,p,a,values,jac):
        return self.frozen(key(t),key(p),float(a),key(values),key(self.c),str(self.projected_source),key(self.polar),jac)

    def scalar_basis(self,t,p,full=True):
        tt=np.asarray(t,float);pp=np.asarray(p,float)
        arc=self.clock.at(variable(tt[:,None],(1,0,0)));shape=(len(tt),1)
        s=real_array(np.broadcast_to(arc.value,shape),2,'registered radial clock')[:,0]
        m=real_array(np.broadcast_to(arc.at(1,0),shape),2,'positive radial speed')[:,0,None,None,None]
        mt=real_array(np.broadcast_to(arc.at(2,0),shape),2,'radial acceleration')[:,0,None,None,None]
        angles_by_order=[angles(pp,k) for k in range(3 if full else 1)]
        jets=list(SIX) if full else [(0,0)]
        result=np.zeros((len(jets),len(tt),len(pp),2*PER))
        for arm,(start,length) in enumerate(((float(EXTENSION),float(L1)),(float(RING_END),float(L2)))):
            layout=self.radial_layout[arm]
            h=np.asarray(layout['steps']);left=np.asarray(layout['left'])
            y=(s[:,None]-start-EPS-left[None,:])/h[None,:]
            valid=(y>0)&(y<4)
            rs=[]
            for dx in range(3 if full else 1):
                R=np.zeros_like(y)
                R[valid]=SPLINE(y[valid],nu=dx)
                R/=h[None,:]**dx
                rs.append(R)
            for j,(i,k) in enumerate(jets):
                v=rs[i][:,None,:,None]*angles_by_order[k][None,:,None,:]
                if i==1:v=m*v
                if i==2:v=m*m*v+mt*rs[1][:,None,:,None]*angles_by_order[k][None,:,None,:]
                result[j,:,:,arm*PER:(arm+1)*PER]=v.reshape(len(tt),len(pp),PER)
        return result

    def position_columns(self,t,p):
        B=self.scalar_basis(t,p,False)[0]
        return (B[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(t),len(p),3,NC)

    def shape_jac(self,t,p,a,values):
        if self.active_space=='projected':return super().shape_jac(t,p,a,values)
        B=self.scalar_basis(t,p)
        return (B[:,:,:,None,:,None]*np.eye(3)[None,None,None,:,None,:]).reshape(6,len(t),len(p),3,NC)

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        old=super().meridians(t,p,a,values,parameter,certification)
        if not np.any(self.cart):return old
        Y=old['six']+self.scalar_basis(t,p)@self.cart.reshape(2*PER,3)
        return dict(old,six=Y,registered_cartesian_controls=aid(self.cart))
