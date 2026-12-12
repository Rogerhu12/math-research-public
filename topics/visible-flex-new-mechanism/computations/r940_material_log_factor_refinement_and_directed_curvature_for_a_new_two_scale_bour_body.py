"""Refine the actual logarithmic metric without interpolation error and test each proposed replacement."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import subprocess
import numpy as np
from scipy.sparse import diags
import physical_product_coframe_update as law
from verified_cardinal_second_differences import OLD,NEW,TEST
from true_product_reference_curvature import piece

def refine(f,den):
    old=np.asarray(f,dtype=np.int64);nx,ny=old.shape;out=np.zeros((2*nx,2*ny),dtype=np.int64)
    if int(np.abs(old).max())*1024>=2**50:raise ValueError('refined exact coefficient budget exceeded')
    for a in range(7):
        for b in range(7):
            out[np.ix_((2*np.arange(nx)+a-3)%(2*nx),(2*np.arange(ny)+b-3)%(2*ny))]+=comb(6,a)*comb(6,b)*old
    # Centered quintic refinement weights have denominator 32 in each direction.
    mk=law.parent.certified.marks
    def test(C,den,q):
        return sum(int(C[x,y])*u*v for x,u in mk.cardinal(q[0],C.shape[0]) for y,v in mk.cardinal(q[1],C.shape[1]))/den
    for i in range(nx):
        for j in range(ny):
            q=F(11*i+4,11*nx),F(13*j+7,13*ny)
            if test(old,den,q)!=test(out,den*1024,q):raise ArithmeticError('refinement indexing mismatch')
    return out,den*1024

def operator(q,ref,rd,w,c,shape):
    base=law.Basis(q,*law.SH,2);b=law.Basis(q,*shape,2).b
    Z=np.concatenate((np.sqrt(c*(1-w))*base.jets(ref[0]/rd),np.sqrt(c*w)*base.jets(ref[1]/rd)),axis=2)
    T=Z[:,1:3];P=Z[:,3:6];G=law.gram(T);I=np.linalg.inv(G);gamma=(P@T.swapaxes(1,2))@I;N=P-gamma@T
    K=(np.sum(N[:,0]*N[:,2],axis=1)-np.sum(N[:,1]**2,axis=1))/np.linalg.det(G)
    d=np.stack([I[:,0,0],2*I[:,0,1],I[:,1,1]],axis=1);drift=np.einsum('ia,iaj->ij',d,gamma)
    lap=sum(diags(u)@v for u,v in zip(d.T,b[3:6]))-diags(drift[:,0])@b[1]-diags(drift[:,1])@b[2]
    return K,lap,b[0],np.sqrt(np.linalg.det(G))
def prepare_curvature():
    orig=Path('original_registered_tensor.cpp').read_text();card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    if orig.count(OLD)!=1:raise ValueError('unrecognized physical derivative evaluator')
    orig=orig.replace(OLD,NEW)
    prefix=orig[:orig.index('V3 eval_cell(')]+piece(card,'struct PowerNet {','V3 eval_cell(')+piece(orig,'I ip(const V3&','struct BadDirection{')+piece(orig,'void read_values(','void prepare_slopes(')
    Path('product_curvature_prefix.hpp').write_text(prefix+'\n'+TEST)
    c=Path('frozen_product_curvature.cpp').read_text()
    if c.count('int main(){')!=1:raise ValueError('unrecognized intrinsic operator')
    Path('new_conformal_curvature.cpp').write_text(c.replace('int main(){','int main(){verify_cardinal_six_jet();'))
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','new_conformal_curvature.cpp','-o','new_conformal_curvature'],check=True)
def directed_curvature(ref,rd,prod,K0,F0,fd,r):
    if prod[2]!=2**20:raise ValueError('the frozen base scalar convention changed')
    (ref.astype('<f8')/rd).tofile('reference-pair.f64')
    Path('static-log-factor.meta').write_text(f'{F0.shape[0]} {F0.shape[1]} {fd}\n'+' '.join(map(str,F0.ravel()))+'\n')
    Path('reference-curvature.meta').write_text(f'97 101 {prod[0]} {prod[1]} {r.numerator} {r.denominator}\n'+' '.join(str(int(k>0)) for k in K0)+'\n')
    subprocess.run(['./new_conformal_curvature'],check=True)
    d=(Path('world')/'directed-signed-curvature-mass-and-pointwise-cap.txt').read_text().split()
    return dict(edges=int(d[0]),mass=[float(d[1]),float(d[2])],visited=int(d[3]),positive=int(d[4]),remaining=int(d[5]),upper=float(d[6]))
