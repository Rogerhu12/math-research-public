"""Two signed height modes on the actual R929 horizontal graph, with a common R924 material clock."""
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,variable,material_partial
from r910_complete_short_cone_and_two_spatial_shoulders import SIX
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION
from r924_arched_cartesian_bridge_and_shared_positive_speed import chain,array,primitive_sum,total,from_table
from r929_broad_cartesian_departure_and_arrival import (
    EPS,L,SHAPES,field as base_field,continued_distance,smooth7,mesh)


def angular_modes(phi):
    half=np.pi/2
    j=np.floor(phi.value/half).astype(np.int64)
    t=phi-j*half
    arg=np.pi*smooth7((t-.25)/(half-.50))
    sn,cs=arg.sincos()
    parity=np.where(j%2==0,1.,-1.)
    cs=cs.where(t.value>.25,1.).where(t.value<half-.25,-1.)
    sn=sn.where((t.value>.25)&(t.value<half-.25),0.)
    return cs*parity,sn*parity


def field(x,phi,values,direction,widths):
    out,arch=base_field(x,phi,values,direction,widths)
    wl,wr=widths
    al=continued_distance(x,wl);ar=continued_distance(L-x,wr)
    v=(x-al+ar-(EPS+wr/2))/(L-2*EPS-(wl+wr)/2)
    v=v.where(x.value>EPS,0.).where(x.value<L-EPS,1.)
    cs,sn=angular_modes(phi)
    return out,arch*(cs+1.5*np.sqrt(3.)*(2*v-1)*sn)


def read_table(book,angles,values,direction,n,widths):
    edges,nodes=mesh(n,widths);h=np.diff(edges)
    key=['R931-flat-axis-signed-two-mode-root-and-speed-v1',list(widths),n,aid(angles),aid(values)]
    radial=variable(nodes[:,None],(1,0,0))
    phi=variable(angles[None,:],(0,1,0))
    def pieces(d):
        p,g=field(radial,phi,values,d,widths)
        return ([material_partial(z,1) for z in p],[material_partial(z,2) for z in p],
                material_partial(g,1),material_partial(g,2))
    def scalar_root():
        p,_,g,_=pieces(np.zeros_like(direction))
        xx,yy,zz=[v.value for v in p]
        xy=xx*xx+yy*yy
        hard=((nodes<=EPS)|(nodes>=L-EPS))[:,None]
        def speed(b):return np.where(hard,1.,np.sqrt(xy+(zz+b*g.value)**2))
        def solve(b):return primitive_sum(speed(b),h)
        low=np.zeros(len(angles));high=np.full(len(angles),5.)
        at_low,at_high=solve(low),solve(high)
        if not np.all(np.isfinite(np.r_[at_low,at_high])) or np.any(at_low>=L) or np.any(at_high<=L):raise ValueError('finite length has no upward convex root within its bounds')
        for _ in range(55):
            center=(low+high)/2
            mask=solve(center)<L
            low=np.where(mask,center,low);high=np.where(mask,high,center)
        chosen=(low+high)/2
        slope=primitive_sum(np.where(hard,0.,(zz+chosen*g.value)*g.value/speed(chosen)),h)
        if np.any(slope<=0) or not np.all(np.isfinite(slope)):raise ValueError('length root lost transversality')
        return dict(b=chosen,bracket=high-low,lower_mass=at_low,upper_mass=at_high,
                    mass_residual=solve(chosen)-L,positive_slope=slope)
    root=book.unit('R931_angular_positive_quadrature_root_on_the_complete_bridge',key,scalar_root)
    def coefficients():
        p,pp,g,gg=pieces(direction)
        hard=((nodes<=EPS)|(nodes>=L-EPS))[:,None]
        horizontal=p[0]*p[0]+p[1]*p[1]
        def terms(b):
            vertical=p[2]+g*b
            speed=(horizontal+vertical*vertical).sqrt().where(~hard,1.)
            rate=(vertical*g/speed).where(~hard,0.)
            return speed,rate
        b=Jet(root['b'])
        for _ in range(3):
            speed,db=terms(b)
            error=total(speed,h)-L
            b-=Jet(coefficients={k:v for k,v in error.c.items() if any(k)})/total(db,h)
        v,_=terms(b)
        vx=(p[0]*pp[0]+p[1]*pp[1]+(p[2]+b*g)*(pp[2]+b*gg))/v
        vx=vx.where(~hard,0.)
        ns,nphi=len(nodes),len(angles)
        V=array(v,(ns,nphi));VX=array(vx,(ns,nphi))
        out=np.empty((6,len(h),7,nphi));before=np.zeros((6,len(h)+1,nphi))
        width_max=np.r_[h[0],np.maximum(h[:-1],h[1:]),h[-1]][:,None]
        node=chain(V[:,::2]);derivative=chain(VX[:,::2])
        slope=derivative/(1+(width_max*derivative/node)**2).sqrt()
        left,right=V[:,:-2:2],V[:,2::2]
        slopes=array(slope,(len(edges),nphi))
        l=h[None,:,None]*slopes[:,:-1]/6;r=h[None,:,None]*slopes[:,1:]/6
        mid=(left+right)/2
        for j,row in enumerate((left,left+l,mid-l,V[:,1::2],mid+r,right-r,right)):
            out[:,:,j]=row
        mass=out.sum(axis=2)*h[None,:,None]/7
        expected=np.zeros((6,nphi));expected[0]=L
        diff=expected-np.sum(mass,axis=1)
        ix=len(h)//2
        out[:,ix,3]+=7*diff/h[ix]
        mass[:,ix]+=diff
        if np.min(out[0])<=0 or not np.all(np.isfinite(out)):
            raise ValueError('nonpositive full angular speed polynomial')
        before[:,1:]=np.cumsum(mass,axis=1)
        # Accumulate from the matching physical end on its half.
        before[:,-1]=expected
        for j in range(len(h)-1,ix,-1):before[:,j]=before[:,j+1]-mass[:,j]
        return dict(edges=edges,density=out,before=before,b=array(b,(nphi,)),root_raw_correction=diff,
                    min_density=float(out[0].min()),root_residual=float(np.max(abs(root['mass_residual']))))
    return book.unit('R931_true_directional_shoulder_clock_and_all_angular_jets',key+[aid(direction)],coefficients)


def first_shoulder(book,s,phi,values,direction,n,widths):
    values=np.asarray(values,dtype=float);direction=np.asarray(direction,dtype=float)
    if values.shape!=(len(SHAPES),) or direction.shape!=values.shape or not np.isfinite(np.r_[values,direction]).all():
        raise ValueError('invalid complete Cartesian shoulder coefficients')
    angles=np.asarray(phi.value).reshape(-1)
    tab=read_table(book,angles,values,direction,n,widths)
    x,info=from_table(tab,s-float(EXTENSION))
    positions,bump=field(x,phi,values,direction,widths)
    positions[2]+=chain(tab['b'])*bump
    target_shape=(len(np.asarray(s.value).reshape(-1)),len(angles),3)
    def six(d):
        return np.stack([np.stack([np.broadcast_to(z.at(i,j,d),target_shape[:2]) for z in positions],axis=-1) for i,j in SIX])
    return six(0),six(1),dict(transition_widths=list(widths),radial_clock_cells=len(tab['edges'])-1,minimum_density=tab['min_density'],
                 arclength_root_residual=tab['root_residual'],registered_inverse=info,
                 angular_mode_plateau=.25,second_height_factor=1.5*np.sqrt(3.),whole_exact_analytic_result_measured_separately=True)
