"""Restore the actual returned torus, release both endpoint affinities, and move physical contacts."""
import hashlib
from collections import OrderedDict
import json
import time
from pathlib import Path

import numpy as np
import r940_measure_the_complete_affine_gram_response_spaces_of_two_physical_torus_phases_and_differentiate_their_principal_angle as angles
import r940_differentiate_the_all_phase_common_tensor_obstruction_after_eliminating_every_global_affinity_of_the_closed_torus as all_affine
import r940_move_the_torus_outside_the_projective_class_with_a_globally_invertible_quadratic_world_field_and_true_second_derivatives as quadratic
import r940_relabel_a_whole_periodic_torus_with_the_all_phase_affine_orthogonal_tangent_stress_and_all_displacement_witnesses_anchored as material
import r940_realize_an_entire_family_of_projective_denominator_deformations_of_a_thick_torus_and_its_two_world_derivatives as projective

import r940_fit_a_single_full_spatial_metric_and_true_phase_affinities_on_the_registered_torus_with_all_time_reach_transport as src
import r940_build_directional_focal_chord_initial_diameter_and_two_moving_endpoint_constraints_for_affine_surface_deformations as direct


old,chart=src.old,src.chart
END,MARK=src.END,src.MARK
aff=src.affine


class CachedShape:
    def __init__(self,shape):
        self.shape=shape;self.cache=OrderedDict();self.bytes=0
    def six(self,t,x):
        # Repeated affine proposals evaluate the same underlying physical
        # field at the same material grid. Only identical grids may be reused.
        if len(x)<60:return self.shape.six(t,x)
        key=(float(t),x.shape,x.dtype.str,hashlib.blake2s(np.ascontiguousarray(x).view(np.uint8),digest_size=16).digest())
        if key in self.cache:
            a=self.cache.pop(key);self.cache[key]=a
            return a
        a=self.shape.six(t,x)
        a.flags.writeable=False
        self.bytes+=a.nbytes;self.cache[key]=a
        while self.bytes>850_000_000:
            _,oldest=self.cache.popitem(last=False);self.bytes-=oldest.nbytes
        return a


class Affinity:
    def __init__(self,shape,knots,controls):
        self.shape=shape
        self.knots=np.asarray(knots);self.controls=np.asarray(controls)
    def six(self,t,x):
        b=aff.time_basis(self.knots,np.array([t]))[0]
        return self.shape.six(t,x)@aff.roots(np.einsum('t,tij->ij',b,self.controls))


def frozen(coeff):
    metric=object.__new__(src.source.prior.spinjob.spin.FrozenChart)
    metric.c=coeff
    metric.n,metric.m=coeff.shape[:2]
    metric.ku=2*np.pi*np.fft.fftfreq(metric.n)*metric.n
    metric.kv=2*np.pi*np.fft.fftfreq(metric.m)*metric.m
    def H(x):
        z=metric.eval(x)[0]
        return z@z.swapaxes(-1,-2)
    return H


def restore():
    base,H,replayed,ancestor,support,weights=src.read_parent()
    paths=list(Path('saved-registered-inputs').rglob('complete-torus-world-affinities-and-one-free-analytic-two-dimensional-metric.npz'))
    audits=list(Path('saved-registered-inputs').rglob('physical-repair-register-for-the-fourteenth-torus.json'))
    if len(audits)!=1:raise RuntimeError('expected the repair ledger from the actual parent')
    audit=json.loads(audits[0].read_text())
    if not paths:
        if audit['accepted'] is not None:raise RuntimeError('missing accepted affine parent')
        return base,H,support,weights,audit,dict(input='raw fourteen, preceding family did not repair')
    if len(paths)!=1:raise RuntimeError('duplicate affine parent')
    d=np.load(paths[0])
    a,b,c,e=d['repair_coefficients']
    base=src.repair.Cap(base,ancestor,END,a,b,c);base.growth_width=e
    base=src.origin.Origin(base,d['origin_knots'],d['origin_controls'],aff.time_basis)
    base=Affinity(base,d['knot_time'],d['P']);err=[]
    ids=np.arange(27,96*32,158);x=chart.grid(96,32)[ids]
    for n in (0,17,33,47):
        w=base.six(d['phase'][n],x)
        err.append(abs(w-d['six'][n].reshape(-1,6,3)[ids]).max(axis=(0,2)).tolist())
    if np.max(err)>4e-7:raise ArithmeticError(('full world coefficient replay',err))
    return base,frozen(d['common_log_cholesky']),d['witness'],d['weights'],audit,dict(input='actual affine parent',replay=err)


