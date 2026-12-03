"""Measure complete signed Cartesian shoulder end jets in their own target frame.

Only the single recorded vertical translation is removed. These are finite
readbacks, not continuous interval estimates or a completed bridge.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def measure(path):
    data=path.read_bytes();edge=json.loads(data)
    actual=np.asarray(edge['final']);target=np.asarray(edge['target'])
    delta=actual-target;delta[:,0,2]-=edge['dz']
    aa=target[:,1];bb=target[:,2]
    an=np.linalg.norm(aa,axis=1);bn=np.linalg.norm(bb,axis=1)
    aa=aa/an[:,None];bb=bb/bn[:,None]
    normal=np.cross(aa,bb);normal/=np.linalg.norm(normal,axis=1)[:,None]
    scales=[np.ones(len(aa)),an,bn,an**2,an*bn,bn**2]
    rows=[]
    for j in range(6):
        value=delta[:,j];nv=np.einsum('ij,ij->i',value,normal)
        tv=value-nv[:,None]*normal
        rows.append(dict(peak=float(np.linalg.norm(value,axis=1).max()),
                         tangent_rms=float(np.sqrt(np.mean(np.sum(tv*tv,axis=1)))),
                         tangent_peak=float(np.linalg.norm(tv,axis=1).max()),
                         normal_rms=float(np.sqrt(np.mean(nv*nv))),normal_peak=float(np.abs(nv).max()),
                         normalized_tangent_rms=float(np.sqrt(np.mean(np.sum(tv*tv,axis=1)/scales[j]**2))),
                         normalized_normal_rms=float(np.sqrt(np.mean(nv*nv/scales[j]**2)))))
    spectrum=np.fft.rfft(delta[:,0,2])/len(delta)
    largest=sorted(range(1,len(spectrum)),key=lambda k:abs(spectrum[k]),reverse=True)[:12]
    return dict(edge_sha256=hashlib.sha256(data).hexdigest(),field_sha256=edge['field_sha256'],
                binding=edge['binding'],order=edge['order'],radial=edge['radial'],rays=edge['rays'],
                vertical_translation=edge['dz'],slots=['X','X_s','X_theta','X_ss','X_s_theta','X_theta_theta'],
                rows=rows,position_z_leading_raw_angle_modes=[dict(mode=k,cos=2*float(spectrum[k].real),sin=-2*float(spectrum[k].imag)) for k in largest],
                reference_frame_dot_peak=float(np.abs(np.einsum('ij,ij->i',aa,bb)).max()))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('edges',type=Path,nargs='+');p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    result=dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Full finite signed Cartesian two-jets; each field uses its own complete target frame',fields=[measure(q) for q in a.edges])
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
