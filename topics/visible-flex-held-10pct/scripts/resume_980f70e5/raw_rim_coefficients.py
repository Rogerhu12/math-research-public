import hashlib,json,sys
from pathlib import Path
import numpy as np
sp,cp,fp,out=map(Path,sys.argv[1:])
def sha(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
with np.load(sp) as s,np.load(cp) as c,np.load(fp) as f:
    odd,even=s['odd'],s['even']
    co=s['jets'][0,:,-1];no=len(odd)
    result=dict(source_shoulder_sha256=sha(sp),source_cap_sha256=sha(cp),source_field_sha256=sha(fp),
        R_hex=float(f['R']).hex(),W_hex=float(f['W']).hex(),source_radius_jets_hex=[float(v).hex() for v in s['radius_jets'][:,0,-1]],
        odd=odd.tolist(),even=even.tolist(),
        x_odd_cos_hex=[float(v).hex() for v in co[:no]],y_odd_sin_hex=[float(v).hex() for v in co[no:2*no]],
        z_mean_hex=float(co[2*no]).hex(),z_even_cos_hex=[float(v).hex() for v in co[2*no+1:]],
        basis='x(psi)=sum xk*cos(k*psi), y(psi)=sum yk*sin(k*psi), z(psi)=z0+sum zk*cos(k*psi), dyadic coefficients without an extra factor of two')
out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(sha(out))

