"""Continue both new true collars on their own frozen initial metric and measure new physical bodies."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb

import r939_rebuild_the_true_initial_spindle_and_its_whole_moving_collars_by_a_bounded_projection_to_the_actual_helicoidal_donor as parent


dom,rim,wide,Jet=parent.dom,parent.rim,parent.wide,parent.Jet
screw=parent.screw
exact=parent.exact


def true_late(donor,src,cfg):
    cap=donor.cap
    S=exact(cap.S)
    r=arb(359)/500
    L=[S*exact(a['hard_beta']) for a in src['regularity']]
    B=[arb(a['hard_curvature_upper']).upper() for a in src['regularity']]
    bound=[]
    for b,l in zip(B,L):
        a=(1/(1+r*b)).acos()
        if b*l<a:
            M=(r*r+2*(1+r*b)*(1-(b*l).cos())/(b*b)).sqrt()
        elif b*l>a:
            M=l+(((1+r*b)**2-1).sqrt()-a)/b
        else:
            M=l+r
        bound.append(M.upper())
    dist=sum((exact(a)-exact(b))**2 for a,b in zip(cap.C[1],cap.C[0])).sqrt()
    req=max((r+bound[i]+L[1-i]).upper() for i in (0,1))
    threshold=((req-dist)/(exact(cfg['terminal_pole_gap'])-dist)).upper()
    return dict(hard_beta=[v['hard_beta'] for v in src['regularity']],B=list(map(str,B)),center_radius=list(map(str,bound)),
                old_chord=str(dist),early_time_remaining=str(threshold),sufficient_pole_chord=str(req))


def field(z,donor,coef,cfg,src,rule):
    move=np.zeros_like(z['jets'])
    stat=[]
    for side in (0,1):
        S=donor.cap.S
        sg=2*side-1
        a=donor.verified
        keep=src['prototypes'][src['frozen_reference_prototype']]['rule'][0]
        cert=src['regularity'][side]
        reg=np.asarray(src['registration'][side]['coefficients'])
        width,plateau,head,fraction=rule
        theta=(donor.cap.pole-sg*z['s'])/S
        distance=S*(theta-a)
        ids=np.flatnonzero((distance>=0)&(distance<width))
        th=theta[ids]
        raw=Jet(th,-sg/S,0.)
        start=a+max(head,keep+.001)/S
        budget=min(cert['beta']-.004,a+.389/S)
        norm=float(np.sum(abs(reg[:,0])))
        hi=budget
        lo=start
        if not lo+(((lo-a)*S/.39)**3)*norm<budget:
            raise ValueError("insufficient regular donor chart for the exact open rim")
        for j in range(44):
            mid=(hi+lo)/2
            if mid+(((mid-a)*S/.39)**3)*norm<budget:lo=mid
            else:hi=mid
        span=(lo-start)*fraction
        if span<=0:raise ValueError("no positive radius for the continuous advancing clock")
        y=np.tanh(np.maximum(0.,th-start)/span)
        eff=Jet(np.minimum(th,start)+span*y,-sg*(1-y*y)/S,0.,-2*y*(1-y*y)/(span*S*S))
        v=Jet(sg*z['u'][ids]-donor.cap.phase[side],0.,sg)
        mapped,ang=parent.labels(eff,v,(eff-a)*(S/.39),reg)
        if np.max(mapped.a[0])>=cert['beta']:raise ArithmeticError("calculated material cap exceeded its encloser")
        args=(donor,cfg['h_targets'][0],coef,cfg['screw_plans'][3],side)
        H0,A,_=rim.analytic_donor_fields(*args,0.,mapped,ang,z['poles'][0,side])
        excess=z['jets'][0][:,ids]-H0
        w=wide.smooth_cut(Jet(distance[ids],-sg,0.),plateau,width)
        identity=0.
        for it,t in enumerate(z['times']):
            if it==0:continue
            H,B,_=rim.analytic_donor_fields(*args,t,mapped,ang,z['poles'][it,side])
            Lt=dom.product(B,dom.tr(A),np.matmul)
            Y=H+dom.product(Lt,excess,rim.apply_matrix)
            V=np.stack([rim.apply_matrix(Lt[k],excess[0]) for k in (1,2)])
            diff=np.stack([Y[k]-rim.apply_matrix(Lt[0],z['jets'][0,k,ids]) for k in (1,2)])
            identity=max(identity,float(abs(diff-V).max()))
            move[it][:,ids]=screw.caps.polar.multiply(w.a,Y-z['jets'][it][:,ids])
        stat.append(dict(count=len(ids),identity=identity,clock_start=start,clock_limit=start+span,
                         largest_mapped_radius=float(max(mapped.a[0]))))
        if identity>3e-8:raise ArithmeticError("actual full donor derivative identity failed")
    return move,stat


def local(z,move,alpha):
    rows=[]
    for it,t in enumerate(z['times']):
        j=z['jets'][it]+alpha*move[it]
        P=j[1:3].transpose(1,2,0)@z['whiten']
        e=np.max(abs(np.linalg.eigvalsh(dom.tr(P)@P)-1),axis=1)
        K,*_=dom.material.repair.lib.md.core.prev.shape.principal(j)
        k=np.max(abs(K),axis=1)
        if not np.isfinite(e).all() or not np.isfinite(k).all():raise ValueError('singular actual material strip')
        row=[]
        for mask in (z['s']<0,z['s']>=0):
            ids=np.flatnonzero(mask)
            ie=ids[np.argmax(e[ids])]
            ik=ids[np.argmax(k[ids])]
            row.append([e[ie],k[ik],ie,ik])
        rows.append(row)
    return np.asarray(rows)


def run(cfg,out):
    src=json.loads(Path('registered/summary.json').read_text())
    donor=screw.offsets.Donors(cfg)
    with np.load('before/offset-world-1/new-spindle-0.npz') as q:coef=q['coef'].copy()
    worlds=[screw.space.des.arrays(f'registered/projected-initial-body-{i}.npz') for i in range(5)]
    for z in worlds:z['whiten']=screw.space.des.whiten(z['jets'][0])
    report=dict(late=true_late(donor,src,cfg),registration=src['registration'],regularity=src['regularity'],local=[],global_tests=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    print('ENLARGED_CAP_LATE',json.dumps(report['late']),flush=True)
    frozen=src['prototypes'][src['frozen_reference_prototype']]
    print('REGISTERED_CAP_COVERAGE',json.dumps([dict(side=i,layout=j,det=v['min_pullback_determinant'],
          outward=v['min_outward_radial_derivative'],overlap_gap=v['min_exterior_foot_minus_old_cut'],
          winding=len(v['winding_complete_circles']),exact_circles=len(v['whole_sampled_material_rings_in_exact_patch']))
          for j,a in enumerate(frozen['coverage']) for i,v in enumerate(a['ends'])]),flush=True)
    base=[wide.geometry(z,cfg) for z in worlds]
    if abs(max(v['k'] for v in base)-2.8822485233359494)>1e-8:raise ValueError("source new initial metric layout did not recover")
    zeros=[np.zeros_like(z['jets']) for z in worlds]
    inputs=[zeros]
    options=[(0,0.)]
    scores=[np.max(np.concatenate([local(z,p,0.)[:,:,:2] for z,p in zip(worlds,zeros)]),axis=0)]
    report['base']=base
    for j,rule in enumerate(cfg['broad_rules']):
        moves=[]
        info=[]
        for i,z in enumerate(worlds):
            v,st=field(z,donor,coef,cfg,src,rule)
            moves.append(v)
            info.append(st)
            np.savez_compressed(out/f'wide-donor-field-{j}-{i}.npz',delta=v)
        inputs.append(moves)
        for a in cfg['broad_scales']:
            reads=[local(z,v,a) for z,v in zip(worlds,moves)]
            val=np.max(np.concatenate([r[:,:,:2] for r in reads]),axis=0)
            options.append((j+1,a))
            scores.append(val)
            report['local'].append(dict(rule=j,scale=a,peaks=val.tolist()))
            save()
        print('WIDE_SLEEVE_REAL_LOCAL',j,json.dumps({'rule':rule,'support':info,'measured':scores[-1].tolist()}),flush=True)
    jscore=cfg['domain_bend_weight']
    sums=[]
    for i,A in enumerate(scores):
        for j,B in enumerate(scores):
            e,k=np.maximum(A[0],B[1])
            sums.append((e+jscore*k,e,k,i,j))
    def diversified(key,n):
        used=[]
        for a in sorted(sums,key=key):
            pair=a[-2:]
            if any(all(options[k][0]==options[l][0] and abs(options[k][1]-options[l][1])<.10
                       for k,l in zip(pair,old)) for old in used):continue
            used.append(pair)
            if len(used)==n:break
        return used
    chosen=list(dict.fromkeys(diversified(lambda x:x[0],7)+diversified(lambda x:x[1],3)+diversified(lambda x:x[2],3)))
    def objective(g):return np.dot(parent.peaks(g),[1.,jscore,cfg['domain_ball_weight']])
    best=objective(base)
    for i,j in chosen:
        if i==j==0:continue
        (ki,ai),(kj,aj)=options[i],options[j]
        sample=[]
        for idx,z in enumerate(worlds):
            shift=np.where((z['s']<0)[None,None,:,None],ai*inputs[ki][idx],aj*inputs[kj][idx])
            sample.append({**z,'jets':z['jets']+shift})
        vals=[wide.geometry(z,cfg) for z in sample]
        e,k=parent.peaks(vals)[:2]
        expected=np.maximum(scores[i][0],scores[j][1])
        if max(abs(expected-np.array([e,k])))>5.e-7:raise ArithmeticError("disjoint-support prediction disagrees with complete physical fields")
        v=dict(choices=[options[i],options[j]],layouts=vals,peaks=parent.peaks(vals))
        report['global_tests'].append(v)
        if objective(vals)<best:
            best=objective(vals)
            report['selected']=v
            for idx,z in enumerate(sample):
                np.savez_compressed(out/f'wide-continued-spindle-{idx}.npz',
                   **{k:z[k] for k in ('s','u','times','jets','G','poles','pole_normals')})
        save()
        print('TRUE_TWO_END_WIDE_RESULT',json.dumps({'choices':v['choices'],'peaks':v['peaks']}),flush=True)
    print('TRUE_EXTENDED_COLLAR_FINAL',json.dumps(report.get('selected')),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
