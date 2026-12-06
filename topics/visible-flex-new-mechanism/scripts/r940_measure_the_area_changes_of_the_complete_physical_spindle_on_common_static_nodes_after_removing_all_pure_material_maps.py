"""Measure actual spindle area changes on common static material nodes after removing each registered pure material pullback."""
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import json,sys,time

import numpy as np
from scipy.optimize import brentq
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as atlas
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion
import r939_restore_both_whole_time_spindle_corrections_in_their_true_common_material_coordinates_against_the_same_bounded_initial_metric as original
import r940_recover_the_whole_positive_speed_spindle_with_two_area_constrained_spline_speeds_at_the_corrected_middle_material_times as whole


def grams(f):
    return f['T']@f['T'].transpose(0,2,1)


def density(f):
    return np.linalg.norm(np.cross(f['T'][:,0],f['T'][:,1]),axis=1)


def det_difference(F,G):
    a,b,c=F[:,0,0],F[:,0,1],F[:,1,1]
    h,j,k=G[:,0,0],G[:,0,1],G[:,1,1]
    return (c+k)*(a-h)/2+(a+h)*(c-k)/2-(b+j)*(b-j)


class StaticNodes:
    def __init__(self,M):
        self.M=M
        self.original_atlas=atlas.compose
        self.original_motion=motion.Motion.eval
        self.raw_read=motion.stack_read
        self.seed=None
        self.native_calls=0

    def record(self,t,x,u):
        matrices=[];capture={}
        def traced_atlas(source,layers,x,u):
            q=self.original_atlas(source,layers,x,u)
            matrices.append(q['J']);return q
        def traced_motion(m,t,x,u,endpoint):
            a=motion.ease(t);w,wp,_=motion.window(x,*m.phase)
            d=a*(endpoint['phase']-np.pi/2)
            foot=u+a*np.pi/2+d*w
            capture['base']=(x.copy(),foot.copy())
            J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy();J[:,0,1]=d*wp
            matrices.append(J)
            with patch.object(atlas,'compose',self.original_atlas):
                return self.original_motion(m,t,x,u,endpoint)
        with patch.object(atlas,'compose',traced_atlas),patch.object(motion.Motion,'eval',traced_motion):
            F=self.M.eval(t,x,u,True)
        if len(capture)!=1 or not matrices:raise ArithmeticError("No common original physical chart")
        J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
        for D in matrices:J=D@J
        return F,*capture['base'],J

    def clear(self):self.seed=None

    def physical(self,t,x,u,second=True):
        if t==0:return self.M.eval(0.,x,u,second)
        def stripped_motion(m,t,x,u,p):
            if self.seed is None:
                with patch.object(atlas,'compose',self.original_atlas):
                    self.seed=(x.copy(),u.copy(),self.raw_read(m.world,x,u,m.chunk))
                self.native_calls+=len(x)
            a,b,raw=self.seed
            if not np.array_equal(x,a) or not np.array_equal(u,b):
                raise ArithmeticError("A retained lower material clock changed the source nodes")
            e=motion.ease(t)
            # Re-evaluate the physical h replacement, yaw and upper lift after dropping
            # the material phase. All subsequent physical maps receive their actual XYZ.
            return m.physical(raw,m.h0+e*(p['h']-m.h0),e*p['yaw'],e*p['lift'])
        def strip_layers(S,layers,x,u):return self.original_atlas(S,[],x,u)
        with patch.object(atlas,'compose',strip_layers),patch.object(motion.Motion,'eval',stripped_motion):
            return self.M.eval(t,x,u,second)


def fixtures(nodes,cfg):
    rng=np.random.default_rng(16836)
    x=np.r_[.0001,.0123,.047,.075,.966,.989, .99981,rng.uniform(.006,.994,19)]
    u=rng.uniform(0,2*np.pi,len(x));rec=[]
    for j in cfg['test_times']:
        t=nodes.M.ts[j]
        F,q,b,J=nodes.record(t,x,u)
        nodes.clear();other=nodes.physical(t,q,b,True)
        det=np.linalg.det(J)
        e=[np.max(abs(F['X']-other['X'])),np.max(abs(F['T']-J@other['T'])),
           np.max(abs(density(F)-det*density(other))),np.max(abs(F['N']-other['N']))]
        if np.min(det)<=0 or max(e)>1.5e-8:raise ArithmeticError(("Bare static node material composition audit",j,e,det.min()))
        rec.append(dict(index=j,points=len(x),errors=list(map(float,e)),minimum_signed_jacobian=float(np.min(det))))
    nodes.clear()
    return rec


