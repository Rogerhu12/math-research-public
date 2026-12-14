"""Physical signed-offset flow of R857 on the actual four-piece shell and its first variation."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261129_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import numpy as np
import ruled_closed_core as director
import wide_density_lip_contacts as contacts

RADIUS=.1422
OFFSETS=np.linspace(-RADIUS,RADIUS,9)
LAMBDA=1200.


def dot(a,b):
    return np.sum(a*b,axis=-1)


def latitude(t,alpha):
    return director.shared_latitude(director, t, alpha)


def direction(j,orientation):
    u=j[...,1,:];v=j[...,2,:];g=np.cross(u,v);a=np.linalg.norm(g,axis=-1)
    if np.min(a)<1.e-12:
        raise ArithmeticError("actual material frame singular in signed-flow measurement")
    return orientation*g/a[...,None],a


def sector(F,n,delta,alpha,height):
    return director.shared_sector(dot, latitude, F, n, delta, alpha, height)


def direction_value(er,h,x,y,n,lam):
    return director.shared_direction_value(dot, er, h, x, y, n, lam)


class Local(contacts.Local):
    def __init__(self,j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight):
        super().__init__(j,b,settings,scale,guide,old,late,extra)
        self.base_cols=self.r.shape[-1]
        n,area=direction(j,orientation)
        u=j[...,1,:];v=j[...,2,:]
        best=np.full(n.shape[:-1]+(2,),np.inf)
        self.grads=np.zeros(n.shape[:-1]+(2,3,3))
        for delta in OFFSETS:
            er,et,beta,bp,h,hp,x,y,R,A,B=sector(j[...,0,:],n,delta,alpha,height)
            for k,lam in enumerate((1.,16.)):
                value,X,size=direction_value(er,h,x,y,n,lam)
                gx=(n-value[...,None]*X)/size[...,None]
                dx=dot(gx,er)+h*gx[...,2];dy=lam*gx[...,2]
                tau=x*(dot(gx,et)+hp*gx[...,2])+dx*1.5*np.sin(beta)*bp-dy*R*hp
                gY=(dx-dy*h)[...,None]*er+(tau/R)[...,None]*et
                gY[...,2]+=dy
                gn=X+delta*gY;gn=orientation*(gn-dot(gn,n)[...,None]*n)/area[...,None]
                g=np.stack((gY,np.cross(v,gn),np.cross(gn,u)),axis=-2)
                take=value<best[...,k]
                self.grads[...,k,:,:]=np.where(take[...,None,None],g,self.grads[...,k,:,:])
                best[...,k]=np.minimum(best[...,k],value)
        self.flow_min=float(np.min(best[...,1]))
        self.flow_min_unit=float(np.min(best[...,0]))
        weights=weight*scale*np.array([.35,1.])
        self.grads*=(-weights*(best<.015))[...,None,None]
        self.r=np.concatenate((self.r,weights*np.maximum(.015-best,0.)),axis=-1)

    def jvp(self,j,b):
        grad=np.sum(self.grads*j[...,None,:3,:],axis=(-2,-1))
        return np.concatenate((super().jvp(j,b),grad),axis=-1)

    def vjp(self,y):
        j,b=super().vjp(y[...,:self.base_cols])
        j[...,:3,:]+=np.sum(self.grads*y[...,self.base_cols:,None,None],axis=-3)
        return j,b

def scan(j,alpha,height,xi,psi,piece):
    return _material_formulas_v2.scan(LAMBDA, OFFSETS, direction, direction_value, np, sector, j, alpha, height, xi, psi, piece)


def combine(left,right):
    return director.shared_combine(left, right)
