"""Solve the physical annular nodes and midpoint equations with free rim heights and a mixed shoulder boundary."""
import argparse
import json
from pathlib import Path

import numpy as np

from affine_macro_model import BASE, install_background, metric_key, specification
from affine_macro_solve import accepted, read_json, write_json
from annulus_lobatto import Annulus, Q, R, W, SOURCES, assemble, digest, fl, interpolated, physical
from annulus_node_nullspace import correction


def maximum(a):
    if not np.isfinite(a).all():
        raise FloatingPointError('Nonfinite physical row')
    return float(np.max(np.abs(a)))


class MixedAnnulus(Annulus):
    def bc(self, left, right):
        height = (R*W)*right[:self.M]
        shoulder = self.shoulder_slope + self.shoulder_jacobian@(height-self.shoulder_height)
        # All first M rows are in unscaled physical height-derivative units.
        return np.r_[W*right[self.M+1:]-shoulder-self.offset,
                     left[self.M:]-(self.P0+self.J0@(left[:self.M]-self.U0))]

    def bc_jac(self, left, right):
        m=self.M; k=2*m+1
        jl=np.zeros((k,k)); jr=np.zeros((k,k))
        jl[m:,:m]=-self.J0; jl[m:,m:]=np.eye(m+1)
        jr[:m,:m]=-(R*W)*self.shoulder_jacobian
        jr[:m,m+1:]=W*np.eye(m)
        return jl,jr


