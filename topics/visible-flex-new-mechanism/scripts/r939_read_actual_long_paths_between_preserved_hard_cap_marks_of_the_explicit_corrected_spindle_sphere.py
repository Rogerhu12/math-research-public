"""Read actual long material paths between preserved hard-cap marks.

This is a new path search on the explicit corrected physical sphere,
without a coordinate PDE or physical fit. The path quadratures are
numerical; a positive obstruction estimate still needs a directed
upper bound on that particular continuous path.
"""
import hashlib
import json
import sys
from pathlib import Path
import time

import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

import r939_evaluate_the_explicit_spindle_movie_at_paired_material_coordinates_and_move_its_true_principal_bending_peaks as shape


def emit(tag,row):
    print(tag,json.dumps(row,allow_nan=False),flush=True)


class Paths:
    def __init__(self,cfg,out):
        self.cfg,self.out = cfg,Path(out)
        self.out.mkdir(exist_ok=True)
        self.start = time.perf_counter_ns()
        self.X = shape.base.Movie.load(cfg["movie_file"])
        self.movie_sha = hashlib.sha256(Path(cfg["movie_file"]).read_bytes()).hexdigest()
        if self.movie_sha != cfg["movie_sha256"]:
            raise ArithmeticError("The selected explicit physical definition changed")
        with np.load(cfg["normal_file"]) as z:
            self.rows,self.coeff = z["rows"].copy(),z["coefficients"].copy()
        self.normal_sha = hashlib.sha256(Path(cfg["normal_file"]).read_bytes()).hexdigest()
        self.q = float(cfg["cap_boundary_angle"])
        if self.q >= self.X.inner:
            raise ArithmeticError("The exact cap shortcut left the preserved hard disk")
        self.s = np.linspace(-self.X.pole+self.X.S*self.q,
                             self.X.pole-self.X.S*self.q,cfg["radial_nodes"])
        self.u = 2*np.pi*np.arange(cfg["angular_nodes"])/cfg["angular_nodes"]
        self.ns,self.nu = len(self.s),len(self.u)
        S,U = np.broadcast_arrays(self.s[:,None],self.u)
        self.native = np.stack([S.ravel(),U.ravel()],axis=-1)
        marks=[]
        for side in (-1,1):
            marks.append(dict(side=side,theta=0.,angle=0.,pole=True))
            for theta in cfg["hard_ring_angles"]:
                for u in 2*np.pi*np.arange(cfg["hard_ring_nodes"])/cfg["hard_ring_nodes"]:
                    marks.append(dict(side=side,theta=float(theta),angle=float(u),pole=False))
        self.marks = marks
        self.mark_coordinates = np.array([[m["side"]*(self.X.pole-self.X.S*m["theta"]),m["angle"]]
                                          for m in marks])
        self.mark_ids = len(self.native)+np.arange(len(marks))
        first,second,delta = [],[],[]
        for ds,du in ((1,0),(0,1),(1,1),(1,-1)):
            for j in range(self.ns-ds):
                if ds==0 and j in (0,self.ns-1):
                    continue
                a = j*self.nu+np.arange(self.nu)
                b = (j+ds)*self.nu+(np.arange(self.nu)+du)%self.nu
                first.extend(a);second.extend(b)
                delta.extend(np.column_stack([
                    np.full(self.nu,self.s[j+ds]-self.s[j]),
                    np.full(self.nu,2*np.pi*du/self.nu)]))
        self.first,self.second = np.asarray(first),np.asarray(second)
        self.delta = np.asarray(delta)
        self.cap_i,self.cap_j,self.cap_length = self.cap_edges()
        self.query_count = 0
        self.report = dict(movie_sha256=self.movie_sha,normal_fields_sha256=self.normal_sha,
            source_physical_run=cfg["physical_run"],marks=marks,frames=[],paths=[],
            no_coordinate_or_physical_solve=True,
            numerical_path_integrals_are_not_directed_upper_bounds=True)
        self.save()

    def save(self):
        self.report["new_physical_point_queries"] = self.query_count
        self.report["scientific_wall_ns"] = time.perf_counter_ns()-self.start
        (self.out/"summary.json").write_text(json.dumps(self.report,indent=2)+"\n")

    def read(self,t,points):
        rows=[]
        for first in range(0,len(points),self.cfg["query_chunk"]):
            p=points[first:first+self.cfg["query_chunk"]]
            J=shape.paired(self.X,float(t),p[:,0],p[:,1])
            rows.append(shape.apply(J,float(t),p[:,0],p[:,1],self.rows,self.coeff))
        self.query_count += len(points)
        return np.concatenate(rows,axis=1)

    def cap_edges(self):
        ai,bi,dist=[],[],[]
        for side in (-1,1):
            ring=(0 if side<0 else self.ns-1)*self.nu+np.arange(self.nu)
            mids=[j for j,m in enumerate(self.marks) if m["side"]==side]
            ids=np.r_[ring,self.mark_ids[mids]]
            theta=np.r_[np.full(self.nu,self.q),[self.marks[j]["theta"] for j in mids]]
            angle=np.r_[self.u,[self.marks[j]["angle"] for j in mids]]
            unit=np.column_stack([np.sin(theta)*np.cos(angle),np.sin(theta)*np.sin(angle),np.cos(theta)])
            a,b=np.triu_indices(len(ids),1)
            dot=np.sum(unit[a]*unit[b],axis=1)
            cross=np.linalg.norm(np.cross(unit[a],unit[b]),axis=1)
            length=self.X.S*np.arctan2(cross,dot)
            ai.extend(ids[a]);bi.extend(ids[b]);dist.extend(length)
        return np.asarray(ai),np.asarray(bi),np.asarray(dist)

    def hard_witnesses(self):
        tt=np.asarray(self.cfg["witness_times"])
        J=np.stack([self.read(t,self.mark_coordinates) for t in tt])
        # Compact normal corrections and the registered label supports
        # both vanish on these two hard disks.
        correction=np.stack([shape.apply(np.zeros((6,len(self.marks),3)),float(t),
            *self.mark_coordinates.T,self.rows,self.coeff) for t in tt])
        difference=float(np.max(abs(correction)))
        support_gap=float(self.X.pole-self.X.S*self.q
            -np.max(abs(self.rows[:,0])+self.rows[:,3])) if len(self.rows) else float(self.X.pole)
        if support_gap<=1e-10:
            raise ArithmeticError("The entire hard cap is not separated from every normal-field support")
        self.report["hard_cap_radial_support_gap"]=support_gap
        if difference>1e-13:
            raise ArithmeticError("A selected hard mark moved under the compact normal correction")
        chord=np.linalg.norm(J[:,0,:,None,:]-J[:,0,None,:,:],axis=-1)
        self.chord_max=chord.max(axis=0)
        self.chord_time=np.argmax(chord,axis=0)
        np.savez_compressed(self.out/"hard-material-witnesses.npz",
            times=tt,material_coordinates=self.mark_coordinates,world_six_jets=J,
            chord_lengths=chord,maximum_chord=self.chord_max,maximum_chord_time=self.chord_time)
        self.report["hard_mark_normal_correction_gap"]=difference
        self.report["witness_times"]=tt.tolist()
        self.save()

    def edge_integrals(self,t,frame):
        q,w=np.polynomial.legendre.leggauss(self.cfg["graph_quadrature"])
        q,w=(q+1)/2,w/2
        result=[]
        block=self.cfg["edge_chunk"]
        for first in range(0,len(self.first),block):
            ids=np.arange(first,min(first+block,len(self.first)))
            v=self.delta[ids]
            points=self.native[self.first[ids],None,:]+q[None,:,None]*v[:,None,:]
            J=self.read(t,points.reshape(-1,2))
            np.savez_compressed(self.out/("graph-%02d-edges-%06d.npz"%(frame,first)),
                time=t,edge_ids=ids,material_coordinates=points,quadrature=q,weights=w,
                world_six_jets=J)
            P=J[1:3].transpose(1,2,0).reshape(len(ids),len(q),3,2)
            speed=np.linalg.norm(np.einsum("nqci,ni->nqc",P,v),axis=-1)
            if not np.isfinite(speed).all() or np.any(speed<=0):
                raise ArithmeticError("A proposed graph edge is not regular")
            result.extend(speed@w)
        return np.asarray(result)

    def graph(self,t,frame):
        lengths=self.edge_integrals(t,frame)
        a,b=np.r_[self.first,self.cap_i],np.r_[self.second,self.cap_j]
        values=np.r_[lengths,self.cap_length]
        graph=coo_matrix((np.r_[values,values],(np.r_[a,b],np.r_[b,a])),
                        shape=(len(self.native)+len(self.marks),)*2).tocsr()
        distances,pre=dijkstra(graph,directed=False,indices=self.mark_ids,return_predecessors=True)
        D=distances[:,self.mark_ids]
        if not np.isfinite(D).all():
            raise ArithmeticError("The physical path graph is disconnected")
        ratio=np.divide(self.chord_max,D,out=np.ones_like(D),where=D>0)
        cross=np.array([m["side"] for m in self.marks])[:,None]<np.array([m["side"] for m in self.marks])[None,:]
        score=np.where(cross,ratio,-np.inf)
        order=np.argsort(score.ravel())[::-1]
        pairs=[]
        for at in order:
            i,j=np.unravel_index(at,score.shape)
            if not np.isfinite(score[i,j]):break
            pairs.append((int(i),int(j)))
            if len(pairs)==self.cfg["optimized_pairs_per_frame"]-1:break
        poles=tuple(i for i,m in enumerate(self.marks) if m["pole"])
        if poles not in pairs:pairs.append(poles)
        else:
            for at in order:
                pair=tuple(map(int,np.unravel_index(at,score.shape)))
                if pair not in pairs:pairs.append(pair);break
        np.savez_compressed(self.out/("complete-path-graph-%02d.npz"%frame),
            time=t,native_coordinates=self.native,first=self.first,second=self.second,
            coordinate_delta=self.delta,physical_edge_lengths=lengths,
            cap_first=self.cap_i,cap_second=self.cap_j,cap_lengths=self.cap_length,
            mark_coordinates=self.mark_coordinates,mark_ids=self.mark_ids,
            all_mark_distances=D,all_predecessors=pre)
        rec=dict(time=float(t),native_points=len(self.native),true_numerical_edges=len(lengths),
            analytic_cap_edges=len(self.cap_i),maximum_chord_over_graph_length=float(score.max()),
            pole_graph_length=float(D[poles]),maximum_sampled_pole_chord=float(self.chord_max[poles]),
            selected_pairs=[list(p) for p in pairs])
        self.report["frames"].append(rec);self.save();emit("LONG_PATH_GRAPH",rec)
        return pre,pairs,D

    def initial_angles(self,pre,i,j):
        cursor=int(self.mark_ids[j]);sequence=[cursor]
        while cursor!=int(self.mark_ids[i]):
            cursor=int(pre[i,cursor])
            if cursor<0 or len(sequence)>len(self.native)+len(self.marks):
                raise ArithmeticError("The path predecessor chain failed")
            sequence.append(cursor)
        nodes=np.array(sequence[::-1]);nodes=nodes[nodes<len(self.native)]
        rows,cols=nodes//self.nu,nodes%self.nu
        angles=np.unwrap(self.u[cols])
        means=np.array([angles[rows==r].mean() for r in range(self.ns)])
        return means,sequence[::-1]

    def cap_leg(self,mark,angle):
        theta=self.marks[mark]["theta"]
        delta=angle-self.marks[mark]["angle"]
        c=np.cos(theta)*np.cos(self.q)+np.sin(theta)*np.sin(self.q)*np.cos(delta)
        c=np.clip(c,-1.,1.)
        length=self.X.S*np.arccos(c)
        derivative=self.X.S*np.sin(theta)*np.sin(self.q)*np.sin(delta)/np.sqrt(max(1e-30,1-c*c))
        return float(length),float(derivative)

    def optimize(self,t,frame,pair,pre,graph_length):
        i,j=pair
        angles,chain=self.initial_angles(pre,i,j)
        folder=self.out/("path-%02d-%02d-%02d"%(frame,i,j));folder.mkdir()
        serial=0;best_value=np.inf;best_angles=None;cache={}
        def evaluate(a,order,record=True):
            nonlocal serial,best_value,best_angles
            key=(int(order),np.asarray(a,dtype=float).tobytes())
            if key in cache:
                length,gradient=cache[key]
                return length,gradient.copy()
            q,w=np.polynomial.legendre.leggauss(order);q,w=(q+1)/2,w/2
            v=np.column_stack([np.diff(self.s),np.diff(a)])
            points=np.column_stack([self.s[:-1],a[:-1]])[:,None,:]+q[None,:,None]*v[:,None,:]
            J=self.read(t,points.reshape(-1,2))
            P=J[1:3].transpose(1,2,0).reshape(len(v),len(q),3,2)
            Pu=J[[4,5]].transpose(1,2,0).reshape(len(v),len(q),3,2)
            velocity=np.einsum("nqci,ni->nqc",P,v)
            derivative=np.einsum("nqci,ni->nqc",Pu,v)
            speed=np.linalg.norm(velocity,axis=-1)
            slope=np.sum(velocity*derivative,axis=-1)/speed
            momentum=np.sum(velocity*P[...,1],axis=-1)/speed
            left=((1-q)[None,:]*slope-momentum)@w
            right=(q[None,:]*slope+momentum)@w
            grad=np.zeros(len(a));grad[:-1]+=left;grad[1:]+=right
            length=float((speed@w).sum())
            l,dl=self.cap_leg(i,a[0]);r,dr=self.cap_leg(j,a[-1])
            length+=l+r;grad[0]+=dl;grad[-1]+=dr
            if record:
                np.savez_compressed(folder/("evaluation-%04d.npz"%serial),
                    time=t,pair=pair,angles=a,source_coordinates=points,world_six_jets=J,
                    quadrature=q,weights=w,gradient=grad,length=length,cap_legs=[l,r])
                serial+=1
                if length<best_value:best_value,best_angles=length,a.copy()
                cache[key]=(length,grad.copy())
            return length,grad
        start,_=evaluate(angles,self.cfg["path_quadrature"])
        answer=minimize(lambda a:evaluate(a,self.cfg["path_quadrature"]),angles,
            jac=True,method="L-BFGS-B",
            options=dict(maxiter=self.cfg["path_iterations"],ftol=3e-12,gtol=2e-8,maxls=25))
        chosen=best_angles.copy()
        refinements=[]
        for order in self.cfg["path_refinement_orders"]:
            length,gradient=evaluate(chosen,order)
            refinements.append(dict(order=order,length=length,gradient_norm=float(np.linalg.norm(gradient))))
        length=refinements[-1]["length"]
        chord=float(self.chord_max[i,j])
        eps=max(0.,(chord*chord-length*length)/(chord*chord+length*length))
        direct=max(0.,chord*chord/(length*length)-1.)
        rec=dict(time=float(t),pair=[i,j],graph_numerical_length=float(graph_length[i,j]),
            initial_monotone_length=start,selected_length=length,
            maximum_sampled_corresponding_chord=chord,
            chord_time=self.cfg["witness_times"][int(self.chord_time[i,j])],
            symmetric_common_metric_necessary_error_estimate=eps,
            necessary_error_if_this_frame_is_the_exact_reference_estimate=direct,
            optimizer_success=bool(answer.success),optimizer_message=str(answer.message),
            new_path_evaluations=serial,refinements=refinements,
            not_a_directed_integral_upper_bound=True)
        np.savez_compressed(folder/"selected-path.npz",time=t,pair=pair,angles=chosen,
            radial_stations=self.s,graph_chain=chain,refined_lengths=[r["length"] for r in refinements])
        self.report["paths"].append(rec);self.save();emit("LONG_MATERIAL_PATH",rec)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    problem=Paths(cfg,Path(sys.argv[2]))
    problem.hard_witnesses()
    for frame,t in enumerate(cfg["path_times"]):
        pre,pairs,D=problem.graph(t,frame)
        for pair in pairs:
            problem.optimize(t,frame,pair,pre,D)
    problem.save()
    emit("LONG_PATH_FINISHED",dict(
        paths=len(problem.report["paths"]),
        largest_numerical_necessary_error=max(v["symmetric_common_metric_necessary_error_estimate"]
                                              for v in problem.report["paths"]),
        new_physical_point_queries=problem.query_count,
        no_PDE_or_shape_fit=True,no_continuous_exclusion_claimed=True))


if __name__=="__main__":
    main()
