"""Use two zero-mean Neumann fluxes on the actual complete Gamma20 cap to lower-bound fixed-rim Dirichlet energy."""
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import json,time
import r940_define_a_single_piecewise_biquintic_world_cap_with_periodic_angular_jets_and_its_exact_hard_and_planar_edges as physical
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as base
OUT="canonical-gamma20-cap-neumann-stream-functions-for-the-complete-fixed-circle-energy"
def assemble(C):
    nu=C.n;s=np.r_[C.s,C.S];ns=len(s)-1;n=ns*nu+1;h=2*np.pi/nu;theta=np.arange(nu)*h
    xg,wg=np.polynomial.legendre.leggauss(3);xg=(1+xg)/2;wg/=2
    J=np.arange(nu);k=(J+1)%nu
    blocks=[];rows=[];cols=[]
    for first in range(0,ns,4):
        ids=np.arange(first,min(first+4,ns));width=np.diff(s)[ids];j=ids[:,None]*nu+J[None,:]
        sec=np.minimum((ids+1)[:,None]*nu+J[None,:],n-1)
        cells=np.stack((j,ids[:,None]*nu+k[None,:],sec,np.minimum((ids+1)[:,None]*nu+k[None,:],n-1)),axis=-1).reshape(-1,4)
        mat=np.zeros((len(cells),4,4))
        for i,x in enumerate(xg):
            sj=s[ids]+x*width
            for l,y in enumerate(xg):
                W=C.field(np.repeat(sj,nu),np.tile(theta+y*h,len(ids)));T=W[:,1:3];g=T@T.swapaxes(-1,-2)
                scale=np.sqrt(np.linalg.det(g))*np.repeat(width,nu)*h*wg[i]*wg[l]
                grad=np.empty((len(cells),4,2))
                grad[:,:,0]=np.array([-(1-y),-y,1-y,y])[None,:]/np.repeat(width,nu)[:,None]
                grad[:,:,1]=np.array([-(1-x),1-x,-x,x])[None,:]/h
                mat+=np.einsum("nai,nij,nbj,n->nab",grad,np.linalg.inv(g),grad,scale)
        sz=mat.shape;rows.append(np.broadcast_to(cells[:,:,None],sz).ravel());cols.append(np.broadcast_to(cells[:,None,:],sz).ravel());blocks.append(mat.ravel())
    L=sparse.coo_matrix((np.concatenate(blocks),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsc()
    integrals=np.column_stack((np.sin(theta+h)-np.sin(theta),np.cos(theta)-np.cos(theta+h)))/h
    edge=np.roll(integrals,1,axis=0)-integrals;force=np.zeros((n,2));force[:nu]=edge
    V=np.zeros_like(force);V[:-1]=splu(L[:-1,:-1]).solve(force[:-1]);B=np.sum(force*V)
    border=V[:nu];nextv=np.roll(border,-1,axis=0);area=np.sum(border[:,0]*nextv[:,1]-border[:,1]*nextv[:,0])/2
    energy=.5*np.sum(V*(L@V));return V[:-1].reshape(ns,nu,2),dict(gauss_energy=energy,boundary_flux=B,boundary_oriented_area=area,
        sampled_anti_conformal_defect=energy-area,sampled_dual_energy=B-energy,sampled_gap=B-energy-np.pi,
        area_budget_for_strict_gap=B-area-np.pi,number_of_world_cells=ns*nu)
def main():
    start=time.perf_counter();[f]=list(Path("canonical").rglob(base.OUT+".npz"))
    with np.load(f) as z:C=physical.Canonical(z["s"],z["jet"],z["hard"],float(z["tip"]),float(z["flat"]),float(z["S"]))
    V,report=assemble(C);np.savez_compressed(OUT+".npz",V=V,s=C.s,S=C.S,phi=np.arange(C.n)*2*np.pi/C.n)
    report.update(complete=True,seconds=time.perf_counter()-start);Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("ACTUAL COMPLETE GAMMA20 NEUMANN STREAMS",json.dumps(report),flush=True)
if __name__=="__main__":main()
