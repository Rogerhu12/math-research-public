"""Construct one common finite approximation to the exact arclength/Frenet jet of a signed raw spatial curve."""
import argparse,json
from pathlib import Path
import numpy as np
from arc_port_jet import port_from_curve,sha
def main():
    p=argparse.ArgumentParser()
    for k in ('raw','cap','field','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--lab',type=int,default=88);p.add_argument('--samples',type=int,default=4096);a=p.parse_args()
    raw=json.loads(a.raw.read_bytes());m=a.lab;odd=np.arange(1,2*m,2);even=np.arange(2,2*m+1,2);no=len(raw['odd'])
    def vh(k):return np.array([float.fromhex(v) for v in raw[k]])
    with np.load(a.cap) as z:
        n=len(z['odd']);assert np.array_equal(z['odd'],raw['odd']) and np.array_equal(z['even'],raw['even'])
        src=z['terminal_shoulder'];rs=float(z['rs']);prior=np.zeros((3,3*m+1))
        prior[:,:n]=src[:,:n];prior[:,m:m+n]=src[:,n:2*n];prior[:,2*m:2*m+n+1]=src[:,2*n:]
    f=np.load(a.field);R=float(f['R']);W=float(f['W']);assert R==float.fromhex(raw['R_hex']) and W==float.fromhex(raw['W_hex']) and sha(a.field)==raw['source_field_sha256']
    prior[0,:]=0;prior[0,:no]=vh('x_odd_cos_hex');prior[0,m:m+no]=vh('y_odd_sin_hex');prior[0,2*m]=float.fromhex(raw['z_mean_hex']);prior[0,2*m+1:2*m+len(raw['even'])+1]=vh('z_even_cos_hex')
    th=np.arange(a.samples)*2*np.pi/a.samples;coef,diag=port_from_curve(prior,odd,even,rs,R,W,th)
    file=a.out.with_suffix('.npz');np.savez_compressed(file,odd=odd,even=even,jets=coef,radius=R,radius_s=rs,slope=W)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),raw=sha(a.raw),array=sha(file),field=sha(a.field),original_cap=sha(a.cap),original_metric=f['geometry'].item(),lab=m,accuracy=diag,scope='Finite projection of the normalized spatial curve. The exact common boundary remains the separately defined arclength/Frenet source.'),indent=2)+'\n');print(sha(file),diag['max_angular_normalization_errors'])
if __name__=='__main__':main()
