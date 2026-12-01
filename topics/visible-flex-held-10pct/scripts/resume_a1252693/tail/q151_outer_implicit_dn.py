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
    group=p.add_mutually_exclusive_group(required=True);group.add_argument('--boundary',type=Path,help='Bound actual nonlinear native response');group.add_argument('--linear-port',type=Path,help='Screen the exterior operator at the original linearized zero-height endpoint only')
    p.add_argument('--cyclic',action='store_true',help='Use independent cyclic QR factorization for comparison');p.add_argument('--angles',type=int,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    f=np.load(a.field);t=f['x'];H=f['Hphysical'];M=len(H);k=2*M+1;y=f['y'].T;v=f['dy'].T;assert M in (24,32) and y.shape==v.shape==(len(t),k)
    geo=json.loads(a.geometry.read_text());records=json.loads(a.history.read_text());sha=digest(a.field);row=next(x for x in records if x.get('field_sha256')==sha and x['accepted'] and x['modes']==M);metric=f['geometry'].item();assert row['source_sha256']==geo['source_sha256']==list(SOURCES) and any(x['metric']==metric and x['accepted'] and x['scale']==row['scale'] for x in geo['history'])
    assert hashlib.sha256(json.dumps(geo['geometry'],separators=(',',':')).encode()).hexdigest()==metric
    fl.RO=Q('.00001');cells=[(Q(l),Q(r),list(map(Q,c))) for l,r,c in geo['geometry']]
    if a.boundary:
        deep=json.loads(a.boundary.with_name('return.json').read_text());z=np.load(a.boundary);assert deep['verified'] and deep['boundary_sha256']==digest(a.boundary) and deep['metric']==metric and deep['field']==sha==z['source_field'].item() and np.array_equal(z['U'],y[0,:M]);assert z['J'].shape==(M+1,M)
        model=Annulus(fl.numerical(cells),H,np.zeros(M),a.angles);model.U0=z['U'];model.P0=z['P'];model.J0=z['J'];source=digest(a.boundary)
    else:
        port=json.loads(a.linear_port.read_text());source=digest(a.linear_port);assert row['port_sha256']==source and port['config_sha256']==fl.CONFIG and len(port['D'])==M and port['graph_sha256']==digest(a.linear_port.with_name('graph.json.gz'))
        model=Annulus(fl.numerical(cells),H,np.asarray(port['D']),a.angles)
    res,dom=assemble(model,t,np.concatenate([y,v],axis=1),1.);root_error=np.max(abs(res));assert root_error<3e-9 and dom>0
    n=len(t)
    if a.cyclic:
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
    A=model.background(t[-1:])[2][0];slope=W*y[-1,M:];second=(W/R)*(v[-1,M:]+A*y[-1,M:]);ds=W*x[-1,M:];dd=(W/R)*(exterior_vy[M:]@x[-1]+A*x[-1,M:]);J=np.r_[ds[1:],dd[1:],ds[:1],dd[:1],np.eye(M)];value=np.r_[slope[1:],second[1:],slope[0],second[0],H]
    dest=a.out/'outer-dn.npz';np.savez_compressed(dest,physical_H=H,slope=slope,second=second,J=J,value=value,inner_height_transfer=model.ri*model.wi*x[0,:M],angles=2*np.arange(1,M+1),radius=R,background_slope=W,background_second=W*A/R,field=sha,metric=metric,inner_boundary=source,nonlinear_deep=bool(a.boundary));report=dict(physical_radius=R,modes=M,angles=a.angles,collocation_nodes=n,source_field=sha,metric=metric,endpoint_source=source,verified_nonlinear_deep=bool(a.boundary),root_original_determinant_max=float(root_error),minD=dom,physical_inner_slope_difference=inner_dp,physical_inner_second_difference=inner_d2,max_nodal_elimination_error=node_error,max_tangent_equation_defect=absdef,relative_backward_error=bw,J_shape=list(J.shape),outer_D22=float(ds[1,0]),packet=digest(dest));(a.out/'outer-dn.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
