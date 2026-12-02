"""Dilation first variation at the original prescribed q151 free-shell family.

This checks a spontaneous local direction at a prescribed shape. It does not
compute a relaxed section or prove a barrier to a distant endpoint.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from koiter import contraction, forms, vector
from phase_mechanics import quadrature, scaled
from q151_geometry import Q151Geometry


def inner(x,k,y):
    return np.einsum("...i,...ij,...j->...",vector(x),k,vector(y),optimize=True)


def coefficients(geometry,nt,order,young,nu,angles):
    u = np.arange(nt)*(2*np.pi/nt)
    scale = 150/geometry.height
    values = np.zeros((len(angles),4))
    for chart in ("shoulder","cap"):
        nodes,weights = quadrature(geometry,chart,order)
        for start in range(0,len(nodes),16):
            q = nodes[start:start+16]
            jets0 = scaled(geometry,chart,q,u,scale)
            a0,b0,jac,normal = forms(jets0)
            orientation = np.sign(np.sum(np.cross(jets0[1],jets0[2])*normal,axis=-1))
            k = contraction(a0,nu)
            w = 2*weights[start:start+16,None]*(2*np.pi/nt)*jac
            w *= young/(1000*(1-nu**2))
            for idx,alpha in enumerate(angles):
                if alpha==0:
                    continue
                # Covariant forms shift in material u. Exact index rolls avoid
                # interpolation whenever the azimuth is present on the grid.
                shift = nt*alpha/360
                if abs(shift-round(shift))<1e-12:
                    a = np.roll(a0,round(shift),axis=1)
                    b = np.roll(b0,round(shift),axis=1)
                else:
                    jets = scaled(geometry,chart,q,u,scale,alpha=np.deg2rad(alpha))
                    a,b,_,_ = forms(jets,orientation=orientation)
                da,db = a-a0,b-b0
                values[idx] += [np.sum(w*inner(da,k,da))/8,np.sum(w*inner(db,k,db))/24,
                                np.sum(w*inner(da,k,a))/2,np.sum(w*inner(db,k,b))/12]
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",required=True,type=Path)
    parser.add_argument("--parameters",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args = parser.parse_args()
    settings = json.loads(args.parameters.read_text())
    geo = Q151Geometry.from_cache(args.cache)
    angles = settings["angles_deg"]
    ratios = {"H150":1.,"D150":geo.height/np.mean(settings["D_model_interval"])}
    levels = []
    for nt,order in settings["native_quadratures"]:
        coef = coefficients(geo,nt,order,settings["E_MPa"],settings["nu"],angles)
        rows = []
        for size,ratio in ratios.items():
            for h in settings[size+"_thickness_mm"]:
                for a,(em,eb,dm,db) in zip(angles,coef):
                    rows.append(dict(size=size,h_mm=h,alpha_deg=a,
                                     U_J=float(h*ratio**2*em+h**3*eb),
                                     dUm_dt_J=float(h*ratio**2*dm),dUb_dt_J=float(h**3*db),
                                     dU_dt_J=float(h*ratio**2*dm+h**3*db)))
        levels.append(dict(nt=nt,gauss_per_original_span=order,rows=rows))
    checks = []
    for coarse,fine in zip(levels,levels[1:]):
        diffs = []
        for a,b in zip(coarse["rows"],fine["rows"]):
            fa,fb = a["dU_dt_J"],b["dU_dt_J"]
            diffs.append(abs(fa-fb)/abs(fb) if fb else abs(fa))
        checks.append(dict(coarse_nt=coarse["nt"],fine_nt=fine["nt"],
                           max_relative_nonzero_or_absolute_zero=max(diffs),
                           pass_gate=bool(max(diffs)<=settings["relative_gate"])))
    rels = ["15391484434/tensor.npz","15391678210/cap-field.npz",
            "joined/cartesian-cap-basis.npz"]
    def digest(path):
        with path.open("rb") as stream:
            return hashlib.file_digest(stream,"sha256").hexdigest()
    obj = dict(scope="dilation first variation at prescribed family only",
               parameters_sha256=digest(args.parameters),source_script_sha256=digest(Path(__file__)),
               geometry_sha256={rel:digest(args.cache/rel) for rel in rels},
               relative_gate=settings["relative_gate"],levels=levels,adjacent=checks)
    args.out.parent.mkdir(exist_ok=True,parents=True)
    args.out.write_text(json.dumps(obj,indent=2)+"\n")
    print(json.dumps(checks),flush=True)


if __name__ == "__main__":
    main()
