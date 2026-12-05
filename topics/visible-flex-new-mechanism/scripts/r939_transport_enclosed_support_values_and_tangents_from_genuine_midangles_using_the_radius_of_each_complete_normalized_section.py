"""Midangle anchors and full-arc Taylor enclosures for stationary donor sections."""
import numpy as np
from flint import arb
import r939_bound_the_true_native_center_inverse_by_lifting_straight_physical_paths_inside_certified_material_rectangles as lift
import r939_enclose_the_spindle_position_and_radius_at_a_prescribed_frozen_normal_by_direct_gauss_inversion_and_cosine_power_primitives as pole
import r939_tighten_the_actual_native_and_spindle_sections_at_their_stopped_heights_and_axes_before_resuming_only_unresolved_schur_cells as sharp
import r939_enclose_the_complete_signed_center_curvature_of_the_initial_wide_bridge_in_a_normalized_planar_section_frame as f
I=f.I;ar=f.ar

def pack(arr):
    return I(np.concatenate([np.atleast_1d(z.l) for z in arr]),np.concatenate([np.atleast_1d(z.h) for z in arr]))

def const(z,n):
    return I(np.full(n,z.l),np.full(n,z.h))

class TrueNative:
    def __init__(self,wide,old):
        self.old=old;self.inverse=lift.Lift(wide);self.inverse.cover=old.old.edges[[0,-1]]
        self.calls=0;self.ok=0
    def read(self,z,cp,sp):
        data=self.old(z,cp,sp);n=len(np.atleast_1d(z.l));idx=np.arange(n)
        def run(ids):
            phi=np.arctan2(sp.mid()[ids],cp.mid()[ids])
            nx=pack([ar.arbI(arb(float(a)).cos()) for a in phi])
            ny=pack([ar.arbI(arb(float(a)).sin()) for a in phi])
            cross=nx*sp[ids]-ny*cp[ids];dot=nx*cp[ids]+ny*sp[ids]
            if dot.l.min()<=0 or cross.absup().max()>.09:return
            dw=(I(cross.absup())*1.005).h
            try:H,valid=self.inverse.enclose(z[ids],phi,nx,ny,dw)
            except ArithmeticError:
                if len(ids)>4:
                    L=len(ids)//2;run(ids[:L]);run(ids[L:])
                return
            chosen=ids[valid]
            if len(chosen):
                v=sharp.intersect(data[chosen],H[valid]);data.l[chosen]=v.l;data.h[chosen]=v.h
                self.ok+=len(chosen)
        for j in range(0,n,256):run(idx[j:j+256])
        self.calls+=n
        return data
    __call__=read
    def tight_axis(self,z,axis):
        # A given physical height may be queried by many angular rectangles.
        zz,inv=np.unique(np.stack((z.l,z.h),axis=1),axis=0,return_inverse=True)
        q=I(zz[:,0],zz[:,1]);val=self.read(q,I(np.full(len(zz),1.-axis)),I(np.full(len(zz),float(axis))))
        return val[inv]

def anchors(n,bottom,upper,source,zl,zr,stop):
    angles=f.Angular(2*n);ids=2*np.arange(n)+1
    cp=angles.sectors.co[ids];sp=angles.sectors.si[ids]
    cap=pole.Points(source);rows=[]
    for side,table,z in ((0,bottom,I(zl)+I(stop)*.5),(1,cap,I(zr)-I(stop)*.5)):
        # The receiver is exactly symmetric in the two coordinate planes.
        # The original finite lower native source is treated on the whole circle.
        limit=n if side==0 else n//4;vals=[]
        for ax in (0,1):
            zz=const(z,1);c=I(np.array([1.-ax]));s=I(np.array([float(ax)]))
            vals.append((table.read(zz,c,s) if not side else table.section(zz,c,s))[0,0])
        ax,ay=[I(1)/q for q in vals];h=[];t=[]
        for first in range(0,limit,256):
            ix=slice(first,min(first+256,limit));c=cp[ix];s=sp[ix];zz=const(z,len(c.l))
            x,y=ax*c,ay*s;mag=f.length([x,y]);nx=x/mag;ny=y/mag
            H=table.read(zz,nx,ny) if not side else table.section(zz,nx,ny)
            h.append(mag*H[...,0]);u=-ax*s;v=ay*c
            t.append((nx*u+ny*v)*H[...,0]+(-ny*u+nx*v)*H[...,3])
        h=pack(h);t=pack(t)
        if side:
            h=pack([h,h[::-1],h,h[::-1]])
            t=pack([t,-t[::-1],t,-t[::-1]])
        rows.append((h,t))
    for j in range(3):
        g=f.rounded(cp,sp,j)
        rows.append((const(g[0],n) if g[0].l.ndim==0 else g[0],const(g[3],n) if g[3].l.ndim==0 else g[3]))
    return rows

def sector_arc(count,anchor,n,bottom,upper,zl,zr,stop):
    if count%n:raise ArithmeticError('Anchored sectors must nest')
    A=f.Angular(count);ids=np.arange(count);c,s=A.trig(ids)
    body=[];col=ids//(count//n)
    pos=f.ar.arbI(arb.pi()*2)*(I(ids)/count-(I(col)+.5)/n)
    end=pos+f.ar.arbI(arb.pi()*2)/count;dx=I(pos.l,end.h)
    h=[];t=[];r=[]
    for j in range(5):
        if j<2:
            tab,edge,sg=(bottom,zl,1) if j==0 else (upper,zr,-1)
            Y=f.normalized(tab,I(np.full(count,edge+sg*2.11*stop)),c,s,edge,sg,stop)
        else:Y=f.rounded(c,s,j-2)
        raw_h,raw_t,rho=[q if q.l.ndim else const(q,count) for q in (Y[0],Y[3],Y[5])]
        h0=anchor[j][0][col];t0=anchor[j][1][col]
        # The derivative bound must hold along the entire segment from
        # the base midpoint, including adjacent subcells at refined levels.
        h.append(raw_h);t.append(raw_t);r.append(rho)
    return c,s,h,t,r,dx,col

def tighten(arc,base_arc,anchor):
    c,s,h,t,r,dx,col=arc
    hh=[];tt=[]
    for i in range(5):
        D=base_arc[4][i][col]-base_arc[2][i][col]
        h0=anchor[i][0][col];t0=anchor[i][1][col]
        hh.append(sharp.intersect(h[i],h0+t0*dx+.5*D*dx.sq()))
        tt.append(sharp.intersect(t[i],t0+D*dx))
    return c,s,hh,tt,r
