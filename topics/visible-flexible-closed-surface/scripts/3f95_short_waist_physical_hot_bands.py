import argparse,importlib.util,json
from pathlib import Path
import numpy as np
def mod(n):
 sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
N=mod('3f95_short_waist_direct_metric_newton');J=mod('3f95_short_waist_exact_numeric_jets')
def main():
 a=argparse.ArgumentParser();a.add_argument('field',type=Path);a.add_argument('ref',type=Path);a.add_argument('--rad',type=int,default=148);a.add_argument('--angles',type=int,default=252);q=a.parse_args()
 raw=np.load(q.field);S=N.Eq.space(N.A,N.A.O.Outer(),int(raw['spans']),raw['ks'],int(raw['equator_multiplicity']) if 'equator_multiplicity' in raw else 1)
 c=N.Eq.load(q.field,S);r=N.Eq.load(q.ref,S)
 for off in (0.,.41):
  g=J.replace(N.A.Grid(S,q.rad,q.angles,off));N.D.install(g,r);_,rs,V,U,pk=g.evaluate(c,True);lab=np.asarray(g.labels)
  p=N.mod('3f95_short_waist_true_peak_positions').Data(g,c)
  for ch,t in g.block:
   ix=np.nonzero(lab[:,0]==ch)[0];i=int(np.argmax(pk[ix]));nr=i//q.angles
   val=rs[ix][nr*q.angles:(nr+1)*q.angles];amp=np.max(abs(np.fft.rfft(val,axis=0)),axis=1)/len(val);top=np.argsort(amp)[::-1][:6]
   kx=np.unravel_index(np.argmax(abs(p.K[ix])),p.K[ix].shape);k=float(p.K[ix[kx[0]],kx[1]])
   print(json.dumps(dict(offset=off,chart=int(ch),true_peak=float(pk[ix[i]]),tu=lab[ix[i],1:].tolist(),spectrum=[(int(i),float(amp[i])) for i in top],K=k,K_tu=lab[ix[kx[0]],1:].tolist())),flush=True)
if __name__=='__main__':main()