def geometry(shape,x,t,support,w,ext_n=3):
    W=old.sample(shape,x,t)
    D,dc=src.repair.diameter(shape,W[0,:,0],x)
    r,ix=src.repair.focal_rows(W)
    foc=src.repair.local_extrema(shape,x,t,r,ix,number=ext_n)
    first=src.repair.initial_focal(shape,W[0],x)
    mm=old.sample(shape,MARK,[0,END])
    g=old.true_geo(W,mm)
    mt=old.sample(shape,support,[0,END])[:,:,0]
    m=src.source.response.pose_price(*mt,w,True)[0]
    D=max(D,g['diameters'][0]);rtrue=min(foc[0][0],first[0][0],g['focal'],*g['radii'])
    return dict(diameter=D,diameter_candidates=dc,focal_extrema=foc,initial_focal=first,
        all_O3=float(m),focal=g['focal'],rolling=g['radii'],dat=g['diameters'],
        dynamic_margin=float(rtrue-.1*D),marked_margin=float(m-.3*D))


def prep_geometric_rows(shape,gt,x,anchor,audit,r,quota):
    records=[];macro=np.asarray(anchor)
    diag=shape.six(0,x)
    drows=direct.diameter_rows(diag[:,0],38)
    for a,b,c,d,e in audit['original']['diameter_witnesses']['refined']:
        z=shape.six(0,np.array([[b,c],[d,e]])%1)[:,0]
        v=z[0]-z[1];drows.append((-1,-1,v,float(np.linalg.norm(v))))
    for tm in gt:
        # Include the actual held continuous-time optimized focal witnesses.
        u=x
        if len(macro):
            ext=macro[abs(macro[:,1]-tm)<.0012,2:4]
            if len(ext):u=np.vstack([x,ext%1])
        W=shape.six(tm,u)
        rec=direct.geometry_rows(W,r,None,quota)
        records.append(rec)
    return records,drows


def relative(E,knots,C,t):
    g=src.transformed(E,knots,C,t)
    e=np.linalg.eigvalsh(g)
    return float(abs(e-1).max()),float(np.sqrt(np.mean(np.log(e)**2)))


def validation(E,times,knots,ctrl):
    train=np.unique(np.r_[np.arange(0,len(times),3),len(times)-1])
    hc,_,_=src.local_center(E[train],knots,ctrl,times[train],True)
    L=np.linalg.inv(np.linalg.cholesky(hc))
    G=src.transformed(E,knots,ctrl,times)
    e=np.linalg.eigvalsh(L[None]@G@L.swapaxes(1,2)[None])
    return float(abs(e-1).max()),float(np.sqrt(np.mean(np.log(e)**2)))


