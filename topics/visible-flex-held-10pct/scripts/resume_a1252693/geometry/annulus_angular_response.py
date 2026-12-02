"""Solve an angularly enlarged annular subsystem on exactly the same radial metric and return every physical outer-height derivative."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline

from affine_macro_model import BASE,SUPPORT,metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,R,W,fl,SOURCES,digest,assemble,restrict_or_lift,physical,interpolated,polynomials,values
from annulus_steer import curv
from annulus_node_nullspace import correction


def read(path):return json.loads(path.read_text())
def write(path,row):path.write_text(json.dumps(row,indent=2,allow_nan=False)+'\n')
def accepted(path):return next(v for v in read(path.parent/'history.json') if v.get('accepted') and v['field_sha256']==digest(path))


def refined_knots(model,t,sub,spacing,start):
    """Preserve every input x knot and add physical subdivisions and true support switches."""
    if sub==1 and spacing==0:return t
    radial=np.asarray(model.background(t)[0]).copy();radial[-1]=R
    assert np.all(np.diff(radial)>0) and 0<start<R
    fixed=sorted({float(v) for _,l,u in SUPPORT for v in (l,u)}|{start,R})
    pieces=[]
    for i,(l,u) in enumerate(zip(t[:-1],t[1:])):
        extra=[l+(u-l)*j/sub for j in range(sub)]
        if spacing and radial[i+1]>start:
            lo=max(start,radial[i]);hi=radial[i+1]
            cuts=[lo]+[v for v in fixed if lo<v<hi]+[hi]
            for a,b in zip(cuts,cuts[1:]):
                count=max(1,int(np.ceil((b-a)/spacing)))
                for j in range(count+1):
                    rr=a+(b-a)*j/count
                    if radial[i]<rr<radial[i+1]:
                        x=np.log(rr/model.ri)
                        if l<x<u:extra.append(float(x))
        # Keep an original endpoint on collisions at the x rounding scale. An exact
        # rational physical support endpoint can differ from this by a few ulps;
        # the continuous audit splits again at its exact declared input radius.
        tol=8*max(np.spacing(float(u)),np.spacing(float(l)))
        kept=[l]
        for value in sorted(extra):
            if value-kept[-1]>tol and u-value>tol:kept.append(value)
        pieces.extend(kept)
    knots=np.r_[pieces,t[-1]]
    assert np.all(np.diff(knots)>0) and np.array_equal(knots[np.searchsorted(knots,t)],t)
    if spacing:
        r=np.asarray(model.background(knots)[0]).copy();r[-1]=R
        assert np.max(np.minimum(np.diff(r),np.maximum(r[1:]-start,0)))<=spacing*(1+1e-11)
    return knots


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','port','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--verified-unit-iterate',type=Path,help='Import a separately reached unit residual-homotopy root after independently replaying all original rows and fixed physical input')
    p.add_argument('--verified-partial-arc',type=Path,help='Previously attained positive partial residual-homotopy state for this exact high affine native center.')
    p.add_argument('--partial-attempts',type=Path)
    p.add_argument('--same-height-unit-continue',type=Path,help='Continue the genuine M48 unforced fixed-height Newton system from its funded last iterate, with original all-row rechecks and no fixed iteration limit.')
    p.add_argument('--free-height-from-reduced',type=Path,help='Solve true unforced annular rows with all common H free, starting from a separately paid fixed-H unit trial. The output H must be imposed on a freshly solved shoulder.')
    p.add_argument('--reduced-physical-nodes',action='store_true',help='Eliminate all original nodal radial derivatives before nonlinear residual evaluation; try the unit equations and independently continue their retained midpoint/BC source.')
    p.add_argument('--arc-steps',type=int,default=90);p.add_argument('--arc-attempts',type=int,default=128)
    p.add_argument('--arc-length',type=float,default=.003)
    p.add_argument('--modes',type=int,required=True);p.add_argument('--angles',type=int,default=400)
    p.add_argument('--physical-depth',type=int,default=8,help='Native far truncation depth at this one fixed physical metric')
    p.add_argument('--original-design',type=Path,help='Hash-bound original native design.json; required to compare a longer stable graph with its physical far and step policy')
    p.add_argument('--rim-shoulder',type=Path,help='A complete accepted Dirichlet shoulder packet, used as the present trace iterate')
    p.add_argument('--rim-vector',type=Path,help='JSON with metric and length-M target_height_hex, including all low modes')
    p.add_argument('--shoulder-anchor',type=Path,help='Bind the fixed physical shoulder peak and both signed-turn caps while changing every trace variable')
    for k in ('tensor','cap','basis'):p.add_argument('--'+k,type=Path)
    p.add_argument('--basis-scale',type=float,help='Proportional physical rim from the original q151 three-source Cartesian coefficients')
    p.add_argument('--boundary',type=Path,help='Optional actual same-metric native anchor. If lower order, only its block is used.')
    p.add_argument('--native-anchor-field',type=Path)
    p.add_argument('--fixed-angular-completion',type=Path,help='Bind the full high-order nonlinear cut solved at explicitly zero-extended U32 and its original analytic physical Jacobian')
    p.add_argument('--step',type=float,default=.25);p.add_argument('--min-step',type=float,default=1/65536)
    p.add_argument('--tol',type=float,default=3e-9);p.add_argument('--iterations',type=int,default=13)
    p.add_argument('--max-attempts',type=int,default=120);p.add_argument('--sub',type=int,default=1)
    p.add_argument('--macro-spacing',type=float,default=0.,help='Maximum added radial spacing in physical units; zero preserves the existing mesh')
    p.add_argument('--macro-start',type=float,default=.018,help='Refine physical radii beyond this point, splitting at every fixed macro support')
    p.add_argument('--full-dn',action='store_true',help='Differentiate with respect to every independent outer height, including every low mode')
    p.add_argument('--dn-batch',type=int,default=16);p.add_argument('--audit-newton',action='store_true')
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    if (a.out/'history.json').exists():raise FileExistsError('Select a fresh output directory')
    f=np.load(a.field);source_record=accepted(a.field);src=digest(a.field);spec=read(a.geometry);key=f['geometry'].item()
    assert tuple(source_record['source_sha256'])==SOURCES
    if 'macro_affine' in spec:
        c=f['coefficients'];cells=spec['log_bernstein'];assert spec==specification(cells,c) and key==metric_key(spec)
    else:
        c=np.zeros(13);cells=spec['geometry'];assert key==BASE==metric_key(cells) and tuple(spec['source_sha256'])==SOURCES
    old=len(f['Hphysical']);m=a.modes;k=2*m+1
    assert 1<=m<=48 and max(m,old)<=48 and a.angles>6*m and 1<=a.sub<=16
    assert 0<a.min_step<=a.step<=1 and a.dn_batch>=1
    port=read(a.port)
    assert port['config_sha256']==fl.CONFIG and port['graph_sha256']==digest(a.port.with_name('graph.json.gz'))
    assert port['modes']==len(port['D'])>=m and np.isfinite(port['D']).all()
    assert 8<=a.physical_depth<=32 and port['steps']==2048 and port['stages']==144*a.physical_depth
    if a.physical_depth==8:
        assert port['verified_prefix_graph_sha256']==fl.GRAPH
    else:
        assert a.original_design and digest(a.original_design)==fl.CONFIG
        original=read(a.original_design)
        assert original['depth']==8 and port['depth']==a.physical_depth and port['original_graph_sha256']==fl.GRAPH
        assert port['linear_far']==original['linearFar'] and port['steps']==original['linearSteps']
    D=np.array(port['D'][:m])
    rim=sum(v is not None for v in (a.rim_shoulder,a.rim_vector,a.basis_scale));assert rim==1
    if a.rim_shoulder:
        b=read(a.rim_shoulder/'summary.json')
        assert b['solver_success'] and b['fixed'] and b['terminal_kind']=='prescribed-physical-Dirichlet-height' and b['annular_metric']==key
        assert digest(a.rim_shoulder/'physical.npz')==b['quintic_sha256'] and digest(a.rim_shoulder/'state.npz')==b['raw_sha256']
        h0=np.asarray(b['imposed_height']);assert len(h0)==b['modes'] and len(h0)<=48
        H=np.zeros(m);H[:min(len(h0),m)]=h0[:min(len(h0),m)]
        rim_source=dict(kind='current finite Dirichlet shoulder trace where the angular chart is the identity at R',physical_sha256=b['quintic_sha256'],reported_nonzero_modes=len(h0),additional_zeros_only_provisional=bool(m>len(h0)))
    elif a.rim_vector:
        target=read(a.rim_vector);assert target['metric']==key
        H=np.array([float.fromhex(x) for x in target['target_height_hex']]);assert H.shape==(m,)
        rim_source=dict(kind='all independent current joint trace variables',source=digest(a.rim_vector))
    else:
        inputs=(a.tensor,a.cap,a.basis);assert all(inputs) and tuple(digest(v) for v in inputs)==SOURCES
        g,df=polynomials(*inputs);assert df['exact_common_cartesian_twojet']
        H=np.array([float(values(g[2,2*j],Q(1))[0]) for j in range(1,m+1)])*a.basis_scale
        # The rounded stored values are the defining overlap, as in the original reference refinement.
        assert a.basis_scale==float(f['scale']) and np.max(abs(H[:min(m,old)]-f['Hphysical'][:min(m,old)]))<1e-16
        H[:min(m,old)]=f['Hphysical'][:min(m,old)]
        rim_source=dict(kind='full frozen regular-cap radial polynomial evaluated independently at each high mode',scale=a.basis_scale,three_source_hashes=SOURCES)
    sp=a.shoulder_anchor or a.rim_shoulder
    if sp:
        sm=read(sp/'summary.json')
        assert sm['solver_success'] and sm['fixed'] and sm['annular_metric']==key and sm['terminal_kind']=='prescribed-physical-Dirichlet-height'
        assert digest(sp/'state.npz')==sm['raw_sha256'] and digest(sp/'physical.npz')==sm['quintic_sha256']
        rim_source.update(fixed_peak_hex=float(sm['peak']).hex(),fixed_turn_caps_hex=[float(v).hex() for v in sm['turn_caps']],fixed_reference_shoulder_raw=sm['raw_sha256'],fixed_reference_shoulder_physical=sm['quintic_sha256'])
        if a.rim_vector and 'fixed_peak_hex' in target:
            assert target['fixed_peak_hex']==rim_source['fixed_peak_hex'] and target['fixed_turn_caps_hex']==rim_source['fixed_turn_caps_hex']
    assert np.isfinite(H).all();fl.RO=Q(1,100000)
    grid=fl.numerical([(Q(l),Q(u),list(map(Q,v))) for l,u,v in cells])
    anchor=None;angular_binding=None;near='true zero-height Robin derivative'
    if a.fixed_angular_completion:assert a.boundary and a.rim_shoulder and a.native_anchor_field and a.native_anchor_field.resolve()==a.field.resolve()
    if a.boundary:
        rec=read(a.boundary.with_name('return.json'));bb=np.load(a.boundary)
        af=a.native_anchor_field or a.field;az=np.load(af);ar=accepted(af)
        assert rec['verified'] and rec['boundary_sha256']==digest(a.boundary) and digest(af)==bb['source_field'].item()==rec['field']
        assert az['geometry'].item()==bb['geometry'].item()==rec['metric']
        if az['geometry'].item()!=key:
            # Only the unaltered common e459 native germ can be transferred.
            ak=az['geometry'].item()
            assert ak==BASE or ('coefficients' in az and metric_key(specification(cells,az['coefficients']))==ak)
            assert az['x'][0]==0 and az['x'][-1]==grid[1]
        if a.fixed_angular_completion:
            from fixed_native_angular_anchor import fixed_angular_anchor
            anchor,angular_binding=fixed_angular_anchor(a.fixed_angular_completion,a.boundary,af,H,port,key)
            assert len(anchor[0])==m
            near='full original high-order affine response at fixed zero-extended U32, analytic physical Jacobian'
        else:
            a0=len(bb['U']);assert a0<=m and bb['J'].shape==(a0+1,a0) and np.array_equal(bb['U'],az['y'][:a0,0])
            anchor=[bb[k].copy() for k in ('U','P','J')]
            near='full affine response at named nonlinear anchor' if a0==m else 'lower-order nonlinear anchor block plus original zero-height high-mode diagonal'
    def make(n):
        md=Annulus(grid,H.copy(),D,n)
        if np.any(c):install_background(md,c)
        if anchor:
            a0=len(anchor[0]);md.U0[:a0]=anchor[0];md.P0[:a0+1]=anchor[1];md.J0[:a0+1,:a0]=anchor[2]
        return md
    md=make(a.angles);ck=make(max(2*a.angles,512));t=f['x']
    assert t[0]==0 and t[-1]==grid[1]
    y=restrict_or_lift(f['y'].T,m);v=restrict_or_lift(f['dy'].T,m)
    assert a.macro_spacing>=0 and np.isfinite(a.macro_spacing)
    if a.sub>1 or a.macro_spacing:
        interp=CubicHermiteSpline(t,y,v)
        t=refined_knots(md,t,a.sub,a.macro_spacing,a.macro_start);y,v=interp(t),interp(t,1)
    if a.verified_unit_iterate:
        verified=read(a.verified_unit_iterate.with_suffix('.json'));u=np.load(a.verified_unit_iterate)
        assert verified['sha256']==digest(a.verified_unit_iterate) and verified['fraction']==1.
        assert verified['seed']==src and verified['metric']==key and verified['source_port']==digest(a.port)
        assert a.boundary and verified['source_cut']==digest(a.boundary) and verified['root_original_residual']<a.tol
        assert np.array_equal(u['Hphysical'],H) and np.array_equal(u['coefficients'],c) and np.array_equal(u['x'],t)
        assert u['geometry'].item()==key and int(u['angles'])==a.angles and u['state'].shape==(len(t),2*k)
        y,v=np.split(u['state'],2,axis=1)
        rz,dd=assemble(md,t,u['state'],1.);assert dd>0 and float(np.max(abs(rz)))<a.tol
    x=np.c_[y,v];base,domain=assemble(md,t,x,1.);assert np.isfinite(base).all() and domain>0
    if a.same_height_unit_continue:
        assert a.fixed_angular_completion and a.boundary and a.rim_shoulder and not a.rim_vector
        assert not a.verified_partial_arc and not a.reduced_physical_nodes and not a.verified_unit_iterate and not a.free_height_from_reduced
        from fixed_native_kept_unit import solve as kept_unit_solve
        x=kept_unit_solve(md,t,a.same_height_unit_continue,a.out/'fixed-height-unit',a.field,a.geometry,key,
                          a.boundary,a.fixed_angular_completion,H,a.tol)
        base,domain=assemble(md,t,x,1.);assert domain>0 and float(np.max(abs(base)))<a.tol
    if a.free_height_from_reduced:
        assert a.fixed_angular_completion and a.boundary and a.rim_shoulder and not a.rim_vector
        assert not a.verified_partial_arc and not a.reduced_physical_nodes and not a.verified_unit_iterate
        from fixed_native_free_height import solve as free_height_solve
        reference_H=H.copy()
        x,H,new_binding=free_height_solve(md,t,a.free_height_from_reduced,a.out/'free-height',a.field,a.geometry,key,
                                          a.boundary,a.fixed_angular_completion,reference_H,a.tol)
        md.H[:]=H;ck.H[:]=H
        target=dict(metric=key,target_height_hex=[float(z).hex() for z in H],source_field_sha256=src,
                    initial_reference_height_hex=[float(z).hex() for z in reference_H],fixed_peak_hex=rim_source['fixed_peak_hex'],
                    fixed_turn_caps_hex=rim_source['fixed_turn_caps_hex'],original_free_height_return=new_binding,
                    original_high_native_cut=digest(a.boundary),reference_shoulder=digest(a.rim_shoulder/'summary.json'))
        a.rim_vector=a.out/'earned-common-height.json';write(a.rim_vector,target)
        rim_source=dict(rim_source,kind='independently solved free common heights; initial shoulder supplied peak/turn caps and seed',
                        initial_reference_height_hex=target['initial_reference_height_hex'],actual_target=digest(a.rim_vector),
                        fresh_same_height_shoulder_required=True)
        base,domain=assemble(md,t,x,1.);assert domain>0 and float(np.max(abs(base)))<a.tol
    if a.reduced_physical_nodes:assert a.verified_partial_arc
    if a.verified_partial_arc:
        assert a.fixed_angular_completion and a.partial_attempts and not a.verified_unit_iterate
        if a.reduced_physical_nodes:
            from fixed_native_reduced_continuation import solve
        else:
            from fixed_native_angular_fold import solve
        x=solve(md,t,x,base,a.verified_partial_arc,a.partial_attempts,a.out/'arc',a.tol,
                dict(field=src,metric=key,native_cut=digest(a.boundary),complete_native=digest(a.fixed_angular_completion),
                     partial_angle=m,original_angle_samples=a.angles,port=digest(a.port),prescribed_H_hex=[float(v).hex() for v in H]),
                a.arc_steps,a.arc_attempts,a.arc_length)
        base,domain=assemble(md,t,x,1.);assert domain>0 and float(np.max(abs(base)))<a.tol
    # R_tau(X)=F(X)-(1-tau)F(X0), with unchanged g and prescribed current trace.
    # Only tau=1 is counted as an accepted unmodified physical annulus.
    st=0.;inc=a.step;prev=None;attempts=[];successes=[];logs=[];goal=1. if max(abs(base))<a.tol else inc
    for iteration in range(a.max_attempts):
        offset=(1-goal)*base
        pred=x.copy() if prev is None else x+(goal-st)/(st-prev[0])*(x-prev[1])
        norms=[];done=False;failure=None
        try:
            for it in range(a.iterations+1):
                Fval,dom=assemble(md,t,pred,1.);res=Fval-offset;norms.append(float(np.max(abs(res))))
                if dom>0 and norms[-1]<a.tol:done=True;break
                if it==a.iterations:break
                diag={} if a.audit_newton else None
                dx=correction(md,t,pred,1.,residual_offset=offset,diagnostics=diag)
                if diag is not None:logs.append(dict(fraction=goal,iteration=it,**diag))
                merit=res@res
                for j in range(13):
                    trial=pred-dx*2.**(-j);v0,d0=assemble(md,t,trial,1.);v0-=offset
                    if d0>0 and v0@v0<merit:pred=trial;break
                else:break
        except (FloatingPointError,np.linalg.LinAlgError) as ex:failure=str(ex)
        attempts.append(dict(fraction=goal,homotopy_residual=norms,success=done,failure=failure))
        write(a.out/'attempts.json',attempts)
        if logs:write(a.out/'linear-row-rechecks.json',logs)
        if not done:
            inc=(goal-st)/2
            if inc<a.min_step:raise RuntimeError('Minimum residual-homotopy step reached; no new original root at this order')
            goal=st+inc;continue
        prev=st,x;x=pred;st=goal;successes.append(st)
        print('collocation continuation',m,st,norms[-1],flush=True)
        if st==1:break
        yy,vv=np.split(x,2,axis=1)
        np.savez_compressed(a.out/'latest-homotopy.npz',x=t,y=yy.T,dy=vv.T,metric=key,fraction=st)
        inc=min(a.step,inc*1.4,1-st);goal=1. if 1-st<=inc*(1+1e-12) else st+inc
    if st!=1:raise RuntimeError('No accepted original angular root before the attempt limit')
    res,dom=assemble(md,t,x,1.);assert float(max(abs(res)))<a.tol and dom>0
    y,v=np.split(x,2,axis=1);checks=[]
    for z in (0.,.25,.5,.75,1.):
        yt,vt=interpolated(y,v,np.diff(t),z);rr,dd=physical(ck,t[:-1]+z*np.diff(t),yt,vt)
        checks.append(dict(radial_fraction=z,projected=float(np.max(abs(rr))),S=float(dd[0]),D=float(dd[1]),raw=float(dd[2]),physical_Darboux=float(dd[3])))
    K,S=curv(t,x,m,md.background(t),257);A=md.background(t[-1:])[2][0];sl=W*y[-1,m:];ss=W/R*(v[-1,m:]+A*y[-1,m:])
    dest=a.out/'field-000.npz';np.savez_compressed(dest,x=t,y=y.T,dy=v.T,Hphysical=H,slope=sl,second=ss,R=R,W=W,geometry=key,coefficients=c,scale=float(f['scale']),fraction=1.,base_field=f['base_field'] if 'base_field' in f else src)
    gg=a.out/'geometry-000.json';gg.write_bytes(a.geometry.read_bytes())
    trace_sha=digest(a.rim_vector) if a.rim_vector else digest(a.rim_shoulder/'summary.json') if a.rim_shoulder else metric_key(rim_source)
    status=dict(accepted=True,field=dest.name,field_sha256=digest(dest),geometry=gg.name,geometry_file_sha256=digest(gg),metric=key,fixed_full_geometry=key,
                base_field_sha256=str(f['base_field'].item()) if 'base_field' in f else src,source_sha256=SOURCES,port_sha256=digest(a.port),frequency_port_modes=len(port['D']),
                source_field_sha256=src,added_macro_maximum_step=a.macro_spacing,added_macro_start=a.macro_start,physical_depth=a.physical_depth,stage_count=port['stages'],physical_graph_sha256=port['graph_sha256'],original_annular_metric=BASE,target_sha256=trace_sha,rim=rim_source,represented_frequencies=list(range(2,2*m+1,2)),modes=m,angles=a.angles,radial_nodes=len(t),R=R,W=W,scale=float(f['scale']),fraction=1.,original_node_mid_boundary_residual=float(max(abs(res))),
                target_height_hex=list(map(float.hex,map(float,H))),coefficients_hex=list(map(float.hex,map(float,c))),native_model=near,native_boundary_sha256=digest(a.boundary) if a.boundary else None,
                anchor_field_sha256=digest(a.native_anchor_field or a.field) if a.boundary else None,nonlinear_deep_at_this_field=False,homotopy_points=successes,checks=checks,minS=float(np.min(S)),sampled_local_principal=float(np.max(K)))
    if angular_binding:
        status['fixed_native_angular_anchor']=angular_binding
        status['actual_new_native_U_distance']=float(np.max(abs(y[0,:m]-anchor[0])))
    write(a.out/'history.json',[status]);write(a.out/'final.json',status)
    if not a.full_dn:return
    slopes=[];seconds=[];inner=[];diag=[]
    for i in range(0,m,a.dn_batch):
        end=min(i+a.dn_batch,m);directions=np.eye(m)[:,i:end];dd={}
        answer=correction(md,t,x,1.,outer_directions=directions,diagnostics=dd)[:,:,1:]
        assert max(dd['original_blockwise_backward'].values())<1e-8
        slopes.append(W*answer[-1,m:k]);seconds.append(W/R*(answer[-1,k+m:]+A*answer[-1,m:k]));inner.append(md.ri*md.wi*answer[0,:m])
        diag.append(dict(first_column=i,past_last=end,**dd))
    ds=np.column_stack(slopes);d2=np.column_stack(seconds);J=np.r_[ds[1:],d2[1:],ds[:1],d2[:1],np.eye(m)]
    value=np.r_[sl[1:],ss[1:],sl[0],ss[0],H];dest2=a.out/'outer-dn.npz'
    assert abs(W*A/R)<1e-13 and abs(md.background(t[-1:])[1][0]-W)<1e-13
    endpoint=digest(a.boundary) if a.boundary else digest(a.port)
    backward=max(max(item['original_blockwise_backward'].values()) for item in diag)
    max_abs=max(max(item['original_absolute'].values()) for item in diag)
    np.savez_compressed(dest2,physical_H=H,slope=sl,second=ss,J=J,value=value,inner_height_transfer=np.column_stack(inner),angles=2*np.arange(1,m+1),radius=R,background_slope=W,background_second=0.,field=digest(dest),metric=key,inner_boundary=endpoint,nonlinear_deep=False)
    write(a.out/'outer-dn.json',dict(packet=digest(dest2),field=digest(dest),source_field=digest(dest),metric=key,modes=m,physical_depth=a.physical_depth,physical_graph_sha256=port['graph_sha256'],angles=a.angles,collocation_nodes=len(t),physical_radius=R,endpoint_source=endpoint,relative_backward_error=backward,max_tangent_equation_defect=max_abs,root_original_determinant_max=float(max(abs(res))),minD=dom,sampled_background_second_at_terminal=W*A/R,J_shape=list(J.shape),near=near,verified_nonlinear_deep=False,original_rows=diag,scope='Every current outer height, including every low mode, is independently variable at this fixed metric. Rebind the actual full nonlinear native endpoint at this new U and solve the true shoulder before claiming a joined root.'))
if __name__=='__main__':main()
