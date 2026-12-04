"""Read coefficient-independent boundary rows from retained complete physical velocity operators."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np

def info(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=h)

def main():
    c=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_operators_repeated=0,new_optimizations=0,new_geometries=0,layouts=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for rec in c['inputs']:
            path=tmp/rec['folder']/rec['file']['name']
            if info(path)!=rec['file']:raise ValueError('Changed retained operator')
            with np.load(path,allow_pickle=False) as a:
                H=a['normalized_half_lie_operator'];x=a['x'];u=a['u'];W=a['six_physical_jets']
                Q=a['scalar_basis'];Qs=a['scalar_basis_s'];Qu=a['scalar_basis_u']
                frozen=np.all(Q==0,axis=1)&np.all(Qs==0,axis=1)&np.all(Qu==0,axis=1)
                fullzero=np.all(H[:,:,1:]==0,axis=(1,2))
                if np.any(frozen&~fullzero):raise ArithmeticError('Vanishing scalar and first derivatives left a nonzero velocity column')
                z=H[:,:,0];eta=.5*abs(z[:,0]+z[:,2])+np.hypot(.5*(z[:,0]-z[:,2]),z[:,1])
                rows=np.flatnonzero(frozen);r=dict(input=rec['file'],points=len(z),columns=H.shape[2]-1,
                    exactly_frozen_scalar_and_first_derivative_rows=int(len(rows)),
                    exactly_zero_velocity_operator_rows=int(fullzero.sum()))
                if len(rows):
                    ix=int(rows[np.argmax(eta[rows])]);i,j=np.unravel_index(ix,(len(x),len(u)))
                    a0,b0,c0=map(float,z[ix]);theta=.5*np.arctan2(2*b0,a0-c0)
                    direction=np.array([np.cos(theta),np.sin(theta)])
                    ray=a0*direction[0]**2+2*b0*np.prod(direction)+c0*direction[1]**2
                    if abs(a0+c0-ray)>abs(ray):direction=np.array([-direction[1],direction[0]]);ray=a0+c0-ray
                    point=W.reshape(6,-1,3)[:,ix]
                    r.update(coefficient_independent_spectral_floor=float(eta[ix]),flat_index=ix,
                        normalized_material_radius=float(x[i]),original_material_angle=float(u[j]),
                        normalized_half_lie_entries=[a0,b0,c0],world_point=point[0].tolist(),
                        witness_unit_direction=direction.tolist(),witness_rayleigh=float(ray),
                        zero_column_maximum=float(np.max(abs(H[ix,:,1:]))))
                doc['layouts'].append(r);save()
        doc['status']='retained_frozen_rows_read_without_any_repeated_program'
        doc['scope']='These are algebraically coefficient-independent rows of the registered finite operator. The scalar controls and both first derivatives vanish exactly in its physical boundary bands. Floating field entries and locations are recorded, not a directed continuous theorem for the analytic donor. No unrestricted velocity or spatial carrier is excluded.'
    finally:
        save();print('FROZEN_BOUNDARY_RESULT',json.dumps(doc,allow_nan=False),flush=True)
if __name__=='__main__':main()
