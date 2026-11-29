"""Immutable per-state horizontal TSQR, all-row variable-projection differentials, and actual trial readout."""
import numpy as np
import hashlib
from r785_actual_matched_pose_search import arrays,finite_json
from r785_actual_nonlinear_cap_continuation_20261128 import pack
from r825_paid_cap_and_material_carrier import token
from r836_horizontal_dirichlet_full_qr import Leaf,Merge,HorizontalSolve,Material,_contract
from r836_material_parent_and_full_height_space import prepare_leaf,derivative_leaf
from r809_same_surface_full_position_observer import quadrature


def _text(s):
    return np.frombuffer(str(s).encode(),dtype=np.uint8)


class StoredHorizontal:
    def __init__(self,book,tag,grid,x,block):
        self.book,self.tag,self.grid=book,tag,grid
        self.x=np.asarray(x,float).copy()
        self.sections=[];self.leaves=[];self.geometry=[]
        seed=None
        weights=quadrature(grid.r)
        for i in range(0,len(grid.r),block):
            ids=np.arange(i,min(i+block,len(grid.r)))
            def make(ids=ids):
                nonlocal seed
                if seed is None:seed=grid.seed(self.x)
                columns,A,b,geometry=prepare_leaf(grid,seed,ids,weights)
                leaf=Leaf(columns,A,b)
                mat,br,bp,ar,ap,measure=geometry
                return dict(indices=ids,columns=columns,A=A,b=b,Q=leaf.Q,R=leaf.R,
                            br=br,bp=bp,ar=ar,ap=ap,measure=measure,
                            **{"metric_"+k:v for k,v in vars(mat).items()})
            q=arrays(book,tag+f"_horizontal_leaf_{i}",make)
            if not np.array_equal(q["indices"],ids):raise ValueError("a paid horizontal leaf changed material rows")
            leaf=Leaf.__new__(Leaf)
            leaf.cols,leaf.A,leaf.b,leaf.Q,leaf.R=(q[k] for k in ("columns","A","b","Q","R"))
            leaf.index=len(self.leaves)
            self.leaves.append(leaf);self.sections.append(ids)
            mat=Material(**{k[7:]:v for k,v in q.items() if k.startswith("metric_")})
            self.geometry.append((mat,q["br"],q["bp"],q["ar"],q["ap"],q["measure"]))
        level=self.leaves[:];j=0
        while len(level)>1:
            nxt=[]
            for i in range(0,len(level),2):
                if i+1==len(level):nxt.append(level[i]);continue
                left,right=level[i:i+2]
                def factor(left=left,right=right):
                    node=Merge(left,right)
                    return dict(columns=node.cols,Q=node.Q,R=node.R)
                t=arrays(book,tag+f"_horizontal_merge_{j}_{i}",factor)
                node=Merge.__new__(Merge);node.left=left;node.right=right
                node.cols,node.Q,node.R=t["columns"],t["Q"],t["R"];nxt.append(node)
            level=nxt;j+=1
        root=level[0]
        if not np.array_equal(root.cols,np.arange(grid.space.nc)) or root.R.shape!=(grid.space.nc,grid.space.nc):
            raise FloatingPointError("the complete horizontal column set has no full material support")
        def spectral():
            U,d,Vt=np.linalg.svd(root.R,full_matrices=False)
            right=_contract(root,[leaf.b for leaf in self.leaves])
            return dict(U=U,d=d,Vt=Vt,right=right,flux=root.R.T@right)
        spec=arrays(book,tag+"_horizontal_full_spectrum",spectral)
        if spec["d"][-1]<=0:raise FloatingPointError("singular horizontal Dirichlet system with all columns retained")
        solver=HorizontalSolve.__new__(HorizontalSolve)
        solver.leaves=self.leaves;solver.root=root;solver.R=root.R;solver.columns=grid.space.nc
        solver.full_spectrum=spec["d"];solver.right=spec["right"];solver.original_flux=spec["flux"]
        self.solver=solver

    def result(self,calibration):
        def solve():
            coeff=self.solver.solve(calibration)
            flux,energy=self.solver.physical_flux_and_energy(coeff)
            return dict(x=self.x,coeff=coeff,raw_flux=flux,energy=np.array(energy),
                        calibration=np.zeros_like(flux) if calibration is None else calibration,
                        full_spectrum=self.solver.full_spectrum)
        return arrays(self.book,self.tag+"_horizontal_position_and_raw_flux",solve)

    def derivative(self,which,coeff):
        def make():
            dseed=self.grid.columns(which)
            deriv=[derivative_leaf(geo,ids,leaf.cols,dseed) for geo,ids,leaf in
                   zip(self.geometry,self.sections,self.leaves,strict=True)]
            return dict(column=np.array(which),dc=self.solver.variation(coeff,deriv),
                        source_shape=self.x,base_world_coefficients=coeff)
        return arrays(self.book,self.tag+f"_full_horizontal_response_{which}",make)["dc"]


