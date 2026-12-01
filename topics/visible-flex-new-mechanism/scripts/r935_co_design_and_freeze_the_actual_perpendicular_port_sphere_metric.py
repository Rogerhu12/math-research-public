"""Co-design a free rotating metric on the actual thick cut sphere; freeze and refine it."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import Sphere,FREE,PORT,R,D,MARKS
from r935_relative_grams_and_all_signed_rotations_of_the_perpendicular_disks import Mesh,readings,gram_rows
from r935_actual_pole_route_lengths_and_wide_spatial_ports_on_the_cut_sphere import PoleRoutes,proposals as wide_proposals


def native(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(str(type(o)))


def digest(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,default=native,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def joint(world,q,frozen,spec,mesh,need):
    G,grows=gram_rows(world,q,frozen,*spec,need)
    P,prows=readings(mesh,q,need)
    P['unregistered_support_separation_lower']=float(1-D-2*world.shifts(q))
    P['marked_rigid_identification']=bool(P['unregistered_support_separation_lower']>0)
    pole,pr=mesh.routes.read(q,need)
    P['two_pole']=pole
    P['positive_unlabelled_discrepancy_if_embedded_with_required_reach']=True
    return {**G,**P}, grows+prows+pr


def directions(q,data,world,iteration):
    allrows=[r for _,rows in data for r in rows]
    names=('gram','curvature','ball','pole')
    idx=np.array([names.index(r[0]) for r in allrows])
    v=np.array([r[1] for r in allrows]);A=np.stack([r[2] for r in allrows])
    n=len(q);k=world.m;freq=np.tile(np.r_[0.,np.repeat(np.arange(1,k+1),2)],world.n)
    scale=np.repeat(world.cfg['trust']/(1+.18*freq),3);Z=A*scale
    I=np.eye(n);total=world.cfg['step_one_norm']
    top=np.block([[Z,-np.eye(4)[idx],np.zeros((len(v),n))],
                  [I,np.zeros((n,4)),-I],[-I,np.zeros((n,4)),-I],
                  [np.zeros((1,n+4)),np.ones((1,n))]])
    rhs=np.r_[-v,np.zeros(2*n),total]
    if iteration%2:weights=np.array([1.,4.,9.,5.])
    else:weights=np.array([1.,8.,4.,8.])
    lp=linprog(np.r_[np.zeros(n),weights,np.full(n,.0002)],A_ub=top,b_ub=rhs,
               bounds=[(-1.,1.)]*n+[(0.,None)]*(n+4),method='highs',options={'time_limit':12})
    ret=[]
    if lp.x is not None:ret.append(('three-Gram and two-sided curved-body minimax',scale*lp.x[:n]))
    positive=np.maximum(v,0.)
    w=np.sqrt(weights[idx]/np.bincount(idx,minlength=3)[idx]);Aw=Z*w[:,None]
    target=-w*positive
    ls=np.linalg.solve(Aw.T@Aw+world.cfg['ridge']**2*I,Aw.T@target)
    ret.append(('joint clamped Cartesian least squares',scale*ls/max(1.,np.max(abs(ls)),np.sum(abs(ls))/total)))
    # Restore compression as well as stretch at individual matched labels.
    # These are exact finite polynomial displacement columns on both sides.
    for kind in (0,):
        sel=(idx==kind)&(v>0)
        if not np.any(sel):continue
        cov=Z[sel];r=v[sel];z=np.linalg.solve(cov.T@cov/len(cov)+.04*I,-cov.T@r/len(cov))
        ret.append(('spatial repair of longitude-dependent metric',scale*z/max(1.,np.max(abs(z)),np.sum(abs(z))/total)))
    return ret,dict(lp=lp.message,slacks=None if lp.x is None else lp.x[n:n+4].tolist())


def score(r):
    return (r['eta']+.18*r['rms']+4*r['two_pole']['ratio_violation']+12*max(r['k_tau']-1,0.)+
            16*max(-r['ball_squared_min']/(.1*r['D'])**2,0.)+
            9*max(0.,.3-r['material_over_D_interval'][1]))

def finite_physics(r):
    return (r['sampled_duplicate_labels']==0 and r['k_tau']<=1+1e-7 and
            r['ball_squared_min']>=-2e-9 and r['material_over_D_interval'][1]>=.30)


def main(cfg,out):
    t0=time.monotonic();costs={}
    def pay(name,fn):
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            c=costs.setdefault(name,[0,0]);c[0]+=1;c[1]+=time.perf_counter_ns()-t
    w=pay('initialize the actual physical sphere controls',lambda:Sphere(cfg))
    q=np.zeros(w.rank*3);frozen=None
    def write():
        doc.update(controls=q.tolist(),costs=costs)
        (out/'summary.json').write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
    specs=[(*z,cfg['training_phases']) for z in cfg['training']]
    meshes=[pay('actual closed training grid',lambda spec=s:Mesh(w,*spec[:3])) for s in specs]
    hs=(*cfg['validation'],cfg['validation_phases'])
    hm=pay('actual independent closed grid',lambda:Mesh(w,*hs[:3]))
    for mesh,degree in zip(meshes+[hm],cfg['pole_quadrature_degrees']):
        mesh.routes=pay('independent whole meridional profiles and third-point columns',
                        lambda n=degree:PoleRoutes(w,n))
    control_mesh=[(spec,mesh) for spec,mesh in zip(specs,meshes)]
    def read(x,fixed,s,m,der=False):
        key=(x.tobytes(),None if fixed is None else fixed.tobytes(),id(m),der)
        if key in cached:return cached[key]
        got=pay('full relative metric and complete all-angle finite cloud geometry with requested linearization',
                lambda:joint(w,x,fixed,s,m,der))
        if len(cached)>18:cached.clear()
        cached[key]=got;return got
    cached={}
    doc=dict(identity=cfg['identity'],material_family='perpendicular-cut unit sphere with actual parallel radius 1/3 and central saddle',
             inherited_steps=0,design=[],fixed=[],accepted_physical=0,qualified=False,continuous_fixed_metric_qualification=False)
    def peek(x):return {k:x[k] for k in ('eta','rms','k_tau','ball_squared_min','D','D_upper','material_over_D_interval')}
    doc['zero_independent']=read(q,None,hs,hm)[0]
    print('CUT_SPHERE_ZERO',peek(doc['zero_independent']),doc['zero_independent']['two_pole'],flush=True);write()
    wide=pay('fit full oblique-axis barrel and opposite-side spatial families',lambda:wide_proposals(w,cfg))
    seeds=[];choice=None;baseline=[read(q,None,s,m)[0] for s,m in control_mesh]
    base_score=max(score(r) for r in baseline);base_pole=max(r['two_pole']['ratio_violation'] for r in baseline)
    for tag,d in wide:
        for sc in cfg['wide_scales']:
            x=sc*d
            try:vals=[read(x,None,s,m)[0] for s,m in control_mesh]
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                seeds.append(dict(family=tag,scale=sc,exception=repr(ex)));continue
            state=max(score(r) for r in vals);debt=max(r['two_pole']['ratio_violation'] for r in vals)
            geom=all(finite_physics(r) for r in vals);dups=any(r['sampled_duplicate_labels'] for r in vals)
            seeds.append(dict(family=tag,scale=sc,score=state,finite_geometry=geom,
                              shift_upper=w.shifts(x),two_pole=[r['two_pole'] for r in vals],observations=[peek(r) for r in vals]))
            # A seed is a separate opening condition. Keep the zero body as the
            # proven geometric anchor even when a wide seed has finite debt.
            if dups or debt>=base_pole-.015:continue
            if state<base_score or (not geom and state<base_score+3.5 and debt<.66*base_pole):
                key=(0 if geom else 1,state)
                if choice is None or key<choice[0]:choice=(key,x.copy(),len(seeds)-1)
    doc['wide_spatial_seeds']=seeds;doc['selected_wide_seed']=None
    if choice is not None:
        _,q,idx=choice;doc['selected_wide_seed']=idx;doc['initial_wide_controls']=q.tolist()
    print('CUT_SPHERE_WIDE',len(seeds),doc['selected_wide_seed'],
          None if choice is None else seeds[choice[2]],flush=True);write()
    for stage,num in [('design',cfg['design_steps']),('fixed',cfg['fixed_steps'])]:
        if stage=='fixed':
            frozen=q.copy()
            desc=dict(identity='rotational Gram cubature of the retained perpendicular-cut sphere',schema=1,
                      fixed_shape_coefficients_hex=[float(x).hex() for x in frozen],
                      angular_rule=cfg['metric_angles'],radial_basis=cfg['radial_controls'],angular_modes=cfg['angular_harmonics'],
                      geometry_version=cfg['geometry_version'],lower_cap='actual marked metric on its full disk and adjoining planar open ring')
            doc['reference']={'descriptor':desc,'sha256':digest(desc)};write()
        for e in range(num):
            if time.monotonic()-t0>cfg['seconds']-cfg['reserve']:break
            start=[read(q,frozen,s,m,True) for s,m in control_mesh]
            tries,info=pay('joint finite spatial trial directions',lambda:directions(q,start,w,e))
            baseline=[r for r,_ in start];record=dict(base=baseline,model=info,trials=[]);doc[stage].append(record)
            ok=False
            for method,d in tries:
                for scale in cfg['scales']:
                    x=q+scale*d
                    if np.max(abs(x-q))<1e-12:continue
                    try:actual=[read(x,frozen,s,m)[0] for s,m in control_mesh]
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                        record['trials'].append(dict(method=method,scale=scale,error=repr(ex)));continue
                    feasible=all(finite_physics(r) for r in actual)
                    base_phys=all(finite_physics(r) for r in baseline)
                    physical_progress=all(r['sampled_duplicate_labels']==0 and
                              r['material_over_D_interval'][1]>=.30 and
                              r['k_tau']<=max(1.,b['k_tau'])+.015 and
                              r['ball_squared_min']>=min(0.,b['ball_squared_min'])-.0003
                              for r,b in zip(actual,baseline))
                    ok=(feasible or (not base_phys and physical_progress)) and all(score(r)<score(b)-1e-7 for r,b in zip(actual,baseline))
                    record['trials'].append(dict(method=method,scale=scale,actual=[peek(r) for r in actual],
                                                 finite_geometry_and_amplitude=feasible,accepted=ok))
                    if ok:
                        q=x;doc['accepted_physical']+=1;record['accepted_controls']=q.tolist();break
                if ok:break
            print('CUT_SPHERE_STEP',stage,e,ok,[peek(r) for r in (actual if ok else baseline)],flush=True);write()
            if not ok:break
    doc['independent']=read(q,frozen,hs,hm)[0]
    # The two disks are outside the free tensor search. Check their actual
    # physical angular and radial tangents against the prescribed hard metric.
    phard=2*np.pi*(np.arange(51)+.267)/51
    uh=np.r_[np.linspace(.018,FREE,18),np.linspace(np.pi-FREE,np.pi-.018,18)]
    U,H=np.meshgrid(uh,phard,indexing='ij')
    for x,y,rad,h,ex in MARKS:
        U=np.r_[U.ravel(),np.pi-np.arcsin(np.hypot(x,y))]
        H=np.r_[H.ravel(),np.arctan2(y,x)]
    def hard_metric():
        zero=np.zeros_like(q);T=w.six(U,H,zero,0.)[:,1:3];M=T@T.swapaxes(1,2)
        L=np.linalg.inv(np.linalg.cholesky(M))
        vals=[]
        for phase in cfg['validation_phases']:
            T=w.six(U,H,q,phase)[:,1:3];V=L@T
            vals.append(float(np.max(abs(np.linalg.eigvalsh(V@V.swapaxes(1,2))-1))))
        return vals
    doc['both_hard_disks_independent_relative_gram']=pay('two full hard disk gauges and their actual fixed marks',hard_metric)
    doc['all_phase_port_jet_debit']=[]
    # Hard labels are compared with the actual zero-control Cartesian
    # derivatives at each of the same phase and material coordinates.
    for phase in [0.,.61*np.pi,np.pi,1.41*np.pi]:
        p=np.linspace(0,2*np.pi,83,endpoint=False);u=np.r_[np.full(len(p),FREE),np.full(len(p),np.pi-FREE)]
        pp=np.tile(p,2)
        debt=pay('compare all hard-port Cartesian two-jets',
                 lambda:np.max(abs(w.six(u,pp,q,phase)-w.six(u,pp,np.zeros_like(q),phase)),axis=(0,2)))
        doc['all_phase_port_jet_debit'].append(debt.tolist())
    # A genuine common labeled triangular sphere, including both single poles.
    ny,nphi=cfg['output_grid'];u=np.arange(1,ny)*np.pi/ny;p=np.arange(nphi)*2*np.pi/nphi
    U,P=np.meshgrid(u,p,indexing='ij');U=np.r_[0.,U.ravel(),np.pi];P=np.r_[0.,P.ravel(),0.]
    faces=[]
    for j in range(nphi):faces.append((0,1+j,1+(j+1)%nphi))
    for i in range(ny-2):
        for j in range(nphi):
            a=1+i*nphi+j;b=1+i*nphi+(j+1)%nphi
            faces.extend(((a,a+nphi,b),(b,a+nphi,b+nphi)))
    for j in range(nphi):faces.append((len(U)-1,1+(ny-2)*nphi+(j+1)%nphi,1+(ny-2)*nphi+j))
    xyz=pay('write three complete matched material phase meshes',
            lambda:np.stack([w.six(U,P,q,b)[:,0] for b in (0.,np.pi/2,np.pi)]))
    np.savez_compressed(out/'matched-shells.npz',xyz=xyz,triangles=np.array(faces),u=U,p=P)
    write();print('CUT_SPHERE_FINAL',doc['reference']['sha256'],doc['accepted_physical'],sum(v[0] for v in costs.values()),
                  sum(v[1] for v in costs.values()),peek(doc['independent']),doc['independent']['curvature_label'],
                  doc['independent']['ball_pair'],doc['independent']['two_pole'],doc['all_phase_port_jet_debit'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('config','output'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();a.output.mkdir(parents=True,exist_ok=True);main(json.loads(a.config.read_text()),a.output)
