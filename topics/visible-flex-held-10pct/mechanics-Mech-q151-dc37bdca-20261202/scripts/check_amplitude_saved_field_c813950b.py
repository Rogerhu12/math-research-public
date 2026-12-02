"""Verify analytic membrane/bending energies, material registration and saved field jets."""
import argparse
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix

from amplitude_fixed_field_thickness_c813950b import THICKNESSES, comparisons, energies_at_thicknesses
from amplitude_free_spline import FreeShell
from amplitude_phase_distance_c813950b import compare_shapes
from amplitude_saved_field_c813950b import SavedField
from q151_geometry import Q151Geometry
from run_amplitude import sha, write


def material_check():
    a0=np.broadcast_to(np.eye(2),(3,2,2)).copy()
    b0=np.zeros_like(a0)
    a,b=a0.copy(),b0.copy()
    da,db=.032,.004
    a[:,0,0]+=da
    b[:,0,0]+=db
    w=np.array([.8,1.3,2.1])
    observed=energies_at_thicknesses(a,b,a0,b0,w,THICKNESSES)/1000.
    expected=np.array([[1300*h*w.sum()*da**2/(8*(1-.38**2))/1000,
                        1300*h**3*w.sum()*db**2/(24*(1-.38**2))/1000] for h in THICKNESSES])
    np.testing.assert_allclose(observed,expected,rtol=2e-13,atol=0)
    scaled=comparisons(observed,list(THICKNESSES),.6)
    for r in scaled:
        assert max(r["Um_over_h_rel_diff_from_h0"],r["Ub_over_h3_rel_diff_from_h0"])<2e-13
    return dict(max_relative_error=float(np.max(np.abs(observed-expected)/expected)),thicknesses=list(THICKNESSES))


class AnalyticPhase:
    def jets(self,chart,q,u,alpha=0.,side=1,reference="q151",markers=True):
        assert markers
        base=(.65+.25*q[:,None])*np.ones((len(q),len(u)))
        rad=base if reference=="revolution" else base*(1+.2*np.cos(2*(u[None,:]-alpha)))
        return (np.stack((rad*np.cos(u)[None,:],rad*np.sin(u)[None,:],side*np.broadcast_to(q[:,None],rad.shape)),axis=-1),)


class AnalyticStates:
    geometry=AnalyticPhase()
    length=1.
    def evaluation_design(self,chart,side,q,u):
        pos=self.geometry.jets(chart,q,u,side=side)[0]
        phase=self.geometry.jets(chart,q,u,alpha=np.pi/6,side=side)[0]
        jets=np.zeros((*pos.shape[:2],6,3))
        jets[:,:,0]=pos
        jets[:,:,1,0]=1.
        jets[:,:,2,1]=1.
        return jets,[csr_matrix((phase-pos).reshape(-1,1))]


class AnalyticGrid:
    def integration(self,chart,side):
        return np.array([.2,.6]),np.array([.4,.6]),np.arange(16)*np.pi/8,np.ones(16)*np.pi/8


def registration_check():
    results=compare_shapes(AnalyticStates(),[np.array([0.]),np.array([1.])],[0.,30.],AnalyticGrid())
    for r in results:
        assert r["F_alpha_registered_rms_mm"]<1e-13 and r["B_registered_rms_mm"]>.05
        assert abs(r["F_alpha_alignment_rotation_det"]-1)<1e-12
        assert r["B_registered_rms_over_nominal_size"]==r["B_registered_rms_mm"]/150
    return [dict(alpha_deg=r["alpha_deg"],F_rms_mm=r["F_alpha_registered_rms_mm"],B_rms_mm=r["B_registered_rms_mm"])
            for r in results]


def jets_check(cache):
    geom=Q151Geometry.from_cache(cache)
    mesh=dict(n_meridian=4,n_angular=8,quad=3,source_stride=128,family_order=4,frame="polar_caps",
              gauge_n_angle=32,control_n_angle=32)
    result=[]
    for size in ("H150","D150"):
        light=SavedField(geom,size,mesh)
        full=FreeShell(cache,size,.6,**mesh)
        assert light.n==full.n and light.n_extra==full.n_extra and light.length==full.length
        assert light.basis_signature==full.basis_signature and light.control_signature==full.control_signature
        assert not any(hasattr(light,k) for k in ("J","G","A","reference_hessian"))
        x=np.random.default_rng(151).normal(scale=.001,size=full.n)
        blocks=0
        for side in (1,-1):
            for chart,extent in (("shoulder",geom.L),("cap",geom.R)):
                q=extent*np.array([.017,.37,.83])
                u=np.array([0.,.36,1.23,2.91,5.8])
                natural,mat=full.evaluation_design(chart,side,q,u)
                other,replayed=light.evaluation_design(chart,side,q,u)
                np.testing.assert_array_equal(natural,other)
                assert len(mat)==len(replayed)==6
                for m,n in zip(mat,replayed):
                    assert m.shape==n.shape==(3*len(q)*len(u),full.n)
                    for key in ("indptr","indices","data"):
                        np.testing.assert_array_equal(getattr(m,key),getattr(n,key))
                    np.testing.assert_array_equal(m@x,n@x)
                blocks+=1
        result.append(dict(size=size,unknowns=full.n,chart_blocks=blocks,exact_CSR_maps=6*blocks,
                           basis=light.basis_signature,controls=light.control_signature))
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    result=dict(analytic_Koiter=material_check(),analytic_registered_distances=registration_check(),
                exact_saved_jets=jets_check(a.cache),equilibria_solved=0)
    root=Path(__file__).resolve().parent
    result["scripts_sha256"]={n:sha(root/n) for n in (Path(__file__).name,"amplitude_fixed_field_thickness_c813950b.py",
        "amplitude_saved_field_c813950b.py","amplitude_phase_distance_c813950b.py","amplitude_readback.py",
        "amplitude_free_spline.py","koiter.py","q151_geometry.py","q151_ritz.py")}
    write(a.out,result)


if __name__=="__main__":
    main()
