"""Retain actual between-grid physical extrema while continuing the attained chiral cap."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter
import r940_continue_the_refined_chiral_cap_with_dense_physical_contacts_and_all_guard_metric_derivatives as dense

parent=dense.parent
PI=np.pi


class MovingExtremaBank(dense.GeometryBank):
    """A growing bank of true material points, with numerical extrema discovery.

    Discovery is not an interval certificate. Every located point is independently
    evaluated as a literal position two-jet, retained, and differentiated in the
    subsequent physical correction.
    """
    def __init__(self,seed,directions,cfg,offset):
        super().__init__(seed,directions,cfg,offset)
        self.grid_shape=self.shape
        self.grid_count=len(self.q)
        self.shape=(1,len(self.q))
        self.edge=np.arccos(seed.b)
        self.cfg=cfg
        self.keys={tuple(row) for row in np.round(self.q,14)}
        self.calls=0
        self.last_oracle=None
        self.remember(np.asarray(cfg["known_focal_addresses"],float))

    def normalize(self,q):
        q=np.array(q,float,copy=True).reshape(-1,2)
        q[:,0]=np.clip(q[:,0],1.e-4,self.edge)
        q[:,1]=np.mod(q[:,1],2*PI)
        return q

    def new_base(self,q):
        base=self.seed.jets(q[:,0],q[:,1])
        E=np.sum(base[1]**2,axis=1)
        G=np.sum(base[2]**2,axis=1)
        sc=np.sqrt(np.column_stack((E,G)))
        if not np.isfinite(sc).all() or np.any(sc<=0):
            raise ArithmeticError("invalid reference metric at a physical contact")
        factor=np.stack((np.ones(len(q)),sc[:,0],sc[:,1],
                         sc[:,0]**2,sc.prod(axis=1),sc[:,1]**2))
        return base,sc,factor

    def remember(self,q):
        fresh=[]
        for row in self.normalize(q):
            key=tuple(np.round(row,14))
            if key not in self.keys:
                self.keys.add(key);fresh.append(row)
        begin=len(self.q)
        if fresh:
            q=np.asarray(fresh)
            base,sc,factor=self.new_base(q)
            self.q=np.concatenate((self.q,q),axis=0)
            self.base=np.concatenate((self.base,base),axis=1)
            self.sc=np.concatenate((self.sc,sc),axis=0)
            self.factor=np.concatenate((self.factor,factor),axis=1)
            self.shape=(1,len(self.q))
        return np.arange(begin,len(self.q))

    def values_at_new_points(self,z,q):
        q=self.normalize(q);values=[]
        for begin in range(0,len(q),640):
            rows=q[begin:begin+640]
            F,sc,factor=self.new_base(rows)
            B=self.directions.basis(rows[:,0],rows[:,1])
            for axis,ids in enumerate(self.ids):
                F[:,:,axis]+=B[:,:,ids]@z[ids]
            F/=factor[:,:,None]
            values.append(parent.constraints(F,None,self.cfg)[0])
        return np.concatenate(values,axis=1)

    def starts(self,values):
        points=[];labels=[]
        for channel,keep in enumerate(self.cfg["oracle_starts"]):
            v=values[channel]
            grid=v[:self.grid_count].reshape(self.grid_shape)
            local=grid>=maximum_filter(grid,size=(3,3),mode=("nearest","wrap"))
            ids=np.flatnonzero(local.ravel())
            # Also retain every current ring maximum before choosing the highest
            # distinct seeds; the grid contains all physical radial breaks.
            rings=np.arange(self.grid_shape[0])*self.grid_shape[1]+grid.argmax(axis=1)
            hot=np.arange(self.grid_count,len(self.q))
            candidates=np.unique(np.r_[ids,rings,hot])
            chosen=candidates[np.argsort(v[candidates])[-min(keep,len(candidates)):]]
            points.extend(self.q[chosen])
            labels.extend([channel]*len(chosen))
        return np.asarray(points),np.asarray(labels,dtype=int)

    def refine(self,z,points,labels):
        points=self.normalize(points)
        n=len(points)
        if not n:return points,{"seeds":0}
        scale=np.array([self.edge/self.cfg["dense_geometry"][0],
                        2*PI/self.cfg["dense_geometry"][1]])
        step=np.broadcast_to(scale,(n,2)).copy()
        directions=np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1],
                             [1,1],[1,-1],[-1,1],[-1,-1]],float)
        initial=self.values_at_new_points(z,points)[labels,np.arange(n)]
        value=initial.copy()
        evaluations=n
        for iteration in range(self.cfg["oracle_iterations"]):
            candidates=points[:,None,:]+step[:,None,:]*directions[None,:,:]
            flat=self.normalize(candidates.reshape(-1,2))
            all_values=self.values_at_new_points(z,flat).reshape(5,n,9)
            target=all_values[labels,np.arange(n)]
            which=target.argmax(axis=1)
            best=target[np.arange(n),which]
            improved=best>value+2.e-14*np.maximum(1.,abs(value))
            locations=flat.reshape(n,9,2)
            points[improved]=locations[np.arange(n)[improved],which[improved]]
            value[improved]=best[improved]
            step[~improved]*=.5
            evaluations+=len(flat)
            if step.max()<self.cfg["oracle_coordinate_tolerance"]:break
        return points,{"seeds":n,"iterations":iteration+1,"evaluations":evaluations,
                       "largest_remaining_coordinate_step":float(step.max()),
                       "initial_channel_maxima":[float(initial[labels==k].max()) for k in range(4)],
                       "final_channel_maxima":[float(value[labels==k].max()) for k in range(4)]}

    def scan(self,z,cfg):
        values=super().scan(z,cfg)
        points,labels=self.starts(values)
        locations,report=self.refine(z,points,labels)
        ids=self.remember(locations)
        if len(ids):
            pieces=[]
            for start in range(0,len(ids),640):
                F,_=self.at(z,ids[start:start+640])
                pieces.append(parent.constraints(F,None,cfg)[0])
            values=np.concatenate((values,np.concatenate(pieces,axis=1)),axis=1)
        self.calls+=1
        report.update(call=self.calls,new_contacts=int(len(ids)),retained_contacts=len(self.q)-self.grid_count)
        self.last_oracle=report
        folder=Path(cfg["_physical_contact_output"])
        suffix="-".join(map(str,cfg["dense_geometry"]))
        np.savez_compressed(folder/("retained-extrema-"+suffix+".npz"),
            material_addresses=self.q[self.grid_count:],
            last_priced_physical_coefficients=np.asarray(z),
            source_parent=cfg["physical_parent_member"],
            search_scope="numerically located addresses; no interval maximum claim")
        print("ACTUAL_EXTREMA_SEARCH "+json.dumps(report),flush=True)
        return values

    def summary(self,values,cfg):
        result=super().summary(values,cfg)
        result["extrema_search"]=self.last_oracle
        result["scope"]="actual sampled and numerically located extrema, not a whole-domain interval bound"
        return result


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3])
    cfg["_physical_contact_output"]=str(out)
    paths=[next(root.rglob(cfg["new_core_member_name"])),
           next(root.rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz")),
           next(root.rglob(cfg["physical_parent_member_name"]))]
    hashes=[hashlib.sha256(path.read_bytes()).hexdigest() for path in paths]
    if hashes!=[cfg["new_core_member_sha"],cfg["parent_member"],cfg["physical_parent_member"]]:
        raise ArithmeticError(("wrong actual continuation input",hashes))
    meta=dict(np.load(paths[0]))
    meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.])
    meta["outward_extension_modes"]=np.array(54)
    seed=parent.inherited.Evaluator(meta,np.load(paths[1]),cfg)
    saved=np.load(paths[2])
    dirs=parent.Directions(seed.b,int(saved["radial_basis"]),int(saved["frequency"]),int(saved["degree"]))
    identity={"seed_member":hashes[0],"original_world":hashes[1],"actual_physical_parent":hashes[2],
              "new_core":[seed.dev.n,seed.dev.nr],"spectral_parameters":[seed.b,seed.end,seed.g0,seed.rate],
              "spectral_modes":len(seed.k)-1,"new_continuation":"actual retained between-grid physical extrema"}
    dense.GeometryBank=MovingExtremaBank
    dense.continue_world(seed,dirs,saved["physical_coefficients"],cfg,out,identity)


if __name__=="__main__":main()
