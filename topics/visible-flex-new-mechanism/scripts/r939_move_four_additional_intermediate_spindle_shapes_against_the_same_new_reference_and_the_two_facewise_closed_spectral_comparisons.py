"""Change four intermediate physical surfaces with the fixed new reference and local CR targets."""
import json,sys
from pathlib import Path
import numpy as np
import r939_move_the_two_actual_ordered_contact_endpoints_and_their_ball_normals_with_separate_signed_guards_on_all_three_closed_spindle_shapes as work
import r939_compare_all_closed_spindle_frames_to_the_new_actual_initial_metric_using_local_triangle_inclusions_and_both_material_layouts as spectra
import r939_replay_the_entire_changed_reference_spindle_with_a_quadratic_intrinsic_cap_cover_and_both_motion_and_material_sources as complete
import r939_inspect_the_complete_early_physical_spindle_motion_and_find_curvature_extrema_between_its_initial_and_first_positive_times as audit


def shape_mesh(X,N,F,initial,count):
    P=spectra.local.prepare(X,F,49/48)
    S=spectra.local.solve(P,11)
    lo=S['lower_candidates'];up,V=spectra.upper(X,F,11)
    grid=np.column_stack((lo[1:]/initial['upper'][1:],initial['lower'][1:]/up[1:]))
    which=np.argsort(-grid.ravel())[:count];loads=[];order=[];ratios=[]
    for where in which:
        i,side=divmod(int(where),2);i+=1
        ratio=grid[i-1,side]
        if side==0:
            g=spectra.local.spatial_load(P,S,i)[1]/initial['upper'][i]
        else:
            g=-ratio*spectra.p1_load(P,V[:,i],up[i])/up[i]
        loads.append(g);order.append([i,side]);ratios.append(ratio)
    return dict(X=X,N=N,F=F,lower=lo,upper=up,cr_vectors=S['edge_fields'],broken_fields=S['broken_fields'],
                p1_vectors=V,reciprocal_residual=S['reciprocal_residual'],order=np.array(order),loads=np.array(loads),ratios=np.array(ratios))


def systems(points,ref,count):
    return [shape_mesh(X,N,F,initial,count) for (X,N,F),initial in zip(points,ref)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);M=complete.Movie(cfg,folder)
    check=[];fixed=[]
    for k in (0,1):
        with np.load(folder/f'facewise-new-reference-closed-0-{k}.npz') as a:
            ref=dict(lower=a['CR'],upper=a['P1']);fixed.append(ref)
            np.savez_compressed(folder/f'closed-spectrum-0-{k}.npz',**ref)
    for j in cfg['closed_shape']['times']:
        t=cfg['shared_read']['times'][j]
        extra=len(M.parent.physical_layers(t))+len(M.parent.applied(t)[0])
        H=M.hard(t)
        with np.load(folder/f'shared-hard-{j}.npz') as z:
            harderr=max(np.max(abs(z['X']-H[0])),np.max(abs(z['N']-H[1])))
        np.savez_compressed(folder/f'closed-shape-hard-{j}.npz',X=H[0],N=H[1])
        for k in (0,1):
            with np.load(folder/f'shared-actual-{j}-{k}.npz') as z:
                D={n:z[n] for n in z.files}
            with np.load(folder/f'new-initial-certified-size-reference-{k}.npz') as z:
                if not np.array_equal(z['x'],D['x']) or not np.array_equal(z['u'],D['u']):raise ArithmeticError('Material pairing changed')
                D['reference_G']=z['G']
            audit_ids=np.unique(np.linspace(0,len(D['x'])-1,7,dtype=int))
            actual=M.eval(t,D['x'][audit_ids],D['u'][audit_ids],True)
            err=float(np.max(abs(complete.change.jets(actual)-D['W'][:,audit_ids])))
            changed=bool(extra or harderr>2e-10 or err>2e-8)
            with np.load(folder/f'facewise-new-reference-closed-{j}-{k}.npz') as z:
                order=z['order'];X=z['X']
                waist=int(np.sum(abs(X[:,2])<1e-13));stride=192//waist
                mesh=dict(X=X,N=z['N'],F=z['F'],order=order,loads=z['spatial_loads'],
                          ratios=np.array([z['ratios'][i-1,b] for i,b in order]))
            if changed:
                P=audit.collect(M,t,D['x'],D['u']);D.update(P)
                X,N,F,info=spectra.surface.build(D,dict(X=H[0],N=H[1]),192,29,stride)
                mesh=shape_mesh(X,N,F,fixed[k],len(order))
            np.savez_compressed(folder/f'closed-shape-world-{j}-{k}.npz',**D)
            np.savez_compressed(folder/f'closed-shape-mesh-{j}-{k}.npz',**mesh)
            row=dict(i=j,layout=k,additional_parent_layers=extra,hard_error=float(harderr),sample_jet_error=err,
                     rebuilt_actual_source=changed,active_ratios=mesh['ratios'].tolist())
            print('REGISTERED_MIDDLE_INPUT',json.dumps(row),flush=True);check.append(row)
    (out/'actual-sampled-parent-comparisons.json').write_text(json.dumps(check,allow_nan=False))
    work.eigensystems=systems
    work.main()

if __name__=='__main__':
    main()
