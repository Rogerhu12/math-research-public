"""Resume only the unstarted axis-density fit of the saved balanced static sphere.

Run 47819206143 completed FLASH, eighty positive harmonic steps and the area
barycenter. Its first fit stopped because a fixed 192-face nearest-centroid
shortlist missed two rays in the very anisotropic mesh. Every retained physical
point and spherical coordinate is restored. Candidate expansion and a finite
exhaustive fallback now locate actual containing faces; no nearest-face value is
substituted for a failed containment test.
"""
from pathlib import Path
import json,sys,time
import numpy as np
import original_uniformize as U
import positive_spherical as P
import static_density as S
from reference_build import named

class CompleteSphereInterpolation(U.SphereInterpolation):
    def __init__(self,Q,F,value):
        super().__init__(Q,F,value)
        self.exhaustive_rays=0;self.exhaustive_calls=0
        self.minimum_accepted_barycentric_weight=1.
    def values_on(self,query,tri):
        ray=np.einsum("nkij,nj->nki",self.inverse[tri],query)
        total=ray.sum(axis=2)
        bary=ray/np.where(abs(total)>1e-20,total,1)[:,:,None]
        score=np.where(total>0,bary.min(axis=2),-np.inf)
        best=np.argmax(score,axis=1)
        selected=score[np.arange(len(query)),best]
        good=selected>=-2e-9
        return bary,best,selected,good
    def __call__(self,query):
        query=np.asarray(query)
        result=np.empty((len(query),)+self.value.shape[1:])
        remaining=np.arange(len(query))
        for k in (12,48,192,768,3072):
            if not len(remaining):break
            _,tri=self.tree.query(query[remaining],k=min(k,len(self.F)))
            tri=np.asarray(tri).reshape(len(remaining),-1)
            bary,best,score,good=self.values_on(query[remaining],tri)
            if np.any(good):
                ii=np.flatnonzero(good);face=tri[ii,best[ii]]
                result[remaining[ii]]=np.einsum("nk,nk...->n...",bary[ii,best[ii]],self.value[self.F[face]])
                self.minimum_accepted_barycentric_weight=min(self.minimum_accepted_barycentric_weight,float(score[ii].min()))
            self.max_candidates=max(self.max_candidates,k)
            remaining=remaining[~good]
        if len(remaining):
            self.exhaustive_calls+=1
            for index in remaining:
                best_score=-np.inf;best_face=-1;best_bary=None
                for start in range(0,len(self.F),16384):
                    tri=np.arange(start,min(len(self.F),start+16384))[None,:]
                    bary,best,score,good=self.values_on(query[index:index+1],tri)
                    if score[0]>best_score:
                        best_score=float(score[0]);best_face=int(tri[0,best[0]]);best_bary=bary[0,best[0]].copy()
                    if good[0]:break
                if best_score < -2e-9:
                    raise ArithmeticError(("Exhaustive actual sphere containment failed",int(index),best_score))
                result[index]=np.einsum("k,k...->...",best_bary,self.value[self.F[best_face]])
                self.minimum_accepted_barycentric_weight=min(self.minimum_accepted_barycentric_weight,best_score)
                self.exhaustive_rays+=1
            self.max_candidates=max(self.max_candidates,len(self.F))
        return result

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    mesh=np.load(named(root,"original-physical-carrier-and-radial-sphere.npz"))
    data=np.load(named(root,"balanced-positive-static-carrier-sphere.npz"))
    V=np.asarray(mesh["physical_vertices"]);F=np.asarray(mesh["faces"],int)
    Q=np.asarray(data["sphere"])
    if not np.array_equal(F,data["faces"]):raise ArithmeticError("Retained face indexing changed")
    omega=P.stable_sphere_area(Q,F)
    if omega.min()<=0 or abs(omega.sum()/(4*np.pi)-1)>1e-8:raise ArithmeticError("Retained positive chart changed")
    original={key:json.loads(named(root,name).read_text()) for key,name in (
        ("harmonic","positive-spherical-result-0.json"),
        ("balance","physical-area-conformal-barycenter-summary.json"),
        ("coordinate_quality","balanced-static-carrier-coordinate-quality.json"))}
    U.sphere_area=P.stable_sphere_area;U.SphereInterpolation=CompleteSphereInterpolation
    S.U=U
    U.save(out/"restored-original-completed-coordinate-reports.json",original)
    U.emit("ACTUAL_RESTORED_COMPLETED_STATIC_SPHERE",dict(original_run=47819206143,
        vertices=len(V),faces=len(F),unchanged_positive_faces=int(np.sum(omega>0)),
        original_harmonic_steps=original["harmonic"]["accepted_steps"],
        original_balance_residual=original["balance"]["centroid_norm"],
        new_FLASH_calls=0,new_harmonic_steps=0,new_balance_steps=0))
    density=S.fit_axis(Q,V,F,cfg,out)
    result=dict(seconds=time.perf_counter()-began,original_run=47819206143,
        restored_original_reports=original,rotational_density=density,
        all_original_coordinates_unchanged=True,physical_shape_unchanged=True,
        original_FLASH_harmonic_barycenter_repeated=False,completion_claimed=False)
    U.save(out/"summary.json",result)
    U.emit("ACTUAL_RESUMED_STATIC_CARRIER_AXIS_DENSITY",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
