"""Isolate inverse images of complete physical rectangles by path continuation."""
import numpy as np
import r939_isolate_the_actual_center_support_jets_of_frozen_native_sections_and_both_true_mirrors_by_a_preconditioned_material_box as root
I=root.I;ar=root.ar

class Lift(root.Inverse):
    def enclose(self,z,phi,nx,ny,angle_width):
        s,u,zt,zu,pt,pu,j=self.proposal(z,phi)
        (zz,n,*_),point=self.physical(I(s),I(u))
        cross=nx*n[...,1]-ny*n[...,0];cdot=nx*n[...,0]+ny*n[...,1]
        if np.min(cdot.l)<.99 or np.max(cross.absup())>1.e-3:
            raise ArithmeticError('The actual central direction needs a fresh numerical inverse')
        if np.any(zz.l<self.cover[0]) or np.any(zz.h>self.cover[1]):
            raise ArithmeticError('The starting point of a lifted path lies outside the certified complete normal chart')
        dz=I((zz-z).absup())
        # For |s| <= .001 the derivative of asin(s) is less than 1.00001.
        dp=I(cross.absup())*1.00001+I(angle_width)
        rs=ar.UP(1.5*(abs(pu/j)*dz.h+abs(zu/j)*dp.h)+4.e-9)
        ru=ar.UP(1.5*(abs(pt/j)*dz.h+abs(zt/j)*dp.h)+4.e-9)
        out=I(point.l.copy(),point.h.copy());valid=np.zeros(len(s),bool)
        for _ in range(5):
            ids=np.flatnonzero(~valid)
            if not len(ids):break
            xi=I(s[ids])+I(-rs[ids],rs[ids]);yi=I(u[ids])+I(-ru[ids],ru[ids])
            if xi.l.min()<self.w.grid[0] or xi.h.max()>self.w.grid[-1]:
                raise ArithmeticError('A material rectangle reaches outside the native source')
            (_,_,zs,zu,ps,pu),_=self.physical(xi,yi);det=zs*pu-zu*ps
            if np.any(det.l<=0):raise ArithmeticError('The enclosing material rectangle needs subdivision')
            ds=(I(pu.absup())*dz[ids]+I(zu.absup())*dp[ids])/det
            du=(I(ps.absup())*dz[ids]+I(zs.absup())*dp[ids])/det
            good=(ds.h<rs[ids])&(du.h<ru[ids]);yes=ids[good]
            if len(yes):
                sh=I(s[yes])+I(-ds.h[good],ds.h[good]);uh=I(u[yes])+I(-du.h[good],du.h[good])
                _,v=self.physical(sh,uh)
                out.l[yes]=v.l;out.h[yes]=v.h;valid[yes]=True
            bad=ids[~good]
            if len(bad):
                rs[bad]=np.maximum(rs[bad],ar.UP(1.4*ds.h[~good]+1e-10))
                ru[bad]=np.maximum(ru[bad],ar.UP(1.4*du.h[~good]+1e-10))
        return out,valid
