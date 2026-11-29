"""Recover the accepted bounded-step record after an interrupted later proposal."""
from pathlib import Path
import argparse,json,hashlib,importlib.util
import numpy as np
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('log',type=Path);ap.add_argument('accepted',type=Path);ap.add_argument('output',type=Path)
 ap.add_argument('basis',type=Path,nargs='+');a=ap.parse_args()
 sp=importlib.util.spec_from_file_location('mix',Path(__file__).resolve().parent/'3f95_short_toroidal_chart_mixture.py')
 m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 with np.load(a.accepted,allow_pickle=False) as z:
  c=z['c'];v=z['parameters'];target=str(z['target']);base=str(z['base'])
 dirs=[]
 for f in a.basis:
  with np.load(f,allow_pickle=False) as b:
   if str(b['target'])!=target or str(b['parent'])!=base:raise ValueError('Different fitted columns')
   dirs.extend(m.masks(b['c']))
 test=np.einsum('rcs,s->rc',np.stack(dirs,axis=-1),v,optimize=True);error=float(np.max(abs(test-c)))
 if error>1e-16:raise ArithmeticError('Saved coefficients do not match actual saved coordinates')
 h=[]
 for l in a.log.read_text().splitlines():
  try:r=json.loads(l)
  except ValueError:continue
  if 'grids' in r and 'step' in r:h.append(r)
 if not h or any(x['step']>=y['step'] for x,y in zip(h,h[1:])):raise ArithmeticError('Invalid accepted history')
 if not all(max(row[1] for row in y['grids'])==0 for y in h):raise ArithmeticError('Accepted history infeasible')
 result=dict(source=digest(Path(__file__)),target=target,parent=base,actual_accepted=digest(a.accepted),basis=[digest(f) for f in a.basis],dimension=len(v),synthesis_error=error,
   history=h,after=h[-1]['grids'],interrupted=True,raw_log=digest(a.log))
 with a.output.open('x') as f:json.dump(result,f);f.write('\n')
 print(json.dumps({k:result[k] for k in ('actual_accepted','parent','target','dimension','synthesis_error','interrupted','raw_log')}))
if __name__=='__main__':main()
