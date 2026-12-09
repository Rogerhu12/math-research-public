"""Certify the two complete southern P4 turning fields with a continuous physical pressure."""
import argparse
import ctypes
import json
import math
from pathlib import Path
import numpy as np
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_native_reference_material_defects import only
from r623_north_high_physical_energies import UP,SMALL,pad_test
from r623_north_material_model_residual import Model
from r623_south_material_turn_basis import mesh
from r623_south_spectral_pressure import measure_fields

FIELD="fb078f80f8c2c195afdf0842a7de8d1510eeff63fd52795f17853c0bed13d5a2"
PREVIOUS="9648f6d5aedb413d8963d418b9b949bb0bea32249684bde4e2988e2a818fedc2"


def norm_on_ray(matrix,b,absolute=False):
    # The energy proof encloses each signed dot product by an outward
    # diagonal Cauchy product. The error matrices instead act on |b|.
    x=abs(b) if absolute else b
    d=np.sqrt(np.maximum(0.,np.diag(matrix))+SMALL)
    bound=2.e-8*(d@abs(b))**2+SMALL
    return math.sqrt(max(0.,x@matrix@x)+bound)*UP+SMALL


def run(base,lib,out):
    p=only(base/"high","south-two-complete-high-trials.npz",FIELD)
    with np.load(p) as f:
        ns=f["nodes"];ms=f["modes"];y=f["coefficients"]
        if not np.array_equal(y[-1,1],f["root"]) or not np.array_equal(y[:-1,1],y[1:,0]):
            raise ValueError("nonconforming southern candidate")
    if not np.array_equal(ns,mesh()) or not np.array_equal(ms,np.arange(4145)):
        raise ValueError("different complete southern field")
    with np.load(only(base/"old","south-high-physical-energy.npz",PREVIOUS)) as f:
        if str(f["trialSHA"])!=FIELD:raise ValueError("different physical coefficient source")
        fixed=f["fixedPhysical"]
        old=f["allEnergy"]
    C,E,edge,err,pressure,zones,cuts,count,length,projection=measure_fields(
        base,lib,ns,ms,np.arange(2),y)
    # Use the actual signed endpoint slope of these two complete fields.
    # The physical pair has a spread of orders 0..4096; a label-order
    # bound for an individual material unit is inapplicable here.
    bank=CollarBank(base/"model",ns[0],ns[-1])
    if sorted(bank.files.values())!=sorted(BANK_SHA):raise ValueError("different full reference")
    n=len(edge);model=Model(bank,ctypes.CDLL(str(lib.resolve())),n)
    r=len(bank.rows)-1;model.set_row(r)
    constant,affine,tent,slopecharge,slope=pad_test(bank,model,ns[-1],r,edge,err,
                                        y[-1],ns[-1]-ns[-2],ms,n,"south")
    denom=math.sqrt(1134226.)
    directions=np.array([[1.,0.],[0.,1./denom],[1.,33/64/denom],[-5/8,1./denom]])
    ray=[]
    for b in directions:
        components=np.array([norm_on_ray(C[0]+C[1],b),norm_on_ray(C[2]+C[3],b),
                             norm_on_ray(E[0],b,True),norm_on_ray(E[1],b,True)])
        residual=sum(components)*UP
        geometry=float(fixed.sum(axis=0)@abs(b))*UP+SMALL
        options=(residual+geometry+np.array([constant,affine+tent])@abs(b))*UP+SMALL
        ray.append(dict(weights=b.tolist(),model=components.tolist(),fixed=geometry,complete=options.tolist()))
    all_energy=np.array([r["complete"] for r in ray[:2]]).T
    out.mkdir(parents=True,exist_ok=True)
    dest=out/"south-high-balanced-energy.npz"
    np.savez_compressed(dest,allEnergy=all_energy,old=old,modelCenter=C,modelError=E,
        pressure=pressure,rootSlope=slope,rootSlopeCharges=json.dumps(slopecharge),trialSHA=FIELD,
        endpointPressure=edge,endpointRadius=err,zoneDiagonals=zones,zoneEdges=cuts,physicalRays=json.dumps(ray))
    doc=dict(sha256=digest(dest),allEnergy=all_energy.tolist(),previous=old.tolist(),rays=ray,
             fixedTrial=FIELD,quads=count,nearLength=length,projectionAllowance=projection)
    (out/"south-high-balanced-energy.json").write_text(json.dumps(doc,sort_keys=True))
    print("BALANCED_SOUTH_HIGH_PAIR",json.dumps(doc,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("base",type=Path)
    p.add_argument("lib",type=Path);p.add_argument("out",type=Path)
    run(**vars(p.parse_args()))