def grid(op):
    radial=np.unique(np.r_[np.linspace(0,1,op['intervals']+1),op['breaks']])
    a,w=np.polynomial.legendre.leggauss(op['order'])
    width=np.diff(radial);x0=radial[:-1]+width/2
    xx=(x0[:,None]+width[:,None]*a[None,:]/2).ravel();ww=(width[:,None]*w[None,:]/2).ravel()
    na=op['angular'];uu=(np.arange(na)+op['angular_offset'])*(2*np.pi/na)
    return np.repeat(xx,na),np.tile(uu,len(xx)),np.repeat(ww*2*np.pi/na,na)


def new_root(z,mass,xi,delta,B):
    def area(c):
        db=c*B
        # At positive slopes, cofactor length = sqrt(Nz^2 + (1+db)^2 (1-Nz^2)).
        a=np.sqrt(1+db*(2+db)*xi)
        return float(np.sum(delta+mass*(db*(2+db)*xi)/(1+a),dtype=np.longdouble))
    left,right=-.16,.16
    if area(left)*area(right)>0:return None
    co=brentq(area,left,right,xtol=2e-14,rtol=2e-14)
    return dict(coefficient=float(co),residual=area(co),area_derivative=float(np.sum(mass*B*xi,dtype=np.longdouble)))


def main(cfg,src,out):
    tic=time.perf_counter()
    parent=json.loads((Path(__file__).resolve().parents[1]/cfg['parent_path']).read_text())
    M=whole.Movie(parent,src)
    # Check the precise lowest restored geometry. In this family the smooth full
    # horizontal correction follows the base motion. It has no additional inner inverse chart.
    current=M;found=None;seen=set()
    while id(current) not in seen:
        seen.add(id(current))
        if isinstance(current,original.RestoredMovie):found=current;break
        if not hasattr(current,'parent'):break
        current=current.parent
    if found is None or found.stage!='horizontal':raise ArithmeticError("A different physical base needs its material map audited")
    op=StaticNodes(M);check=fixtures(op,cfg)
    print('REGISTERED_STATIC_MATERIAL_AUDIT',json.dumps(check),flush=True)
    vals=[]
    for case in cfg['grids']:
        x,u,w=grid(case);arrays={j:dict(z=[],m=[],w=[],delta=[]) for j in cfg['integral_times']}
        zero_area=np.longdouble(0)
        for i in range(0,len(x),cfg['batch']):
            sl=slice(i,i+cfg['batch']);xx,aa=x[sl],u[sl];ww=w[sl].astype(np.longdouble)
            base=op.physical(0.,xx,aa,True);G0=grams(base).astype(np.longdouble);mass0=density(base).astype(np.longdouble)
            zero_area+=np.sum(ww*mass0,dtype=np.longdouble)
            op.clear()
            for j in cfg['integral_times']:
                f=op.physical(M.ts[j],xx,aa,True)
                mass=density(f).astype(np.longdouble);G=grams(f).astype(np.longdouble)
                delta=det_difference(G,G0)/(mass+mass0)
                if np.max(abs(delta-(mass-mass0)))>2e-11:raise ArithmeticError("Common-domain area difference identity failed")
                q=arrays[j];q['z'].extend(f['X'][:,2]);q['m'].extend(f['N'][:,2]);q['w'].extend(ww*mass);q['delta'].extend(ww*delta)
            op.clear()
        for j,tab in arrays.items():
            z,m,mass,delta=[np.array(tab[k]) for k in ('z','m','w','delta')]
            B=whole.initial.axial.profile(z,*cfg['root_band'])[0];xi=(1-m)*(1+m)
            if np.min(xi)<-1e-11:raise ArithmeticError("Nonunit normal")
            root=new_root(z,mass,xi,delta,B)
            report=dict(grid=case['label'],index=j,points=len(x),initial_single_annulus_area=float(zero_area),absolute_single_annulus_difference=float(delta.sum(dtype=np.longdouble)),
                   relative_to_initial_annulus=float(delta.sum(dtype=np.longdouble)/zero_area),upper_half_root=root)
            vals.append(report)
            np.savez_compressed(out/f"common-static-weights-{case['label']}-{j}.npz",x=x,u=u,height=z,normal_vertical=m,
                            quadrature_mass=np.asarray(mass,float),reference_mass=np.asarray(mass-delta,float),weighted_difference=np.asarray(delta,float))
            print('REGISTERED_STATIC_AREA_RULE',json.dumps(report),flush=True)
    summary=dict(seconds=time.perf_counter()-tic,native_positive_points=op.native_calls,fixture=check,area=vals)
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
