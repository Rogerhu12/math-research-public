"""Run a radial-only nonlinear refinement of the original high annulus at the fixed high physical native cut."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,R,W,fl,SOURCES,assemble,physical,interpolated
from fixed_native_angular_anchor import fixed_angular_anchor
from fixed_native_phase_grid import make_fields,measure
from fixed_native_radial_root import solve,read,sha,word,write,peak
from scipy.interpolate import CubicHermiteSpline


def main(a):
    m=a.order;g=read(a.geometry);center=read(a.field.parent/'history.json');sm=read(a.shoulder/'summary.json')
    old=next(q for q in center if q.get('accepted') and q['field_sha256']==sha(a.field))
    assert tuple(old['source_sha256'])==SOURCES and m in (40,48) and a.level in ('level1','level2')
    assert sm['solver_success'] and sm['fixed'] and sm['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert sha(a.shoulder/'state.npz')==sm['raw_sha256'] and sha(a.shoulder/'physical.npz')==sm['quintic_sha256']
    with np.load(a.field) as z:
        t0=z['x'];H32=z['Hphysical'];coef=z['coefficients'];metric=z['geometry'].item();scale=float(z['scale'])
        original_field=z['base_field'].item()
    assert metric_key(g)==metric==sm['annular_metric'] and g==specification(g['log_bernstein'],coef)
    assert word(H32)==word(sm['imposed_height']) and len(H32)==32 and len(t0)==977
    H=np.r_[H32,np.zeros(m-32)]
    port=read(a.port);assert port['modes']==m and sha(a.port.with_name('graph.json.gz'))==port['graph_sha256']
    assert port['stages']==1152 and port['steps']==2048 and port['config_sha256']==fl.CONFIG
    complete=a.native/'complete.json';cut=a.native/'independent-cut/boundary.npz'
    fl.RO=Q(1,100000)
    anchor,verified=fixed_angular_anchor(complete,cut,a.field,H,port,metric)
    grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']])
    model=Annulus(grid,H.copy(),np.asarray(port['D']),512);install_background(model,coef)
    model.U0[:],model.P0[:],model.J0[:]=anchor;model.scale=1.
    a.out.mkdir(parents=True,exist_ok=False)
    write(a.out/'original-native-input.json',verified)
    t,y,v,replay=solve(model,t0,a.paid,a.grid,a.level,a.out/'original-radial',a.field,a.geometry,metric,cut,complete,H,a.tol)
    F,D=assemble(model,t,np.c_[y,v],1.);assert peak(F)<a.tol and D>0 and word(model.H)==word(H)
    r,w,A=model.background(t[-1:]);assert abs(w[0]-W)<1e-13 and abs(W*A[0]/R)<1e-13
    slope=W*y[-1,m:];second=W/R*(v[-1,m:]+A[0]*y[-1,m:])
    f=a.out/'field-000.npz';np.savez_compressed(f,x=t,y=y.T,dy=v.T,Hphysical=H,slope=slope,second=second,R=R,W=W,
                    geometry=metric,coefficients=coef,scale=scale,fraction=1.,base_field=original_field)
    gp=a.out/'geometry-000.json';gp.write_bytes(a.geometry.read_bytes())
    # Re-evaluate the solved field's measured principal thickness (it can move from the seed).
    dense=make_fields(grid,coef,H32,[(m,CubicHermiteSpline(t,y,v))],1024)
    try:
        q=measure(dense,t,9,{})
        phase_check=dict(maximum=float(np.max(q)),cell=int(np.argmax(q)),positive_chart=True)
    except FloatingPointError as exc:
        phase_check=dict(maximum=None,cell=None,positive_chart=False,reason=str(exc))
    checks=[]
    high=dense[0][0]
    for f0 in (0.,.25,.5,.75,1.):
        yy,vv=interpolated(y,v,np.diff(t),f0);V,b=physical(high,t[:-1]+f0*np.diff(t),yy,vv)
        checks.append(dict(subcell_fraction=f0,doubled_angle_projection=peak(V),angular_S=b[0],angular_D=b[1],pointwise_determinant=b[2]))
    result=dict(accepted=True,theta_modes=m,levels_radial=a.level,radial_nodes=len(t),grid_words=word(t),physical_target_H=word(H),
       target_height_hex=[float(s).hex() for s in H],metric=metric,fixed_full_geometry=metric,field=f.name,field_sha256=sha(f),
       geometry=gp.name,geometry_file_sha256=sha(gp),source_field_sha256=sha(a.field),source_sha256=list(SOURCES),
       fixed_actual_native_cut=sha(cut),fixed_analytic_native=sha(complete),verified_original_native=verified,
       source_shoulder=sm['raw_sha256'],peak_hex=float(sm['peak']).hex(),turn_caps_hex=[float(q).hex() for q in sm['turn_caps']],
       unforced_original_physical_rows=F.size,original_node_mid_boundary_residual=peak(F),positive_original_domain=D,
       field_principal_9x1024=phase_check,
       estimated_initial_phase_threshold=read(a.grid.with_suffix('.json'))['levels'][a.level]['threshold'],
       original_radial_audit=checks,refinement=replay,physical_R=R,physical_W=W,physical_near_normalized_U_distance=peak(y[0,:m]-anchor[0]),
       fresh_native_solved_at_new_U=False,checked_shoulder_at_this_new_return=False)
    write(a.out/'history.json',[result]);write(a.out/'final.json',result)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for dest in ('field','geometry','shoulder','native','port','paid','grid','out'):p.add_argument('--'+dest,type=Path,required=True)
    p.add_argument('--order',type=int,choices=[40,48],required=True);p.add_argument('--level',choices=['level1','level2'],required=True)
    p.add_argument('--tol',type=float,default=2e-9);a=p.parse_args();assert 0<a.tol<=2e-9;main(a)
