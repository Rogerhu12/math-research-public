"""R869 physical Cartesian height charts, integrated angular derivative and actual overlap costs."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261129_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import numpy as np
import positive_macro_lip_flow as signed_flow


def dot(x,y):
    return np.sum(x*y,axis=-1)


def norm(x):
    return np.sqrt(dot(x,x))


def unit_jet(j):
    u=j[...,1,:];speed=norm(u);T=u/speed[...,None]
    us=j[...,3,:];Ts=(us-dot(us,T)[...,None]*T)/speed[...,None]
    return T,Ts


def base_values(b):
    T,Ts=unit_jet(b);P=b[...,2,:];Ps=b[...,4,:]
    f=dot(T,P);fs=dot(Ts,P)+dot(T,Ps)
    w2=dot(P,P)-f*f
    return f,fs,w2,dot(P,Ps)-f*fs


def choices(j,b):
    return _material_formulas_v2.choices(base_values, np, unit_jet, j, b)


def chart(j,b,which,sign):
    return _material_formulas_v2.chart(base_values, dot, np, unit_jet, j, b, which, sign)


class Transport:
    def __init__(self,j,b,physical_l,weight,derivatives,edge):
        self.axis,self.previous,self.sign=choices(j,b)
        self.mask=np.broadcast_to(((physical_l>edge-1e-10)&(physical_l<.96-edge+1e-10))[:,None],self.axis.shape)
        self.switch=(self.axis!=self.previous)&self.mask
        self.weight=weight
        out,raw,good,err,flow,prev_raw,prev_good,gap=self.value(j,b)
        self.r=out
        valid=good&self.mask;crossing=self.switch&good&prev_good
        def maximum(arr,mask):
            if not np.any(mask):return None
            return float(np.max(arr[mask]))
        self.facts=dict(central_points=int(np.sum(self.mask)),
             axis_uses=[int(np.sum(self.mask&(self.axis==i))) for i in range(3)],
             unavailable_primary=int(np.sum(self.mask&~good)),minimum_signed_squared_chart_margin=float(np.min(raw[self.mask])),
             actual_height_chart_changes=int(np.sum(self.switch)),unavailable_previous_at_change=int(np.sum(self.switch&~prev_good)),
             maximum_normalized_actual_angular_vector_error=maximum(norm(err),valid),
             maximum_normalized_longitudinal_transport_components=[maximum(abs(flow[...,k]),valid) for k in range(2)],
             maximum_normalized_target_jump_at_chart_change=maximum(norm(gap),crossing),
             minimum_previous_squared_margin_at_change=float(np.min(prev_raw[self.switch])) if np.any(self.switch) else None)
        self.inputs=(j,b) if derivatives else None
        self.grads=None

    def linearize(self):
        return _material_formulas_v2.linearize(np, self)

    def value(self,j,b):
        return _material_formulas_v2.value(chart, np, self, j, b)

    def jvp(self,j,b):
        self.linearize()
        vec=np.stack((j[...,1:5,:],b[...,1:5,:]),axis=-3)
        return np.sum(self.grads*vec[...,None,:,:,:],axis=(-3,-2,-1))

    def vjp(self,y):
        return _material_formulas_v2.vjp(np, self, y)


class Local(signed_flow.Local):
    def __init__(self,j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight,physical_l,central_weight,edge):
        super().__init__(j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight)
        self.pre_cols=self.r.shape[-1]
        self.transport=Transport(j,b,physical_l,scale*central_weight,True,edge)
        self.r=np.concatenate((self.r,self.transport.r),axis=-1)

    def jvp(self,j,b):
        return np.concatenate((super().jvp(j,b),self.transport.jvp(j,b)),axis=-1)

    def vjp(self,y):
        j,b=super().vjp(y[...,:self.pre_cols])
        u,v=self.transport.vjp(y[...,self.pre_cols:])
        return j+u,b+v


def actual_physical_chart(j,part,x):
    import positive_macro_lip_shape as shape
    t=x if part==1 else 1-x
    l,lp,lpp=shape.clock(t)
    lp=lp if part==1 else -lp
    z=j.copy()
    z[...,1,:]=j[...,1,:]/lp[:,None,None]
    z[...,3,:]=(j[...,3,:]-lpp[:,None,None]*z[...,1,:])/lp[:,None,None]**2
    z[...,4,:]=j[...,4,:]/lp[:,None,None]
    return (z,l) if part==1 else (z[::-1],l[::-1])
