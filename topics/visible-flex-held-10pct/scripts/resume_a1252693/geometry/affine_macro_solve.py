"""Re-solve the full projected q151 annular equations for arbitrary 32 outer heights and 13 radial controls."""
import argparse
import json
from pathlib import Path

import numpy as np

import annulus_steer as steering
from affine_macro_model import BASE, PORT, SUPPORT, install_background, metric_key, modification, specification
from annulus_lobatto import Annulus, Q, R, W, SOURCES, assemble, digest, fl, interpolated, physical
from streamed_lobatto import correction


def read_json(path):
    return json.loads(path.read_text())


def write_json(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


def accepted(path):
    return next(r for r in read_json(path.parent/'history.json') if r.get('accepted') and r['field_sha256']==digest(path))


def solve(model,t,guess,tolerance,iterations,stepper=correction):
    state=guess.copy(); norms=[]
    for _ in range(iterations+1):
        residual,domain=assemble(model,t,state,1.)
        error=float(np.max(abs(residual)));norms.append(error)
        if error<tolerance and domain>0:return state,norms
        if len(norms)>iterations:break
        update=stepper(model,t,state,1.);merit=residual@residual
        for i in range(13):
            trial=state-update*2.**(-i)
            new,admissible=assemble(model,t,trial,1.)
            if admissible>0 and new@new<merit:
                state=trial;break
        else:break
    return None,norms


def tangent(model,raw,t,state,delta_H,delta_a,node_qr=False,audits=None):
    original=steering.local_controls; H=model.H
    def direction(x,unused,tag):
        r,w,A=raw(x);dw,dwp=modification(r,w,A*w/r,delta_a);da=dw/r
        return da[:,None],(dwp-da)[:,None]
    try:
        steering.local_controls=direction
        if node_qr:
            from annulus_node_nullspace import correction as node_correction
            forcing=lambda at,y,v:steering.forcing(model,at,y,v,[],[(0,0)])
            info={} if audits is not None else None
            result=node_correction(model,t,state,1.,outer_directions=delta_H[:,None],interior_directions=forcing,diagnostics=info)
            if audits is not None:audits.append(dict(operation='joint physical tangent',**info))
            return result[:,:,1]
        model.H=delta_H
        result=steering.sensitivities(model,t,state,[],[(0,0)])
        return result[:,:,0]+result[:,:,1]
    finally:
        model.H=H;steering.local_controls=original


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','port','target','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--boundary',type=Path,help='An actual all-node native root and complete tangent at its reported U')
    p.add_argument('--restart',type=Path,help='Previously accepted field from this solver on the same e459 family')
    p.add_argument('--anchor-field',type=Path,help='The accepted field used by --boundary; defaults to --field')
    p.add_argument('--step',type=float,default=.20);p.add_argument('--min-step',type=float,default=1/65536)
    p.add_argument('--angles',type=int,default=264);p.add_argument('--tol',type=float,default=3e-9)
    p.add_argument('--iterations',type=int,default=13);p.add_argument('--max-attempts',type=int,default=90)
    p.add_argument('--node-nullspace',action='store_true',help='Use full [F_y F_v] QR for both nonlinear corrections and the coupled height/metric predictor')
    p.add_argument('--check-linear',action='store_true',help='Replay every node-nullspace correction and predictor against every unscaled Jacobian row')
    p.add_argument('--sub',type=int,default=1,help='Fixed input radial subdivisions of every starting interval')
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    if (a.out/'history.json').exists():raise FileExistsError('Choose a new output directory to preserve accepted states')
    original=np.load(a.field);source_sha=digest(a.field);source_record=accepted(a.field)
    g=read_json(a.geometry);spec=read_json(a.target);cells=g['geometry']
    assert spec['base_field_sha256']==source_sha and spec['base_metric']==original['geometry'].item()==metric_key(cells)==BASE
    assert tuple(g['source_sha256'])==SOURCES and source_record.get('modes',32)==32
    port=read_json(a.port)
    assert digest(a.port)==PORT and port['config_sha256']==fl.CONFIG and len(port['D'])==32
    assert port['graph_sha256']==digest(a.port.with_name('graph.json.gz')) and port['verified_prefix_graph_sha256']==fl.GRAPH
    H1=np.array([float.fromhex(v) for v in spec['target_height_hex']]);C1=np.array([float.fromhex(v) for v in spec['coefficients_hex']])
    assert H1.shape==(32,) and C1.shape==(len(SUPPORT),) and np.isfinite(H1).all() and np.isfinite(C1).all()
    assert a.angles>=193 and 0<a.min_step<=a.step<=1 and 1<=a.sub<=16
    fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(u),list(map(Q,c)))for l,u,c in cells]);D=np.asarray(port['D']);m=32
    seed=original;C0=np.zeros(len(C1))
    if a.restart:
        record=accepted(a.restart);seed=np.load(a.restart);C0=seed['coefficients'].copy()
        assert record['base_field_sha256']==source_sha and metric_key(specification(cells,C0))==seed['geometry'].item()
    H0=seed['Hphysical'].copy();assert H0.shape==(m,);t=seed['x'];assert t[0]==0 and t[-1]==mesh[1]
    x=np.column_stack((seed['y'].T,seed['dy'].T))
    if a.sub>1:
        from scipy.interpolate import CubicHermiteSpline
        f=CubicHermiteSpline(t,seed['y'].T,seed['dy'].T)
        t=np.r_[(t[:-1,None]+np.diff(t)[:,None]*np.arange(a.sub)/a.sub).ravel(),t[-1]]
        x=np.column_stack((f(t),f(t,1)))
    native=None;anchor=None
    if a.boundary:
        d=np.load(a.boundary);report=read_json(a.boundary.with_name('return.json'));anchor=a.anchor_field or a.field
        ar=accepted(anchor);az=np.load(anchor)
        assert report['verified'] and report['boundary_sha256']==digest(a.boundary) and report['field']==digest(anchor)==d['source_field'].item()
        assert az['geometry'].item()==d['geometry'].item() and np.array_equal(az['y'][:m,0],d['U'])
        if az['geometry'].item()!=BASE:
            assert ar['base_field_sha256']==source_sha and metric_key(specification(cells,az['coefficients']))==az['geometry'].item()
        native=[d[k].copy()for k in ('U','P','J')]
        assert [v.shape for v in native]==[(m,),(m+1,),(m+1,m)] and all(np.isfinite(v).all() for v in native)
    def model(s,n):
        H=H1.copy() if s==1 else H0+s*(H1-H0)
        c=C1.copy() if s==1 else C0+s*(C1-C0)
        md=Annulus(mesh,H.copy(),D,n);md.qr=True
        raw=install_background(md,c)
        if native is not None:md.U0,md.P0,md.J0=native
        return md,raw,c
    if a.check_linear and not a.node_nullspace:raise ValueError('--check-linear requires --node-nullspace')
    audits=[] if a.check_linear else None
    def stepper(mm,tt,xx,ss):
        if not a.node_nullspace:return correction(mm,tt,xx,ss)
        from annulus_node_nullspace import correction as node_correction
        info={} if audits is not None else None
        ans=node_correction(mm,tt,xx,ss,diagnostics=info)
        if audits is not None:audits.append(dict(operation='genuine Newton correction',**info))
        return ans
    rows=[];attempts=[];s=0.;step=a.step;predict=None
    unchanged=H0.astype('<f8').tobytes()==H1.astype('<f8').tobytes() and C0.astype('<f8').tobytes()==C1.astype('<f8').tobytes()
    desired=1. if unchanged else 0.
    for _ in range(a.max_attempts):
        md,raw,c=model(desired,a.angles);guess=x if predict is None else x+(desired-s)*predict
        try:
            result,norms=solve(md,t,guess,a.tol,a.iterations,stepper)
        except (np.linalg.LinAlgError,FloatingPointError) as exc:
            result=None;norms=[];why=type(exc).__name__
        else:why='line search or iteration limit' if result is None else None
        attempts.append(dict(fraction=desired,accepted=result is not None,iterations=norms,detail=why))
        write_json(a.out/'attempts.json',attempts)
        if audits is not None:write_json(a.out/'linear-row-rechecks.json',audits)
        if result is None:
            if desired==s:raise RuntimeError('The fixed starting point could not be rebound to the requested native model')
            step=(desired-s)/2
            if step<a.min_step:raise RuntimeError('Minimum continuation step reached; see preserved original residuals')
            desired=s+step;continue
        s=desired;x=result;y,v=np.split(x,2,axis=1);baseRimA=md.background(t[-1:])[2][0]
        # These arrays are Fourier corrections; add W to the mean outer slope for total f_r.
        slopes=W*y[-1,m:];seconds=(W/R)*(v[-1,m:]+baseRimA*y[-1,m:])
        current=specification(cells,c);key=metric_key(current);idx=len(rows)
        field=a.out/f'field-{idx:03d}.npz';geometry=a.out/f'geometry-{idx:03d}.json'
        np.savez_compressed(field,x=t,y=y.T,dy=v.T,Hphysical=md.H,slope=slopes,second=seconds,R=R,W=W,geometry=key,base_field=source_sha,coefficients=c,fraction=s,scale=float(original['scale']))
        write_json(geometry,current)
        ck,_,_=model(s,max(2*a.angles,512));K,S=steering.curv(t,x,m,ck.background(t),257);checks=[]
        for q in (0.,.25,.5,.75,1.):
            yq,vq=interpolated(y,v,np.diff(t),q);eq,det=physical(ck,t[:-1]+q*np.diff(t),yq,vq)
            checks.append(dict(fraction=q,projected=float(np.max(abs(eq))),S=float(det[0]),D=float(det[1]),raw=float(det[2]),physical_Darboux=float(det[3])))
        row=dict(accepted=True,field=field.name,field_sha256=digest(field),geometry=geometry.name,geometry_file_sha256=digest(geometry),metric=key,fixed_full_geometry=key,
                 base_field_sha256=source_sha,original_annular_metric=BASE,target_sha256=digest(a.target),source_sha256=SOURCES,port_sha256=PORT,
                 fraction=s,scale=float(original['scale']),scale_role='original input label only',coefficients_hex=[float(x).hex()for x in c],target_height_hex=[float(h).hex()for h in md.H],
                 newton_solver='full node nullspace QR' if a.node_nullspace else 'nodal derivative pivot QR',modes=m,angles=a.angles,radial_nodes=len(t),R=R,W=W,f_sign='minus_z',iterations=norms,checks=checks,minS=float(np.min(S)),sampled_local_principal=float(np.max(K)),
                 native_model='affine at verified full nonlinear root' if native is not None else 'zero-height Robin linearization',
                 native_boundary_sha256=digest(a.boundary) if a.boundary else None,anchor_field_sha256=digest(anchor) if anchor else None,
                 native_anchor_U_difference=float(np.max(abs(y[0,:m]-native[0]))) if native is not None else None)
        rows.append(row);write_json(a.out/'history.json',rows)
        print(s,key,field.name,norms[-1],row['minS'],row['sampled_local_principal'],flush=True)
        if s==1:
            assert np.array_equal(md.H,H1) and np.array_equal(c,C1)
            write_json(a.out/'final.json',row);return
        predict=tangent(md,raw,t,x,H1-H0,C1-C0,a.node_nullspace,audits)
        step=min(a.step,step*1.4,1-s)
        desired=1. if 1-s<=step*(1+1e-12) else s+step
    raise RuntimeError('Attempt budget reached; earlier accepted roots are preserved')


if __name__=='__main__':main()
