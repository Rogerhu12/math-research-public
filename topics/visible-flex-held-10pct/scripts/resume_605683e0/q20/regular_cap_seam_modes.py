"""Separate the measured Cartesian seam errors into true height modes, mean, normal, and tangential parts."""
import argparse,json
from pathlib import Path
import numpy as np
from regular_cap_darboux import digest,write
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['join','port','out']:p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();j=json.loads((a.join/'verified-join.json').read_text());port=json.loads((a.port/'port.json').read_text());M=port['source_modes']
    assert digest(a.join/'physical-jet-differences.npz')==j['all_jet_difference_sha256']
    assert j['cut_sha256']==digest(a.port/'cut-cartesian.npz')==port['cartesian_sha256']
    with np.load(a.port/'cut-cartesian.npz') as z:
        n=np.cross(z['Xr'],z['Xt']);n/=np.linalg.norm(n,axis=1)[:,None]
    rows={}
    with np.load(a.join/'physical-jet-differences.npz') as z:
        for k in z.files:
            diff=z[k];h=diff[:,2];mean=float(h.mean());N=len(h)
            ft=2*np.fft.rfft(h-h.mean())/N;normal=(diff*n).sum(axis=1)
            mag=abs(ft);order=np.argsort(mag[1:])[-7:][::-1]+1
            # Columns are physical angular order, ordinary real cosine coefficient and sine coefficient.
            rows[k]=dict(mean_height=mean,nonconstant_height_sup=float(abs(h-mean).max()),
                represented_height_spectrum_l1=float(mag[2:2*M+1:2].sum()),
                above_represented_height_l1=float(mag[2*M+1:].sum()),
                leading_height_modes=[[int(m),float(ft[m].real),float(-ft[m].imag)] for m in order],
                normal_sup=float(abs(normal).max()),tangent_sup=float(np.max(np.linalg.norm(diff-normal[:,None]*n,axis=1))))
    ret=dict(joint_field_sha256=j['cap_field_sha256'],cut_sha256=j['cut_sha256'],source_modes=M,material_angles=4096,rows=rows)
    write(a.out,ret);print(json.dumps(ret))
if __name__=='__main__':main()
