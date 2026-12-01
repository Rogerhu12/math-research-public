"""Differentiate the actual undivided twofold Lobatto map at a verified native response."""
import argparse,gzip,hashlib,json,sys
from pathlib import Path
import numpy as np
from q151_annulus import Annulus,Q,fl,R,W,digest,SOURCES
from q151_outer_dn import solve_adjacent
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'geometry'))
from annulus_lobatto import physical,interpolated,assemble


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','history','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--analytic-cut',type=Path,help='Use this authenticated implicit derivative of the same true value/root for a separate variational replay')
    p.add_argument('--reference-outer',type=Path,help='Original finite-difference endpoint outer packet on exactly this field, height and deep root')
    p.add_argument('--affine-native-binding',type=Path,help='Original new-target native binding for a complete affine macro metric')
    group=p.add_mutually_exclusive_group(required=True);group.add_argument('--boundary',type=Path,help='Bound actual nonlinear native response');group.add_argument('--linear-port',type=Path,help='Screen the exterior operator at the original linearized zero-height endpoint only')
    algorithm=p.add_mutually_exclusive_group()
    algorithm.add_argument('--cyclic',action='store_true',help='Use independent cyclic QR factorization for comparison')
    algorithm.add_argument('--node-nullspace',action='store_true',help='Solve all original node and midpoint rows without inverting their derivative block')
    p.add_argument('--dn-batch',type=int,default=8,help='Number of simultaneous physical height columns for the full-node factorization')
    p.add_argument('--angles',type=int,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    f=np.load(a.field);t=f['x'];H=f['Hphysical'];M=len(H);k=2*M+1;y=f['y'].T;v=f['dy'].T;assert M in (24,32,40,42,44,48) and y.shape==v.shape==(len(t),k)
    geo=json.loads(a.geometry.read_text());records=json.loads(a.history.read_text());sha=digest(a.field);row=next(x for x in records if x.get('field_sha256')==sha and x['accepted'] and x['modes']==M);metric=f['geometry'].item()
    if 'macro_affine' in geo:
        from affine_macro_model import BASE, specification, metric_key, install_background
        if a.affine_native_binding is None or not a.boundary:
            raise ValueError('A complete affine metric requires its actual new native binding and boundary')
        bound=json.loads(a.affine_native_binding.read_text());actual=bound['angular_validation'] if 'angular_validation' in bound else bound['affine_validation']
        cells=geo['log_bernstein'];coeff=f['coefficients']
        assert geo==specification(cells,coeff) and metric_key(cells)==BASE and metric_key(geo)==metric
        assert metric==row['metric']==row['fixed_full_geometry']==bound['annulus_geometry']
        assert sha==bound['annulus_sha256'] and actual['base_metric']==row.get('original_annular_metric',geo['base_metric'])==geo['base_metric']==BASE
        assert actual['schema']==('q151-angular-fixed-metric-v1' if 'angular_validation' in bound else 'q151-complete-affine-annulus-v1') and digest(a.geometry)==actual['geometry_file']==row['geometry_file_sha256']
        assert actual['annular_history']==digest(a.history) and row['source_sha256']==list(SOURCES)
        assert [float(h).hex() for h in H]==row['target_height_hex']==actual['actual_outer_height_hex']
        assert [float(q).hex() for q in coeff]==row['coefficients_hex']==actual['actual_coefficients_hex']
        assert np.asarray(y[0,:M],'<f8').tobytes()==np.asarray(bound['normalized_U'],'<f8').tobytes()
        assert row['angles']==a.angles and row['radial_nodes']==len(t) and f['R'].item()==R and f['W'].item()==W
    else:
        assert a.affine_native_binding is None and row['source_sha256']==geo['source_sha256']==list(SOURCES)
        assert any(x['metric']==metric and x['accepted'] and x['scale']==row['scale'] for x in geo['history'])
        assert hashlib.sha256(json.dumps(geo['geometry'],separators=(',',':')).encode()).hexdigest()==metric
        cells=geo['geometry']
    fl.RO=Q('.00001');cells=[(Q(l),Q(r),list(map(Q,c))) for l,r,c in cells]
    if a.boundary:
        deep=json.loads(a.boundary.with_name('return.json').read_text());z=np.load(a.boundary);assert deep['verified'] and deep['boundary_sha256']==digest(a.boundary) and deep['metric']==metric and deep['field']==sha==z['source_field'].item() and z['geometry'].item()==metric and np.asarray(z['U'],'<f8').tobytes()==np.asarray(y[0,:M],'<f8').tobytes();assert z['J'].shape==(M+1,M)
        model=Annulus(fl.numerical(cells),H,np.zeros(M),a.angles);model.U0=z['U'];model.P0=z['P'];model.J0=z['J'];source=digest(a.boundary)
    else:
        port=json.loads(a.linear_port.read_text());source=digest(a.linear_port);assert row['port_sha256']==source and port['config_sha256']==fl.CONFIG and len(port['D'])==M and port['graph_sha256']==digest(a.linear_port.with_name('graph.json.gz'))
        model=Annulus(fl.numerical(cells),H,np.asarray(port['D']),a.angles)
    if a.boundary and (M>=32 or 'macro_affine' in geo):
        if deep.get('verified_nonlinear_deep'):
            assert all(isinstance(deep.get(k),str) and len(deep[k])==64 for k in ('saved_root','bound_native_J','source_input','verified_source'))
        else:
            audit=deep['audit'];keys={'fullD','normalizedFullDefect','minLeading','minD','formalCurvature','maxPhysicalPV','actualMetric','holonomy'}
            assert set(audit)==keys and all(np.isfinite(list(audit.values()))) and min(audit['minD'],audit['minLeading'])>0
        assert deep['verified'] and max(deep['root_blocks'].values())<1e-9
        assert deep['J_shape']==[3*M+2,M] and min(deep['min_A'],deep['min_D'])>0
    variant={}
    if (a.analytic_cut is None)!=(a.reference_outer is None):
        raise ValueError('Supply both the analytic cut and the original outer packet')
    if a.analytic_cut is not None:
        if a.boundary is None or not a.node_nullspace or a.affine_native_binding is None:
            raise ValueError('Analytic replay requires the native value, its actual binding and the full-node equations')
        packet=a.analytic_cut;file_digest=digest(packet)
        replay_path=packet.with_name('analytic-comparison.json');replay=json.loads(replay_path.read_text())
        ix=[i for i,c in enumerate(replay['checks']) if c['matrix']==file_digest];assert len(ix)==1
        ix=ix[0];c=replay['checks'][ix];input_row=replay['sources'][ix]
        assert c['analytic_consistency_passed'] and c['stored_original_cut_reproduced']
        assert input_row['binding']==digest(a.affine_native_binding) and input_row['original_return']==digest(a.boundary.with_name('return.json'))
        assert input_row['real_cut']==source and input_row['state']==deep['saved_root'] and input_row['field']==sha
        assert input_row['raw_physical_J']==deep['bound_native_J'] and input_row['original_data']==deep['source_input']
        assert replay['metric']==metric
        with np.load(packet) as analytic:
            assert analytic['source_field'].item()==sha and analytic['original_boundary'].item()==source and analytic['root'].item()==deep['saved_root'] and analytic['metric'].item()==metric
            raw=analytic['raw_J'];J0=analytic['J']
            assert raw.shape==(3*M+2,M) and J0.shape==(M+1,M) and np.isfinite(raw).all() and np.isfinite(J0).all()
            assert np.array_equal(raw[-M:],np.eye(M))
            # Both variants save the same extended-precision matrix, rounded before or after the final fixed scaling.
            assert np.max(abs(J0-R*np.vstack((raw[2*M],raw[:M])))/(1+abs(J0)))<5e-16
            model.J0=J0.copy()
        rp=a.reference_outer;oldr=json.loads(rp.with_name('outer-dn.json').read_text());oldnp=np.load(rp)
        assert rp.resolve()!=(a.out/'outer-dn.npz').resolve()
        assert oldr['packet']==digest(rp) and oldr['verified_nonlinear_deep'] and oldr['modes']==M
        assert oldr['source_field']==sha and oldr['metric']==metric and oldr['endpoint_source']==source
        assert oldr['affine_native_binding']==digest(a.affine_native_binding) and oldr['collocation_nodes']==len(t)
        assert oldnp['field'].item()==sha and oldnp['metric'].item()==metric and oldnp['inner_boundary'].item()==source
        assert oldnp['physical_H'].tobytes()==np.asarray(H).tobytes() and 'analytic_cut_variation' not in oldnp.files
        variant=dict(analytic_cut_variation=file_digest,analytic_root=deep['saved_root'],analytic_comparison=digest(replay_path),original_outer_packet=digest(rp))
    if 'macro_affine' in geo:install_background(model,coeff)
    res,dom=assemble(model,t,np.concatenate([y,v],axis=1),1.);root_error=np.max(abs(res));assert root_error<3e-9 and dom>0
    n=len(t);node_audit=[];direct_v=None
    if a.node_nullspace:
        from annulus_node_nullspace import correction
        assert a.dn_batch>=1
        state=np.column_stack((y,v));x=np.empty((2,k,M));direct_v=np.empty((M+1,M))
        directions=np.eye(M)
        for j in range(0,M,a.dn_batch):
            col=slice(j,min(j+a.dn_batch,M));diag={}
            sol=correction(model,t,state,1.,outer_directions=directions[:,col],diagnostics=diag)
            assert sol.shape==(n,2*k,1+col.stop-col.start)
            x[0,:,col]=sol[0,:k,1:];x[-1,:,col]=sol[-1,:k,1:];direct_v[:,col]=sol[-1,k+M:,1:]
            assert max(diag['original_blockwise_backward'].values())<1e-11
            node_audit.append(dict(first_column=j,column_count=col.stop-j,**diag))
            del sol
        node_error=max(d['original_absolute']['node'] for d in node_audit)
        absdef=max(max(d['original_absolute'].values()) for d in node_audit)
        bw=max(max(d['original_blockwise_backward'].values()) for d in node_audit)
    elif a.cyclic:
        n=len(t);dt=np.diff(t);VY=np.empty((n,k,k));left=np.empty((n-1,k,k));right=np.empty_like(left);node_error=0.
        for i in range(0,n,16):
            sl=slice(i,i+16);_,_,fy,fv=physical(model,t[sl],y[sl],v[sl],True);VY[sl]=np.linalg.solve(fv,-fy);node_error=max(node_error,float(np.max(abs(fv@VY[sl]+fy))))
        ym,vm=interpolated(y,v,dt,.5);tm=(t[:-1]+t[1:])/2
        for i in range(0,n-1,16):
            sl=slice(i,min(i+16,n-1));_,_,fy,fv=physical(model,tm[sl],ym[sl],vm[sl],True);d=dt[sl,None,None]
            left[sl]=fy/2-1.5*fv/d+(d*fy/8-fv/4)@VY[sl];right[sl]=fy/2+1.5*fv/d+(-d*fy/8-fv/4)@VY[sl.start+1:sl.stop+1]
        bl,br=model.bc_jac(y[0],y[-1]);rhs=np.zeros((n,k,M));rhs[-1,:M]=np.eye(M)/(R*W);x=solve_adjacent(left,right,bl,br,rhs)
        absdef=float(max(np.max(abs(left@x[:-1]+right@x[1:])),np.max(abs(bl@x[0]+br@x[-1]-rhs[-1]))));denom=max(np.max(np.sum(abs(left),axis=2)+np.sum(abs(right),axis=2)),np.max(np.sum(abs(bl)+abs(br),axis=1)))*np.max(abs(x))+np.max(abs(rhs));bw=absdef/denom;assert np.isfinite(x).all() and bw<1e-11
        exterior_vy=VY[-1]
    else:
        from q151_annular_qr import solve_physical
        x,exterior_vy,node_error,absdef,bw=solve_physical(model,t,y,v,R*W)
    inner_dp=inner_d2=None
    if a.boundary:
        Ai=model.background(t[:1])[2][0];inner_second=model.wi/model.ri*(v[0,M:]+Ai*y[0,M:]);inner_d2=float(np.max(abs(inner_second-z['physical_second'])));inner_dp=float(model.wi*np.max(abs(y[0,M:]-z['P'])))
    A=model.background(t[-1:])[2][0];slope=W*y[-1,M:];second=(W/R)*(v[-1,M:]+A*y[-1,M:]);ds=W*x[-1,M:];dd=(W/R)*((exterior_vy[M:]@x[-1] if direct_v is None else direct_v)+A*x[-1,M:]);J=np.r_[ds[1:],dd[1:],ds[:1],dd[:1],np.eye(M)];value=np.r_[slope[1:],second[1:],slope[0],second[0],H]
    physical_rim=(M>=32 and (metric=='e4591df0fd113d235ea9f5f8cefab4a5aed3b6e2ebdc5048b73f3e230963ca6e' or 'macro_affine' in geo))
    if physical_rim:assert abs(W*A/R)<1e-13
    dest=a.out/'outer-dn.npz';np.savez_compressed(dest,physical_H=H,slope=slope,second=second,J=J,value=value,inner_height_transfer=model.ri*model.wi*x[0,:M],angles=2*np.arange(1,M+1),radius=R,background_slope=W,background_second=0. if physical_rim else W*A/R,field=sha,metric=metric,inner_boundary=source,nonlinear_deep=bool(a.boundary),**variant);report=dict(physical_radius=R,modes=M,angles=a.angles,collocation_nodes=n,source_field=sha,metric=metric,endpoint_source=source,verified_nonlinear_deep=bool(a.boundary),root_original_determinant_max=float(root_error),minD=dom,physical_inner_slope_difference=inner_dp,physical_inner_second_difference=inner_d2,max_nodal_elimination_error=node_error,max_tangent_equation_defect=absdef,relative_backward_error=bw,J_shape=list(J.shape),outer_D22=float(ds[1,0]),packet=digest(dest));
    if variant:
        for name,val in [('value',value),('slope',slope),('second',second)]:
            assert np.asarray(val).tobytes()==oldnp[name].tobytes(),name
        diff=J-oldnp['J'];assert np.array_equal(J[-M:],oldnp['J'][-M:])
        def peak(z):
            i=np.unravel_index(np.argmax(abs(z)),z.shape)
            return dict(max_abs=float(abs(z[i])),signed=float(z[i]),index=list(map(int,i)))
        row_scale=np.maximum(1,np.max(abs(oldnp['J']),axis=1))
        report.update(variation_method='Implicit original angular momentum and radial two-jet tangent at the same genuine nonlinear value',**variant,
                      inner_normalized_change=peak(model.J0-z['J']),outer_raw_change=peak(diff),
                      outer_by_block={n:peak(diff[q]) for n,q in [('slope',slice(0,M)),('second',slice(M,2*M)),('mean_slope',slice(2*M,2*M+1)),('mean_second',slice(2*M+1,2*M+2))]},
                      largest_row_scaled_outer_change=peak(diff/row_scale[:,None]))
        oldnp.close()
    if physical_rim:report['sampled_background_second_at_terminal']=W*A/R
    if node_audit:report.update(factorization='QR on full node rows followed by adjacent radial elimination',all_original_tangent_rows=node_audit)
    if a.affine_native_binding:report.update(affine_native_binding=digest(a.affine_native_binding),affine_geometry_file=digest(a.geometry),fixed_full_geometry=metric,complete_C2_seam_verified=False,inner_seam_scope='The raw nodal slope and second-jet discrepancies are diagnostic. Bind the exact cut-transport and actual shared Cartesian frame before a global C2 seam claim.')
    (a.out/'outer-dn.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
