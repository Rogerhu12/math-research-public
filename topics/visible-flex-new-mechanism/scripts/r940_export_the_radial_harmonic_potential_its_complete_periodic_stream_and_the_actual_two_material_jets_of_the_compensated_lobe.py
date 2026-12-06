"""Export the full material harmonic coordinate and its conjugate trial from existing physical fields."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.interpolate import BSpline
from stable import recover,LAYOUTS
from energies import Space,azimuth,analytic_test

def universal(space,model,x,u,C):
    intervals=np.unique(np.r_[model.X,model.X[:-1]+.25*model.W[1:],model.X[:-1]+.5*model.W[1:],model.X[:-1]+.75*model.W[1:]])
    knot=np.r_[[0.]*3,intervals,[intervals[-1]]*3];nr=len(knot)-4
    rb=BSpline(knot,np.eye(nr),3)
    c=C.reshape(nr,2*space.angular+1,-1)
    return np.stack([np.einsum('xa,abj,ub->xuj',rb(x,i),c,azimuth(u,space.angular,j)) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]],axis=2)

def main(cfg,src,out):
    out.mkdir(exist_ok=True,parents=True);world=recover(cfg)
    print('FLAT_EXACT_CAPACITY',analytic_test(),flush=True);rows=[]
    for tag,order,*_ in LAYOUTS:
        with np.load(next(src.rglob(tag+'-base.npz'))) as b:x,u,y=[b[k] for k in ['x','u','jets']]
        space=Space(world,x,u,order,angular=6,trace=3)
        f=space.solve(y);c=f['coefficients'];d=f['stream_coefficients']
        F=universal(space,world,x,u,c)
        Psi=universal(space,world,x,u,d[:-1])
        q=d[-1,0]
        if q>=0:raise ArithmeticError('harmonic period orientation')
        sigma=-F[:,:,:,0].copy();sigma[:,:,0]+=1
        beta=Psi[:,:,:,0].copy()/q;beta[:,:,0]+=u[None,:];beta[:,:,2]+=1
        P=y[:,1:3];G=P@P.swapaxes(1,2);inv=np.linalg.inv(G);vol=np.sqrt(np.linalg.det(G))
        A=vol[:,None,None]*inv
        ds=sigma[:,:,1:3].reshape(-1,2)
        db=beta[:,:,1:3].reshape(-1,2)
        J=ds[:,0]*db[:,1]-ds[:,1]*db[:,0]
        primal=(A@ds[:,:,None])[:,:,0];dual=np.column_stack([-q*db[:,1],q*db[:,0]])
        residual=(primal-dual)[:,:,None]
        density=(residual.swapaxes(1,2)@np.linalg.solve(A,residual))[:,0,0]
        hh=F[:,:,0].reshape(-1,c.shape[1])
        U,L=f['U'],f['L']
        target=U[0,0]-L[0,0]
        got=float(space.weight@density)
        if abs(got-target)>1e-7*(1+abs(target)):raise ArithmeticError(('energy gap lost',got,target))
        error=eig=np.linalg.eigvalsh(U-L)
        report=dict(tag=tag,n=len(y),upper=float(U[0,0]),lower=float(L[0,0]),period=float(q),gap=got,
            min_dual_matrix_gap=float(error[0]),phi_x_range=[float(ds[:,0].min()),float(ds[:,0].max())],
            jacobian_range=[float(J.min()),float(J.max())],sigma_range=[float(sigma[:,:,0].min()),float(sigma[:,:,0].max())],
            width_range=[float(db[:,1].min()),float(db[:,1].max())],
            hard_boundary_angle_error=float(abs(beta[[0,-1],:,0]-u[None,:]).max()))
        np.savez_compressed(out/(tag+'-true-lobe-harmonic-material-fields.npz'),x=x,u=u,actual_metric=G,actual_six=y,
           potential_all_columns=F,stream_all_columns=Psi,primal_coefficients=c,stream_coefficients=d,
           upper=U,lower=L,sigma_jets=sigma,beta_jets=beta,primal_flux=primal,dual_flux=dual,
           pointwise_primal_dual_density=density,quadrature_weights=space.weight,material_determinant=J,angular=np.array(space.angular))
        rows.append(report);(out/'true-harmonic-material-coordinate.json').write_text(json.dumps(rows,allow_nan=False))
        print('TRUE_RADIAL_POTENTIAL_AND_PERIOD',json.dumps(report),flush=True)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
