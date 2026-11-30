"""Compare native implicit tangent arithmetic after same-height physical depth refinement."""
import argparse
import gzip
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

from regular_cap_darboux import digest,write
from threefold_micro_binding import read_physical_packet

HERE=Path(__file__).resolve().parent
def one(d,n):
    accept=list(d.rglob(n))
    if len(accept)!=1:raise ValueError(f"Expected one {n} under {d}")
    return accept[0]

def describe(matrix,new,scale):
    diff=abs(new-matrix);row=np.arange(74)
    rowscale=np.r_[np.full(24,scale),np.full(24,scale**2),scale,scale**2,np.ones(24)]
    ratio=diff/np.maximum(1.,abs(matrix));natural=diff*rowscale[:,None]
    def entry(weights):
        r,c=np.unravel_index(np.argmax(weights),weights.shape)
        if r<24:name="slope_"+str(3*(r+1))
        elif r<48:name="second_"+str(3*(r-23))
        elif r<50:name=("mean_slope","mean_second")[r-48]
        else:name="height_"+str(3*(r-49))
        return dict(out=name,in_mode=3*(int(c)+1),original=float(matrix[r,c]),refined=float(new[r,c]),criterion=float(weights[r,c]),
                    dimensionless_change=float(natural[r,c]),absolute_change=float(diff[r,c]))
    return dict(largest_legacy_ratio=entry(ratio),largest_physical_dimensionless=entry(natural),largest_absolute=entry(diff),
                block_max_dimensionless={label:float(natural[rows].max()) for label,rows in
                  (("slopes",slice(0,24)),("seconds",slice(24,48)),("mean_slope",48),("mean_second",49),("Dirichlet",slice(50,74)))},
                relative_dimensionless_maxnorm=float(natural.max()/np.max(rowscale[:,None]*abs(matrix))),
                Frobenius_dimensionless_relative=float(np.linalg.norm(rowscale[:,None]*(new-matrix))/np.linalg.norm(rowscale[:,None]*matrix)))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("annulus","disk","design","eight","ten","out"):p.add_argument("--"+k,required=True,type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    df=one(a.design,"microtail-linear-design.json");d=json.loads(df.read_text());arr=[]
    for i,folder in enumerate([a.eight,a.ten]):
        f=one(folder,"packet.json.gz");pk=read_physical_packet(f,d,digest(df));resp=pk["response"]
        if resp["checkpoint"]["parameters"]["physicalDepth"]!=(8,10)[i]:raise ValueError("Wrong depth order")
        local=a.out/f"outer-{i}";subprocess.run([sys.executable,HERE/"threefold_annulus_dn.py","--annulus",a.annulus,
               "--design",a.design,"--disk",a.disk,"--matched-packet",f,"--out",local],check=True)
        with np.load(one(local,"full-outer-dn.npz")) as z:
            arr.append((np.array(pk["request"]["height"]),np.array(resp["heightJetJacobian"]).reshape(74,24),
                        z["physical_DN"].copy(),z["micro_height_transfer"].copy()))
    x,y=arr
    if not np.array_equal(x[0],y[0]):raise ValueError("Different microscopic physical height")
    report=dict(inner=describe(x[1],y[1],d["r_inner"]),outer=describe(x[2],y[2],.3),
                scope="Same inner and exterior Dirichlet height, geometry and outer collocation state. Only the nonlinear native terminal depth changes for the derivative.")
    write(a.out/"comparison.json",report);print(json.dumps(report),flush=True)
if __name__=="__main__":main()
