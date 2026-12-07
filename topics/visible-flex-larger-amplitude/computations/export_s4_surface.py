"""Write only runtime generated S4 shoulder controls for the directed verifier."""
from pathlib import Path
import argparse,json
import numpy as np
from spindle_s4_body import S4,A
p=argparse.ArgumentParser();p.add_argument('rec');p.add_argument('out');a=p.parse_args();r=json.loads(Path(a.rec).read_text())[-1];g=S4(A,r['W'],r['J'],r['M'],3,12);M=r['M'];v=np.arange(1,M+1)/(M+1);kn=np.r_[np.zeros(6),.7*v+.15*(1-np.cos(np.pi*v)),np.ones(6)];rows=[(0,0,4,-r['W'])]
for sec,co in [(1,r['p']),(-1,r['u'])]:
 for (hz,k,tag),f in zip(g.ids[sec],co):
  kind=int(tag[1:])+6 if tag[0]=='b' else {'center':3,'waist':3,'waistd':4,'waistdd':5}[tag];rows.append((int(hz),k,kind,f))
Path(a.out).write_text(' '.join([r['W'].hex(),str(M),str(r['J']),str(len(rows))])+'\n'+' '.join(float(x).hex() for x in kn)+'\n'+'\n'.join('%d %d %d %s'%(h,k,i,float(x).hex()) for h,k,i,x in rows)+'\n')
