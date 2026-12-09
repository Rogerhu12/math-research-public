"""Build a different closed biquintic world using genuine irregular jets and a prescribed normal-curvature reserve."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_rebuild_one_complete_periodic_spatial_torus_from_the_selected_four_physical_steps_and_enclose_its_own_endpoint_diameters as sp

OUT="closed-spatial-torus-with-fitted-mixed-jets-and-a-normal-curvature-reserve"
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
MIXED=((2,1),(1,2),(2,2))
SCALE=np.array([sp.N**-i*sp.M**-j for i,j in ORDERS])
WORK=.9531
LIMIT=.981/WORK
def capped(w):
    T=w[:,1:3];G=T@sp.tr(T);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    old=(w[:,3:6]*N[:,None,:]).sum(axis=-1)
    B=old[:,[0,1,1,2]].reshape(-1,2,2)
    L=np.linalg.cholesky(G);inv=np.linalg.inv(L);k,V=np.linalg.eigh(inv@B@sp.tr(inv))
    diff=L@(V*np.clip(k,-LIMIT,LIMIT)[:,None,:])@sp.tr(V)@sp.tr(L)-B
    y=w.copy();y[:,3:6]+=diff[:,[0,0,1],[0,1,1]][:,:,None]*N[:,None,:]
    return y
def hermite(s,side,j,d):
    # Endpoint derivative cardinal polynomials. Derivatives are in one local unit cell.
    coeff={1:[0,1,0,-6,8,-3],2:[0,0,.5,-1.5,1.5,-.5]}[j]
    return (-1 if side and (j+d)%2 else 1)*np.polynomial.polynomial.polyval(1-s if side else s,np.polynomial.polynomial.polyder(coeff,d))
class Fit:
    def __init__(self,z):
        lengths=np.array([sp.N,sp.M]);k0=z*lengths-np.array(list(map(float,sp.SHIFT)));k=np.floor(k0).astype(int);s=k0-k
        value=[];row=[];col=[]
        for idx,(u,v) in enumerate(ORDERS):
            for i in range(2):
                for j in range(2):
                    node=((k[:,0]+i)%sp.N)*sp.M+(k[:,1]+j)%sp.M
                    for l,(a,b) in enumerate(MIXED):
                        val=hermite(s[:,0],i,a,u)*hermite(s[:,1],j,b,v)
                        row.extend(6*np.arange(len(z))+idx);col.extend(3*node+l);value.extend(val)
        nnode=sp.N*sp.M
        self.A=sparse.coo_matrix((value,(row,col)),shape=(6*len(z),3*nnode)).tocsr()
        # Frobenius weight on the mixed second derivative in normalized material coordinates.
        weights=np.tile([16.,4.,4.,1.,2.,1.],len(z))
        self.transpose=self.A.T.multiply(weights).tocsr()
        G=(self.transpose@self.A).tocsc()
        neighbors=np.arange(nnode).reshape(sp.N,sp.M);ii=neighbors.ravel()
        D=sparse.vstack([sparse.coo_matrix((np.tile([1.,-1.],nnode),
             (np.repeat(ii,2),np.column_stack((ii,np.roll(neighbors,-1,axis=a).ravel())).ravel())),shape=(nnode,nnode)) for a in (0,1)])
        penalty=sparse.kron(sparse.eye(nnode)+.2*(D.T@D),sparse.eye(3),format="csc")
        self.ridge=.003*float(np.mean(G.diagonal()))
        self.solve=splu(G+self.ridge*penalty).solve
    def correction(self,actual,base):
        residual=((actual-base)*SCALE[None,:,None]).reshape(-1,3)
        c=self.solve(self.transpose@residual).reshape(sp.N,sp.M,3,3)
        if not np.isfinite(c).all() or abs(c).max()>500:raise ArithmeticError("mixed-jet conditioning")
        return np.rint(c*sp.UNIT).astype(np.int64)
def extended_net():
    code=getsource(sp.net).replace("def net(w,factor):","def net(w,factor,correction):")
    before="    hi=max("
    if code.count(before)!=1:raise ValueError("fixed integer tensor definition changed")
    code=code.replace(before,"    for d,index in enumerate(((2,1),(1,2),(2,2))):v[index]=v[index]+48*correction[:,:,d]\n"+before)
    scope=dict(sp.__dict__);exec(code,scope);return scope["net"]
def main():
    root=Path("parent");state=json.loads(next(root.glob("*.json")).read_text())
    if not state["complete"] or state["phases"]!=301:raise ValueError("complete expanded parent required")
    with np.load(next(root.glob("*.npz"))) as d:
        w=d["registered_six"];z=d["material"];t=d["phase_numerator_768"];h=d["common_two"]
    knots,off=sp.registry(z)
    # One seventh of the irregular material sites are reserved as genuine unsolved observations.
    keep=np.arange(len(off))%7!=3;use,hold=off[keep],off[~keep]
    fit=Fit(z[use]);B=extended_net();train=sp.Evaluation(z[use]);test_z=np.row_stack([z[hold],sp.lattice(.5,.5),sp.lattice(.2113248654051871,.2113248654051871),
               sp.lattice(.7886751345948129,.2113248654051871),sp.lattice(.2113248654051871,.7886751345948129),sp.lattice(.7886751345948129,.7886751345948129)])
    test=sp.Evaluation(test_z)
    coords=sp.metric_coordinates(h);common=sp.fixed_nodal(coords,knots)
    co=fit.correction(coords[use],train.eval(sp.net(common,2)))
    common_net=B(common,2,co);target=sp.gram_from_log(test.eval(common_net))
    rows=[];world=[];mixed=[];ends=[];squared=0.;count=0;worst=[]
    for j,source in enumerate(w):
        altered=capped(source);nodes=sp.fixed_nodal(altered,knots);base=sp.net(nodes,2)
        delta=fit.correction(altered[use],train.eval(base))
        real=B(nodes,2,delta);Y=test.eval(real);current=sp.geometric(Y,target)
        if not current["rank"]:raise ArithmeticError(("observed immersion failure",j))
        pos=float(np.linalg.norm(Y[:len(hold),0]-source[hold,0],axis=-1).max())
        tan=float(np.max(abs(Y[:len(hold),1:3]-source[hold,1:3])/(1+abs(source[hold,1:3]))))
        if j in (0,len(w)-1):ends.append(real)
        world.append(nodes);mixed.append(delta);squared+=current["squared"];count+=current["n"]
        rows.append(dict(phase_integer_over_768=int(t[j]),position_disagreement=pos,tangent_disagreement=tan,**current))
        key=current["worst_focal"]
        if not worst or key>worst[0]:worst=[key,j,test_z[current["worst_site"]].tolist(),current["worst_site"]]
        if j%45==0:print("FITTED NEW TRUE SPATIAL WORLD",j,current["peak_log"],key,pos,flush=True)
    ep=sp.endpoint(*ends,z[:2]);mode="same nonlinear continuous raw movie; knot rounding corrected by piecewise affine cardinal weights at the defining phases"
    report=dict(parent=48248867071,phases=len(w),training_materials=len(use),held_original_materials=len(hold),
          extra_interior_materials=len(test_z)-len(hold),defining_temporal_correction=mode,normalized_mixed_unit=sp.UNIT,
          normal_curvature_cap_at_raw_samples=LIMIT,nodal_mixed_fit_ridge=fit.ridge,endpoint=ep,full_geometry_certificate=False,
          worst_focal=worst,peak_log=max(a["peak_log"] for a in rows),RMS=float(np.sqrt(squared/count)),
          worst_held_position=max(a["position_disagreement"] for a in rows),worst_held_tangent=max(a["tangent_disagreement"] for a in rows),rows=rows)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")))
    np.savez_compressed(OUT+".npz",phase_integer_over_768=t,world_normalized_jets=np.array(world),world_mixed_correction=np.array(mixed),
       common_log_cholesky_normalized_six=common,common_mixed_correction=co,two_material_marks=z[:2],held=z[hold],ridge=fit.ridge)
    from r940_enclose_true_marked_intrinsic_paths_on_a_periodic_biquintic_torus_by_rational_restriction_to_degree_ten_curves import endpoint_paths
    report["two_true_marked_path_tests"]=endpoint_paths(*ends,z[:2])
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")))
    print("EXACT MARKED PATHS ON DISTINCT FITTED WORLD",[r["display"] for r in report["two_true_marked_path_tests"]],flush=True)
    print("COMPLETE DISTINCT FITTED INTEGER WORLD",json.dumps({k:v for k,v in report.items() if k not in ("rows","two_true_marked_path_tests")}),flush=True)
if __name__=="__main__":
    main()
