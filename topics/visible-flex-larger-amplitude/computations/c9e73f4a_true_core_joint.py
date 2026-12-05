"""Coupled shape and material correction on one positive-width genuine cylinder."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

import numpy as np
from c9e73f4a_conformal_exchange import emit,transfer,geometry,BASE_SHA,WARM_SHA
from c9e73f4a_harmonic_guide import Guide,spectrum
from c9e73f4a_knot_joint import GUIDE,STATE,survey
from c9e73f4a_true_core_world import Shoulder,CoreChart,PhysicalCore,fg
from c9e73f4a_metric_curvature import values,stations,project,curvature,walls
from c9e73f4a_core_metric_bound import certify,radius_interval
from c9e73f4a_core_conic import assemble,program
from c9e73f4a_core_geometry import Guard,screen

HARD='10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f'
FIELD='1c35704d2b1716241e0046c5b410c4f52c3b5e91420737151e6c02bdacad755c'
MIXED='c9cfd21b7e98c5e3d84849a149c7e5f7bcf892dc4241a3b4bbba5a9fd49012e3'


def check(path,digest):
    payload=path.read_bytes()
    if hashlib.sha256(payload).hexdigest()!=digest:raise ValueError('mismatched '+path.name)
    return payload


class Stream:
    def __init__(self,g,ch,pairs):
        self.g,self.ch,self.pairs=g,ch,np.array(sorted(pairs))
    @property
    def bank(self):
        t,u=fg.grid(self.g,self.ch,33)
        for i in range(0,len(t),3):
            yield fg.Bank(self.g,self.ch,t[i:i+3],u,True),slice(None)
        for i in range(0,len(self.pairs),8):
            p=self.pairs[i:i+8];tt,a=np.unique(p[:,0],return_inverse=True);uu,b=np.unique(p[:,1],return_inverse=True)
            yield fg.Bank(self.g,self.ch,tt,uu,True),a*len(uu)+b


def mixed_seed(g,source,warm,field,state,archive,original):
    from c9e73f4a_native_mixed_donor import NativeDonor,basis
    check(field,FIELD);check(state,MIXED)
    donor=NativeDonor(source,warm,field,state,nt=55,nq=49,levels=201)
    ch=CoreChart(g,archive);ch.guide=None;c=np.zeros_like(original)
    ts=np.unique(np.r_[np.linspace(0.,1.,180),archive.t[::3],np.linspace(0.,.02,7),np.linspace(.98,1.,7)])
    ts=ts[np.r_[True,np.diff(ts)>1e-10]]
    u=np.linspace(0.,np.pi/2,97);co=[]
    d=float(np.exp(.5*donor.E(0.))/ch.L)-1
    if abs(d)>=1:raise ArithmeticError('nonmonotone arclength regrading')
    def regrade(v):return v+d*np.sin(2*np.pi*v)/(2*np.pi)
    def slope(v):return 1+d*np.cos(2*np.pi*v)
    def inverse(v):
        x=np.array(v,dtype=float)
        for _ in range(5):x-=(regrade(x)-v)/slope(x)
        if max(abs(regrade(x)-v))>1e-13:raise ArithmeticError('bad radius regrading')
        return x
    for i in range(0,len(ts),8):
        t=ts[i:i+8];D=donor.at(t[:,None],u[None,:]);base=fg.Bank(g,ch,t,u).fields(c)
        co.append(np.stack([spectrum(regrade(1-D['v'])-base[0].reshape(len(t),-1),False,48),
                            spectrum(D['theta']-base[3].reshape(len(t),-1),True,48)],axis=1))
    guide=Guide(ts,np.concatenate(co),0.,False);ch=CoreChart(g,guide)
    v=stations(ch,5);B=values(ch,v,c)[5];x=inverse(v)
    A=np.exp(.5*donor.E(1-x))/slope(x)
    c[-ch.nr:]=np.linalg.lstsq(B,A-ch.L,rcond=1.e-12)[0]
    def R(v):
        x=1-inverse(v)
        return np.exp(.5*donor.G(x))/(1+basis(x,donor.nr)[0]@donor.hg)
    c,p=project(ch,c,R,13.45)
    return ch,c,guide,p


def save(out,label,g,ch,c,guide):
    path=out/(label+'.json')
    d=dict(physical_collar=HARD,base=BASE_SHA,warm=WARM_SHA,guide=guide,collar_native=g.base.pinned,
           return_native=g.base.H,fixed_flat_reference=ch.hard,gate_end=ch.transition,
           meridian_scale=ch.L,cap_rho=ch.rho,physical_arclength_radius_approximation=ch.fixed_radius,
           metric='direct_A_R_with_true_waist_arclength',metric_knots=ch.R.t.tolist(),shape=g.z.tolist(),
           shape_knots=g.sp.t.tolist(),shape_modes=g.modes,patch_fourier=g.base.release_coefficients.tolist(),coordinate_modes=len(ch.k)-1,
           material_knots=ch.V.t.tolist(),coordinates_and_fixed_metric=c.tolist())
    p=(json.dumps(d,separators=(',',':'))+'\n').encode();path.write_bytes(p)
    return hashlib.sha256(p).hexdigest()


def full_geometry(g):
    geo=geometry(g);geo.update(screen(g,geo['D_sample']));return geo


def uniform_core(ch,g,c):
    u=np.linspace(0.,np.pi/2,97);t=np.linspace(0.,g.base.pinned,5)
    bank=fg.Bank(g,ch,t,u);r=bank.evaluate(c)[1]
    if r['peak']>1e-10:raise ArithmeticError('hard physical core has strain')
    return r['peak']


def iterate(g,ch,c,m,geo,pairs,rad,steps,out,guide_hash,label,fixed=False):
    v=stations(ch,7);fine=stations(ch,59);n=g.dim
    for step in range(1,steps+1):
        r,J=assemble(Stream(g,ch,pairs),c);at=ch.nv+ch.nq
        emit('assembled_physical_coordinate_tensor',level=label,step=step,sites=len(r[0]),
             variables=J[0].shape[1],nnz=[m.nnz for m in J])
        trust=np.r_[np.full(g.ordinary,.0025),np.full(3,1.)]
        target=min(9.9990,max(9.984,geo['kD']-.0015))
        guard=Guard(g,geo,trust,target)
        P,h=walls(ch,v,c,13.63)
        emit('assembled_complete_geometry_walls',level=label,step=step,curvature_sites=len(guard.B),normal_chords=len(guard.phi))
        accepted=False
        for retry in range(3):
            pending=set()
            if hasattr(ch,'shape_strategy'):
                from functools import partial
                solve=partial(ch.shape_strategy,g,ch,c,retry)
            else:solve=program
            p,hist=solve(r,J,guard,trust*.55**retry,chart_limit=.006*.65**retry,
                frozen_from=at if fixed else None,profile_walls=None if fixed else (n+1+at,P,h))
            emit('whole_tensor_conic',stage_name=label,step=step,retry=retry,model=hist,unknowns=J[0].shape[1])
            if p is None:continue
            for alpha in (1.,.65,.38,.20,.10,.04):
                zz=g.z+alpha*p[:n];cc=c+alpha*p[n+1:]
                if fixed and not np.array_equal(cc[at:],c[at:]):raise ArithmeticError('fixed target moved')
                if np.max(abs(curvature(ch,fine,cc)))>=13.90:continue
                trial=Shoulder(g.base,g.modes,np.unique(g.sp.t),zz)
                radius=trial.radial_bound()
                if radius>=1:continue
                sg=geometry(trial)
                if hasattr(ch,'shape_strategy'):
                    from c9e73f4a_hierarchical_step import knot_geometry
                    sg=knot_geometry(trial,sg)
                if sg['kD']>target+.0003:guard.exchange(trial,sg,zz-g.z)
                if sg['kD']>9.99996 or sg['delta_over_D']<.200001:continue
                sm,add=survey(trial,ch,cc)
                if sm['peak']>=m['peak']-max(2e-13,m['peak']*1.e-6):
                    # Exchange genuinely moving off-grid Gram tips back into
                    # the material Jacobian before shrinking another model.
                    t,u=sm['worst_native']
                    for dt in (0.,-.00045,.00045):
                        for du in (0.,-.006,.006):
                            pending.add((float(np.clip(t+dt,0,1)),float(np.clip(u+du,0,np.pi/2))))
                    continue
                if min(sm[k] for k in ('det_min','v_t_min','angle_u_min','A_min','R_min'))<=.001:continue
                sg.update(screen(trial,sg['D_sample']))
                if sg['finite_ratio_upper']<.100001:continue
                try:cert=certify(ch,cc,rad)
                except ArithmeticError as e:
                    emit('unclosed_trial_reference',level=label,step=step,alpha=alpha,reason=str(e));continue
                refsha=save(out,label+str(step),trial,ch,cc,guide_hash)
                emit('actual_new_shoulder',step=step,level=label,alpha=alpha,Gram=sm,geometry=sg,
                     radial_multiplier_deviation_upper=str(radius),oriented_reference=cert,core_Gram=uniform_core(ch,trial,cc),state=refsha)
                g,c,m,geo,pairs=trial,cc,sm,sg,pairs|add;accepted=True;break
            if accepted:break
            if pending-pairs:
                emit('moving_metric_tips',level=label,iteration=step,new_sites=len(pending-pairs))
                pairs|=pending
                r,J=assemble(Stream(g,ch,pairs),c)
        if not accepted:
            emit('no_accepted_joint_step',level=label,step=step,Gram=m,geometry=geo);break
    return g,c,m,geo,pairs


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','guide','first','field','mixed','out'):p.add_argument(k,type=Path)
    p.add_argument('--steps',type=int,default=4)
    p.add_argument('--refine',type=int,default=2)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    orig=np.array(json.loads(check(args.first,STATE))['coordinates_and_fixed_metric'])
    doc=json.loads(check(args.collar,HARD));_,old=transfer(args.source,args.warm)
    arr=np.vectorize(Q,otypes=[object])
    pieces=[(Q(b['left']),Q(b['right']),arr(b['coefficients'])) for b in doc['pieces']]
    physical=PhysicalCore(old,pieces);g=Shoulder(physical,11)
    archive=Guide.read(args.guide,GUIDE);ch=CoreChart(g,archive)
    oldchart=fg.Chart(old,6,20,True,True)
    c,a=project(ch,orig,lambda v:oldchart.reference(v,ch.fixed_radius,orig,False)[0],13.45)
    h,b,other,report=mixed_seed(g,args.source,args.warm,args.field,args.mixed,archive,orig)
    # Both native input charts use the same union of guide stations in the
    # seed comparison and thereafter, independently of their spline dimensions.
    common=np.unique(np.r_[archive.t,other.t]);ch.guide.t=common;h.guide.t=common
    rad=radius_interval(pieces[0]);best=None
    for name,chart,coeff,gg,pro in [('harmonic',ch,c,archive,a),('mixed',h,b,other,report)]:
        m,pairs=survey(g,chart,coeff);cert=certify(chart,coeff,rad)
        gsha=GUIDE if name=='harmonic' else gg.save(args.out/(name+'-guide.json'))
        emit('actual_positive_cylinder_start',seed=name,sha=gsha,Gram=m,curvature=cert,
             core_peak=uniform_core(chart,g,coeff),projected=pro)
        if best is None or m['peak']<best[0]['peak']:best=m,pairs,chart,coeff,gsha
    m,pairs,ch,c,guide=best;geo=full_geometry(g)
    save(args.out,'selected-start',g,ch,c,guide)
    g,c,m,geo,pairs=iterate(g,ch,c,m,geo,pairs,rad,args.steps,args.out,guide,'design')
    fixed=save(args.out,'frozen-reference',g,ch,c,guide)
    emit('freeze_entire_reference',state=fixed,certified_reference=certify(ch,c,rad),
         finite_phases=fg.clock_probes(g,ch,c),geometry=geo,Gram=m)
    if args.refine:
        from c9e73f4a_core_nested import prolong
        g,ch,c=prolong(g,ch,c)
        m,pairs=survey(g,ch,c);geo=full_geometry(g)
        g,c,m,geo,pairs=iterate(g,ch,c,m,geo,pairs,rad,args.refine,args.out,guide,'refined',True)
        shifted,_=survey(g,ch,c,True)
        emit('actual_frozen_parameter_refinement',baseline=fixed,shifted_Gram=shifted,world=geo,
             finite_phases=fg.clock_probes(g,ch,c),end=save(args.out,'refined-final',g,ch,c,guide))


if __name__=='__main__':main()
