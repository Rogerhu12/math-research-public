"""Recenter the accepted physical wide surface and localize new acceleration fields at both observed defects."""
from fractions import Fraction as Q
import numpy as np
import r938_separate_true_cylindrical_shape_from_its_two_material_labels_with_clamped_curvature_controls as space
cyl=space.cyl


class Windows:
    def __init__(self,definitions,odd,L,previous=None,z=None):
        self.blocks=[];start=0
        self.previous=previous;self.anchor=z
        for v in definitions:
            a,b=v['span']
            if not 0<=a<b<=1:raise ValueError('A local field must lie in the registered annulus')
            vals=list(space.channels(v['modes'],v.get('bump',0)))
            if odd and v.get('bump',0):raise ValueError('Even axial bumps may only enter an even physical field')
            if v.get('center') is not None:
                n=v['width_order'];size=max(len(vals[0]),n+1)
                vals=[np.pad(w,(0,size-len(w)),constant_values=Q(0)) for w in vals]
                raw=space.channels([0],n)[1]
                center=v['center']
                # Reflection of a shifted narrow even angular bump about both material mirrors.
                # Odd label fields use the difference of the two reflected copies.
                row=[w*space.rational((np.sin if odd else np.cos)(2*j*center)) for j,w in enumerate(raw)]
                vals.append(np.pad(np.asarray(row,dtype=object),(0,size-len(row)),constant_values=Q(0)))
            f=space.Family(v['knots'],v['reserves'],np.array(vals,dtype=object),odd,L*(b-a))
            self.blocks.append((a,b,f,slice(start,start+f.n)));start+=f.n
        self.n=start
    def field(self,x,p,z):
        out=self.previous.field(x,p,self.anchor) if self.previous is not None else np.zeros((6,*x.shape))
        for a,b,f,idx in self.blocks:
            t=(x-a)/(b-a);on=(t>=0)&(t<=1)
            if on.any():out[:,on]+=f.field(t[on],p[on],z[idx])
        return out
    def basis(self,x,p):
        out=np.zeros((6,*x.shape,self.n))
        for a,b,f,idx in self.blocks:
            t=(x-a)/(b-a);on=(t>=0)&(t<=1)
            if on.any():
                part=out[...,idx];part[:,on,:]=f.basis(t[on],p[on])
        return out
    def exact_bound(self,z,ds=0,du=0):
        # The sufficient triangle bound uses only the increments on each window.
        return sum(f.exact_bound(z[idx],ds,du)/(space.rational(b)-space.rational(a))**ds for a,b,f,idx in self.blocks)


class Recentered(space.Surface):
    def __init__(self,anchor,z,certificate,op):
        self.__dict__.update(anchor.__dict__);self.parent_surface=anchor;self.old_z=np.asarray(z)
        self.incoming=certificate
        self.F=[Windows(op['shape_windows'],False,self.L),
                Windows(op['latitude_windows'],False,self.L,anchor.F[1],z[anchor.parts[1]]),
                Windows(op['azimuth_windows'],True,self.L,anchor.F[2],z[anchor.parts[2]])]
        sizes=[0,*np.cumsum([f.n for f in self.F])];self.parts=[slice(a,b) for a,b in zip(sizes[:-1],sizes[1:],strict=True)]
        self.n=sizes[-1]

    def fixed(self,a,phi,field):
        src=self.parent_surface
        g=src.fixed(a,phi,field)
        if field!=2:return g
        h=src.F[0].field(a/self.L,phi,self.old_z[src.parts[0]])
        e=np.exp(g[0]);gp=cyl.chain(g,e,e,e)
        y=np.exp(-e);room=cyl.chain(gp,-np.expm1(-e),y,-y)
        c=cyl.multiply(h,room)
        # log1p keeps a gap far below one ulp in the original radius distinguishable.
        r=1+c[0];log=cyl.chain(c,np.log1p(c[0]),1/r,-1/r**2)
        d=gp-log
        if np.min(d[0])<=0:raise ValueError('Unresolved logarithmic room in the recovered world shape')
        return cyl.chain(d,np.log(d[0]),1/d[0],-1/d[0]**2)

    def room(self,z):
        sizes=[f.exact_bound(z[idx],ds=int(i==1),du=int(i==2)) for i,(f,idx) in enumerate(zip(self.F,self.parts,strict=True))]
        limits=[Q(1),Q(self.incoming['new_latitude_derivative_lower']),Q(self.incoming['new_azimuth_derivative_lower'])]
        return [m-v for m,v in zip(limits,sizes,strict=True)]
    def ordered(self,z):
        h,a,b=self.room(z);g=space.rational(self.parent_surface.cert['height_speed'])
        return dict(passed=bool(min(h,a,b)>0),horizontal_radius_ratio_lower=str(h),azimuth_u_lower=str(b),
                    meridian_register_derivative_lower=str(a),height_speed_lower=str(a*g),radius_exact=str(space.rational(self.radius)))
