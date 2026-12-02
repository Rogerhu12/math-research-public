"""First measured cubic and conditional fifth on the bounded negative-turn reference.

The physical collar, cone and two smoothing strips are integrated on their
own true arclength intervals. One first-mode boundary zero selects one input;
every validation then keeps its duration and all geometric constants fixed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import r938_algebraic_canonical_cones_on_an_actual_cubic_material as ports
import r938_signed_first_preserving_fifth_on_three_returned_inverse_materials as signed


T = .8
WAIST = .005
EPS = 1e-6
BETA0 = np.arctan2(7.,24.)
BETASTAR = np.arctan2(4.,3.)
LIMIT = (BETASTAR-BETA0)/4.
# The integrated min-quadratic/constant core ends in a symmetric smooth taper.
TOTAL = 4*(.795-4/9)
SCALE = (np.pi/2-BETA0)/TOTAL


def step(x):
    x = np.clip(x,0.,1.)
    return x**3*(10.-15.*x+6.*x*x)


def profile(t):
    return 4*SCALE*min((1.5*t)**2,1.)*(1-step((t-.79)/.01))


def constant(k):
    return lambda u,y:k


def piece(initial,length,normal,label,tol):
    def rhs(u,y):
        p,z,beta,a,b,x = y
        sig = np.sin(beta)
        dx = sig/p**2
        n = normal(u,y)
        q = n*(p/sig)**3
        return length*np.array([-np.cos(beta),sig,-n,2*b*dx,2*q*a*dx,dx])
    sol=solve_ivp(rhs,(0.,1.),initial,rtol=tol,atol=.003*tol,
                  max_step=.10,method='DOP853',dense_output=True)
    if not sol.success:
        raise ValueError(label+': '+sol.message)
    return dict(label=label,length=length,normal=normal,state=sol.sol,end=sol.y[:,-1])


class Backbone:
    def __init__(self,tol):
        self.tol=tol
        self.base=[]
        y=np.array([1.,WAIST,np.pi/2,1.,0.,0.])
        for lo,hi in ((0.,2/3),(2/3,.79),(.79,T)):
            n=lambda u,v,lo=lo,hi=hi:profile(lo+(hi-lo)*u)
            block=piece(y,hi-lo,n,'slow positive entrance',tol)
            self.base.append(block)
            y=block['end']
        width=(y[0]-.35)/(24/25)
        cone=piece(y,width,constant(0.),'true cone to p=.35',tol)
        self.base.append(cone)
        entrance=piece(cone['end'],EPS,lambda u,y:-4*step(u),'smooth entrance to negative turn',tol)
        self.base.append(entrance)
        self.full=piece(entrance['end'],LIMIT,constant(-4.),'bounded negative turn',tol)

    def capped(self,length):
        if not 0<=length<=LIMIT:
            raise ValueError('negative-turn duration outside its physical bracket')
        f=length/LIMIT
        stopped=self.full['state'](f)
        core=self.base.copy()
        if length>0.:
            core.append(dict(label='fixed negative turn',length=length,normal=constant(-4.),
                             state=lambda u:self.full['state'](u*f),end=stopped))
        def n(u,y):
            t=step(u)
            return -4*(1-t)+t*np.sin(y[2])/y[0]
        core.append(piece(stopped,EPS,n,'smooth exit to the actual sphere',self.tol))
        return core

    def event(self,length):
        p,_,angle,a,b,_=self.full['state'](length/LIMIT)
        return b+(p/np.sin(angle)+.04)*a

    def final_robin(self,length):
        end=self.capped(length)[-1]['end']
        p,_,angle,a,b,_=end
        return 2*(b+(p/np.sin(angle))*a)

    def first_stop(self):
        # This scalar decreases in logarithmic form until the first zero
        # of the positive column. The theorem supplies a prezero stop;
        # use an ODE event on the existing dense main turn, just up to it.
        def stop(u,y):
            p,_,beta,a,b,_=y
            return b+(p/np.sin(beta)+.04)*a
        stop.terminal=True
        stop.direction=-1
        def rhs(t,y):
            p,z,beta,a,b,x=y
            sig=np.sin(beta);dx=sig/p**2
            return [-np.cos(beta),sig,4.,2*b*dx,-8*(p/sig)**3*a*dx,dx]
        res=solve_ivp(rhs,(0.,LIMIT),self.base[-1]['end'],rtol=self.tol,atol=.003*self.tol,
                      max_step=LIMIT/40,method='DOP853',events=stop)
        if not res.success or len(res.t_events[0])!=1:
            raise ValueError('the proven prezero negative bracket was not located')
        predicted=float(res.t_events[0][0])
        # Use the confirmed crossing on the saved dense backbone. Both
        # trajectories and their event mismatch remain visible.
        half=1e-5*LIMIT
        left,right=max(0.,predicted-half),min(LIMIT,predicted+half)
        root=brentq(self.event,left,right,xtol=5.e-15,rtol=1.e-14)
        return root,dict(event_prediction=predicted,dense_event=root,
                         dense_event_value=self.event(root),event_position_difference=predicted-root)


class Canonical:
    def __init__(self,core):
        p,z,angle,a,b,x=core[-1]['end']
        self.R=p/np.sin(angle)
        self.blocks=[]
        self.physical=core
        for block in core:
            def coeff(u,block=block,R=self.R):
                pos=block['state'](u)
                p=pos[0];sig=np.sin(pos[2])
                # s=R*x, q=Q/R^2. The physical coordinate x is never
                # confused with the unit-sphere normalized coordinate s.
                return R*block['length']*sig/p**2,block['normal'](u,pos)*(p/sig)**3/R**2
            self.blocks.append((None,coeff))

    def lens(self,delta):
        return np.zeros(1)


def audit(material,tol):
    def rhs(z,q):
        Y,V,a,b,Z=z
        return np.array([V,q*Y,2*b,2*q*a,1/Y**2])
    _,solutions=ports.true_step(material,np.zeros(1),rhs,np.array([1.,0.,1.,0.,0.]),tol,True)
    error=np.zeros(5);radius=0.;curv=1.;first_min=1.
    re=material.R
    for block,(_,coefficient,ode) in zip(material.physical,solutions,strict=True):
        for u in np.linspace(0.,1.,73):
            p,z,beta,a,b,x=block['state'](u)
            expected=np.array([1/p,1/(re*np.tan(beta)),a,b/re,(z-WAIST)*re])
            delta=abs(ode.sol(u)-expected)
            error=np.maximum(error,delta)
            first_min=min(first_min,a)
            curv=max(curv,abs(block['normal'](u,block['state'](u))),np.sin(beta)/p)
            radius=max(radius,np.hypot(p,z))
    p,z,beta,a,b,x=material.physical[-1]['end']
    pole=z+p*np.tan(beta/2)
    return dict(Y_V_a_b_Z_max_errors=error.tolist(),R=re,disk_angle=beta,physical_first_Robin=2*(b+re*a),
                canonical_first_Robin=2*(a+b/re),positive_first_sample_min=first_min,
                physical_sampled_D=2*max(radius,pole),physical_sampled_max_curvature=max(curv,1/re),
                p_end=p,z_end=z,pole_height=pole,cone_end=material.physical[3]['end'].tolist(),
                exact_initial_tube_lower=.25,proved_initial_D_upper=2.38)


def checkpoint(file,**arrays):
    temp=file.with_name('.'+file.name+'.tmp')
    with temp.open('wb') as stream:
        np.savez_compressed(stream,**arrays)
    temp.replace(file)
    data=file.read_bytes()
    return dict(name=file.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def jsonable(v):
    if isinstance(v,np.ndarray): return v.tolist()
    if isinstance(v,np.generic): return v.item()
    raise TypeError(type(v).__name__)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',required=True)
    p.add_argument('--state-dir',required=True)
    args=p.parse_args()
    outpath=Path(args.output);outpath.parent.mkdir(parents=True,exist_ok=True)
    states=Path(args.state_dir);states.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    out=dict(status='entered',fixed_source='new physical slow entrance and bounded negative turn',
             eps=EPS,waist=WAIST,raw_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             refinements=[],old_material_states_reused=0,new_finite_flex_proved=False)
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-start
        tmp=outpath.with_suffix('.tmp')
        tmp.write_text(json.dumps(out,default=jsonable,allow_nan=False)+'\n')
        tmp.replace(outpath)
    save()
    try:
        fine=Backbone(5e-13)
        base_blocks=fine.base+[fine.full]
        nodes=np.linspace(0.,1.,129)
        out['backbone_checkpoint']=checkpoint(states/'new_lens_untrimmed_backbone.npz',
            physical_p_z_beta_a_b_x=np.stack([v['state'](nodes) for v in base_blocks]),
            arclengths=[v['length'] for v in base_blocks],local_coordinates=nodes,
            max_negative_turn_arclength=LIMIT,eps=EPS,waist=WAIST)
        save()
        neg,event=fine.first_stop()
        out['bracket_before_root']=dict(negative_bracket=neg,event=event,
            endpoint_values=[fine.final_robin(0.),fine.final_robin(neg)])
        save()
        root=brentq(fine.final_robin,0.,neg,xtol=5e-15,rtol=1e-14)
        out['single_first_root']=dict(fixed_length=root,fixed_hex=float(root).hex(),negative_bracket=neg,
            endpoint_values=[fine.final_robin(0.),fine.final_robin(neg)],fixed_endpoint=fine.final_robin(root),
            event=event)
        save()
        old=ports.WAIST
        try:
            ports.WAIST=WAIST
            for tol,nu in ((6e-10,40),(1e-11,48),(5e-13,64)):
                source=fine if tol==5e-13 else Backbone(tol)
                core=source.capped(root)
                mat=Canonical(core)
                entry=dict(tol=tol,angular_points=nu,fixed_length_hex=float(root).hex(),
                           physical_audit=audit(mat,tol))
                out['refinements'].append(entry)
                check=entry['physical_audit']
                grid=np.linspace(0.,1.,129)
                coords=np.stack([b['state'](grid) for b in core])
                file=states/('new_slow_lens_'+str(nu)+'.npz')
                entry['geometry_checkpoint']=checkpoint(file,physical_p_z_beta_a_b_x=coords,local_coordinates=grid,
                    arclengths=[b['length'] for b in core],radius=mat.R,cut_length=root,
                    true_sphere_coordinate=check['disk_angle'],waist=WAIST,eps=EPS)
                save()
                low=ports.direct(mat,[0.],tol)
                entry['physical_lower']=low
                check=entry['physical_audit']
                entry['independent_comparison']=dict(
                    angle=low['regular_disk_angle']-check['disk_angle'],
                    R=1/low['chi']-check['R'],first=low['H2']-check['canonical_first_Robin'],
                    D=low['Dsample']-check['physical_sampled_D'],
                    max_curvature=low['curvsample']-check['physical_sampled_max_curvature'],
                    cubic_integral_difference=low['I3']-low['I3_annulus']-low['I3_disk'])
                h2_scale=1+2*abs(low['A2'])
                cubic_scale=1+abs(low['I3_annulus'])+abs(low['I3_disk'])
                entry['physical_first_screen']=bool(max(abs(low['H2']),abs(check['canonical_first_Robin']))<2e-8
                                                     and abs(low['H2'])/h2_scale<1e-8
                                                     and max(check['Y_V_a_b_Z_max_errors'])<1e-6)
                entry['cubic_residual_screen']=bool(abs(low['I3'])<1e-6 and abs(low['I3'])/cubic_scale<1e-8)
                save()
                if min(abs(low['H'+str(k)]) for k in (4,6,8,10))<=1e-8:
                    entry['upper_status']='held: another homogeneous polar column approaches zero'
                    save()
                    continue
                top=signed.all_upper(mat,low,tol,nu)
                entry['actual_upper']=top
                rr=top['true_third']['Robin']['2']
                entry['joint_lower_floating_screen']=bool(entry['physical_first_screen']
                    and entry['cubic_residual_screen'] and abs(rr)<1e-6)
                entry['upper_status']=('fifth reading after passing both floating lower screens'
                    if entry['joint_lower_floating_screen'] else 'conditional fifth; lower branch unresolved')
                entry['Wronskian_I3_plus_a1_Robin2']=low['I3']+low['A2']*rr
                save()
        finally:
            ports.WAIST=old
        out['joint_lower_screens_on_all_three_levels']=bool(
            len(out['refinements'])==3 and all(r.get('joint_lower_floating_screen') for r in out['refinements']))
        out['proved_fifth_jet']=False
        out['status']=('completed fixed-material cubic and conditional fifth measurements' if all('actual_upper' in r for r in out['refinements']) else 'completed lower measurements with held upper modes')
        save()
    except Exception as ex:
        out['status']='partial';out['stop']=f'{type(ex).__name__}: {ex}'
        save()
        raise


if __name__=='__main__':
    main()