def certified_relative_maps(P,Q,marks,modes):
    from fractions import Fraction as F
    pcert=[]
    for a in P:
        v=[[F.from_float(float(a[i,j])) for j in range(3)] for i in range(3)]
        d2=v[0][0]*v[1][1]-v[0][1]*v[1][0]
        d3=sum(v[0][i]*(v[1][(i+1)%3]*v[2][(i+2)%3]-v[1][(i+2)%3]*v[2][(i+1)%3]) for i in range(3))
        if min(v[0][0],d2,d3)<=0:raise ArithmeticError('singular phasewise world affinity')
        pcert.append(min(v[0][0],d2,d3))
    # Rational bounds valid uniformly for every convex interpolation of knots.
    q=max(sum(abs(F.from_float(float(v))) for v in x.flat) for x in Q)
    freq=[0,*np.repeat(np.sum(abs(modes.freq),axis=1),2).tolist()]
    bound=max(F(44,7)*sum(sum(abs(F.from_float(float(v))) for v in c)*(int(k)+3*len(modes.marks))
              for k,c in zip(freq,x)) for x in marks)
    if 8*q>=1 or bound>=1:raise ArithmeticError('uncertified full-world or torus chart injectivity')
    return dict(all_affinity_controls=len(P),minimum_affine_leading_minor=str(min(pcert)),
        quadratic_world_lipschitz_upper=str(8*q),marked_chart_lipschitz_upper=str(bound))


