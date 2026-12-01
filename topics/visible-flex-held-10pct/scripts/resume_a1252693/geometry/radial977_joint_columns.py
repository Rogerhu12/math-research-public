"""All joint physical variational columns at the actual 977-knot cut, including the fixed-base metric source."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from annulus_lobatto import Annulus, Q, R, W, assemble, fl, interpolated, physical
from annulus_node_nullspace import correction
from affine_macro_model import BASE, SUPPORT, install_background, metric_key, modification, specification
import annulus_steer as steer
from run_angular_refinement import digest,read,rules,write
from q151_annulus import SOURCES


FIELD='bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a'
GEO='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
METRIC='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
RAW='a17cef96631f95b67a8820847f0e5a667522838d0f5f339a5832d459184da20c'
PHYS='d63dbc011d4b601009eb6177a62ab2cd3ae2d09068bac721212abed61eebf38f'
SHJ='de3c6437d87e1dc6abd8ee40df53905c3a90a196f70a80ee2816314c80e4b5bd'
HEIGHT='ac6cd2f59c50abbe4ceb240ce07c550f1a6bb5307c1ba8847a714483907ebf2a'
NW=len(SUPPORT)


def locate(folder,name,token):
    found=sorted(p for p in folder.rglob(name) if digest(p)==token)
    if not found:raise FileNotFoundError(f'{name} / {token}')
    return found[0]


def bits(x):
    return np.asarray(x,dtype='<f8').tobytes()


def fixed_basis(background,t):
    """The unit vectors refer to the unmodified log-Bernstein base, even at nonzero c."""
    r,w,A=background(t);wp=A*w/r
    cols=[modification(r,w,wp,unit) for unit in np.eye(NW)]
    return np.column_stack([p for p,_ in cols]),np.column_stack([q for _,q in cols])


def verify_direct_source(md,original,grid,y,v,forcing):
    """Differentiate the full undivided original physical rows independently in complex arithmetic."""
    rr=md.background(grid)[0];pick=[0,len(grid)-1]
    for _,lo,hi in SUPPORT:
        for f in (.23,.50,.77):
            pick.append(int(np.argmin(abs(rr-(float(lo)+(float(hi)-float(lo))*f)))))
    pick=np.unique(pick);t=grid[pick];yy=y[pick];vv=v[pick]
    r,w,A=md.background(t);eta,ep=fixed_basis(original,t);analytic=forcing(t,yy,vv)[:,:,:NW]
    trial=copy.copy(md);cs=1e-25j;errors=[]
    for j in range(NW):
        # w(z)=w(c)+z*eta where eta is fixed from w0, not from w(c).
        wc=w+cs*eta[:,j];Ac=(A*w+cs*r*ep[:,j])/wc
        trial.background=lambda at:(r,wc,Ac)
        res,_=physical(trial,t,yy,vv)
        observed=-res.imag/cs.imag;d=float(np.max(abs(observed-analytic[:,:,j])))
        errors.append(d/max(1.,float(np.max(abs(observed)))))
    assert max(errors)<1e-10 and len(t)<=96
    return dict(test_rows=len(t),original_projected_source_relative_by_direction=errors)


def sampled_guards(md,background,t,y,v,tangent,out):
    """Keep the complete sampled symmetric shape matrix and all 45 first variations, including ties."""
    m=md.M;k=2*m+1;q=NW+m;rad=np.empty(2*len(t)-1)
    rad[::2]=t;rad[1::2]=(t[:-1]+t[1:])/2
    ym,vm=interpolated(y,v,np.diff(t),.5)
    # Assemble 2*(n-1)+1 sampled circles from exactly the same Hermite trace.
    T=md.co[:,:md.co.shape[1]//4+1].T
    T1=md.dt[:,:T.shape[0]].T;T2=md.dtt[:,:T.shape[0]].T
    N=len(rad);na=len(T);r,w,A=md.background(rad);eta,ep=fixed_basis(background,rad)
    eta=np.c_[eta,np.zeros((N,m))];ep=np.c_[ep,np.zeros((N,m))]
    base=np.empty((N,na,6));dS=np.empty((N,na,q));dB=np.empty((N,na,3,q))
    smooth=np.empty((N,na),dtype=bool);dk=np.empty((N,na,q))
    step=1e-25j;finalD=np.inf
    for i in range(N):
        j=i//2
        if i%2:
            Y,V=ym[j],vm[j];h=t[j+1]-t[j]
            L,Lv=np.split(tangent[j],2);U,Uv=np.split(tangent[j+1],2)
            direction=(L+U)/2+h*(Lv-Uv)/8
            velocity=1.5*(U-L)/h-(Lv+Uv)/4
        else:
            Y,V=y[j],v[j];direction,velocity=np.split(tangent[j],2)
        def lift(val,der):return val[:,None]+step*der
        u=lift(T1[:,1:]@Y[:m],T1[:,1:]@direction[:m])
        utt=lift(T2[:,1:]@Y[:m],T2[:,1:]@direction[:m])
        p=lift(T@Y[m:],T@direction[m:])
        bp=lift(T1@Y[m:],T1@direction[m:])-u
        vp=lift(T@V[m:],T@velocity[m:])
        wc=w[i]+step*eta[i];ec=1+wc**2;ac=wc/r[i]
        Ac=(A[i]*w[i]+step*r[i]*ep[i])/wc
        s=1+p+ec*utt;D=1-wc**2*((1+p)**2/ec+u*u)
        assert np.min(D.real)>0
        X=ac/ec*(vp+Ac*(1+p)/ec)/np.sqrt(D)
        Yc=ac*bp/np.sqrt(ec*D);Z=ac*((1+p)/ec+utt)/np.sqrt(D)
        bx,by,bz=X.real[:,0],Yc.real[:,0],Z.real[:,0]
        tr=bx+bz;gap=np.hypot(bx-bz,2*by);K=(abs(tr)+gap)/2
        dX=X.imag/step.imag;dY=Yc.imag/step.imag;dZ=Z.imag/step.imag
        dS[i]=s.imag/step.imag;dB[i]=np.stack((dX,dY,dZ),axis=1)
        base[i]=np.stack((s.real[:,0],K,bx,by,bz,D.real[:,0]),axis=1)
        eps=1e-12*np.maximum(1,abs(bx)+abs(bz)+2*abs(by));ok=(gap>eps)&(abs(tr)>eps)
        smooth[i]=ok
        dk[i]=0.
        dk[i,ok]=.5*(np.sign(tr[ok,None])*(dX[ok]+dZ[ok])+((bx-bz)[ok,None]*(dX[ok]-dZ[ok])+4*by[ok,None]*dY[ok])/gap[ok,None])
        finalD=min(finalD,float(np.min(base[i,:,5])))
    assert all(np.isfinite(z).all() for z in (base,dS,dB,dk))
    full=out/'all-sampled-shape.npz'
    np.savez_compressed(full,radial_t=rad,r=r,theta=2*np.pi*np.arange(na)/md.co.shape[1],base_S_K_X_Y_Z_D=base,dS=dS,dshape_X_Y_Z=dB,
                        differentiable=smooth,field=FIELD,metric=METRIC)
    # The design packet includes every near-characteristic/high-K guard. The
    # full-grid packet above retains every other node and midpoint for replay.
    take=(base[:,:,0]<.58)|(base[:,:,1]>2.95)
    ii,jj=np.where(take);M=base[take];grad=dS[take];G=dk[take].copy()
    ties=np.flatnonzero(~smooth[take]);B=dB[ii[ties],jj[ties]]
    # For a nonsmooth row ||sum p_j dB_j||_op <= sum |p_j| ||dB_j||_op.
    # The exact 2x2 affine matrix also remains available for every sampled row.
    weyl=(abs(B[:,0]+B[:,2])+np.hypot(B[:,0]-B[:,2],2*B[:,1]))/2
    G[ties]=np.nan
    assert np.isfinite(weyl).all()
    subset=dict(guard_samples=np.c_[ii,jj,M[:,0],M[:,1]],guard_dS=grad[:,:NW],guard_dSH=grad[:,NW:],
                guard_dK=G[:,:NW],guard_dKH=G[:,NW:],nonsmooth_indices=ties,nonsmooth_Weyl=weyl,
                nonsmooth_dshape_X_Y_Z=B,guard_radial_t=rad,guard_radial_physical_r=r,
                guard_sample_node_or_midpoint=ii%2)
    report=dict(archived_sampled_shape=digest(full),radial_circles=N,angles_on_fundamental_quadrant=na,
                sampled_minS=float(base[:,:,0].min()),sampled_maxK=float(base[:,:,1].max()),sampled_minD=finalD,
                active_guard_count=len(ii),nonsmooth_active_count=len(ties),nonsmooth_all_count=int(np.sum(~smooth)),
                guard_basis='Twofold reflection symmetry. All original nodes and their Hermite midpoints. shape=(X,Y;Y,Z). At spectral ties use nonsmooth_Weyl @ abs(delta), or exact norm of the affine 2x2 shape matrix. Sampled guards are local continuation data.')
    return subset,report

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    a=p.parse_args();r=a.root.resolve();out=r/'joint-977-45';out.mkdir()
    fine=locate(r/'fine','field-000.npz',FIELD);folder=fine.parent;row=read(folder/'final.json')
    gfile=folder/row['geometry'];g=read(gfile);z=np.load(fine)
    assert digest(gfile)==GEO and row['field_sha256']==FIELD and row['accepted'] and row['source_sha256']==list(SOURCES)
    assert row['metric']==row['fixed_full_geometry']==METRIC==z['geometry'].item() and metric_key(g)==METRIC
    assert any(x['accepted'] and x['field_sha256']==FIELD for x in read(folder/'history.json'))
    assert row['modes']==32 and row['angles']==264 and row['radial_nodes']==977 and row['physical_depth']==8
    cap=r/'new-cap/radial-native';progress=read(cap/'progress.json');manifest=read(cap/'science-manifest.json')
    boundary=cap/'independent-cut/boundary.npz';outer=cap/'outer/outer-dn.npz'
    root=cap/'root/verified-state.npz';cr=read(boundary.with_name('return.json'));oj=read(outer.with_suffix('.json'))
    assert digest(root)=='6bd0e16af23e2745d898d773eda939f6ba28213df18f594216e152fd183e057d'
    assert digest(boundary)=='f235087748ca70d54c1d297664b9ba5b581af57446a13c3d283291de134866c9'
    assert digest(outer)=='123df0c1d4b36a09d8bdd5cd91dccbe3df02729e07dc44d78b31eb816c1be56f'
    assert progress['all-original-FJ']['final_input']=='d803917c9c1f001e89bee9f503b9b687a02d964651b7b6a4aa3d288b0b4ea2b5'
    assert progress['all-original-FJ']['original_complete_FJ']=='01d5b1e35b7c667553db94d385774c8ee45b25df2f99c409cbd5f8f26dd2522c'
    for path in (boundary,boundary.with_name('return.json'),outer,outer.with_suffix('.json'),root,cap/'registered-cap.json',cap/'progress.json'):
        assert digest(path)==manifest[str(path.relative_to(cap))]
    assert progress['new-input']['field']==FIELD and progress['complete-cap']['state']==digest(root)==cr['saved_root']
    assert cr['verified_nonlinear_deep'] and cr['field']==FIELD and cr['metric']==METRIC and cr['J_shape']==[98,32]
    assert cr['boundary_sha256']==progress['verified-cut']['boundary']==digest(boundary) and max(cr['root_blocks'].values())<1e-9 and min(cr['min_A'],cr['min_D'])>0
    assert progress['new-exterior-response']['physical_outer']==digest(outer)==oj['packet']
    assert oj['verified_nonlinear_deep'] and oj['endpoint_source']==digest(boundary) and oj['source_field']==FIELD and oj['metric']==METRIC and oj['J_shape']==[98,32]
    assert oj['collocation_nodes']==977 and oj['angles']==264 and oj['relative_backward_error']<1e-8
    sjp=locate(r/'shoulder','shoulder-dn.npz',SHJ);sr=read(sjp.with_suffix('.json'))
    assert digest(sjp.with_suffix('.json'))=='3a2d759dacf629b6c5a4e281c44b2d81416fc6c61442580e3bd1711009b60ce6'
    shoulder=locate(r/'shoulder','state.npz',RAW).parent;sm=read(shoulder/'summary.json')
    assert sr['packet']==SHJ and sr['state']==sm['raw_sha256']==RAW and sr['physical']==digest(shoulder/'physical.npz')==PHYS
    assert sr['rows']==70745 and sr['columns']==32 and sr['tangent_backward']<2e-12
    assert sm['solver_success'] and sm['fixed'] and sr['annular_metric']==sm['annular_metric']==METRIC and sr['verified_nonlinear_deep']
    H=z['Hphysical'];c=z['coefficients'];m=len(H);k=2*m+1;t=z['x'];y=z['y'].T;v=z['dy'].T
    assert m==32 and np.all(np.diff(t)>0) and y.shape==v.shape==(977,65)
    assert hashlib.sha256(bits(H)).hexdigest()==HEIGHT and words(H)==row['target_height_hex']
    assert metric_key(g['log_bernstein'])==BASE and specification(g['log_bernstein'],c)==g and words(c)==row['coefficients_hex']
    shallow=np.load(sjp);actual=np.load(outer);cut=np.load(boundary)
    assert bits(H)==bits(shallow['H'])==bits(actual['physical_H'])==bits(sm['imposed_height'])
    assert actual['field'].item()==cut['source_field'].item()==FIELD and actual['inner_boundary'].item()==digest(boundary)
    assert shallow['shoulder'].item()==RAW and shallow['physical'].item()==PHYS and shallow['annular_metric'].item()==METRIC
    assert np.array_equal(cut['U'],y[0,:m]) and cut['geometry'].item()==METRIC and cut['J'].shape==(33,32)
    cells=[(Q(l),Q(h),list(map(Q,d))) for l,h,d in g['log_bernstein']];fl.RO=Q(1,100000)
    model=Annulus(fl.numerical(cells),H.copy(),np.zeros(m),row['angles'])
    original=install_background(model,c);model.U0,model.P0,model.J0=cut['U'],cut['P'],cut['J']
    state=np.c_[y,v];eq,dom=assemble(model,t,state,1.);res=float(np.max(abs(eq)))
    assert np.isfinite(res) and res<3e-9 and dom>0
    def metric_directions(at,unused_cells,unused_basis):
        eta,ep=fixed_basis(original,at);rad=model.background(at)[0]
        da=eta/rad[:,None]
        return da,ep-da
    steer.local_controls=metric_directions
    def forcing(at,yy,vv):
        source=steer.forcing(model,at,yy,vv,cells,SUPPORT)
        return np.concatenate((source,np.zeros((len(at),k,m))),axis=2)
    src_check=verify_direct_source(model,original,t,y,v,forcing)
    ym,vm=interpolated(y,v,np.diff(t),.5)
    src_mid=verify_direct_source(model,original,(t[1:]+t[:-1])/2,ym,vm,forcing)
    rhs=np.c_[np.zeros((m,NW)),np.eye(m)];audit={}
    solution=correction(model,t,state,1.,outer_directions=rhs,interior_directions=forcing,diagnostics=audit)
    assert np.isfinite(solution).all() and max(audit['original_blockwise_backward'].values())<1e-9
    tang=solution[:,:,1:];assert tang.shape==(len(t),2*k,NW+m)
    e=model.background(t[-1:])[2][0];slope=W*tang[-1,m:k];second=W/R*(tang[-1,k+m:]+e*tang[-1,m:k])
    assert abs(W*e/R)<1e-13 and np.all(fixed_basis(original,t[-1:])[0]==0.) and np.all(fixed_basis(original,t[:1])[1]==0.)
    J=np.r_[slope[1:],second[1:],slope[:1],second[:1],rhs]
    mismatch=np.max(abs(J[:,NW:]-actual['J']),axis=0)
    relative=mismatch/np.maximum(1.,np.max(abs(actual['J']),axis=0))
    assert np.max(relative)<2e-7
    assert np.max(abs(tang[-1,:m]-rhs/(R*W)))<2e-7
    val=np.r_[W*y[-1,m+1:],W/R*(v[-1,m+1:]+e*y[-1,m+1:]),W*y[-1,m:m+1],W/R*(v[-1,m:m+1]+e*y[-1,m:m+1]),H]
    assert np.max(abs(val-actual['value']))<1e-12
    assert np.array_equal(J[-m:],rhs) and np.max(abs(shallow['J'][-m:]-np.eye(m)))<2e-8
    component=out/'all-node-tangents.npz'
    np.savez_compressed(component,x=t,y_tangent=tang[:,:k],dy_tangent=tang[:,k:],coefficient_origin=c,physical_H=H,field=FIELD,metric=METRIC,cut=digest(boundary),
                        column_order=np.r_[np.arange(NW),2*np.arange(1,m+1)],macro_count=NW)
    rules(r)
    grd,guard_receipt=sampled_guards(model,original,t,y,v,tang,out)
    metadata=dict(field=FIELD,metric=METRIC,physical_H=H,coefficient_origin=c,windows=json.dumps([(kind,float(lo),float(hi)) for kind,lo,hi in SUPPORT]),
                  inner_boundary=digest(boundary),native_root=digest(root),nonlinear_deep=True,radius=R,background_slope=W)
    packet=out/'macro-columns.npz'
    np.savez_compressed(packet,**metadata,**grd,Jphysical=J[:,NW:],columns=J[:,:NW],slopes=slope[:,:NW],seconds=second[:,:NW],value=val,
                        inner_normalized_tangents=tang[0,:m],support_gap_height_jacobian=shallow['support_gap_height_jacobian'],
                        actual_shoulder_jacobian=shallow['J'],actual_shoulder_values=shallow['value'],actual_outer=digest(outer),shoulder_jacobian_sha256=SHJ)
    report=dict(field=FIELD,metric=METRIC,geometry=GEO,physical_H_sha256=HEIGHT,current_coefficients_hex=words(c),immutable_basis_background=BASE,cases=45,
                shape=list(J.shape),native_root=digest(root),true_cut=digest(boundary),actual_outer=digest(outer),actual_shoulder=RAW,actual_shoulder_physical=PHYS,shoulder_jacobian=SHJ,
                source_new_native_progress=digest(cap/'progress.json'),new_cap_receipt=digest(cap/'registered-cap.json'),original_shoulder_rows=sr['rows'],actual_G=sm['axis_support_gap'],
                original_annulus_residual=res,original_domain=float(dom),fresh_98x32_H_check_max=float(max(mismatch)),H_columnwise_scaled_error=relative.tolist(),
                basis_source_node=src_check,basis_source_midpoint=src_mid,original_variational_rows=audit,nodal_tangent_file=digest(component),guard_and_column_packet=digest(packet),
                **guard_receipt,scope='Derivatives at this single frozen metric and true nonlinear native anchored U. No new design, changed metric, accepted trial, or exact joined rim is claimed.')
    write(out/'receipt.json',report)
    print('REAL_FRESH_977_ORIGINAL_45_COLUMNS',json.dumps({k:v for k,v in report.items() if k not in ('original_variational_rows','H_columnwise_scaled_error','basis_source_node','basis_source_midpoint','current_coefficients_hex')}),flush=True)


def words(values):
    return [float(x).hex() for x in values]


if __name__=='__main__':main()
