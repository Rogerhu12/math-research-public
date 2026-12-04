"""Resume only the unfinished true-height material rows with centered extended entropy arithmetic."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
import r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates as E
from r938_extended_entropy_arithmetic_for_the_unfinished_actual_height_roots import PreciseSupport,RecoveredHeightCoordinates
from r938_return_the_small_support_to_both_true_open_donors_by_physical_moments import MomentReturn
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain,metric_report,balls

def rotation_metric(W):
    a,b=W[1:3];I=np.empty(a.shape[:-1]+(2,2))
    I[...,0,0]=np.sum(a*a,axis=-1);I[...,0,1]=I[...,1,0]=np.sum(a*b,axis=-1);I[...,1,1]=np.sum(b*b,axis=-1)
    g=I.mean(axis=1);C=np.linalg.inv(np.linalg.cholesky(g))
    Z=np.einsum('rai,ruij,rbj->ruab',C,I,C)-np.eye(2)
    ev=np.linalg.eigvalsh(Z);j=np.unravel_index(np.abs(ev).argmax(),ev.shape)
    return g,dict(maximum_relative_error=float(abs(ev).max()),worst_index=list(map(int,j)),
        reference_minimum_eigenvalue=float(np.linalg.eigvalsh(g).min()),
        fixed_action='u maps to u+tau modulo 2pi; one angular-average metric at each physical s',
        scope='Finite quadrature diagnostic; no continuum metric certificate or completed image-changing mark')

def main():
    cfg,tmp,out=map(Path,sys.argv[1:4]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True)
    started=time.perf_counter_ns();doc=dict(status='entered',old_support_definitions_repeated=0,
        old_physical_sections_repeated=0,old_anchor_points_recomputed=0,old_complete_rows_recomputed=0,cut_checks=[],layouts=[],errors=[],chunks=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
        print('TRUE_HEIGHT_CLOCK_PROGRESS',json.dumps(dict(status=doc['status'],layouts=len(doc['layouts']),chunks=len(doc['chunks']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save();outer=None;raw=None
    try:
        for item in c['paid_recovery_files']:
            if info(tmp/'recovery'/item['name'])!=item:raise ValueError('Changed retained partial material field '+item['name'])
        prior=json.loads((tmp/'recovery'/'summary.json').read_bytes())
        saved_rows={(a['layout'],a['row']):a for a in prior['chunks']}
        for folder,key in [('native','paid_native'),('core','paid_core'),('world','paid_world'),('fixed','paid_fixed_definition')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed retained input '+key)
        with np.load(tmp/'world'/c['paid_world']['name'],allow_pickle=False) as f:z={k:f[k].copy() for k in f.files}
        with np.load(tmp/'native'/c['paid_native']['name'],allow_pickle=False) as f:native=K.NativeRuling.restore(f)
        with np.load(tmp/'core'/c['paid_core']['name'],allow_pickle=False) as f:
            par={k:float(f[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')};CW=f['six_physical_jets'].copy()
        with np.load(tmp/'fixed'/c['paid_fixed_definition']['name'],allow_pickle=False) as f:
            centers=f['centers'].copy();radius=float(f['radius']);temperature=float(f['temperature'])
        anchors=[]
        for item in c['paid_recovery_anchors']:
            with np.load(tmp/'recovery'/item['name'],allow_pickle=False) as f:anchors.append({k:f[k].copy() for k in f.files})
        with np.load(tmp/'recovery'/c['paid_calibration']['name'],allow_pickle=False) as f:calibration={k:f[k].copy() for k in f.files}
        L=c['physical_length'];hard=[K.Hard(native,par,L,j,c['native_flat_distance']) for j in range(2)]
        rr=[K.RegisteredRim(z['left_X'],z['left_N'],z['left_u'],radius),K.RegisteredRim(z['right_X'],z['right_N'],z['right_u'],radius)]
        raw=PreciseSupport(rr,centers,radius,temperature,c['support_batch'])
        rims=[E.PhysicalRim(hard[j],raw,j,L,c['donor_chart_extent'][j]) for j in range(2)]
        outer=RecoveredHeightCoordinates(raw,hard,rims,c,calibration,anchors,prior['initial_coordinate_report'])
        world=K.World(raw,hard,outer,c);world.rims=rims;world.patches=[MomentReturn(rims[j],c['physical_core'][j],c['physical_return'][j]) for j in range(2)]
        doc['calibration']=c['paid_calibration'];doc['restored_anchor_definitions']=c['paid_recovery_anchors'];doc['initial_coordinate_report']=outer.report.copy();save()
        p0,p1=native.p0+native.v*c['native_flat_distance'],par['P']
        def pref(s):return p0+(p1-p0)*np.asarray(s)/L
        for side in range(2):
            if any(a['side']==side for a in prior['cut_checks']):
                doc['cut_checks'].extend([{**a,'restored':True} for a in prior['cut_checks'] if a['side']==side]);save();continue
            try:
                u=2*np.pi*(np.arange(c['cut_angles'])+.411)/c['cut_angles']
                outer.prepare(u)
                x=np.full(len(u),c['material_cut'][0] if side==0 else 1-c['material_cut'][1])
                W=outer.geometry(x,u)[2];Y,Q=rims[side].project(W,u);d=rims[side].sign*Y[0]
                f=out/('true-height-material-cut-'+str(side)+'.npz');np.savez_compressed(f,x=x,u=u,six_jets=W,physical_y_six=Y,physical_angle_six=Q)
                doc['cut_checks'].append(dict(side=side,definition=info(f),minimum_physical_distance=float(d.min()),coordinate_report=outer.report.copy()))
                if min(d)<=c['physical_return'][side]:raise ValueError('A new material cut remains inside the modified physical collar')
                save()
            except Exception as ex:doc['errors'].append(dict(stage='cut',side=side,error=repr(ex)));traceback.print_exc();save()
        for j,(nr,nu,shift) in enumerate(c['new_layouts']):
            try:
                u=2*np.pi*(np.arange(nu)+shift)/nu;outer.prepare(u)
                save()
                d=np.array([.19,.79,1.41,2.31,5.17,29.3])*c['physical_core'][0]
                x=np.unique(np.r_[0.,(np.arange(nr)+.293)/nr,d/L,1-d/L,1.])
                parts=[]
                for k,value in enumerate(x):
                    if (j,k) in saved_rows:
                        item=saved_rows[(j,k)]
                        with np.load(tmp/'recovery'/item['definition']['name'],allow_pickle=False) as f:
                            if float(f['x'])!=value or not np.array_equal(f['u'],u):raise ValueError('The saved row belongs to another material point set')
                            W=f['six_physical_jets'].copy()
                        parts.append(W);doc['chunks'].append({**item,'restored':True});save();continue
                    W=world.physical(np.array([L*value]),u)[:,0]
                    f=out/('extended-height-layout-'+str(j)+'-row-'+str(k)+'.npz')
                    np.savez_compressed(f,x=value,u=u,six_physical_jets=W);doc['chunks'].append(dict(layout=j,row=k,definition=info(f)));parts.append(W);save()
                W=np.stack(parts,axis=1);rep,N=metric_report(W,pref(L*x));g,gm=rotation_metric(W)
                f=out/('extended-height-complete-material-world-'+str(j)+'.npz')
                np.savez_compressed(f,x=x,s=L*x,u=u,six_physical_jets=W,unit_normal=N,angular_average_metric=g)
                X=W[0,::4,::7].reshape(-1,3);NN=N[::4,::7].reshape(-1,3)
                CN=np.cross(CW[2],CW[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
                li=np.arange(0,len(z['left_X']),128)
                X=np.vstack((X,CW[0].reshape(-1,3)[::12],z['left_X'][li],[0.,0.,par['H']]))
                NN=np.vstack((NN,CN.reshape(-1,3)[::12],z['left_N'][li],[0.,0.,1.]))
                refl=np.array([1.,1.,-1.]);X=np.vstack((X,X*refl));NN=np.vstack((NN,NN*refl))
                doc['layouts'].append(dict(definition=info(f),**rep,radial_points=len(x),angles=len(u),angular_average_metric=gm,
                    mixed_world_balls=balls(X,NN,c['test_radius'],128),coordinate_report=outer.report.copy(),collar_reports=[a.report.copy() for a in rims]))
                doc['status']='complete_new_layout_'+str(j);save()
            except Exception as ex:doc['errors'].append(dict(stage='layout',layout=j,error=repr(ex)));traceback.print_exc();save()
        doc['status']='unfinished_height_reads_recovered'
        doc['scope']='Same analytic finite-center support; extended arithmetic and a discarded Gibbs-mass estimate for its numerical evaluation. All previously completed rows and all new angle anchors are restored without evaluation. One fixed smooth body and the already retained physical collars. Only the actual material coordinate changes. Raw latitude height is strictly increasing because z_theta=cos(theta)<n_theta,R n_theta> and R>=rho I. Positive two-dimensional Jacobians are checked separately. A periodic action is explicit; its induced metric need not be rotational. Exact original material donor strips are retained by the physical collar construction.'
    finally:
        if outer is not None:doc['final_coordinate_report']=outer.report.copy()
        if raw is not None:doc['extended_precision_report']=raw.precision_report.copy()
        save();print('EXTENDED_HEIGHT_RECOVERY_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
