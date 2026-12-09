"""Restore a real double-lid return, then vary its physical coefficients with the Dirichlet disk eliminated."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
import r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter as free
import r940_solve_the_double_lid_complete_world_and_radial_tensor_with_its_own_diameter_and_two_cap_clearance as pair
import r940_price_the_actual_outward_world_with_free_harmonic_disk_coordinates_and_differentiate_its_area_moments as disk


def state(ref,cfg,base,r,t):
    factory=pair.Caps
    if cfg.get('release_curved_birth'):
        from r940_release_the_actual_curved_birth_strip_of_the_nonround_high_excess_cap import ReleasedBirth
        factory=ReleasedBirth
    obj=factory(ref,r,t,cfg,base,(None,[]))
    obj.stored_base=base
    return obj


def geom(w,j,p,dirs,side,cfg):
    met=core.evaluate(j,w.r,w.ref.dh(w.r))
    P=j[:,0];S,N,A=side
    width=pair.widths(P,dirs,cfg['cube'])[0]
    D=float(width.max());rho=cfg['ratio']*D
    W=pair.pole(w.ref,p,A)[0]
    near=core.ball_defect(P,met['N'],S,N,rho)
    across=pair.cross_lids(P,met,rho,False)[0]
    focal=float(rho*abs(met['curv']).max())
    rep=dict(diameter=D,radius=rho,focal=focal,ball=float(near),cross_ball=float(across),
             macro_four_mark_at_prescribed_pole=float(W/D),height_floor=float(P[:,1].min()),
             rank=float(met['area'].min()))
    rep['defect']=max(0.,focal-cfg['safe_focal'])+max(0.,4*max(near,across)/rho-1.e-5)
    return met,rep


def intrinsic(mesh,count,m,inner,w,p,co,cfg,grad):
    F=w.evaluate(p,co)[:,1:3]
    ans=disk.functional(mesh,count,m,inner,F,grad,cfg['center_weight'],particle_gradient=grad)
    hp=ans[0] if grad else ans
    pole=hp['harmonic_pole']
    if pole is None or pole['roots']!=1:raise ArithmeticError('ambiguous material pole')
    r=float(pole['r']);theta=float(pole['theta'])
    test=state(w.ref,cfg,w.stored_base,np.array([max(r,1.e-12)]),np.array([theta]))
    at=test.evaluate(p,co)[0]
    B=float(np.hypot(at[0,0],at[0,2]))
    hp['harmonic_pole_horizontal_radius']=B
    if not grad:return hp
    _,L,radial_load=ans
    # The motion of the material pole in the source disk is its radial implicit
    # derivative. Mirror symmetry fixes its angular axis throughout these trials.
    def physical_load(L):
        dp=[np.einsum('nki,nki->',col[:,1:3],L) for col in w.columns(p)]
        dx=[np.sum(vals[:,1:3]*L[ids,:,axis]) for ids,axis,vals in w.soft]
        return np.r_[dp,dx]
    cart=np.array([at[0,0],0.,at[0,2]])/max(B,1.e-14)
    term=np.zeros((1,6,3));term[0,0]=cart
    direct=free.scatter(test,list(test.columns(p)),np.array([0]),term)[0]
    dB=direct+np.dot(at[1],cart)*physical_load(radial_load)
    return hp,physical_load(L),dB


def clock_mark(hp,g,side):
    B=hp['harmonic_pole_horizontal_radius']
    return (min(B,np.sqrt(2)*side[2])-np.sin(1/128)*B)/g['diameter']


def lifted_score(geo,hr,cfg):
    return (cfg['geometry_weight']*geo['defect']+np.sqrt(max(1.e-12,hr['merit']))
            +cfg['harmonic_macro_weight']*max(0.,cfg['harmonic_macro_target']-hr['registered_four_mark_ratio']))


def proposal(w,J,p,co,met,rep,hp,gradient,side,dirs,cfg,keep,trust,hB,mark_supports=None):
    cols=list(w.columns(p));k=len(cols)+len(co)
    rows=[];rhs=[]
    rho=rep['radius'];D=rep['diameter']
    def add(A,d,n,limit):
        A=np.atleast_2d(A);block=np.zeros((len(A),k+4));block[:,:k]=A;block[:,k]=d
        if n:block[:,k+n]=-1
        rows.append(block);rhs.append(np.broadcast_to(limit,len(A)).copy())
    vals=core.calc_values(met,rho)
    active=core.selected(vals,w.r,w.t,keep,90)
    for z in (2,3):
        i=active[z];K=core.row_kernels(met,i,z,rho)
        add(free.scatter(w,cols,i,K),vals[i,z]/D,1,cfg['safe_focal']-vals[i,z])
    S,N,A=side
    F,d,cut=free.pair_grad(w,cols,J,met,S,N,rho)
    if len(cut):add(F,d*cfg['ratio'],2,1.e-5-cut)
    _,close=pair.cross_lids(J[:,0],met,rho,True)
    for ii,jj,X,Y,dr,cut in close:
        add(free.scatter(w,cols,ii,X)+free.scatter(w,cols,jj,Y),dr*cfg['ratio'],2,1.e-5-cut)
    if mark_supports is None:
        B=hp['harmonic_pole_horizontal_radius'];fac=(1. if B<np.sqrt(2)*A else 0.)-np.sin(1/128)
        mc=clock_mark(hp,rep,side)
        add(-fac*hB/D,mc/D,3,mc-cfg['harmonic_macro_target'])
    else:
        for witness,dw in mark_supports:
            add(-dw/D,witness/D**2,3,witness/D-cfg['harmonic_macro_target'])
    width,i,j,u,v=pair.widths(J[:,0],dirs,cfg['cube'])
    pick=np.argsort(width)[-80:];F=np.zeros((len(pick),k))
    for idx,X in [(i[pick],u[pick]),(j[pick],v[pick])]:
        mv=idx>=0
        if not mv.any():continue
        K=np.zeros((mv.sum(),6,3));K[:,0]=X[mv]
        F[mv]+=free.scatter(w,cols,idx[mv],K)
    add(F,-1.,0,D-width[pick])
    # True linear loading from the two solved disk potentials. It has no target-metric parameters.
    obj=np.r_[gradient/(2*np.sqrt(max(1.e-12,hp['merit']))),0.,
              cfg['geometry_weight'],cfg['geometry_weight'],cfg['harmonic_macro_weight']]
    add(gradient,0.,0,max(.000015,.003*hp['merit']))
    bounds=[(-trust,trust)]*k+[(-.12,.12),(0.,None),(0.,None),(0.,None)]
    sol=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,
                method='highs',options={'time_limit':95})
    return (sol.x[:k] if sol.success else None),sol.message


def main():
    cp,refp,wp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    sha=hashlib.sha256(wp.read_bytes()).hexdigest()
    if sha!=cfg['world_sha']:raise ValueError('state')
    raw=np.load(wp);p=raw['pose'].copy();co=raw['coefficients'].copy()
    base=raw['base_coefficients'];ref=disk.FastProfile(refp,cfg['reference_parameters'])
    if len(p)==4:p=np.r_[p,0.]
    def geometry(grids):
        sets=[ref.bank(*spec) for spec in grids]
        sets.append((np.array([182/256,23/64,39/64,39/64]),np.pi*np.array([1.,1.,6/32,54/32])))
        r,t=(np.concatenate(a) for a in zip(*sets))
        return state(ref,cfg,base,r,t)
    def dtn(n,m):
        mesh,count=disk.polar_mesh(ref,n,m)
        return mesh,count,m,disk.inner_disk(m),state(ref,cfg,base,*mesh[:2])
    bank=geometry(cfg['geometry_banks']);hbank=dtn(*cfg['training_mesh'])
    dirs=pair.directions(cfg['cube']);side=pair.fixedside(240)
    truth=bank.evaluate(p,co);met,g=geom(bank,truth,p,dirs,side,cfg)
    keep=[set(range(len(truth)-4,len(truth))) for _ in range(4)]
    history=[];start=time.monotonic();trust=cfg['physical_trust']
    oldtarget=raw['tensor_coefficients'] if 'tensor_coefficients' in raw else np.empty((0,3))
    def save(report=None):
        np.savez_compressed(out/'actual-double-lid-on-the-intrinsic-harmonic-area-and-rolling-branch.npz',
                            pose=p,coefficients=co,base_coefficients=base,previous_tensor=oldtarget,
                            predecessor=sha,history=json.dumps(history),independent=json.dumps(report))
    for step in range(cfg['max_steps']):
        if time.monotonic()-start>cfg['direction_seconds']:break
        hp,dh,hB=intrinsic(*hbank,p,co,cfg,True)
        hp['registered_four_mark_ratio']=clock_mark(hp,g,side)
        score=lifted_score(g,hp,cfg)
        if step==0:print('RESTORED_PHYSICAL_INTRINSIC_DISK',sha,json.dumps(g),json.dumps(hp),flush=True)
        dx,msg=proposal(bank,truth,p,co,met,g,hp,dh,side,dirs,cfg,keep,trust,hB)
        if dx is None:
            print('INTRINSIC_LP_STATUS',msg,flush=True);break
        ok=False
        for line in range(12):
            a=.67**line;p2=p+a*dx[:5];co2=co+a*dx[5:]
            if min(p2[:2])<=.1:continue
            trial=bank.evaluate(p2,co2);mm,gg=geom(bank,trial,p2,dirs,side,cfg)
            vv=core.calc_values(mm,gg['radius'])
            for z in (2,3):keep[z].update(map(int,np.argpartition(vv[:,z],-25)[-25:]))
            if gg['height_floor']<=-.40 or gg['rank']<.04:continue
            if cfg['geometry_weight']*gg['defect']>score:continue
            hh=intrinsic(*hbank,p2,co2,cfg,False)
            hh['registered_four_mark_ratio']=clock_mark(hh,gg,side)
            if hh['registered_four_mark_ratio']<min(.30012,hp['registered_four_mark_ratio']-1.e-9):continue
            gain=score-lifted_score(gg,hh,cfg)
            if gain<=5.e-8 or hh['merit']>hp['merit']*1.012:continue
            estimated_pde=float(a*(dh@dx))
            history.append(dict(factor=a,box=trust,geometry=gg,harmonic=hh,loaded_first_variation=estimated_pde))
            p,co,met,g,truth=p2,co2,mm,gg,trial
            trust=min(cfg['physical_trust'],trust*(1.25 if a>.3 else .8));ok=True
            print('NEW_INTRINSIC_PHYSICAL_STEP',len(history),json.dumps(history[-1]),flush=True);save();break
        if not ok:
            trust*=.5
            if trust<.00015:break
    del hbank,bank,truth,met
    fine=geometry(cfg['independent_banks']);jets=fine.evaluate(p,co)
    _,gg=geom(fine,jets,p,dirs,pair.fixedside(320),cfg)
    del fine,jets
    hb=dtn(*cfg['independent_mesh']);hh=intrinsic(*hb,p,co,cfg,False)
    hh['registered_four_mark_ratio']=clock_mark(hh,gg,side)
    report=dict(geometry=gg,harmonic=hh)
    print('INDEPENDENT_INTRINSIC_AND_TWO_LID_GEOMETRY',len(history),json.dumps(report),flush=True)
    save(report)
if __name__=='__main__':
    main()