class PhysicalField:
    def __init__(self,ev,x,coeff):
        self.ev=ev;self.base=ev.band.base;self.level=ev.level
        self.r=ev.work.r;self.phi=ev.work.phi;self.space=ev.space
        self.x=x.copy();self.coeff=coeff.copy()
        self.weights,z=self.space.unpack(x)
        self.center_delta=np.r_[coeff[0],z[0]]
    def read(self,r,phi):
        grid=self.ev.get_grid(r,phi)
        return dict(unscaled=grid.position(self.x,self.coeff),E=grid.E,Ep=grid.Er)


class Evaluation:
    def __init__(self,book,key,space,band,primary,work,independent,observer,cfg,level,calibration):
        self.b,self.key,self.space,self.band=book,key,space,band
        self.primary,self.work,self.independent=primary,work,independent
        self.observer,self.cfg,self.level,self.calibration=observer,cfg,level,calibration
        self.anchor=None;self.basefit=None;self.basecoeff=None
        self.grids={self._address(g.r,g.phi):g for g in (primary,work,independent)}
    @staticmethod
    def _address(r,phi):return (np.asarray(r,dtype="<f8").tobytes(),np.asarray(phi,dtype="<f8").tobytes())
    def get_grid(self,r,phi):
        from r836_material_parent_and_full_height_space import MaterialGrid
        key=self._address(r,phi)
        if key not in self.grids:self.grids[key]=MaterialGrid(self.space,self.band,r,phi,self.level)
        return self.grids[key]
    def name(self,x):return self.key+"_state_"+hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()
    def fit(self,x):
        return StoredHorizontal(self.b,self.name(x),self.primary,x,self.cfg["horizontal_radial_block"])
    def exact_coeff(self,x):
        k=self.name(x)+"_horizontal_position_and_raw_flux"
        if k in self.b.data:return arrays(self.b,k,lambda:None)["coeff"]
        return self.fit(x).result(self.calibration)["coeff"]
    def begin_model(self,x):
        self.anchor=x.copy()
        self.basefit=self.fit(x)
        self.basecoeff=self.basefit.result(self.calibration)["coeff"]
    def state(self,x):return PhysicalField(self,x,self.exact_coeff(x))
    def _signed_rows(self,x,mode):
        # All coordinate derivatives differentiate the same eliminated variational optimum.
        # Independent signed multicolumn checks and every physical trust-region trial solve it anew.
        if self.anchor is None:raise ValueError("no genuine center for the complete reduced operator")
        ids=np.flatnonzero(x!=self.anchor)
        if len(ids)==1:
            i=int(ids[0]);dc=self.basefit.derivative(i,self.basecoeff)
            coeff=self.basecoeff+(x[i]-self.anchor[i])*dc
        else:coeff=self.exact_coeff(x)
        field=PhysicalField(self,x,coeff)
        return self.observer.read(field,self.work,x,coeff,False)
    def __call__(self,x,mode):
        try:return self._signed_rows(x,mode)
        except ValueError as exc:
            if str(exc) not in ("the actual horizontal metric is outside the positive chart",
                    "the actual world height leaves the positive projection domain",
                    "finite physical immersion has a singular material tangent"):raise
            raise FloatingPointError(str(exc)) from exc
    def pair(self,x):
        def actual():
            try:
                field=self.state(x);out=dict(x=x,coeff=field.coeff,regular=np.array(True))
                for label,grid in (("work",self.work),("independent",self.independent)):
                    y,obs=self.observer.read(field,grid,x,field.coeff,True)
                    out[label+"_rows"]=y;out[label]=np.frombuffer(pack(finite_json(obs)),dtype=np.uint8)
                return out
            except (FloatingPointError,ArithmeticError,np.linalg.LinAlgError) as exc:
                return dict(x=x,regular=np.array(False),reason=_text(exc))
            except ValueError as exc:
                if str(exc) not in ("the actual horizontal metric is outside the positive chart",
                    "the actual world height leaves the positive projection domain",
                    "finite physical immersion has a singular material tangent"):raise
                return dict(x=x,regular=np.array(False),reason=_text(exc))
        return arrays(self.b,self.name(x)+"_whole_physical_pair",actual)
