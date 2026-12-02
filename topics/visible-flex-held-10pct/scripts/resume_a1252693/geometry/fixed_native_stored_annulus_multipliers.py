"""Certify every stored-word native nodal and midpoint derivative block by an exact integer left-inverse test."""
import argparse,hashlib,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl,interpolated,physical,restrict_or_lift


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def enc(z):return dict(numerator=str(z.numerator),denominator=str(z.denominator),display=float(z))


def certificate(md,t,y,v,binding):
    m=md.M;n=m+1;scale=1<<24
    ym,vm=interpolated(y,v,np.diff(t),.5);tt=np.r_[t,(t[:-1]+t[1:])/2];ys=np.r_[y,ym];ds=np.r_[v,vm]
    eye=np.eye(n,dtype=np.int64)*scale**2;ident=hashlib.sha256();worst=F(0);inverse=F(0);cond=F(0)
    for i in range(0,len(tt),8):
        sl=slice(i,i+8);_,_,_,fv=physical(md,tt[sl],ys[sl],ds[sl],True);A=np.ascontiguousarray(fv[:,m:,m:])
        ident.update(np.ascontiguousarray(A,dtype='<f8').tobytes())
        inverse_float=np.linalg.inv(A)
        assert np.isfinite(A).all() and np.isfinite(inverse_float).all()
        assert max(float(abs(A).max()),float(abs(inverse_float).max()))<32
        # Multiplication by 2^24 and floor are exact on these binary64 words.
        aq=np.floor(A*scale).astype(np.int64);cq=np.floor(inverse_float*scale).astype(np.int64)
        assert int(abs(aq).max())*int(abs(cq).max())*n+scale**2<2**62
        defect=eye-cq@aq
        assert int(abs(defect).max())*n<2**62
        rowdef=np.max(np.sum(abs(defect),axis=2),axis=1);cn=np.max(np.sum(abs(cq),axis=2),axis=1);an=np.max(np.sum(abs(aq),axis=2),axis=1)
        for j in range(len(A)):
            eta=F(int(rowdef[j])+int(cn[j])*n,scale**2)
            assert eta<1
            bound=F(int(cn[j]),scale)/(1-eta);kappa=F(int(an[j])+n,scale)*bound
            worst=max(worst,eta);cond=max(cond,kappa)
            if bound>inverse:inverse=bound;p=i+j
    assert ident.hexdigest()==binding and len(tt)==1953
    return dict(matrix_count=len(tt),original_input_matrices_sha256=ident.hexdigest(),max_neumann_defect_infty=enc(worst),
                max_original_inverse_infty=enc(inverse),max_original_condition_infty=enc(cond),
                argmax_inverse_location='node' if p<len(t) else 'midpoint',argmax_index=p%len(t))


def run(a):
    rec=json.loads(a.replay.read_bytes());cert=json.loads(a.certificate.read_bytes());g=json.loads(a.geometry.read_bytes())
    assert sha(a.field)==rec['field']==cert['field'] and sha(a.replay)==cert['replay'] and sha(a.geometry)==cert['geometry']
    with np.load(a.field) as z:t=z['x'];H=z['Hphysical'];coef=z['coefficients'];base=z['y'].T;der=z['dy'].T
    assert metric_key(g)==rec['metric'] and g==specification(g['log_bernstein'],coef)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']]);levels={}
    for m in (40,48):
        note=rec['levels'][str(m)];pp=a.partials/str(m)/'angular-ring/latest-homotopy.npz';assert sha(pp)==note['checkpoint']
        with np.load(pp) as z:
            assert np.array_equal(t,z['x']) and z['metric'].item()==rec['metric'] and float(z['fraction'])==note['actual_fraction']
            cases=[('seed',restrict_or_lift(base,m),restrict_or_lift(der,m)),('partial',z['y'].T,z['dy'].T)]
        md=Annulus(grid,np.r_[H,np.zeros(m-32)],np.zeros(m),512);install_background(md,coef);out={}
        for name,y,v in cases:
            reg=cert['levels'][str(m)][name]['sampled_original_blocks'];out[name]=certificate(md,t,y,v,reg['original_binary64_blocks_sha256'])
        levels[m]=out
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),all_radial_angular_certificate=sha(a.certificate),
        field=sha(a.field),geometry=sha(a.geometry),replay=sha(a.replay),levels=levels),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','certificate','replay','partials','out'):p.add_argument('--'+key,type=Path,required=True)
    run(p.parse_args())