def main():
    tic=time.monotonic()
    shape,H,support,w,audit,receipt=restore()
    shape=CachedShape(shape)
    probes=(chart.grid(113,47)+[.251/113,.313/47])%1
    base=geometry(shape,probes,np.linspace(0,END,65),support,w)
    focal=np.array(base['focal_extrema']+list(audit['original']['local']))
    spacing=np.linspace(0,END,21)
    gt=np.unique(np.r_[spacing,focal[:,1],0.])
    # Select a single physical gauge; only initial true diameter is constrained.
    Dbar=base['diameter']+.00006;r=.1*Dbar+.000012
    print('RESTORED',receipt,base,'fixed gauge',Dbar,r,flush=True)
    knots=np.linspace(0,END,13);I=np.eye(3)
    gx=(chart.grid(83,39)+[.21/83,.37/39])%1
    geom,drows=prep_geometric_rows(shape,gt,gx,focal,audit,r,7)
    mx=np.vstack([chart.grid(73,35),support])
    M=old.sample(shape,mx,[0,END])[:,:,0]
    ids,w,macro0=src.source.response.witness(*M,np.array([len(mx)-2,len(mx)-1]))
    support=mx[ids];mark=(M[0,ids],M[1,ids],w)
    x=np.vstack([chart.grid(69,33),support,
        [[.12293985,.44726230],[.19548062,.36210169],[.50757851,.55123529],[.18470992,.75333898]]])
    t=np.unique(np.r_[np.linspace(0,END,37),knots])
    E=src.field_tables(shape,H,x,t)
    ctrl=np.repeat(I[None],len(knots),axis=0)
    _,score,_=src.local_center(E,knots,ctrl,t,True)
    valid_x=(chart.grid(95,43)[::4]+[.413/95,.579/43])%1
    valid_t=np.linspace(0,END,77)
    VE=src.field_tables(shape,H,valid_x,valid_t)
    best_check,best_rms=validation(VE,valid_t,knots,ctrl)
    start_check=best_check
    start=float(score.max());best=start;accepted=None;trials=[];chosen=[]
    base_shape=shape;best_shape=shape;best_pc=np.zeros((len(knots),3))
    raw=old.sample(shape,x,t);Y=raw[:,:,0]
    principal,checks,wit,loads=angles.pressure_table(E,t)
    _,j,wdir=wit
    centers,pc,work=projective.proposals(E,Y,j,t,knots,loads,aff.time_basis)
    full_dir,full_loads,full_price=all_affine.solve(E,Y,t,knots,wdir,aff.time_basis)
    if full_price.get('simple_gap_observed',False):pc[0]=('all-phase projective',full_dir)
    qdir,qwork=quadratic.controls(E,Y,full_loads,t,knots,centers,aff.time_basis)
    qd=np.zeros_like(qdir);best_qd=qd.copy()
    modes,matdir,matwork=material.controls(raw,H,x,full_loads,t,knots,support)
    mat_control=np.zeros_like(matdir);best_mat=mat_control.copy()
    physical=base_shape;best_physical=base_shape
    curvature=quadratic.curvature_signs(shape.six(0.,x),shape.six(END,x),x)
    pd=np.zeros((len(knots),3));mode='identity denominator'
    def checkpoint(stage):
        with open('directional-contraction-partial-scientific-ledger.json','w') as f:
            json.dump(dict(stage=stage,source=receipt,base=base,work_begin=start,
                work_best=best,affine_pressure=principal,all_phase=full_price,
                projective=work,quadratic=qwork,material=matwork,
                parent_curvature=curvature,trials=trials),f)
        np.savez_compressed('best-reconstructible-directional-world-and-material-controls.npz',
            P=ctrl if accepted is None else accepted,knots=knots,centers=centers,
            projective=best_pc,quadratic=best_qd,material=best_mat,witness=support,weights=w)
    checkpoint('whole baseline and independent projective-space responses')
    print('TRUE AFFINE RESPONSE ANGLES',principal,checks,work,full_price,flush=True)
    for it in range(6):
        if it in (2,4):
            if it==2:
                mode,direction=pc[0]
                pd=.0007*direction;qd=np.zeros_like(qdir)
                physical=projective.Denominator(base_shape,knots,pd,centers,aff.time_basis)
                mat_control=np.zeros_like(matdir);shape=physical
            else:
                pd=np.zeros_like(pd);qd=.0013*qdir;mode='all-phase nonprojective quadratic'
                physical=quadratic.Quadratic(base_shape,knots,qd,centers,aff.time_basis)
                mat_control=matdir.copy();shape=material.Relabel(physical,knots,mat_control,modes,aff.time_basis)
            E=src.field_tables(shape,H,x,t)
            VE=src.field_tables(shape,H,valid_x,valid_t)
            _,score,_=src.local_center(E,knots,ctrl,t,True)
            chosen=[]
            Mnew=old.sample(shape,support,[0,END])[:,:,0]
            mark=(Mnew[0],Mnew[1],w)
            geom,drows=prep_geometric_rows(physical,gt,gx,focal,audit,r,7)
            pred=angles.angles(angles.operator(E[0]),angles.operator(E[j]),wdir)[0]
            print('PROJECTIVE RESPONSE',mode,pd.tolist(),pred,flush=True)
        chosen=src.spread(x,score,chosen,18 if it==0 else 10)
        active=np.array([[j,p] for p in chosen for j in range(len(t))])
        P,info=direct.solve(E,t,knots,active,max(.025,.94*best),
            geom,gt,drows,mark,Dbar,r,trust=.12)
        rec=dict(exchange=it,mode=mode,solve=info,lines=[]);trials.append(rec)
        if P is None:
            checkpoint('conic exchange '+str(it));continue
        alpha=1.
        for line in range(6):
            C=I+alpha*(P-I)
            _,sc,_=src.local_center(E,knots,C,t,True)
            val=float(sc.max());score=sc
            price=dict(alpha=alpha,free_reference=val)
            rec['lines'].append(price)
            if val<best-1.e-5:
                heldval,vrms=validation(VE,valid_t,knots,C)
                price.update(held_fiber=heldval,held_rms=vrms)
                if heldval>best_check+.00012 or vrms>best_rms*1.012:
                    alpha*=.5
                    continue
                candidate=Affinity(physical,knots,C)
                test_times=np.unique(np.r_[gt,np.linspace(0,END,47)])
                geometry_test=geometry(candidate,probes,test_times,support,w,ext_n=2)
                price['physical']=geometry_test
                print('DIRECTIONAL',it,alpha,val,geometry_test['dynamic_margin'],flush=True)
                if geometry_test['dynamic_margin']>1.e-5 and geometry_test['marked_margin']>.001 and geometry_test['diameter']<=Dbar+2.e-5:
                    accepted=C.copy();best=val;best_check=heldval;best_rms=vrms;best_shape=shape;best_pc=pd.copy();best_qd=qd.copy();best_mat=mat_control.copy();best_physical=physical;break
                # Separate the true offending stations rather than simply
                # shrinking the time grid on every subsequent exchange.
                extra=np.array(geometry_test['focal_extrema'])
                focal=np.vstack([focal,extra])
                new_t=np.unique(np.r_[gt,extra[:,1]])
                if len(new_t)!=len(gt):
                    gt=new_t;geom,dr=prep_geometric_rows(physical,gt,gx,focal,audit,r,7)
                    drows.extend(dr)
                for _,u1,v1,u2,v2 in geometry_test['diameter_candidates']['refined']:
                    p=physical.six(0.,np.array([[u1,v1],[u2,v2]])%1)[:,0]
                    d=p[0]-p[1];drows.append((-1,-1,d,float(np.linalg.norm(d))))
            alpha*=.5
        checkpoint('physical exchange '+str(it))
    if accepted is None:accepted=ctrl
    shape=best_shape
    dense=np.unique(np.r_[np.linspace(0,END,51),old.DEFINITION[::2]])
    common,defmax,deflower=src.finite_metric(shape,H,accepted,knots,dense)
    ix=(chart.grid(135,61)+[.313/135,.531/61])%1;ih=np.linspace(0,END,123)
    held=src.evaluate(shape,common,accepted,knots,ix,ih)
    final=Affinity(shape,knots,accepted)
    xg=(chart.grid(163,69)+[.199/163,.287/69])%1
    g=geometry(Affinity(best_physical,knots,accepted),xg,np.unique(np.r_[np.linspace(0,END,97),gt]),support,w,ext_n=5)
    area=[];fx=chart.grid(107,43)
    for t0 in np.linspace(0,END,37):
        T=final.six(t0,fx)[:,1:3]
        area.append(float(np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()))
    grid=chart.grid(96,32)
    refs=old.sample(final,grid,old.DEFINITION)
    exact_maps=certified_relative_maps(accepted,best_qd,best_mat,modes)
    result=dict(parent=receipt['input'],certified_relative_maps=exact_maps,sample_parent_curvature_signs=curvature,quadratic_response=qwork,material_velocity=matwork,accepted_material_bound=modes.bound(best_mat),quadratic_control_max=float(abs(best_qd).max()),projective_max=float(abs(best_pc).max()),affine_pressure=principal,pressure_difference=checks,projective_response=work,full_phase_pressure=full_price,free_initial_change=float(abs(accepted[0]-I).max()),
        control_min_eigen=float(np.linalg.eigvalsh(accepted).min()),
        control_max_eigen=float(np.linalg.eigvalsh(accepted).max()),geometry_initial=base,
        geometry_final=g,work_begin=start,work_final=best,start_validation=start_check,final_validation=best_check,definition_relative=defmax,
        definition_lower=deflower,held123=held,mean_area_window=[min(area),max(area)],
        changed=bool(np.any(accepted!=ctrl)),exchanges=len(trials),elapsed=time.monotonic()-tic)
    np.savez_compressed('complete-torus-directional-contraction-with-both-initial-and-terminal-shapes-free.npz',
        six=refs.reshape(48,96,32,6,3),phase=old.DEFINITION,knots=knots,P=accepted,
        witness=support,weights=w,common_log_cholesky=common.c,projective_controls=best_pc,projective_centers=centers,quadratic_controls=best_qd,material_control=best_mat,material_anchors=support,principal_weights=wdir,principal_time=t[j],pressure_initial=loads[0],pressure_second=loads[1],all_phase_tangent_loads=full_loads)
    with open('directional-torus-affine-physical-and-common-metric-exchange.json','w') as f:
        json.dump(dict(summary=result,source=receipt,trials=trials),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
