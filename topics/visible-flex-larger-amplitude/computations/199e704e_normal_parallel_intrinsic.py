import importlib,sys
from pathlib import Path
from fractions import Fraction as Q
from types import SimpleNamespace
c=importlib.import_module('199e704e_normal_curvature_retune');ar=SimpleNamespace(**{k:Path(sys.argv[1])/n for k,n in c.vector.FILES.items()});_,ch,z=c.restored(ar);ed,p=c.gram.profile(ch,z)
for l,lo,hi in [(Q(28,125),Q('.488'),Q('.491')),(Q(11,25),Q('.516'),Q('.519'))]:
 h=min(x for x in ed if x>l);A,R=p(l,h);f=c.derivative;d=h-l
 r,a=R[0],A[0];rv=f(R,d);P=-(f(rv,d)[0]*a-rv[0]*f(A,d)[0])/(a**3*r);kg=abs(rv[0])/(a*r)
 assert lo<kg<hi
 if l==Q(11,25):assert Q('.27')<P<Q('.28') and Q('.985')<r<Q('.988')
 print('latitude',l,'K',float(P),'radius',float(r),'geodesic_curvature',float(kg),'exact_guards',str(lo),str(hi))
