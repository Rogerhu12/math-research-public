"""Restrict the certified energy of the eight material tests to the actual shell and cuts."""
import hashlib,json,sys
import numpy as np
from pathlib import Path
p=next(Path(sys.argv[1]).rglob('physical-test-energy.npz'))
data=np.load(p);ab=data['cells'];m=data['upper']
if ab.shape!=(11906,2) or m.shape!=(11906,3,8) or np.any(m<0) or np.any(ab[:-1,1]!=ab[1:,0]): raise ValueError('complete wave energy')
# The endpoint motion is much less than either outward decimal guard.
shell=(ab[:,1]>6.2157)&(ab[:,0]<6.23099)
outside=(ab[:,0]<4.29)|(ab[:,1]>7.11)
up=lambda a: (np.sqrt(np.sum(a,axis=0))*(1+3e-10)+1e-155).tolist()
print('R596_RESTRICTED_SOURCE_TESTS',json.dumps(dict(input=hashlib.sha256(p.read_bytes()).hexdigest(),
  shellH=up(np.sum(m[shell],axis=1)),outerL2=up(m[outside,2,:]),fullL2=up(m[:,2,:]),shellCells=int(shell.sum()),outsideCells=int(outside.sum()))))
