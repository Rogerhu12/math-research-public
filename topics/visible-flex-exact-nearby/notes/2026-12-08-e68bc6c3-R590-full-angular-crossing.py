"""Uniform continuum multiplier crossing, for arbitrary P<=46 inputs and all remaining angular tests."""
from pathlib import Path
import json, math, sys
import numpy as np

directory=Path(sys.argv[1])
def read(name):
    paths=list(directory.rglob(name))
    if len(paths)!=1:raise ValueError(name)
    return paths[0]
# These are the seven real weak coefficient holomorphic suprema on phi-strip .07158.
M=np.array([157.,12.3,36.3,130.,1.64,2860.,454.])
sigma=.07158
# Positive and negative tail convolution kernels land on disjoint output halves.
# The normalized L1 norm of (1-e^-sigma exp(i phi))^-1 is <1.558.
s=math.exp(-sigma);N=4096;x=np.arange(N)*(math.pi/(2*N))
slo=x-x**3/6+x**5/120-x**7/5040
norm=np.sum(1/np.sqrt((1-s)**2+4*s*slo**2))/N
assert norm*(1+1e-10)<1.558
analytic=(1+1e-10)*np.sqrt(2)*1.558*math.exp(-93*sigma)*M
analyticL2=(1+1e-10)*np.sqrt(2)*math.exp(-93*sigma)*M
omega=math.sqrt(1+141**2)
gamma=np.zeros(5);col=0.;count=0;cover=[]
for shard in range(4):
    clock=np.array(json.loads(read(f'operator6-{shard}.json').read_text()))
    rows=np.memmap(read(f'operator6-{shard}.bin'),dtype='<f8',mode='r',shape=(len(clock),7,93,8))
    for c in clock:
        l,r=c[:2]; i=int(c[2]); count+=1;cover.append((l,r))
        if not r>l:raise ValueError('empty clock interval')
        ub=(np.sum(np.abs(rows[i,:,:,:7]),axis=-1)+rows[i,:,:,7])*(1+2e-12)+1e-245
        head=np.sqrt(2*np.sum(np.arange(1,93)*ub[:,1:]**2,axis=1))
        # On each positive output half the truncated kernel has l1 norm <= sum_{k>0}|c_k|.
        head=np.minimum(head,np.sqrt(2)*np.sum(ub[:,1:],axis=1))
        D,S,G,V=(head+analytic)[:4]*(1+2e-12)
        eig=(D+G+math.sqrt((D-G)**2+4*S*S))*.5
        gamma=np.maximum(gamma,[D,S,G,V,math.hypot(eig,V/omega)])
        simple=np.sqrt(2*np.sum(ub[:,47:]**2,axis=1)+analyticL2**2)*(1+2e-12)
        c1=min(13.261,(sum(abs(c[3:10]))+c[10])*(1+2e-12))
        g=min(1.235,(sum(abs(c[11:18]))+c[18])*(1+2e-12))
        e=math.hypot(c1*simple[4],(g*simple[5]+c1*simple[6])/omega)/16
        col+=(r-l)*e*e*(1+2e-12)
cover.sort()
assert count==11906 and all(a[1]==b[0] for a,b in zip(cover[:-1],cover[1:]))
# Cauchy-Schwarz here combines the two independent test components. The
# zeroth-order test uses ||phi||<=||phi||H1/omega; without test orthogonality,
# use their sum rather than their hypotenuse. A sqrt(2) factor covers this case.
eta=math.sqrt(2*col)*(1+4e-10)
print('P46_ALL_CROSSING',list(map(float,gamma*(1+4e-10))),eta,count,flush=True)
