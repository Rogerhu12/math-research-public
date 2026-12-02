"""Sample actual finite polar Cartesian fields and the original radial target for a common Cartesian correction."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from affine_macro_cartan import field_data,fl
from affine_macro_model import SUPPORT
from readback_closed_step import eval_field,sample_grid
from smallcut_c2_representative import SharedJetQuintic

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','field','geometry','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=96);p.add_argument('--sub',type=int,default=4);p.add_argument('--offset',type=float,default=0)
    a=p.parse_args();meta=json.loads(a.cap.with_suffix('.json').read_bytes());assert sha(a.cap)==meta['arrays'] and sha(a.field)==meta['field'] and sha(a.geometry)==meta['geometry']
    fd,_,controls,_,_,_,_=field_data(a.field,a.geometry);assert fd['geometry'].item()==meta['fixed_metric']
    with np.load(a.cap) as z:k=z['knots'];J=z['jets'];o=z['odd'];e=z['even']
    r=sample_grid(k,a.sub);theta=(np.arange(a.quarter*4)+a.offset)*np.pi/(2*a.quarter);R=k[-1]
    T=SharedJetQuintic(k,J);Xs=eval_field(T,r,1,theta,o,e,False,0);Xt=eval_field(T,r,0,theta,o,e,False,1)
    t=(r/R)**2;w0=float(fl.K)*r*(1-2*t/3+t**2/5);w=w0.copy()
    for (typ,l,h),coef in zip(SUPPORT,controls,strict=True):
        v=np.clip((r-float(l))/float(h-l),0,1);b=float(coef)*(4*v*(1-v))**3
        w+=-w0*b if typ=='relative' else b
    G=np.empty((len(theta),len(r),3));G[:,:,0]=1+w*w;G[:,:,1]=0;G[:,:,2]=r*r
    dst=a.out.with_suffix('.npz');np.savez_compressed(dst,theta=theta,knots=r,source_s=Xs,source_theta=Xt,target_Gram=G)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),cap=sha(a.cap),field=sha(a.field),geometry=sha(a.geometry),arrays=sha(dst),fixed_metric=meta['fixed_metric'],quarter=a.quarter,sub=a.sub,offset=a.offset),indent=2)+'\n')

if __name__=='__main__':main()
