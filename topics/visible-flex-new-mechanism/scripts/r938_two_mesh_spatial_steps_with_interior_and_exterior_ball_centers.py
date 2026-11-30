"""Public bounded field solve on the one-tenth-diameter R938 closed material."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import lsq_linear
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import ID, N, TAU
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import Grid, check, PHASES, dist_triangle

def write(path,data):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
    tmp.replace(path)

def scores(rows):
    def one(r):
        return (np.log1p(max(0.,r['curv']-1)) + np.log1p(max(0.,r['ball']-1))
                + np.log1p(max(0.,r['phase_zero_interior']['max_ratio']-1))
                + np.log1p(max(0.,r['complementary']-1)) + np.log1p(r['strain']) + 2*max(0.,.30-r['hold'])
                + 2*max(0.,r['diameter_envelope']-1))
    return [float(one(r)) for r in rows]

def candidates(grid,q,row):
    states=[grid.state(q,b) for b in PHASES]
    selected=[]
    for i,(_,_,kap,grams) in enumerate(states):
        a=(grams[...,0]+grams[...,2])/2
        b=np.hypot((grams[...,0]-grams[...,2])/2,grams[...,1])
        ix=np.argsort((abs(a-1)+b).ravel())[-16:]
        iy=np.argsort((a-b).ravel())[:12]
        cur=np.argsort(kap)[-16:]
        selected.append((np.unique(np.r_[ix,iy]),cur,row['contacts'][i],row['complementary_contacts'][i]))
    return selected

def rows_at(grid,q,old,selection):
    ss=[grid.state(q,b) for b in PHASES]
    ref=ss[0][0]; i,j=old['diameter_pair']
    D=np.linalg.norm(ref[i]-ref[j]); tau=.1*D
    parts=[]
    for i,(P,n,K,g) in enumerate(ss):
        ix,ixk,contact,opposite=selection[i]
        gram=g.reshape(-1,3)[ix]
        e,f,z=gram.T
        lam=(e+z)/2-np.hypot((e-z)/2,f)
        parts.extend((.40*(e-1), .55*f, .40*(z-1), 3*np.maximum(0.,.45-lam)))
        parts.append(np.log1p(np.maximum(0.,tau*K[ixk]-1)))
        balls=[]
        for _,a,b,sign in contact:
            v=P[b]-P[a]; rr=v@v
            if rr<=0: raise ArithmeticError('coincident retained material labels')
            balls.append(np.log1p(max(0.,2*tau*sign*(n[a]@v)/rr-1)))
        parts.append(np.asarray(balls))
        complementary=[]
        for _,a,b,sign in opposite:
            v=P[b]-P[a]; rr=v@v
            if rr<=0: raise ArithmeticError('coincident distinct labels in complementary row')
            dn=n[b]-n[a]
            ratio=(tau*tau*(dn@dn)+2*tau*sign*(v@(n[a]+n[b])))/rr
            complementary.append(np.log1p(max(0.,ratio-1)))
        parts.append(np.asarray(complementary))
    P,n=ss[0][:2]
    I=P-tau*n
    for name in ('ball_ball','ball_vertex'):
        _,i,j=old['phase_zero_interior'][name]
        two=name=='ball_ball'
        diameter=(np.linalg.norm(I[i]-(I[j] if two else P[j]))+(2 if two else 1)*tau)
        parts.append(np.array([np.log1p(max(0.,diameter/D-1))]))
    for _,i,a,b in old['macro']:
        P=ss[i][0]
        for v,F,k in ((P[a[1]],ref,a[2]),(ref[b[1]],P,b[2])):
            dd,_=dist_triangle(v,F[grid.tri[k:k+1]])
            parts.append(np.array([3*max(0.,.30-dd/D)]))
    return np.concatenate(parts)

def solve(cfg,out):
    start=time.monotonic()
    exclusive_ns=dict(grid_construction=0, complete_candidates=0, directional_rows=0, linear_solve=0)
    def timed(category,call):
        t=time.perf_counter_ns()
        try: return call()
        finally: exclusive_ns[category]+=time.perf_counter_ns()-t
    grids=timed('grid_construction',lambda:[Grid(**g) for g in cfg['grids']])
    q=np.zeros(N)
    if cfg['reach_ratio']!=.1 or cfg['reference_radius']!=TAU or cfg['identity']!=ID:
        raise ValueError('different physical radius or immutable world')
    count=dict(full_candidates=0,field_perturbations=0,rejected_domains=0)
    def full(z):
        count['full_candidates']+=1
        return timed('complete_candidates',lambda:[check(g,z) for g in grids])
    before=full(q)
    current=before
    work=0; finite=0; history=[]; paths=[]
    def save(status):
        report=dict(identity=ID,status=status,elapsed_seconds=time.monotonic()-start,
                    q=q.tolist(),q_sha256=hashlib.sha256(q.astype('<f8').tobytes()).hexdigest(),
                    first=before,last=current,work_accepts=work,all_sampled_gates=finite,
                    counts=count,exclusive_science_ns=exclusive_ns,exclusive_total_ns=sum(exclusive_ns.values()),history=history,states=paths,continuous_complete=False,
                    exact_isometry=False,analytic_bounds_for_prescribed_pieces_only=True,phase_zero_interior_constraints_are_sampled=True)
        write(out/'state.json',report)
        return report
    save('initial two complete closed meshes')
    for iteration,width in enumerate(cfg['subspace_columns']):
        mark=time.perf_counter_ns()
        sels=[candidates(g,q,r) for g,r in zip(grids,current,strict=True)]
        old=np.concatenate([rows_at(g,q,r,sel) for g,r,sel in zip(grids,current,sels,strict=True)])
        # The first directions have radial and angular freedom in all three Cartesian coordinates.
        rng=np.random.default_rng(938104+iteration)
        V=np.linalg.qr(rng.normal(size=(N,width)))[0] if width<N else np.eye(N)
        J=[]
        for v in V.T:
            h=cfg['directional_step']
            rr=[]
            for sign in (-1.,1.):
                z=q+sign*h*v
                rr.append(np.concatenate([rows_at(g,z,r,sel)
                        for g,r,sel in zip(grids,current,sels,strict=True)]))
                count['field_perturbations']+=1
            J.append((rr[1]-rr[0])/(2*h))
        J=np.stack(J,axis=1)
        exclusive_ns['directional_rows']+=time.perf_counter_ns()-mark
        mark=time.perf_counter_ns()
        reg=.04*np.eye(width)
        b=np.r_[-old,np.zeros(width)]
        a=lsq_linear(np.vstack((J,reg)),b,bounds=(-cfg['trust'],cfg['trust']),
                     max_iter=100).x
        move=V@a
        exclusive_ns['linear_solve']+=time.perf_counter_ns()-mark
        step=dict(iteration=iteration,columns=width,merit_before=scores(current),
                  norm=float(np.linalg.norm(move)),trials=[])
        history.append(step)
        for scale in (1.,.5,.25,.125,.0625,.03125):
            z=q+scale*move
            try: after=full(z)
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                count['rejected_domains']+=1
                step['trials'].append(dict(scale=scale,domain=str(exc)))
                continue
            merit=scores(after)
            passes=all(r['strain']<=1e-6 and r['curv']<=1. and r['ball']<=1. and r['complementary']<=1.
                       and r['phase_zero_interior']['max_ratio']<=1. and r['hold']>=.3 and r['fixed_holding_diameter_lower']>=.2*r['diameter'] for r in after)
            step['trials'].append(dict(scale=scale,merits=merit,
                  metric=[r['strain'] for r in after],curvature=[r['curv'] for r in after],
                  complementary=[r['complementary'] for r in after],balls=[r['ball'] for r in after],hold=[r['hold'] for r in after],
                  interior=[r['phase_zero_interior']['max_ratio'] for r in after],both_finite=passes))
            if max(merit)<max(step['merit_before'])-1e-7 and sum(merit)<sum(step['merit_before']):
                work+=1;finite+=int(passes);q=z;current=after
                paths.append(dict(iteration=iteration,scale=scale,q=q.tolist()))
                break
        save('completed bounded block '+str(iteration))
    return save('completed requested finite joint field steps')

def main():
    p=argparse.ArgumentParser();p.add_argument('configuration');p.add_argument('output')
    args=p.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(Path(args.configuration).read_text())
    try: report=solve(cfg,out)
    except Exception as e:
        write(out/'failure.json',dict(error=repr(e),previous_state=(out/'state.json').exists()))
        raise
    print('R938_HALF_DISK_FOLD',json.dumps({k:report[k] for k in
          ('identity','status','elapsed_seconds','q_sha256','work_accepts','all_sampled_gates','counts','exclusive_science_ns','exclusive_total_ns')}))
    for r in report['last']:
        print('R938_LOWERED_FOLD_GRID',json.dumps({k:r[k] for k in
           ('diameter','required_radius','strain','curv','ball','hold','diameter_envelope',
            'phase_zero_interior','curvature_label','ball_labels','complementary','complementary_labels','absolute_radius_curvature','absolute_radius_ball')}))

if __name__=='__main__':main()
