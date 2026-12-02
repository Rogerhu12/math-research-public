"""Restore the Cartesian cap controls from their signed scalar coefficients in the frozen material frame."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from joint_frame_step import basis_vectors
from arc_port_jet import sha

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','inner','controls','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();d=json.loads(a.controls.read_bytes());assert sha(a.cap)==d['prior'] and sha(a.inner)==d['inner']
    def words(row):return np.array([float.fromhex(v) for v in row])
    kn=words(d['knots_hex']);_,_,co,_,_=basis_vectors(a.cap,kn,d['angular_degree'],np.array([0.]),d['basis_samples'])
    scalar=np.stack([words(row) for row in d['variable_hex']])
    assert scalar.shape==co.shape[:2]
    physical=1e-8*np.einsum('jm,jml->jl',scalar,co)
    np.savez_compressed(a.out,knots=kn,cartesian=physical,cap=sha(a.cap),inner=sha(a.inner),port_step=words(d['port_step_hex']))
    print(sha(a.out))
if __name__=='__main__':main()
