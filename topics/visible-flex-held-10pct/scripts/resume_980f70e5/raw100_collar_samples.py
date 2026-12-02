"""Build one actual finite .280 to .295 material collar from its signed three-dimensional Codazzi trajectory."""
import argparse,json
from pathlib import Path
import numpy as np
from raw100_spatial_port import solve,sha,read

def main():
    p=argparse.ArgumentParser(description='Material splines on the original changed-rim radial Codazzi collar')
    for name in ('raw','geometry','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--level',default='448:3072:960');p.add_argument('--faces',type=int,default=24);p.add_argument('--modes',type=int,default=255)
    p.add_argument('--method',choices=['integrated-tangent','position'],default='integrated-tangent')
    a=p.parse_args();assert sha(a.raw)=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7' and sha(a.geometry)=='acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5'
    raw=read(a.raw);M,N,steps=map(int,a.level.split(':'));R=float.fromhex(raw['R_hex']);assert a.faces%3==0 and steps%a.faces==0
    knots=np.r_[np.linspace(.280,.285,a.faces//3+1)[:-1],np.linspace(.285,R,2*a.faces//3+1)]
    odd=np.arange(1,a.modes+1,2);even=np.arange(2,a.modes+2,2);ks=(odd,odd,np.r_[0,even]);rows=[];radii=[]
    def capture(r,coef):
        v=coef[[0,1,3]].copy()
        if a.method=='integrated-tangent':
            f=np.arange(1,coef.shape[1]);v[0,1:]=coef[2,1:]/(1j*f[:,None])
        lanes=[]
        for j in range(3):
            pieces=[]
            for axis,m in enumerate(ks):
                vf=v[j,m,axis];pieces.append(-2*vf.imag if axis==1 else np.where(m,2.,1.)*vf.real)
            lanes.append(np.concatenate(pieces))
        rows.append(lanes);radii.append(r)
    capture.knots=knots
    solve(raw,read(a.geometry),M,N,steps,600,capture)
    T=np.array(rows[::-1]).transpose(1,2,0).copy();radius=np.array(radii[::-1]);assert np.max(abs(radius-knots))<2e-14
    arr=a.out.with_suffix('.npz');np.savez_compressed(arr,knots=radius,odd=odd,even=even,jets=T)
    rec=dict(source=sha(Path(__file__)),arrays=sha(arr),raw=sha(a.raw),geometry_controls=sha(a.geometry),radius_words=[float(x).hex() for x in radius],shape_modes=M,angles=N,steps=steps,faces=a.faces,highest_odd=a.modes,method=a.method)
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec['arrays'],T.shape)
if __name__=='__main__':main()
