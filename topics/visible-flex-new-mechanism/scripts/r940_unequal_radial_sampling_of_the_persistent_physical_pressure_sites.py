"""Repeat the signed focal and strain contact solve with extra
radial sites inside the wider material cells. All preceding positions
are included in each fit and in every validation measurement.
"""
from r940_adaptive_material_pulses_with_signed_physical_curvature_contacts import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,memory,
 focal,propose)
from r940_full_motion_compact_physical_columns_with_free_initial_vertex import collect

def sweep(setup,plan,az,noff,n,cut,last):
 peak=focus=-1.;maxdisp=0.;events=[]
 # Bound the radial spacing in active nonpolar cells.
 groups=[]
 for k in range(len(setup.sites)-1):
  a,b=setup.sites[k:k+2]
  r=noff
  if k<=84:r=max(r,int(np.ceil((b-a)*noff/.006)))
  if k in (71,76,78,80):r=max(r,noff*4)
  groups.extend(np.linspace(a,b,r,endpoint=False))
 groups.append(1.)
 # Disjoint radial samples keep the footprint bounded.
 width=120
 for j in range(0,len(groups)-1,width):
  D=Domain(setup,groups[j:j+width+1],az,1)
  p,f,m,count=collect(setup,D,plan,0,1,az,n,cut,events,last)
  peak=max(p,peak);focus=max(focus,f);maxdisp=max(maxdisp,m)
  if j%(4*width)==0:report('SCAN',first=j,peak=peak,focus=focus,events=count,memory=memory(),elapsed=time.monotonic()-start)
  del D
 if not events:return np.zeros((12,0)),peak,focus,maxdisp
 S=np.concatenate(events,axis=1)
 S[2]=np.searchsorted(setup.sites,S[5],side='right')-1
 assert S[2].min()>=0 and S[2].max()<102
 return S[:,np.argsort(-S[0])],peak,focus,maxdisp

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[];history=[]
 for path in sys.argv[3:]:
  plan.extend(json.loads(Path(path).read_text()))
 passes=[(1920,12,36,91.36),(2160,14,44,91.27),(2400,16,52,0.)]
 for it,(az,off,n,level) in enumerate(passes,6):
  S,peak,focus,deviation=sweep(setup,plan+history,az,off,n,90.7,43)
  assert np.isfinite(S).all()
  report('STEP',it=it,peak=peak,focus=focus,deviation=deviation,count=S.shape[1],
         above92=int((S[0]>92.).sum()),sha=hashlib.sha256(S.astype('<f8').tobytes()).hexdigest(),
         elapsed=time.monotonic()-start)
  seen=set()
  for row in S.T:
   cell=tuple(row[1:4].astype(int).tolist())
   if cell in seen:continue
   seen.add(cell)
   if len(seen)>8:break
   report('CELL',it=it,cell=cell,peak=float(row[0]),time=float(row[4]),v=float(row[5]),angle=float(row[6]))
  if not level:break
  C=focal(setup,plan+history,.990)
  z=propose(setup,S,C,level)
  history+=z
  data=json.dumps(history,sort_keys=True).encode()
  path='unequal-%d.json'%it
  Path(path).write_bytes(data)
  report('SAVED',file=path,sha256=hashlib.sha256(data).hexdigest())
  if not z:break
if __name__=='__main__':main()
