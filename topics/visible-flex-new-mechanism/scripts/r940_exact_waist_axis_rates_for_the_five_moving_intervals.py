"""Read the three moving directions only. Their intercept values are rational.
Run in the original working directory with the pinned velocity.npy.
"""
import hashlib
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
p=Path('velocity.npy')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='43e70a86ca40c33b76615c3705e9d20a7c5e659152b88ee006ed6c63f747c718'
A=np.load(p,allow_pickle=False)
assert A.shape==(3,23603)
for i,a in enumerate(A):
 def val(k):return Q.from_float(float(a[k]))
 def x(j):return (2*val(56*j+1)+val(56*j))/3
 def y(j):return (2*val(7840+56*j+55)+val(7840+56*j+54))/3
 def interp(f):return (10*f(0)+21*f(1))/31
 X,Y=interp(x),interp(y)
 print("RATES",9*i,"X",X,"Y",Y,"diff",X-Y,"values",float(X),float(Y),float(X-Y))
 assert min(abs(X),abs(Y))>0 and max(abs(X),abs(Y))<Q(1,1000)
 assert abs((X-Y)-Q([8,30,40][i],1000000))<Q(1,10**16)
