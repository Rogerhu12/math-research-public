"""Build the continuous parent profile's deterministic sampling grid and independently audit a corrected world against its exact radial functions."""
import argparse
from pathlib import Path
import numpy as np
from larger_r1330_grid_from_verified_parents import Donor
from r1330_chart_small import Family

def main():
 p=argparse.ArgumentParser()
 p.add_argument('inputs');p.add_argument('profile');p.add_argument('--build',action='store_true')
 p.add_argument('--state');p.add_argument('--grid',action='append',default=[])
 a=p.parse_args();model=Donor(a.inputs).model
 if a.build:
  v=np.linspace(0,1,4097);samples=[model.newprofiles(x) for x in np.array_split(v,48)];aa,rr,av,rv=[np.concatenate([y[k] for y in samples]) for k in range(4)]
  np.savez_compressed(a.profile,v=v,a=aa,r=rr,av=av,rv=rv)
 if a.state:
  w=np.load(a.state);p=w['p'];nr,ng,j,k=w['design']
  for fn in a.grid:
   g=Family(fn,a.profile,nr,ng,j,k);g.PA=lambda v:model.newprofiles(v)[0];g.PR=lambda v:model.newprofiles(v)[1]
   for frac in (0.,1.):
    print('exact',Path(fn).name,frac,g.audit(p*frac,ck=450)[-1],flush=True)
if __name__=='__main__':main()
