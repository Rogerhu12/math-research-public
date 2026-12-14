"""Intrinsic Gauss curvature of the one fixed affine mean of 570 true Gram forms.

The map Phi=(X_1,...,X_570)/sqrt(570) is an actual C2 immersion in R1710.
We compute its Gauss equation from true second jets, with no differentiation
of sampled metric entries and no projection onto an R3 normal.
Every run uses the same physical input, clocks and constant weights.
Sampling is diagnostic only; none of the reported extrema are intervals.
"""
import time,sys,json,hashlib,resource
from pathlib import Path
import numpy as np
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as center
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import Files,Domain,basis

def inner(a,b):return np.sum(a*b,axis=0)
def forms(Y):
 U,V,A,B,C=np.asarray(Y[1:],dtype=np.longdouble)
 E,F,G=inner(U,U),inner(U,V),inner(V,V)
 return np.asarray([E,F,G,inner(U,A),inner(V,A),inner(U,B),inner(V,B),
                    inner(U,C),inner(V,C),inner(A,C)-inner(B,B)])
def gauss(q):
 E,F,G,au,av,bu,bv,cu,cv,J=q;det=E*G-F*F
 assert det.min()>0
 subtract=(G*au*cu-F*(au*cv+av*cu)+E*av*cv)/det
 add=(G*bu*bu-2*F*bu*bv+E*bv*bv)/det
 return (J-subtract+add)/det
def actual_gauss(Y):
 U,V,A,B,C=np.asarray(Y[1:],dtype=np.longdouble)
 n=np.cross(V,U,axisa=0,axisb=0,axisc=0)
 d=inner(n,n);n/=np.sqrt(d)
 return (inner(n,A)*inner(n,C)-inner(n,B)**2)/d

def main():
 start=time.monotonic()
 cf,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 cfg=json.loads(Path(sys.argv[6]).read_text());setup=Files(cf,af)
 plan=[]
 for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
 raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert x.shape==(285,5649) and hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 knots=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in knots],angular=40)
 D=Domain(setup,setup.sites,cfg['az'],cfg['rad']);G=basis(D,old,False);repairs=center.restore()
 total=None;count=0;checks=[];actual_extrema=[float('inf'),-float('inf')]
 for link,clock,Y,step in center.actual(D,G,plan,x,repairs,4):
  q=forms(Y);cur=gauss(q);physical=actual_gauss(Y)
  err=float(np.max(abs(cur-physical)));checks.append(err)
  actual_extrema[0]=min(actual_extrema[0],float(physical.min()))
  actual_extrema[1]=max(actual_extrema[1],float(physical.max()))
  if total is None:total=np.zeros_like(q)
  total+=q;count+=1
 assert count==285
 total/=count
 parity=np.array([1,-1,1,1,-1,-1,1,1,-1,1],dtype=np.longdouble)[:,None,None]
 total=.5*(total+total[:,:,::-1]*parity)
 K=gauss(total);nr,nt=K.shape
 assert np.isfinite(K).all() and max(checks)<cfg['single_surface_tolerance']
 R=cfg['reach'];price=R*R*abs(K)
 def record(i,j):
  return dict(v=float(D.N.v[i]),phi=float(D.N.phi[j]),K=float(K[i,j]),
              reach_curvature_product=float(price[i,j]),E=float(total[0,i,j]),
              F=float(total[1,i,j]),G=float(total[2,i,j]))
 top=np.argpartition(price.ravel(),-24)[-24:]
 top=top[np.argsort(-price.ravel()[top])]
 argmin=np.unravel_index(np.argmin(K),K.shape);argmax=np.unravel_index(np.argmax(K),K.shape)
 waist=K[0];positive=np.flatnonzero(waist>0)
 output=dict(configuration=cfg,poses=570,target_source='1ae0ba99fca7b3315e072769b8c7e9d09d614e2a',
  target='equal affine mean of the same 570 actual Gram forms',radial=nr,angular=nt,
  v_range=[float(D.N.v[0]),float(D.N.v[-1])],K_min=record(*argmin),K_max=record(*argmax),
  peak_curvature_product=float(price.max()),top_sites=[record(*np.unravel_index(i,K.shape)) for i in top],
  axes=[record(0,0),record(0,nt-1)],waist_K_range=[float(waist.min()),float(waist.max())],
  waist_positive_sites=len(positive),waist_sample_arclength=float(D.N.C*np.trapezoid(np.sqrt(total[2,0]),D.N.phi)),
  raw_frame_scales=[float(D.N.L),float(D.N.C)],
  waist_absolute_K_integral=float(D.N.C*np.trapezoid(abs(waist)*np.sqrt(total[2,0]),D.N.phi)),
  waist_signed_K_integral=float(D.N.C*np.trapezoid(waist*np.sqrt(total[2,0]),D.N.phi)),
  actual_input_K_range=actual_extrema,one_R3_surface_gauss_check=max(checks),
  symmetry_error=float(np.max(abs(K-K[:,::-1]))),fixed_metric=True,full_domain_certified=False,
  seconds=time.monotonic()-start,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
 tag=str(cfg['az'])+'x'+str(cfg['rad']);file=Path('mean-intrinsic-gauss-'+tag+'.npz')
 np.savez(file,v=D.N.v,phi=D.N.phi,L=D.N.L,C=D.N.C,waist=np.asarray(total[:,0],float),waist_K=np.asarray(waist,float),
          mirror0=np.asarray(total[:,:,0],float),mirror0_K=np.asarray(K[:,0],float),
          mirror1=np.asarray(total[:,:,-1],float),mirror1_K=np.asarray(K[:,-1],float))
 assert file.stat().st_size<5_000_000
 output['file_sha256']=hashlib.sha256(file.read_bytes()).hexdigest();output['file_bytes']=file.stat().st_size
 Path('mean-intrinsic-gauss-'+tag+'.json').write_text(json.dumps(output))
 print("MEAN_INTRINSIC_GAUSS",json.dumps(output),flush=True)
if __name__=='__main__':main()
