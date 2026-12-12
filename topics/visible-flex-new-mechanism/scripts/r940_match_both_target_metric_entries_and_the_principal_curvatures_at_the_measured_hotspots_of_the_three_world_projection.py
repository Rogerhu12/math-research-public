"""Correct material metric and curvature jets on the actual closed three-world torus."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
import actual_three_world_matrix_projection as parent
import physical_cubic_metric_jets as cubic
from three_world_input import REPORT,PARAMETERS,RUN,ZIP
from returned_integer_shift_window import OUT as SHIFT_WINDOW

OUT='true_six_jet_material_corrections_at_directed_hotspots_of_the_three_world_projection.json'
PAR='accepted_six_jet_repaired_three_world_torus_with_preserved_curvature_at_its_target_centers.npz'
AX=((0,0),(0,1),(1,1))
SH=parent.shifts.law.SH
SCALE=2**24

def ring_distance(x,y):
    v=(x-y+.5)%1-.5
    return np.linalg.norm(v,axis=-1)

def sample_hot(K,d,W,grid,rho):
    law=parent.shifts.law
    B=law.Basis(grid,*SH,1);white=W(grid)
    prev=white@B.jets(K[0]/d)[:,1:3]
    modes={}
    for k in range(435):
        nxt=white@B.jets(K[k+1]/d)[:,1:3]
        for u in ((0.,.5,.9998779296875,1.) if k in (0,6) else (0.,.5,1.)):
            Z=float(parent.gain(k+u,rho))*((1-u)*prev+u*nxt)
            diag=Z@Z.swapaxes(-1,-2)
            E=np.linalg.eigvalsh(diag)
            err=np.maximum(1-E[:,0],E[:,1]-1)
            chosen=[]
            for ix in np.argsort(-err):
                q=grid[ix]
                if not chosen or min(ring_distance(q,pt) for pt in chosen)>.048:
                    chosen.append(q)
                    for node,weight in ((k,1-u),(k+1,u)):
                        if weight<.1:
                            continue
                        row=modes.setdefault(node,[])
                        row.append((float(err[ix]),list(q)))
                    if len(chosen)>=3:break
        prev=nxt
    return modes

def metric_at(W,q):
    V=np.linalg.inv(W(q))
    return V@V.swapaxes(-1,-2)

def normal_target(full,metric,dmetric,gain):
    T=full[1:3]
    Hess=full[3:]
    g=T@T.T
    C=np.linalg.cholesky(g)
    # The positive replacement keeps the old tangent plane, normal and the old shape
    # operator in its orthonormal material frame. Material metric and its two derivatives
    # interpolate to the one frozen target.
    goal=(1-gain)*g+gain*metric
    L=np.linalg.cholesky(goal)
    Cinv=np.linalg.inv(C)
    H=L@Cinv
    U=H@T
    N=np.cross(T[0],T[1]);N=N/np.linalg.norm(N)
    Hs=np.array([[Hess[0],Hess[1]],[Hess[1],Hess[2]]])
    II=Hs@N
    shape=H@II@H.T
    dg=np.array([Hs[i]@T.T+T@Hs[i].T for i in range(2)])
    deriv=(1-gain)*dg+gain*dmetric
    gi=np.linalg.inv(goal)
    Hnew=[]
    for i,j in AX:
        lower=np.array([.5*(deriv[i,j,k]+deriv[j,i,k]-deriv[k,i,j]) for k in range(2)])
        Hnew.append((lower@gi)@U+shape[i,j]*N)
    updated=np.vstack((np.zeros(3),U-T,np.asarray(Hnew)-Hess))
    return updated

def local_fields(q,width):
    x=parent.shifts.law.grid(SH,0.).reshape(*SH,2)
    parts=[]
    for p in q:
        u,v=np.moveaxis(((x-p+.5)%1-.5)/width,-1,0)
        bump=np.maximum(0.,1-u*u-v*v)**6
        parts.extend([bump*s for s in (1.,u,v,u*u/2,u*v,v*v/2)])
    return np.stack(parts,axis=-1)

def control_patch(k,sites,K,d,width,gain,rho,W):
    if not sites:return np.zeros_like(K[k])
    q=np.asarray(sites)
    B=parent.shifts.law.Basis(q,*SH,2)
    jets=B.jets(K[k]/d)
    fac=float(parent.gain(k,rho))
    target=metric_at(W,q)/fac**2
    h=2.**-18
    dg=np.stack([(metric_at(W,(q+h*e)%1)-metric_at(W,(q-h*e)%1))/(2*h*fac**2) for e in np.eye(2)],axis=1)
    wanted=np.stack([normal_target(v,T,Z,gain) for v,T,Z in zip(jets,target,dg)])
    basis=local_fields(q,width)
    A=B.jets(basis)
    weights=np.array([1.,width,width,width**2,width**2,width**2])
    rows=(A*weights[None,:,None]).reshape(len(q)*6,-1)
    rhs=(wanted*weights[None,:,None]).reshape(-1,3)
    co=np.linalg.solve(rows,rhs)
    increment=(basis@co).reshape(*SH,3)
    if not np.all(np.isfinite(increment)) or np.max(abs(increment))>.6 or np.linalg.norm(rows@co-rhs)>2.e-8*(1+np.linalg.norm(rhs)):
        raise ArithmeticError('ill-conditioned local physical jet match')
    return np.rint(increment*d).astype(np.int64)

def restored_diameter(directory, record, world, denominator, row, meta, cap):
    unit = int(record['unit'])
    if unit != 32768 or record['nodes'][0] != 0:
        raise ValueError('initial matrix placement differs from the certified projection')
    diameter_report = json.loads((directory/'critical_chord_enclosures_and_positive_physical_scale_changes_of_both_repaired_late_tori.json').read_text())
    core = json.loads((directory/parent.CORE_REPORT).read_text())
    harmonic = core['cases']['harmonic']
    if (not diameter_report['finished'] or diameter_report['source'] != parent.CORE_RUN
            or diameter_report['archive'] != parent.CORE_ZIP or not harmonic['all_435_slabs_complete']):
        raise ValueError('different harmonic diameter and rolling inputs')
    with np.load(directory/('harmonic-'+parent.CORE_PARAMS), allow_pickle=False) as donor:
        controls = donor['controls']
        digest = hashlib.sha256(memoryview(np.ascontiguousarray(controls))).hexdigest()
        if (digest != harmonic['base_control_sha256'] or digest != str(donor['world_sha256'].item())
                or any(not np.array_equal(donor[name], value) for name, value in meta.items())):
            raise ValueError('harmonic first frame belongs to another world or target')
        old_den = int(donor['spatial_denominator'])
        if denominator % old_den:
            raise ValueError('incompatible first-frame control units')
        original = controls[0].astype(object)*(denominator//old_den)
        del controls
    diameter = diameter_report['cases']['harmonic']
    upper = F(diameter['diameter']['directed_upper'])
    if upper != F(2585935498297,10**12) or F(diameter['original_radius'])*10 != cap:
        raise ValueError('different directed initial diameter or rolling cap')
    coef = np.asarray(row['coefficients'][0],dtype=np.int64)
    if not 0 <= int(coef[0]) < unit:
        raise ValueError('invalid initial contraction')
    alpha = F(unit-int(coef[0]),unit)
    allowance = (1-alpha)*cap
    if coef.any():
        osc = record['initial_oscillations']
        load = F(2,denominator)
        for matrix, widths in zip(coef[1:].reshape(-1,3,3),osc,strict=True):
            load += sum(F(int(width)*sum(abs(int(v)) for v in matrix[i]),denominator*unit)
                        for i,width in enumerate(widths))
        if load > allowance:
            raise ValueError('recorded split did not pay for every initial field')
    elif not np.array_equal(world[0],original):
        raise ValueError('zero initial coefficients changed the first body')
    residual = unit*world[0].astype(object) - (unit-int(coef[0]))*original
    oscillation = F(sum(int(x) for x in np.ptp(residual,axis=(0,1))),denominator*unit)
    estimate = alpha*upper + min(allowance,oscillation)
    if not 0 < estimate < cap:
        raise ValueError('initial diameter reserve missing')
    return estimate, dict(source_world=digest,source_upper=str(upper),carrier_weight=str(alpha),
                          allowed_oscillation=str(allowance),control_oscillation=str(oscillation),
                          initial_upper=str(estimate),tube_minus_required=str((cap-estimate)/10))

def apply(K,d,nodes,patches,cap,initial_upper):
    Y=K.copy()
    for k,patch in zip(nodes,patches):
        Y[k]=K[k]+patch
    if 0 not in nodes or not np.any(Y[0]-K[0]):return Y,F(1)
    delta=Y[0]-K[0]
    osc=F(sum(int(x) for x in np.ptp(delta,axis=(0,1))),d)
    if initial_upper+osc<=cap:return Y,F(1)
    limit=(cap-F(2,d))/(initial_upper+osc)
    scale=F((limit.numerator*SCALE)//limit.denominator,SCALE)
    if not 0<scale<1 or scale*(initial_upper+osc)+F(2,d)>cap:
        raise ValueError('the moved initial world exceeds the original diameter')
    Y[0]=parent.nearest(Y[0],scale)
    return Y,scale

def main():
    ctx.prec=196
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rec=json.loads((p/REPORT).read_text());shift=json.loads((p/SHIFT_WINDOW).read_text())
    if not rec['finished'] or rec['selected']!=3 or len(rec['candidates'])!=12 or not rec['beats_all_three_on_this_grid']:
        raise ValueError('the fully rolling three-world projection was not restored')
    if not shift['finished'] or shift['positive_grade_counts']!=[148023539,177924796,27,10] or len(shift['adverse_points'])!=1:raise ValueError('the true adversarial shift foot is unavailable')
    row=rec['candidates'][3]
    cap=F(*row['endpoint']['D_rational'])
    if not row['endpoint']['valid'] or set(row['all_435_rolling_intervals'])!=set(range(435)) or cap!=F(51728501,20000000):
        raise ValueError('different source geometry')
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];d=int(z['spatial_denominator']);rho=F(int(z['gain_numerator']),int(z['gain_denominator']));sha=hashlib.sha256(K.tobytes()).hexdigest()
        if rho!=F(1025,1024) or sha!=str(z['world_sha256'].item()) or int(z['choice'])!=3 or not np.array_equal(z['scale_ramp'],[429,430,432,433]) or not np.array_equal(z['coefficients'],row['coefficients']):
            raise ValueError('different accepted controls or temporal law')
        meta={k:z[k] for k in ('reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock')}
    initial_upper,reserve=restored_diameter(p,rec,K,d,row,meta,cap)
    print('directed initial diameter and available absolute rolling margin',reserve,flush=True)
    law=parent.shifts.law
    pr=meta['initial_product']
    def white(q):
        return parent.shifts.target(q,meta['reference_controls'],int(meta['reference_spatial_denominator']),pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
    _,ci,cj,x,y,edge,at=shift['adverse_points'][0].split()
    bad=np.array([(int(ci)+float(x))/97,(int(cj)+float(y))/101])
    spots=[bad]
    for tab in list(rec['donor_prices'].values())+[r['spectrum'] for r in rec['candidates']]:
        spots.extend(np.asarray(q) for t,q in tab['arg'])
    offsets=np.array([[0,0],[.001,.001],[-.001,.001],[.001,-.001],[-.002,-.001]])
    known=(np.array(spots)[:,None]+offsets).reshape(-1,2)%1
    probe=np.unique(np.vstack([known,parent.shifts.EARLY,law.grid((47,53),.273),law.grid((37,41),.657)]),axis=0)
    modes=sample_hot(K,d,white,probe,rho)
    peak=max(v[0] for r in modes.values() for v in r)
    top=sorted(modes,key=lambda k:max(v[0] for v in modes[k]),reverse=True)
    nodes=sorted(set(top[:14])|{0,1,int(edge),int(edge)+1,435})
    fine=np.vstack([probe,law.grid((71,73),.219),law.grid((53,59),.719),law.grid((61,67),.411)])
    W=white(fine)
    times=np.unique(np.r_[np.arange(0,435.01,.5),np.arange(429,433.01,.125),.9998779296875,int(edge)+float(at)])
    base=parent.sample(K,d,fine,W,times,rho)
    data=dict(source=RUN,archive=ZIP,sha=sha,initial_reserve=reserve,proposed_nodes=nodes,probe_peak=peak,shift_counterpoint=shift['adverse_points'][0],baseline=base,finished=False,candidates=[],rejected_fields=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(data))
    save()
    raw=json.loads((p/law.parent.OUT).read_text());cert=law.parent.certified;cert.DEN=d;law.DEN=d
    def patches_for(order,centers,width,strength):
        if order==3:
            return [cubic.control_patch(k,centers[k],K,d,width,strength,rho,white,cap,parent) for k in nodes]
        return [control_patch(k,centers[k],K,d,width,strength,rho,white) for k in nodes]
    bank=[]
    for width in (.045,.075,.105):
        centers={}
        for k in nodes:
            sites=[]
            for err,q0 in sorted(modes[k],key=lambda v:-v[0]):
                q=np.asarray(q0)
                if err<.90*peak:break
                if all(ring_distance(q,h)>1.65*width for h in sites):sites.append(q.tolist())
                if len(sites)>=4:break
            centers[k]=sites
        if not any(centers.values()):continue
        proposals=[(2,v) for v in (.12,.04,.012,.004)]
        if width>=.075:
            proposals.extend((3,v) for v in (.04,.012,.004))
        for order,strength in proposals:
            try:
                patches=patches_for(order,centers,width,strength)
            except (np.linalg.LinAlgError, ArithmeticError) as exc:
                data['rejected_fields'].append(dict(order=order,width=width,strength=strength,reason=str(exc)))
                save()
                continue
            Y,initial_scale=apply(K,d,nodes,patches,cap,initial_upper)
            ep=law.endpoints(Y,raw,cap)
            if not ep['valid']:continue
            val=parent.sample(Y,d,fine,W,times,rho)
            idx=len(data['candidates'])
            info=dict(order=order,width=width,strength=strength,centers=centers,initial_scale=str(initial_scale),spectrum=val,endpoint=ep)
            data['candidates'].append(info);save()
            print('actual material metric-jet correction',idx,order,width,strength,val,flush=True)
            if val['peak']<base['peak']-1.e-9:bank.append((val['peak'],idx))
    cert.prepare()
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for _,idx in sorted(bank):
        info=data['candidates'][idx];width=info['width'];strength=info['strength'];centers=info['centers']
        patches=patches_for(info['order'],centers,width,strength)
        Y,scale=apply(K,d,nodes,patches,cap,initial_upper)
        if str(scale)!=info['initial_scale']:raise ValueError('different corrected initial body')
        ch=[k for k in nodes if not np.array_equal(Y[k],K[k])]
        if not ch:continue
        info['changed_nodes']=ch;info['index']=idx
        if not parent.complete_groups(Y,d,cap,ch,rho,info,save,stop):
            if time.time()>stop-100:break
            continue
        digest=hashlib.sha256(Y.tobytes()).hexdigest()
        data['selected']=idx
        np.savez_compressed(o/PAR,controls=Y,spatial_denominator=d,source=RUN,source_sha=sha,choice=idx,world_sha256=digest,scale_ramp=[429,430,432,433],gain_numerator=rho.numerator,gain_denominator=rho.denominator,**meta)
        break
    data['finished']=True;save()
    print('selected complete actual metric-jet repair of the projected torus',data['selected'],flush=True)
if __name__=='__main__':
    main()
