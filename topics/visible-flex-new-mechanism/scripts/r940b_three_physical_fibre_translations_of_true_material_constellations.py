"""Move full B11 material neighborhoods in actual world space by three globally invertible fibre translations."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import exact_coefficients,sphere_rows,sphere_positions
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

PAIRS=((0,0),(0,1),(1,1))


def clock(t):return t**3*(10.+t*(-15.+6.*t))


def nearest(P):
    length=np.linalg.norm(P[:,None]-P[None,:],axis=2);np.fill_diagonal(length,np.inf)
    return np.min(length,axis=1)


def label_positions(surface,labels,path,t):
    k=np.array([p[0] for p in labels]);v=np.array([p[1:] for p in labels]);F,c=exact_coefficients(path,t)
    out=np.empty((len(k),3))
    for kind in np.unique(k):
        ix=np.flatnonzero(k==kind);u,angle=v[ix].T
        out[ix]=surface.native(kind,u,angle,F,c)[:,0]
    return out


def plateau(q):
    a=.16
    u=np.clip((q-a)/(1.-a),0.,1.);h=1.-u**3*(10.+u*(-15.+6.*u))
    first=-30.*u*u*(1.-u)**2/(1.-a)
    second=-60.*u*(1.-u)*(1.-2.*u)/(1.-a)**2
    return h,first,second


class Translation:
    def __init__(self,projection,centres,displacements,widths):
        self.P=projection;self.centres=centres;self.moves=displacements;self.widths=widths
        if not np.all(np.isfinite(displacements)) or not np.all(np.isfinite(widths)) or np.min(widths)<=0:
            raise ValueError('the source fibre has no usable transverse separation')

    def apply(self,Y):
        Z=Y.copy()
        for c,d,r in zip(self.centres,self.moves,self.widths,strict=True):
            if not np.any(d):continue
            z=(Y[:,0]-c)@self.P
            q=np.einsum('ni,ni->n',z,z)/(r*r);ii=np.flatnonzero(q<1.)
            if not len(ii):continue
            W=Y[ii];z=z[ii];b,b1,b2=plateau(q[ii])
            first=(2./r**2)*np.einsum('nsc,nc->ns',W[:,1:3],z)
            h=np.empty((len(ii),6));h[:,0]=b;h[:,1:3]=b1[:,None]*first
            A=W[:,1:3]@self.P
            for slot,(i,j) in enumerate(PAIRS,3):
                sec=2.*(np.einsum('nc,nc->n',W[:,slot],z)+np.einsum('nc,nc->n',A[:,i],A[:,j]))/(r*r)
                h[:,slot]=b2*first[:,i]*first[:,j]+b1*sec
            Z[ii]+=h[:,:,None]*d
        return Z

    def points(self,X,inverse=False):
        Y=X.copy()
        for c,d,r in zip(self.centres,self.moves,self.widths,strict=True):
            z=(X-c)@self.P;q=np.einsum('ni,ni->n',z,z)/(r*r)
            Y+=(-1. if inverse else 1.)*plateau(q)[0][:,None]*d
        return Y


class Anchors:
    @measured('B11_choose_one_fixed_world_projection_and_positive_widths_for_the_true_transport_endpoints')
    def __init__(self,body,path,labels,kind,width,contraction=None,axis=None,angle=None,slow_start=False):
        self.body=body;self.path=path;self.labels=labels;self.kind=kind;self.width=float(width)
        self.contraction=contraction;self.axis=axis;self.angle=angle;self.slow_start=bool(slow_start)
        names=np.array([p[0] for p in labels]);coords=np.array([p[1:] for p in labels])
        self.labels_on_sphere=sphere_rows(names,*coords.T)[:,0]
        self.x0=label_positions(body,labels,path,0.);self.x1=label_positions(body,labels,path,1.)
        if kind=='diameter contraction':
            if len(labels)!=2:raise ValueError('this proposal contracts precisely two true material endpoints')
            self.ratio=contraction*np.linalg.norm(self.x0[1]-self.x0[0])/np.linalg.norm(self.x1[1]-self.x1[0])
        self.y1=self.targets(self.x1,1.)
        best=None
        for i in range(89):
            z=1.-2.*(i+.5)/89;p=2*np.pi*((i+.5)*.6180339887498949%1)
            e=np.array([np.sqrt(1.-z*z)*np.cos(p),np.sqrt(1.-z*z)*np.sin(p),z]);Q=np.outer(e,e);P=np.eye(3)-Q
            a=np.minimum(nearest(self.x0@P),nearest(self.x1@P))
            h=nearest(self.x0@Q)
            b=np.minimum(nearest(self.x0@P),nearest(self.y1@P))
            grade=min(np.min(a),np.min(b),np.min(h))
            if best is None or grade>best[0]:best=(grade,e,P,Q,a,h,b)
        sep,self.e,self.P,self.Q,a,h,b=best
        if not np.isfinite(sep) or sep<=1.e-10:raise ValueError('no numerically separated real endpoint projection')
        self.r1=width*a;self.r2=width*h;self.r3=width*b;self.cache={}
        if self.slow_start:
            self.r1=self.r3=width*np.minimum(a,b)
        self.info=dict(kind=kind,labels=labels,width_fraction=width,preserves_original_first_geometric_velocity=self.slow_start,
              ambient_axis=self.e,terminal_source=self.x1,
              earliest_position=self.x0,terminal_target=self.y1,widths=[self.r1,self.r2,self.r3],
              minimum_selected_transverse_separation=sep,turn_axis=axis,turn_radians=angle,contraction=contraction,
              actual_initial_chord=float(np.linalg.norm(self.x0[1]-self.x0[0])) if len(labels)==2 else None,
              prescribed_terminal_chord=float(np.linalg.norm(self.y1[1]-self.y1[0])) if len(labels)==2 else None,
              prescribed_label_lower_in_length_units=.5*abs(np.linalg.norm(self.x0[1]-self.x0[0])-np.linalg.norm(self.y1[1]-self.y1[0])) if len(labels)==2 else None,
              all_time_interpolation_certified=False,initial_map_identity=True,complete_spatial_diffeomorphism=True)

    def targets(self,x,t):
        if t==0.:return self.x0.copy()
        swing=clock(t)**(2 if self.slow_start else 1)
        if self.kind=='diameter contraction':
            c=x.mean(axis=0)
            return c+(1.+swing*(self.ratio-1.))*(x-c)
        q=Rotation.from_rotvec(swing*self.angle*np.asarray(self.axis)).as_matrix()
        return sphere_positions(self.body,self.labels_on_sphere@q.T,self.path,t)

    def layers(self,t):
        if t in self.cache:return self.cache[t]
        x=label_positions(self.body,self.labels,self.path,t);y=self.targets(x,t)
        lift=self.x0@self.Q
        result=(Translation(self.P,x,(self.x0-x)@self.Q,self.r1),
                Translation(self.Q,lift,(y-x)@self.P,self.r2),
                Translation(self.P,y,(y-self.x0)@self.Q,self.r3))
        tip=x.copy()
        for v in result:tip=v.points(tip)
        back=tip.copy()
        for v in reversed(result):back=v.points(back,True)
        actual=dict(anchor_position_error=float(np.max(np.linalg.norm(tip-y,axis=1))),
                    anchor_inverse_error=float(np.max(np.linalg.norm(back-x,axis=1))),
                    projected_source_core_gap=float(np.min(nearest(x@self.P)-self.r1)),
                    projected_target_core_gap=float(np.min(nearest(y@self.P)-self.r3)))
        self.cache[t]=(result,actual);return result,actual

    def apply(self,Y,t,indices=()):
        if t==0.:return Y,dict(anchor_position_error=0.,anchor_inverse_error=0.,zero_phase_identity=True)
        block,info=self.layers(t);z=Y
        for v in block:z=v.apply(z)
        result=dict(info)
        if len(indices):
            ids=np.asarray(indices,int)
            r=float(np.max(abs(z[ids,1:]-Y[ids,1:])))
            result['actual_maximum_change_of_five_nonposition_jets_at_anchors']=r
            if t==1.:
                end=float(np.max(np.linalg.norm(z[ids,0]-self.y1,axis=1)))
                result['actual_terminal_interpolation_error']=end
                if end>1.e-7 or r>1.e-6:raise ArithmeticError('the positive endpoint plateau missed the prescribed physical position or jets')
        return z,result

class UnitSpeedBend:
    """Move a true diameter chord through prescribed longitudinal contraction with unit-speed axial fibres.

    The transverse tangent makes one full turn. This closes the transverse displacement at both
    terminal labels exactly even when the requested longitudinal compression is large.
    """
    def __init__(self,body,path,labels,contraction,width,orientation,hand,slow_start):
        self.kind='unit-speed contracted material chord';self.body=body;self.path=path;self.labels=labels
        self.width=float(width);self.rim=.012;self.hand=int(hand);self.slow_start=bool(slow_start)
        self.x0=label_positions(body,labels,path,0.);self.x1=label_positions(body,labels,path,1.)
        v=self.x1[1]-self.x1[0];self.L=float(np.linalg.norm(v));self.e=v/self.L
        d0=float(np.linalg.norm(self.x0[1]-self.x0[0]));self.ratio=contraction*d0/self.L
        a=np.eye(3)[np.argmin(abs(self.e))];a-=np.dot(a,self.e)*self.e;a/=np.linalg.norm(a)
        b=np.cross(self.e,a);self.v=np.cos(orientation)*a+np.sin(orientation)*b
        self.w=np.cross(self.e,self.v);self.I1=float(self.primitive(1.,1));self.I2=float(self.primitive(1.,2))
        square=(1.-self.ratio)/((1.+self.ratio)*self.I2)
        if not (0.<square<1. and 0.<self.width<.5-self.rim and self.hand in (-1,1)):
            raise ValueError('prescribed contraction lies outside the positive branch of the unit-speed world graph')
        self.limit=np.sqrt(square)
        midpoint=.5*(self.x1[0]+self.x1[1]);self.y1=midpoint+self.ratio*(self.x1-midpoint)
        self.info=dict(kind=self.kind,labels=self.labels,width_fraction=self.width,zero_density_end_rim=self.rim,
            source_diameter_chord=d0,terminal_donor_chord=self.L,terminal_contraction_factor=self.ratio,
            prescribed_terminal_chord=contraction*d0,original_terminal_positions=self.x1,terminal_targets=self.y1,
            prescribed_label_lower_in_length_units=.5*(1.-contraction)*d0,physical_axis=self.e,transverse_axis=self.v,
            hand=self.hand,orientation_radians=orientation,preserves_original_first_geometric_velocity=self.slow_start,
            full_time_analytic_minimum_positive_axial_speed=(1.-square)/(1.+square),
            analytic_whole_space_diffeomorphism=True,analytic_axial_fibre_speed=1.,exact_formula_for_all_true_labels=True,
            continuous_shell_metric_or_reach_verified=False)

    @staticmethod
    def ramp_integral(y,power):
        if power==1:return y**4*(2.5+y*(-3.+y))
        return y**7*(100./7.+y*(-75./2.+y*(115./3.+y*(-18.+y*36./11.))))

    def primitive(self,u,power):
        a=self.rim;d=self.width;left=np.clip((u-a)/d,0.,1.);right=np.clip((1.-a-u)/d,0.,1.)
        mid=np.clip(u-a-d,0.,1.-2*(a+d))
        return d*(self.ramp_integral(left,power)+self.ramp_integral(1.,power)-self.ramp_integral(right,power))+mid

    def density(self,u):
        right=u>.5
        z=np.clip((np.where(right,1.-u,u)-self.rim)/self.width,0.,1.)
        return clock(z),np.where(right,-1.,1.)*30.*z*z*(1.-z)**2/self.width

    def profiles(self,s,t):
        # The same increasing polynomial and primitives define positions and their two derivatives.
        lam=self.limit*clock(t)**(2 if self.slow_start else 1);a=lam*lam;total=1.+a*self.I2
        z=s/self.L;goal=total*z
        lo=np.zeros_like(z);hi=np.ones_like(z);u=np.clip(z,0.,1.)
        inside=(z>0.)&(z<1.)
        for _ in range(15):
            h,_=self.density(u);diff=u+a*self.primitive(u,2)-goal
            lo=np.where(diff<=0.,u,lo);hi=np.where(diff>=0.,u,hi)
            nxt=u-diff/(1.+a*h*h)
            u=np.where(inside,np.where((nxt>=lo)&(nxt<=hi),nxt,.5*(lo+hi)),u)
        # Outside the source segment both continuations are exact translations on open half-spaces.
        u=np.where(z<=0.,goal,np.where(z>=1.,goal-a*self.I2,u))
        H2=self.primitive(u,2);h,hu=self.density(u)
        residual=u+a*H2-goal
        if np.max(abs(residual))>5.e-12*max(1.,np.max(abs(goal))):
            raise ArithmeticError('unit-speed meridian inverse did not converge')
        den=1.+a*h*h
        k=(1.-a*h*h)/den;b=2.*lam*h/den
        ph=self.hand*2.*np.pi*self.primitive(u,1)/self.I1
        cp,sp=np.cos(ph),np.sin(ph)
        # At the endpoints 2*pi is exactly one geometric turn; remove the floating sine residual.
        exterior=(u<=self.rim)|(u>=1.-self.rim);cp=np.where(exterior,1.,cp);sp=np.where(exterior,0.,sp)
        radial=cp[:,None]*self.v+sp[:,None]*self.w;tangent=-sp[:,None]*self.v+cp[:,None]*self.w
        shift=self.L*a*(self.I2-2.*H2)/total
        scale=self.L*lam*self.I1/(self.hand*np.pi*total)
        offset=shift[:,None]*self.e+scale*(sp[:,None]*self.v+(1.-cp)[:,None]*self.w)
        first=(k-1.)[:,None]*self.e+b[:,None]*radial
        ku=-4.*a*h*hu/den**2;bu=2.*lam*hu*(1.-a*h*h)/den**2
        phiu=self.hand*2.*np.pi*h/self.I1
        second=(ku[:,None]*self.e+bu[:,None]*radial+(b*phiu)[:,None]*tangent)*(total/(self.L*den))[:,None]
        return offset,first,second,residual

    def apply(self,Y,t,indices=()):
        if t==0.:return Y,dict(anchor_position_error=0.,zero_phase_identity=True)
        s=(Y[:,0]-self.x1[0])@self.e;s1=Y[:,1:3]@self.e;s2=Y[:,3:]@self.e
        d,d1,d2,err=self.profiles(s,t)
        z=Y.copy();z[:,0]+=d;z[:,1:3]+=s1[:,:,None]*d1[:,None,:]
        z[:,3:]+=s2[:,:,None]*d1[:,None,:]
        for slot,(i,j) in enumerate(PAIRS,3):
            z[:,slot]+=(s1[:,i]*s1[:,j])[:,None]*d2
        info=dict(axial_inverse_residual=float(np.max(abs(err))),
                  unit_speed_error=float(np.max(abs(np.linalg.norm(d1+self.e,axis=1)-1.))),
                  maximum_local_world_second_derivative=float(np.max(np.linalg.norm(d2,axis=1))))
        if len(indices):
            ii=np.asarray(indices,int)
            info['actual_chord_length']=float(np.linalg.norm(z[ii[1],0]-z[ii[0],0]))
            if t==1.:
                gap=float(np.max(np.linalg.norm(z[ii,0]-self.y1,axis=1)));jets=float(np.max(abs(z[ii,1:]-Y[ii,1:])))
                if gap>1.e-7 or jets>1.e-6:raise ArithmeticError('unit-speed end translations missed their actual labels')
                info.update(actual_terminal_interpolation_error=gap,actual_maximum_change_of_five_nonposition_jets_at_anchors=jets)
        return z,info
