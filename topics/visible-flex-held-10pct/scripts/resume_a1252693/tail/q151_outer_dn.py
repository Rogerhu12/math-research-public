"""Physical outer height Jacobian of the coupled twofold nonlinear annulus and native tail."""
import argparse,gzip,json
from pathlib import Path
import numpy as np
from scipy.linalg import lu_factor,lu_solve
from q151_annulus import Annulus,Q,fl,R,W,digest,SOURCES


def solve_adjacent(left,right,bc_left,bc_right,rhs):
    """Solve all block-bidiagonal interval rows and both ends by orthogonal elimination."""
    k=len(bc_left);levels=[];nodes=len(left)+1;ends=rhs[-1];b=rhs[:-1]
    while len(left)>1:
        pairs,extra=divmod(len(left),2)
        stacked=np.concatenate([right[:2*pairs:2],left[1:2*pairs:2]],axis=1)
        orth,upper=np.linalg.qr(stacked,mode='complete');orth=orth.transpose(0,2,1)
        first=orth[:,:,:k]@left[:2*pairs:2];second=orth[:,:,k:]@right[1:2*pairs:2]
        f=orth@np.concatenate([b[:2*pairs:2],b[1:2*pairs:2]],axis=1)
        levels.append((upper[:,:k].copy(),first[:,:k].copy(),second[:,:k].copy(),f[:,:k].copy(),extra))
        left=np.concatenate([first[:,k:],left[-1:]]) if extra else first[:,k:]
        right=np.concatenate([second[:,k:],right[-1:]]) if extra else second[:,k:]
        b=np.concatenate([f[:,k:],b[-1:]]) if extra else f[:,k:]
    end_system=np.block([[left[0],right[0]],[bc_left,bc_right]])
    x=lu_solve(lu_factor(end_system),np.concatenate([b[0],ends])).reshape(2,k,-1)
    for upper,first,second,f,extra in reversed(levels):
        m=len(upper);middle=np.linalg.solve(upper,f-first@x[:m]-second@x[1:m+1]);z=np.empty((2*m+extra+1,k,x.shape[2]));z[:2*m+1:2]=x[:m+1];z[1:2*m:2]=middle
        if extra:z[-1]=x[-1]
        x=z
    assert len(x)==nodes
    return x


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('field','history','boundary','out'):parser.add_argument('--'+k,required=True,type=Path)
    parser.add_argument('--outer',default='.00001');a=parser.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    f=np.load(a.field);t=f['x'];y=f['y'];H=f['Hphysical'];M=len(H);n=2*M+1;assert y.shape==(n,len(t))
    hist=json.loads(a.history.read_text());assert hist['source_sha256']==list(SOURCES);sha=digest(a.field);row=next(r for r in hist['history'] if r.get('accepted') and r['field_sha256']==sha)
    deep=json.loads(a.boundary.with_name('return.json').read_text());z=np.load(a.boundary);assert deep['verified'] and deep['boundary_sha256']==digest(a.boundary) and deep['metric']==row['metric'] and deep['field']==sha and z['source_field'].item()==sha and np.array_equal(z['U'],y[:M,0]);assert z['J'].shape==(M+1,M)
    fl.RO=Q(a.outer);cells=[(Q(l),Q(r),list(map(Q,c))) for l,r,c in hist['geometry']];model=Annulus(fl.numerical(cells),H,np.zeros(M),row['angles']);model.U0=z['U'];model.P0=z['P'];model.J0=z['J'];assert max(abs(model.bc(y[:,0],y[:,-1])))<1e-10
    I=np.eye(n);left=np.empty((len(t)-1,n,n));right=np.empty_like(left)
    # The exact derivative of the original fourth-order Hermite midpoint collocation rows.
    for i in range(0,len(t)-1,24):
        sl=slice(i,min(i+24,len(t)-1));sr=slice(i,sl.stop+1);tt=t[sr];yy=y[:,sr];dt=np.diff(tt);d=dt[:,None,None];F=model.rhs(tt,yy);mid=(yy[:,1:]+yy[:,:-1])/2-dt[None,:]*(F[:,1:]-F[:,:-1])/8
        J=model.jac(tt,yy).transpose(2,0,1);Jm=model.jac((tt[1:]+tt[:-1])/2,mid).transpose(2,0,1)
        left[sl]=-I-d*(J[:-1]+2*Jm)/6-d*d*(Jm@J[:-1])/12;right[sl]=I-d*(J[1:]+2*Jm)/6+d*d*(Jm@J[1:])/12
    bl,br=model.bc_jac(y[:,0],y[:,-1]);rhs=np.zeros((len(t),n,M));rhs[-1,:M]=np.eye(M)/(R*W);x=solve_adjacent(left,right,bl,br,rhs)
    defect=left@x[:-1]+right@x[1:];bd=bl@x[0]+br@x[-1]-rhs[-1];absdef=float(max(np.max(abs(defect)),np.max(abs(bd))));
    denom=max(np.max(np.sum(abs(left),axis=2)+np.sum(abs(right),axis=2)),np.max(np.sum(abs(bl)+abs(br),axis=1)))*np.max(abs(x))+np.max(abs(rhs));bw=absdef/denom
    assert bw<1e-11 and np.isfinite(x).all();eta=np.array([t[-1]]);outer=y[:,-1:];A=model.background(eta)[2][0];p=outer[M:,0];slope=W*p;second=(W/R)*(model.rhs(eta,outer)[M:,0]+A*p);dP=x[-1,M:];dSlope=W*dP;dSecond=(W/R)*(model.jac(eta,outer)[:,:,0][M:]@x[-1]+A*dP)
    # Original native packet layout: non-mean slopes, non-mean seconds, mean
    # slope correction, mean second correction, and non-constant input heights.
    jac=np.concatenate([dSlope[1:],dSecond[1:],dSlope[:1],dSecond[:1],np.eye(M)]);value=np.r_[slope[1:],second[1:],slope[0],second[0],H]
    dest=a.out/'outer-dn.npz';np.savez_compressed(dest,physical_H=H,slope=slope,second=second,J=jac,value=value,inner_height_transfer=model.ri*model.wi*x[0,:M],angles=2*np.arange(1,M+1),radius=R,background_slope=W,background_second=W*A/R,field=sha,metric=row['metric'],inner_boundary=digest(a.boundary));out=dict(physical_radius=R,modes=M,collocation_nodes=len(t),source_field=sha,metric=row['metric'],deep_boundary=digest(a.boundary),max_tangent_equation_defect=absdef,relative_backward_error=bw,J_shape=list(jac.shape),outer_D22=float(dSlope[1,0]),mean_slope_correction=float(slope[0]),maximum_kinematic_Dirichlet_error=float(np.max(abs(x[-1,:M]*R*W-np.eye(M)))),packet=digest(dest),scope='Original nonlinear annulus at the actual physical height. Its inner value and tangent use the verified complete nonlinear finite deep response.')
    (a.out/'outer-dn.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
