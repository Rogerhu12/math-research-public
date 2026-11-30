"""Solve the remaining two Gram rows and all real shell tests on two joined unit-tangent bridges."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.optimize import lsq_linear
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import (
    write,candidates,rows_at,dist_triangle)
from r938_resume_the_half_disk_with_actual_hull_faces_and_local_two_jets import (
    assess as initial_assess,selection_rows,scores as original_scores)
from r938_two_unit_tangent_bridges_through_a_middle_angular_lobe import (
    Grid,MID,COUNT,table,K,ANGLES,PANEL)

ID='R938-real-two-spatial-endpoint-moments-and-an-interior-angular-lobe-v1'
def assess(grid,q):
    row=initial_assess(grid,q)
    # The immediate predecessor has six nonlinear seed controls. Here the coordinates are genuine
    # middle positions/tangents and independent direction fields, on exactly the same prescribed g.
    row.pop('six_global_fold_controls',None)
    j=int(np.flatnonzero(grid.s==MID)[0])
    i0=grid.active_start+j*grid.na
    a=grid.state(q,0.)[0];b=grid.state(q,np.pi/2)[0]
    # Rotation and material registration shift label 0 through na/4 at phase pi/2.
    i=i0+grid.na//4
    d,k=dist_triangle(b[i],a[grid.tri]);dr,kr=dist_triangle(a[i0],b[grid.tri])
    row['middle_witness']={'material':[MID,0.],'registered_quarter_turn_vertex':i,
        'reference_vertex':i0,'quarter_turn':[b[i].tolist(),d,k],
        'reverse':[a[i0].tolist(),dr,kr],'ratio':max(d,dr)/row['diameter']}
    jets=grid.jets(q);v=jets[...,1,:];t=jets[...,2,:]/grid.d[:,None,None]
    row['three_gram_sup']=[float(np.max(np.abs(np.sum(v*v,axis=-1)-1))),
        float(np.max(np.abs(np.sum(v*t,axis=-1)))),float(np.max(np.abs(np.sum(t*t,axis=-1)-1)))]
    row['hold']=max(row['hold'],row['middle_witness']['ratio'])
    return row

def residual(grid,q,r,p):
    base=selection_rows(grid,q,r,p)
    P=grid.state(q,0.)[0];P1=grid.state(q,np.pi/2)[0]
    i,j=r['diameter_pair'];D=np.linalg.norm(P[i]-P[j])
    w=r['middle_witness']
    a,_=dist_triangle(P1[w['registered_quarter_turn_vertex']],P[grid.tri[w['quarter_turn'][2]:w['quarter_turn'][2]+1]])
    b,_=dist_triangle(P[w['reference_vertex']],P1[grid.tri[w['reverse'][2]:w['reverse'][2]+1]])
    return np.r_[base,6*max(0.,.30-a/D),6*max(0.,.30-b/D)]

def status(reports):
    return all(r['strain']<=1e-6 and max(r['curv'],r['ball'],r['complementary'],
        r['phase_zero_interior']['max_ratio'])<=1 and r['hold']>=.30 and
        r['fixed_holding_diameter_lower']>=.2*r['diameter'] for r in reports)
def scores(reports):
    return [x+4*max(0.,.30-r['middle_witness']['ratio']) for x,r in zip(original_scores(reports),reports)]

def main():
    p=argparse.ArgumentParser();p.add_argument('request',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();cfg=json.loads(args.request.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    if cfg['identity']!=ID or cfg['reach_ratio']!=.1:raise ValueError('different mathematical input')
    cost={'grid':0,'whole':0,'selected_rows_and_two_root_differences':0,'linear_solve':0}
    def timed(k,f):
        clk=time.perf_counter_ns()
        try:return f()
        finally:cost[k]+=time.perf_counter_ns()-clk
    grids=timed('grid',lambda:[Grid(**a) for a in cfg['grids']])
    q=np.zeros(COUNT);history=[];paths=[];work=whole=0;cur=None;initial=None
    counts={'full_candidates':0,'directional_points':0,'candidate_root_or_geometry_failures':0}
    def save(stage):
        result={'identity':ID,'status':stage,'q':q.tolist(),'q_sha256':hashlib.sha256(q.astype('<f8').tobytes()).hexdigest(),
               'first':initial,'last':cur,'work_accepts':work,'all_finite_gates':whole,'counts':counts,'history':history,
               'states':paths,'exclusive_ns':cost,'total_exclusive_ns':sum(cost.values()),'continuous_complete':False,
               'root_angle_count':ANGLES,'panels_each':PANEL,'middle_s':MID,'middle_lobe_power':K}
        write(out/'state.json',result);return result
    def full(z):
        counts['full_candidates']+=1
        return timed('whole',lambda:[assess(g,z) for g in grids])
    try:
        initial=cur=full(q);save('initial both actual meshes')
        for iteration,width in enumerate(cfg['subspace_columns']):
            start=time.perf_counter_ns()
            handles=[candidates(g,q,r) for g,r in zip(grids,cur)]
            def rows(z):
                return np.concatenate([residual(g,z,r,h) for g,r,h in zip(grids,cur,handles)])
            base=rows(q);V=np.eye(COUNT) if width==COUNT else np.linalg.qr(
               np.random.default_rng(938197+iteration).normal(size=(COUNT,width)))[0]
            cols=[];directions=[];fd=[]
            for v in V.T:
                h=cfg['directional_step'];pair=[None,None];issues=[]
                for back in range(4):
                    for idx,sign in enumerate((-1,1)):
                        counts['directional_points']+=1
                        try:pair[idx]=rows(q+sign*h*v)
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            pair[idx]=None;issues.append(str(exc))
                    if any(z is not None for z in pair):break
                    h/=2
                if pair[0] is not None and pair[1] is not None:
                    col=(pair[1]-pair[0])/(2*h);scheme='centered'
                elif pair[0] is not None:col=(base-pair[0])/h;scheme='backward'
                elif pair[1] is not None:col=(pair[1]-base)/h;scheme='forward'
                else:fd.append(['unavailable',h,issues]);continue
                if not np.isfinite(col).all():raise ArithmeticError('nonfinite physical residual differential')
                cols.append(col);directions.append(v);fd.append([scheme,h,issues])
            cost['selected_rows_and_two_root_differences']+=time.perf_counter_ns()-start
            step={'iteration':iteration,'columns':len(cols),'fd':fd,'before':scores(cur),'trials':[]};history.append(step)
            if not cols:save('unavailable block');continue
            J=np.array(cols).T
            def solve():
                reg=.045*np.eye(len(cols))
                return np.array(directions).T@lsq_linear(np.vstack((J,reg)),np.r_[-base,np.zeros(len(cols))],
                                          bounds=(-cfg['trust'],cfg['trust']),max_iter=120).x
            delta=timed('linear_solve',solve)
            for sh in (1.,.5,.25,.125,.0625,.03125):
                z=q+sh*delta
                try:r=full(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    counts['candidate_root_or_geometry_failures']+=1
                    step['trials'].append({'scale':sh,'failed_material_domain':str(exc)});continue
                sc=scores(r);step['trials'].append({'scale':sh,'merit':sc,'gram':[a['three_gram_sup'] for a in r],
                         'curvature':[a['curv'] for a in r],'hold':[a['hold'] for a in r],
                         'ball':[a['ball'] for a in r],'all_finite':status(r)})
                if max(sc)<max(step['before'])-1e-7 and sum(sc)<sum(step['before']):
                    work+=1;whole+=int(status(r));q=z;cur=r;paths.append(q.tolist());break
            save('completed joint block '+str(iteration))
        result=save('completed all spatial blocks')
        for a,g in zip(cur,grids):
            print('R938_MIDDLE_MOMENT_GRID',json.dumps({k:a[k] for k in ('diameter','strain','three_gram_sup','curv','ball','complementary','hold','middle_witness','lowest_metric','phase_zero_interior','support')},sort_keys=True))
        print('R938_MIDDLE_MOMENT_FINAL',json.dumps({k:result[k] for k in ('identity','q_sha256','work_accepts','all_finite_gates','counts','exclusive_ns','total_exclusive_ns')},sort_keys=True))
        write(out/'true-angle-roots.json',[t[1] for t in table(q.astype('<f8').tobytes())])
    except Exception as exc:
        save('failed with present original state');write(out/'failure.json',{'exception':repr(exc)});raise
if __name__=='__main__':main()
