"""One fixed-material phase direction at an existing free-shell center."""
from copy import copy
import numpy as np
from scipy.linalg import cho_factor, cho_solve
import single_F5_material_direction_4f20805d as single
import amplitude_local_angular_order_4f20805d as angular
from free_shell_4f20805d import FreeShell
from q151_ritz import dot

require=single.require

def chord(old,chart,q,u,side,markers=False):
    def source(a):
        return np.asarray(old._geom.jets(chart,q,u,side=side,alpha=np.deg2rad(a),markers=markers),dtype=np.longdouble)
    center=source(60)
    # The same fixed cap mark occurs in all three physical fields. Its coefficient sums to zero.
    y=((source(55)-center)+(source(65)-center))*(np.longdouble('0.5')*old.scale*150/old._geom.height)
    return np.asarray(y,dtype=float)

class PhaseProbe(FreeShell):
    def sample(self,chart,q,u,side):
        view=self.legacy_parent.sample(chart,q,u,side)
        view.basis=copy(view.basis)
        view.basis.extra=[*view.basis.extra,chord(self.legacy_parent,chart,q,u,side)/self.chord_norm]
        view.size=self.size
        return view

def extend(old,x):
    new=copy(old)
    new.__class__=PhaseProbe
    new.legacy_parent=old
    new.s=copy(old.s)
    new.basis=copy(old.basis)
    g=old.grid
    delta=np.empty_like(g.y0)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            indices=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            for start in range(0,len(indices),16):
                ii=indices[start:start+16]
                delta[:,ii]=chord(old,chart,g.q[ii],g.u,side)
    new.chord_norm=float(np.sqrt(np.einsum('iruc,iruc,ru->',delta,delta,old.weights/old.area,optimize=True)))
    require(np.isfinite(new.chord_norm) and new.chord_norm>1e-11,'Material chord unavailable on original grid')
    new.basis.extra=[*old.basis.extra,delta/new.chord_norm]
    new.size=old.size+1
    new.s.basis,new.s.size=new.basis,new.size+2
    new.s.xrest=np.zeros(new.s.size)
    new.s._last=new._reference=None
    new.gauge=new.pose_rows(new.registration_weights,g.yr[0])
    new.observables=angular.material_rows(new)
    require(max(np.max(abs(new.gauge[:,:-1]-old.gauge)),np.max(abs(new.observables[:,:-1]-old.observables)))<1e-9,
            'Retained material frame or two-harmonic controls differ')
    embedded=np.r_[x,0.]
    checks=[]
    for chart,side,q,u,kind in single.probe_sets(old):
        view=new.sample(chart,q,u,side)
        exact=chord(old,chart,q,u,side,True)/new.chord_norm
        before=old.sample(chart,q,u,side).jets(x)
        def rel(v,w):
            return (np.max(abs(v-w),axis=(1,2,3))/np.maximum(1.,np.max(abs(w),axis=(1,2,3)))).tolist()
        checks.append(dict(chart=chart,side=side,nodes=kind,chord=rel(view.basis.extra[-1],exact),
                           retained=rel(view.jets(embedded),before)))
    require(max(max(t['chord']+t['retained']) for t in checks)<1e-7,'Material probe or retained field failed six-jet check')
    return new,dict(raw_native_jet_norm=new.chord_norm,checks=checks)

def orthogonal_direction(old,new,D,x,g):
    H=old.reference_stiffness()
    e=np.zeros(new.size)
    e[-1]=1.
    H_action=new.hessian_action(np.zeros(new.size))
    cross=H_action(e)
    old_rows=np.vstack((old.gauge,old.projected_equator(np.pi/3)[1]))
    new_rows=np.vstack((new.gauge,new.projected_equator(np.pi/3)[1]))
    row_scale=np.linalg.norm(old_rows,axis=1)
    require(np.all(row_scale>0),'Degenerate frame or material control')
    y,_,rank,_=np.linalg.lstsq(old_rows/row_scale[:,None],-new_rows[:,-1]/row_scale,rcond=None)
    require(rank==8,'Incomplete two-ring section and six-row gauge')
    gram=D.T@(H@D)
    gram=(gram+gram.T)*.5
    chol=cho_factor(gram,lower=True,check_finite=True)
    y-=D@cho_solve(chol,D.T@(H@y+cross[:-1]))
    direction=np.r_[y,1.]
    action=H_action(direction)
    value=float(direction@action)
    border=float(y@(H@y)+2*y@cross[:-1]+cross[-1])
    projected=D.T@action[:-1]
    leakage=float(projected@cho_solve(chol,projected))
    roundoff=float(128*np.finfo(float).eps*max(1.,np.linalg.norm(direction)*np.linalg.norm(action)))
    floor=abs(value-border)+max(0.,leakage)+roundoff
    info=dict(direct_native_curvature=value,border_native_curvature=border,metric_observed_error=floor,
              retained_leakage_squared=leakage,new_coordinate_identified=bool(np.isfinite(value) and value>32*floor))
    if not info['new_coordinate_identified']:
        return None,info
    direction/=np.sqrt(value)
    leftover=cho_solve(chol,projected/np.sqrt(value))
    errors=new_rows@direction
    gram_norm=float(direction@H_action(direction))
    dx=np.r_[x,0.]
    info.update(normalized_curvature=gram_norm,normalized_gauge_inf=float(max(abs(errors[:6]))),
                normalized_control_inf=float(max(abs(errors[6:]))),physical_C_S_variation=errors[-2:].tolist(),
                signed_original_gauge_inf=float(max(abs(new.gauge@dx))),new_last_coordinate=float(direction[-1]),
                finite_orthogonality_old_work_bound=float(np.linalg.norm(leftover)*np.linalg.norm(D.T@g)),
                orthogonality_inf=float(max(abs(projected))/np.sqrt(value)))
    require(max(abs(errors))<1e-8 and abs(gram_norm-1)<1e-5,'Natural normalization or material controls changed')
    return direction,info

def work(block,x,v,j0,steps):
    y=block.jets(x)
    dv=block.basis.apply(v)
    n,j,e,k=block.forms_at(y)
    wm,S=block.s.invariant(e,block.Cm)
    wb,B=block.s.invariant(k,block.Cb)
    p,q,r,s,t=y[1:]
    sv=[z[...,None] for z in S];bv=[z[...,None] for z in B]
    gn=bv[0]*r+2*bv[1]*s+bv[2]*t
    gc=(gn-dot(gn,n)[...,None]*n)/np.maximum(j,1e-18)[...,None]
    forces=(sv[0]*p+sv[1]*q+np.cross(q,gc),sv[1]*p+sv[2]*q+np.cross(gc,p),
            bv[0]*n,2*bv[1]*n,bv[2]*n)
    def contract(jets):
        return sum(float(np.sum(a*b)) for a,b in zip(forces,jets[1:],strict=True))
    # Accumulate true feasible trial energy *differences* locally before summing across panels.
    shifts=[];areas=[]
    for step in steps:
        _,jac,es,ks=block.forms_at(y+step*dv)
        em=block.s.invariant(es,block.Cm)[0];eb=block.s.invariant(ks,block.Cb)[0]
        shifts.append(float(np.sum(em-wm)+np.sum(eb-wb)))
        areas.append(float(np.min(jac/j0)))
    return np.r_[wm.sum(),wb.sum(),contract(dv),contract(block.basis.extra[-1]),shifts],np.array(areas)
