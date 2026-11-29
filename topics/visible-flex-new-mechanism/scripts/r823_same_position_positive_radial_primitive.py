"""One nonuniform-material Hermite position whose full closure has positive weights (R823)."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline

from r823_world_displacement_moments import represented_jets,mixed_direction


def smooth(z):
    t=np.clip(z,0.,1.)
    return t**3*(10+t*(-15+6*t)),30*t**2*(1-t)**2,60*t*(1-t)*(1-2*t)


def left_integral(z):
    t=np.clip(z,0.,1.)
    return t-t**4*(2.5+t*(-3.+t))


class RadialMap:
    """A positive C3 physical map with s_i=i; all old material nodes are retained."""
    def __init__(self,radii):
        self.r=np.asarray(radii,float)
        if self.r.ndim!=1 or len(self.r)<2 or np.any(np.diff(self.r)<=0) or not np.isfinite(self.r).all():
            raise ValueError('Need a full, finite and strictly increasing physical radial mesh.')
        h=np.diff(self.r)
        self.nu=np.r_[h[0],(h[:-1]+h[1:])/2,h[-1]]
        left,right=self.nu[:-1],self.nu[1:]
        self.edge=np.minimum(.25,h/(4*(left+right+h)))
        self.middle=(h-self.edge*(left+right)/2)/(1-self.edge)
        self.weights=self.nu.copy();self.weights[[0,-1]]*=.5
        self.min_speed=float(min(np.min(self.nu),np.min(self.middle)))
        self.max_speed=float(max(np.max(self.nu),np.max(self.middle)))
        if not self.min_speed>0:raise ValueError('No strictly positive physical reparametrization.')

    def within(self,k,t):
        t=np.asarray(t,float);e=self.edge[k];c=self.middle[k]
        zl=t/e;zr=(1-t)/e
        zl0,zl1,_=smooth(zl);zr0,zr1,_=smooth(zr)
        left=self.nu[k]-c;right=self.nu[k+1]-c
        r=self.r[k]+c*t+e*(left*left_integral(zl)+right*(.5-left_integral(zr)))
        speed=c+left*(1-zl0)+right*(1-zr0)
        slope=(-left*zl1+right*zr1)/e
        r=np.where(t==0.,self.r[k],np.where(t==1.,self.r[k+1],r))
        speed=np.where(t==0.,self.nu[k],np.where(t==1.,self.nu[k+1],speed))
        return r,speed,slope

    def inverse(self,radii):
        r=np.asarray(radii,float)
        if r.ndim!=1 or not np.isfinite(r).all() or np.any((r<self.r[0])|(r>self.r[-1])):
            raise ValueError('Out-of-domain actual material radii.')
        k=np.clip(np.searchsorted(self.r,r,'right')-1,0,len(self.r)-2)
        lo=np.zeros_like(r);hi=np.ones_like(r)
        for _ in range(56):
            mid=(lo+hi)/2;v,_,_=self.within(k,mid)
            lo=np.where(v<r,mid,lo);hi=np.where(v<r,hi,mid)
        t=np.where(r==self.r[k],0.,np.where(r==self.r[k+1],1.,(lo+hi)/2))
        actual,speed,slope=self.within(k,t)
        return k+t,speed,slope,actual-r

    def total(self,delta):
        d=np.asarray(delta)
        if d.shape!=(2,3,len(self.r),3):raise ValueError('Need complete mixed traces at the same radial nodes.')
        return (np.einsum('r,krc->kc',self.weights,d[0])
                +(self.nu[0]**2*d[1,:,0]-self.nu[-1]**2*d[1,:,-1])/12)

    def primitive(self,delta):
        d=np.asarray(delta)
        values=np.moveaxis(d[0],1,0)*self.nu[:,None,None]
        slopes=np.moveaxis(d[1],1,0)*self.nu[:,None,None]**2
        velocity=CubicHermiteSpline(np.arange(len(self.r)),values,slopes,extrapolate=False,axis=0)
        return velocity,velocity.antiderivative()


def grade(r,left,right,decreasing):
    if not right>left:raise ValueError('The physical blending window must have positive width.')
    v,first,second=smooth((r-left)/(right-left))
    out=(v,first/(right-left),second/(right-left)**2)
    return (1-out[0],-out[1],-out[2]) if decreasing else out


def closed_position_inputs(radial,X,Y,original_X,mask,positions,*,physical_angle,periodic_bias):
    """These world arrays refer to one physical phi; call likewise at each requested true label.

    Supply cap displacement jets positions[inner/outer, phi_order, xyz].
    The old derivatives are subtracted before constructing the primitive.
    """
    cap=np.asarray(positions,float)
    if cap.shape!=(2,3,3):raise ValueError('Two actual cap displacements and their first two angular jets are required.')
    delta=np.asarray(X)-np.asarray(original_X)
    initial=cap[0]-cap[1]+radial.total(delta)
    v=periodic_bias.at([physical_angle])[:,0]
    result=represented_jets(X,Y,mask,radial.weights,initial,v)
    result['represented_input_jump']=initial
    result['velocity_increment_from_original']=delta+result['delta_X']
    return result


def closed_position_direction(radial,X,Y,Xdir,Ydir,original_Xdir,mask,capdir,closed,*,physical_angle,periodic_direction):
    base=np.asarray(Xdir)-np.asarray(original_Xdir)
    initial=capdir[0]-capdir[1]+radial.total(base)
    d=periodic_direction.at([physical_angle])[:,0]
    out=mixed_direction(X,Y,Xdir,Ydir,mask,radial.weights,initial,closed,bias_direction=d)
    out['velocity_increment_from_original']=base+out['delta_X_direction']
    return out


def six(radial,r,old_six,positions,delta,*,cap_radial_jets=None,widths=None):
    """All unscaled derivatives of the one position and exact same-phi signed jump.

    This operation is linear in the donor, the two installed cap displacements,
    their radial seam data, and delta. It also evaluates their full variations.
    """
    r=np.asarray(r,float);old=np.asarray(old_six,float);cap=np.asarray(positions,float)
    if old.shape!=(6,len(r),3) or cap.shape!=(2,3,3):
        raise ValueError('The full unscaled old six jets and two actual cap traces must use the same true labels.')
    grid=radial.r;a,b=grid[0],grid[-1];length=b-a
    s,v,vp,err=radial.inverse(r);vel,primitive=radial.primitive(delta)
    first=vel(s);second=vel(s,1)
    lower=primitive(0);upper=primitive(len(grid)-1)
    difference=primitive(s)-upper
    jump=cap[0]-cap[1]+(upper-lower)
    z,zr,zrr=grade(r,a+.2*length,b-.2*length,True)
    fr=first/v[:,None,None]
    frr=second/v[:,None,None]**2-first*vp[:,None,None]/v[:,None,None]**3
    out=np.stack((cap[1,0]+difference[:,0]+z[:,None]*jump[0],
                  fr[:,0]+zr[:,None]*jump[0],
                  cap[1,1]+difference[:,1]+z[:,None]*jump[1],
                  frr[:,0]+zrr[:,None]*jump[0],
                  fr[:,1]+zr[:,None]*jump[1],
                  cap[1,2]+difference[:,2]+z[:,None]*jump[2]))
    residual=[]
    if cap_radial_jets is not None:
        cj=np.asarray(cap_radial_jets)
        if cj.shape!=(2,2,3,3) or widths is None or len(widths)!=2 or min(widths)<=0 or sum(widths)>=length:
            raise ValueError('Need true radial cap increments and disjoint physical seam windows.')
        for j,(k,h) in enumerate(zip((0,len(grid)-1),widths,strict=True)):
            true=cj[j]
            B,C=true-np.stack((vel(k)/radial.nu[k],vel(k,1)/radial.nu[k]**2))
            residual.append((B,C));d=(r-grid[k])[:,None]
            lo,hi,down=(grid[k]+.2*h,grid[k]+h,True) if j==0 else (grid[k]-h,grid[k]-.2*h,False)
            w,wr,wrr=[z[:,None] for z in grade(r,lo,hi,down)]
            for i,(rd,pd) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                poly=d*B[pd]+.5*d*d*C[pd];der=B[pd]+d*C[pd]
                if rd==0:out[i]+=w*poly
                elif rd==1:out[i]+=wr*poly+w*der
                else:out[i]+=wrr*poly+2*wr*der+w*C[pd]
    actual=np.where(out==0.,old,old+out)
    return dict(unscaled=actual,signed_three_angle_jump=jump,
                integral_minus_positive_weight_formula=upper-lower-radial.total(delta),
                inverse_material_radius_difference=err,cap_radial_corrections=residual,
                radial_map_minimum_speed=radial.min_speed,radial_map_maximum_speed=radial.max_speed,
                has_true_cap_radial_data=cap_radial_jets is not None)
