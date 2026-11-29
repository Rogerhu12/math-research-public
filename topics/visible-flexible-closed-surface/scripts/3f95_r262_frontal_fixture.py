"""Compare a real 20-row radial principal minor with all three original Gram channels."""
import hashlib,importlib.util,json,subprocess
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.sparse import load_npz
from scipy.linalg import cholesky_banded,cho_solve_banded
import argparse
p=argparse.ArgumentParser()
for key in ('native','scripts','initial','work','solver'):p.add_argument('--'+key,type=Path,required=True)
p.add_argument('--verify-complete-native',action='store_true')
a=p.parse_args();raw=a.native;s=a.scripts;w=a.work;w.mkdir(parents=True,exist_ok=True)
def load(p):
 sp=importlib.util.spec_from_file_location(p.stem,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
F=load(a.solver);core=load(s/'2ecf-m12-h2-inplace-direct-lm.py');bvp=load(s/'6a65-m12-positive-ramp-position-bvp.py')
normal=load(s/'6a65-m12-complete-gram-normal-preconditioner.py');assembly=load(s/'2ecf-m12-complete-gram-assembly-only.py')
with np.load(a.initial) as z:
 b=object.__new__(bvp.Basis);zero=z['coefficients'];b.nb,b.na=zero.shape
 b.pm=z['planar_modes'];b.zm=z['vertical_modes'];b.knots=z['unit_knots']
b.order=32;b.modes=np.r_[b.pm,b.zm];lin=SimpleNamespace(basis=b,bandwidth=5,block=24)
for key in ('nodes','weights','Xs','Xt','bb','weight','residual'):
 q=raw/(key+'.npy')
 if not q.is_file():
  q=w/(key+'.npy')
  if not q.is_file():subprocess.run(['zstd','-qdf',str(raw/(key+'.npy.zst')),'-o',str(q)],check=True)
 setattr(lin,key,np.load(q,mmap_mode='r'))
lin.B0,lin.B1,lin.B2=[load_npz(raw/(k+'.npz')) for k in ('B0','B1','B2')]
lin.N=lin.bb.shape[1];lin.shape=(len(lin.nodes)*lin.N*3,zero.size)
lin.factors={int(k):(np.zeros((1,1)),True) for k in set(abs(b.modes))}
J,JT=core.raw_ops(normal,lin);grad=JT(lin.residual.ravel())
assert F.digest(grad)=='e0788123eeff103ff5b9e4c7319734e21109b8f4ad81ba4399c545d106d818be'
i,j=180,200;nc=b.na;n=(j-i)*nc;kd=6*nc;lam=1e-12
op=F.PhysicalStrips(lin,assembly,s/'6a65-cartesian-complete-radial-normal.py',8)
band=op.packed(i*nc,j*nc)
expected_slice='048420de28d3a18f5b071646c22bbc6314e03abb3b8166f775ba383638a25d64'
if F.digest(band)!=expected_slice:raise ArithmeticError('The observed physical columns differ')
if (raw/'H.npy.zst').is_file():
 with subprocess.Popen(['zstd','-qdc',str((raw/'H.npy.zst').resolve())],stdout=subprocess.PIPE) as z:
  skip=128+kd*i*nc*8
  while skip:
   data=z.stdout.read(min(1048576,skip))
   if not data:raise ValueError('Short compressed original native array')
   skip-=len(data)
  truth=np.frombuffer(z.stdout.read(kd*n*8),dtype='<f8').reshape(kd,n,order='F')
  z.stdout.close();z.wait()
 if not np.array_equal(truth,band):raise ArithmeticError('Physical band columns differ')
if a.verify_complete_native:
 import io
 buf=io.BytesIO();width=zero.size
 np.lib.format.write_array_header_1_0(buf,dict(descr='<f8',fortran_order=True,shape=(kd,width)))
 h=hashlib.sha256(buf.getvalue())
 for l in range(0,width,24*nc):
  h.update(op.packed(l,min(l+24*nc,width)).tobytes(order='F'))
 expected='3a1f2a4f3830d5a60ef6c09c40d8be5bba375be12095f975dc213f564052dc85'
 if h.hexdigest()!=expected:raise ArithmeticError('Complete packed physical matrix changed')
 print('verified complete native NPY',expected,flush=True)
S=core.h2_bands(lin);ss=S[:,:,i:j];rhs=-grad[i:j].ravel()
direct=band.copy(order='F');F.regularize(direct,0,nc,ss,lam,n);scale=1/np.sqrt(direct[0])
for delta in range(kd):direct[delta,:n-delta]*=scale[delta:]*scale[:n-delta]
cf=cholesky_banded(direct,lower=True,overwrite_ab=True,check_finite=False);ref=scale*cho_solve_banded((cf,True),scale*rhs,check_finite=False)
solver=F.FrontalSolve(nc,n,lambda l,h:band[:,l:h].copy(order='F'),ss,lam,w/'frontal',chunk_blocks=1);x=solver.solve(rhs)
whole=np.zeros_like(zero);whole[i:j]=x.reshape(j-i,nc);reg=JT(J(whole))+lam*core.apply_h2(S,whole)+grad
rel=np.linalg.norm(reg[i:j])/np.linalg.norm(rhs);dif=np.linalg.norm(ref-x)/np.linalg.norm(ref)
if not(rel<1e-8 and dif<1e-6):raise ArithmeticError((rel,dif))
print(json.dumps(dict(physical_columns=[i*nc,j*nc],all_native_entries_identical=True,raw_band=F.digest(band),
 gradient=F.digest(grad),actual_nonzero_rhs_norm=np.linalg.norm(rhs),original_J_JT_relative_regularized_residual=rel,
 relative_to_native_monolithic_direction=dif,native_direction=F.digest(ref),frontal_direction=F.digest(x))),flush=True)