def newton(md,t,start,tol,limit):
    state=start.copy(); records=[]
    for i in range(limit+1):
        F,dom=assemble(md,t,state,1.);err=maximum(F)
        records.append(dict(residual=err,domain=float(dom)))
        if dom>0 and err<tol:return state,records
        if i==limit:break
        check={}
        dx=correction(md,t,state,1.,diagnostics=check)
        records[-1]['complete_original_J_replay']=check
        merit=F@F
        for ls in range(15):
            trial=state-2.**(-ls)*dx;v,d=assemble(md,t,trial,1.)
            if np.isfinite(v).all() and d>0 and v@v<merit:
                records[-1]['step']=2.**(-ls);state=trial;break
        else:break
    return None,records


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','native-anchor-field','boundary','shoulder','shoulder-jet','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--angles',type=int,default=264)
    p.add_argument('--fractions',default='.0625,.125,.25,.5,1',help='Increasing fractions of the initial physical slope defect to close')
    p.add_argument('--tol',type=float,default=3e-10)
    p.add_argument('--iterations',type=int,default=11)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    row=accepted(a.field);anchor_row=accepted(a.native_anchor_field)
    f=np.load(a.field);anchor=np.load(a.native_anchor_field);z=np.load(a.boundary)
    source=digest(a.field);anchor_sha=digest(a.native_anchor_field);boundary_sha=digest(a.boundary)
    key=f['geometry'].item();g=read_json(a.geometry);c=f['coefficients'];cells=g['log_bernstein']
    assert g==specification(cells,c) and metric_key(g)==key==anchor['geometry'].item() and row['metric']==key==anchor_row['metric']
    assert tuple(row['source_sha256'])==SOURCES and tuple(anchor_row['source_sha256'])==SOURCES
    deep=read_json(a.boundary.with_name('return.json'))
    assert deep['verified'] and max(deep['root_blocks'].values())<1e-9 and min(deep['min_D'],deep['min_A'])>0
    assert deep['field']==anchor_sha==z['source_field'].item() and deep['metric']==z['geometry'].item()==key
    assert deep['boundary_sha256']==boundary_sha
    h=f['Hphysical'];m=len(h);k=2*m+1
    assert m>=1 and a.angles>=4*m+1 and np.array_equal(anchor['y'][:m,0],z['U'])
    assert z['U'].shape==(m,) and z['P'].shape==(m+1,) and z['J'].shape==(m+1,m)
    sm=read_json(a.shoulder/'summary.json');sp=np.load(a.shoulder_jet)
    srec=read_json(a.shoulder_jet.with_suffix('.json'));sh=digest(a.shoulder_jet)
    assert sm['solver_success'] and sm['fixed'] and sm['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert digest(a.shoulder/'state.npz')==sm['raw_sha256']==sp['shoulder'].item()
    assert digest(a.shoulder/'physical.npz')==sm['quintic_sha256']==sp['physical'].item()
    assert sp['annular_metric'].item()==sm['annular_metric']==key and srec['packet']==sh
    assert srec['state']==sm['raw_sha256'] and srec['physical']==sm['quintic_sha256'] and srec['columns']==m
    H0=sp['H'].copy();s0=sp['value'][:m].copy();J=sp['J'][:m].copy()
    assert H0.shape==(m,) and np.array_equal(H0,sm['imposed_height']) and np.array_equal(h,H0)
    assert sp['J'].shape==(3*m+2,m) and J.shape==(m,m) and np.isfinite(J).all()
    t=f['x'];y=f['y'].T;v=f['dy'].T;state=np.c_[y,v]
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(u),list(map(Q,cc))) for l,u,cc in cells])
    assert t[0]==0 and t[-1]==grid[1] and y.shape==v.shape==(len(t),k) and float(f['R'])==R and float(f['W'])==W
    def make(n):
        md=MixedAnnulus(grid,H0.copy(),np.zeros(m),n);install_background(md,c)
        md.U0=z['U'].copy();md.P0=z['P'].copy();md.J0=z['J'].copy()
        md.shoulder_height=H0;md.shoulder_slope=s0;md.shoulder_jacobian=J
        md.offset=np.zeros(m);return md
    md=make(a.angles);ck=make(max(2*a.angles,512))
    original=md.bc(y[0],y[-1])[:m].copy()
    fractions=list(map(float,a.fractions.split(',')))
    assert np.isfinite(fractions).all() and all(0<x<=1 for x in fractions) and all(q<p for q,p in zip(fractions,fractions[1:]))
    assert maximum(H0-(R*W)*y[-1,:m])<3e-10 and len(fractions)==len(set(fractions))
    geometry=a.out/'geometry.json';geometry.write_bytes(a.geometry.read_bytes())
    accepted_rows=[];runs=[];previous=None;tau=0.
    for target in fractions:
        md.offset=(1-target)*original
        guess=state if previous is None else state+(target-tau)/(tau-previous[0])*(state-previous[1])
        try:result,checks=newton(md,t,guess,a.tol,a.iterations)
        except (FloatingPointError,np.linalg.LinAlgError) as exc:
            checks=[dict(failure=repr(exc))];result=None
        runs.append(dict(fraction=target,converged=result is not None,iterations=checks))
        write_json(a.out/'mixed-attempts.json',runs)
        if result is None:
            # A failed requested fraction leaves the previous actual solutions intact.
            # Do not replace them with a presumed continuation across a fold.
            break
        previous=(tau,state);tau=target;state=result;y,v=np.split(state,2,axis=1)
        H=(R*W)*y[-1,:m];P=W*y[-1,m:];A=md.background(t[-1:])[2][0]
        second=(W/R)*(v[-1,m:]+A*y[-1,m:]);b=md.bc(y[0],y[-1])
        arr,domain=assemble(md,t,state,1.);rows=arr.reshape(len(t),2*k)
        assert domain>0 and maximum(rows)<a.tol
        assert maximum(rows[-1,k:]-b)<1e-13 and maximum(P[1:]-s0-J@(H-H0)-md.offset)<a.tol
        # With its actual freely solved H this is also a solution of every original Dirichlet row.
        actual_dirichlet=np.r_[y[-1,:m]-H/(R*W),b[m:]]
        direct=max(maximum(rows[:,:k]),maximum(rows[:-1,k:]),maximum(actual_dirichlet))
        assert direct<a.tol
        ck.offset=md.offset.copy();dense=[]
        for q in (0.,.25,.5,.75,1.):
            yy,vv=interpolated(y,v,np.diff(t),q);eq,d=physical(ck,t[:-1]+q*np.diff(t),yy,vv)
            dense.append(dict(fraction=q,projected=maximum(eq),S=float(d[0]),D=float(d[1]),raw=float(d[2]),physical_Darboux=float(d[3])))
        idx=len(accepted_rows);field=a.out/f'field-{idx:03d}.npz'
        np.savez_compressed(field,x=t,y=y.T,dy=v.T,Hphysical=H,slope=P,second=second,R=R,W=W,geometry=key,
                            base_field=f['base_field'].item(),coefficients=c,fraction=tau,scale=float(f['scale']))
        record=dict(accepted=True,modes=m,field=field.name,field_sha256=digest(field),geometry=geometry.name,
                    geometry_file_sha256=digest(geometry),metric=key,fixed_full_geometry=key,original_annular_metric=BASE,
                    source_sha256=list(SOURCES),base_field_sha256=f['base_field'].item(),port_sha256=row['port_sha256'],
                    coefficients_hex=[float(x).hex() for x in c],target_height_hex=[float(x).hex() for x in H],
                    anchor_height_hex=[float(x).hex() for x in H0],source_annulus=source,
                    source_shoulder_jacobian=sh,active_shoulder_raw=sm['raw_sha256'],active_shoulder_physical=sm['quintic_sha256'],
                    native_boundary_sha256=boundary_sha,source_inner_cut=boundary_sha,anchor_field_sha256=anchor_sha,native_anchor_field_sha=anchor_sha,
                    active_deep_state=deep['saved_root'],true_deep_at_current_U=bool(np.array_equal(y[0,:m],z['U'])),
                    inner_U_change=maximum(y[0,:m]-z['U']),active_rim_height_change=maximum(H-H0),angles=a.angles,radial_nodes=len(t),
                    fraction=tau,scale=float(f['scale']),R=R,W=W,f_sign='minus_z',checks=dense,source_mixed_anchor_defect=maximum(original),
                    original_node=maximum(rows[:,:k]),original_midpoint=maximum(rows[:-1,k:]),original_inner=maximum(b[m:]),
                    mixed_physical_rows=maximum(b[:m]),original_Dirichlet_rows_at_actual_H=direct,affine_shoulder_full_slope_gap=maximum(P[1:]-s0-J@(H-H0)),
                    true_shoulder_at_current_H=bool(np.array_equal(H,H0)),q151_native_response_role='affine about the named verified nonlinear deep state',
                    endpoint_model='all-M free heights, full shoulder affine slope at named anchor, no annular Dirichlet-to-Neumann inverse',
                    scope='Every material annular node/midpoint row at fixed g was recomputed. The actual new shoulder and deep response at the new height require nonlinear recomputation.')
        accepted_rows.append(record);write_json(a.out/'history.json',accepted_rows)
        write_json(a.out/'mixed.json',record);write_json(a.out/'final.json',record)
        print('MIXED_FREE_RIM',json.dumps(record),flush=True)
    if not accepted_rows:raise RuntimeError('No tested mixed root converged; see mixed-attempts.json')


if __name__=='__main__':main()
