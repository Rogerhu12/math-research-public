"""Register a whole positive Gauss density and both tangent columns across the actual scalar turns."""
import hashlib
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from scipy.optimize import brentq
from r938_join_positive_longitude_densities_separately_on_each_attained_intrinsic_curvature_branch import BranchTransport,Frame
from r938_repair_the_returning_small_core_gauss_latitude_and_register_the_actual_height_of_both_tangent_columns import (
    file_info,positions,projected_metrics,quad,centroid,report,inspect_ends,differential,radial_samples,TAU)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    op=cfg['branches'];start=time.perf_counter_ns();S=dict(status='enter',cases=[],selected=[],
        old_single_segment_trials=0,old_frame_fits=0,old_shoulder_PDE=0)
    def save():
        S['inner_ns']=time.perf_counter_ns()-start
        q=out/'partial.tmp';q.write_text(json.dumps(S,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save();files={}
        for k,d in cfg['input_objects'].items():
            f=inp/d['name']
            if file_info(f)!=d:raise ValueError('Different upstream '+k)
            files[k]=f
        F=Frame.load(files['frame']);D=json.loads(files['summary'].read_bytes())
        with np.load(files['rims'],allow_pickle=False) as w:
            ends=[w['independent_left'],w['independent_right']];sample_u=w['independent_u']
            off=w['left'][0].mean(axis=0)-w['right'][0].mean(axis=0)+np.asarray(D['pose']['pole'])
        yold=radial_samples(F,op['read_rows']);arr=[];S.update(original_frame=cfg['input_objects']['frame'],centroid_offset=off.tolist())
        for n,(left,inner,a,b) in enumerate(op['cases']):
            row=dict(case=n,endpoint_width=left,turn_width=inner,phase_windows=[a,b]);S['cases'].append(row)
            try:
                T=BranchTransport(F,left,inner,[a,b],op['order'],op['end_restore'])
                row.update(turn_y=T.turn.tolist(),scalar_intervals=[[v.ta,v.tb] for v in T.segments],
                    attained_widths=[v.radius for v in T.segments],minimum_secant_densities=[v.mean_density_lower for v in T.segments],
                    minimum_central_densities=[v.central_lower for v in T.segments],phase_moments=T.phase_moments.tolist());save()
                yy=np.unique(np.r_[yold,T.breaks,np.linspace(0,T.T,op['radial_grid'])])
                V=positions(T,yy,.213,op['angular_grid'])
                y,dy=quad(T,op['height_order'],[]);base=positions(T,y,.3131,op['height_angles'])
                def height(x):
                    p=x*base['phase'][:,0];return float(off[2]+dy@(base['C']*np.cos(p)+base['D']*np.sin(p)))
                target=op['target_height'];xx=np.linspace(-op['phase_limit'],op['phase_limit'],65);h=np.array([height(x) for x in xx])
                opts=[('free_height',0.)]
                for i in np.flatnonzero((h[:-1]-target)*(h[1:]-target)<0):
                    opts.append(('registered_height',float(brentq(lambda a:height(a)-target,xx[i],xx[i+1],xtol=1e-13))))
                row.update(phase_range_heights=[float(h.min()),float(h.max())],candidates=[])
                for kind,x in opts:
                    j=projected_metrics(V,x);s=j['curl']+op['normal_penalty']*j['normal_derivative']
                    row['candidates'].append(dict(kind=kind,amplitude=x,height=height(x),metrics=j,score=s))
                    arr.append((kind,s,n,x,T))
                row['status']='measured';save()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                row.update(status='returned_no_frame',error=repr(e),where=traceback.format_exc());save()
        for kind in ('free_height','registered_height'):
            eligible=sorted((q for q in arr if q[0]==kind),key=lambda q:q[1])
            if not eligible:continue
            _,_,n,amp,T=eligible[0];T.amplitude=amp
            path=out/('full-small-core-branchwise-transport-'+kind+'.npz');T.archive(path,cfg['input_objects']['frame']['sha256'])
            item=dict(kind=kind,case=n,amplitude=amp,definition=file_info(path));S['selected'].append(item);save()
            y=np.unique(np.r_[yold,np.linspace(0,T.T,op['read_rows']+31),T.breaks])
            u=TAU*(np.arange(op['read_angles'])+.44913)/op['read_angles']
            V,q=report(T,y,u);item.update(whole=q,independent_ends=inspect_ends(T,ends,sample_u),
                centroid_material=centroid(T,off,op['check_height_order'],op['check_height_angles']).tolist(),
                derivative_test=differential(T,T.T*(np.arange(1,18)+.308)/19,TAU*(np.arange(17)*.126+.3014),op['difference_step']))
            R=BranchTransport.load(files['frame'],path).evaluate(y[::17,None],u[None,::13])
            item['replay_sup']=max(float(np.max(abs(q-V[k][::17,::13]))) for k,q in R.items())
            arrfile=out/('physical-read-of-small-core-branchwise-transport-'+kind+'.npz')
            np.savez_compressed(arrfile,y=y,u=u,**{k:V[k] for k in ('N','N_y','N_u','e','T','Uu','Uy','div','curl')})
            item['physical_read']=file_info(arrfile);save()
        S.update(status='finished_branchwise_transport',scope='Same finite 59903 metric and both original registered rim approximants. The numerical turning-point classification is checked separately from sampled curl and height. Each positive per-branch rate integrates to the complete angular difference of its two attained spherical height graphs. The independently reconstructed surface, reach and marking are open.');save()
    except BaseException as e:S.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('SMALL_CORE_BRANCH_FRAME_RESULT',json.dumps(S,allow_nan=False),flush=True)

if __name__=='__main__':main()
