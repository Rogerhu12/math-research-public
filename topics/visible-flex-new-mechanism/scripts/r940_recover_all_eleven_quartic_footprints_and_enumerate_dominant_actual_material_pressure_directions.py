"""Sampled directional prices of the certified eleven-footprint 285-row position field.
Restore every signed integer record at its real link clocks before reducing the material directions.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

from r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link import material,distinct

def blend(t):
 a=1.-t
 return a**4,4.*a**3*t,6.*a*a*t*t,4.*a*t**3,t**4

def corrected(D,G,plan,x,steps):
 for i,t,Y in physical(D,plan,steps):
  z=sum(r*u for r,u in zip(blend(t),x[4*i:4*i+5]))
  Z=G.apply(z)
  yield i,t,Y+Z,Z

import os,subprocess,zipfile
from scipy.interpolate import BSpline
from numpy.polynomial import Polynomial
from collections import Counter

# SHA-256 values for the eleven accepted proposals and the exact
# parameter conventions of each of their compact spatial fields.
patches=[
 [
  "local96",
  "16777900005",
  "658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980",
  "abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd",
  96,
  3,
  71,
  ".2408"
 ],
 [
  "local37",
  "16780984662",
  "4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc",
  "36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1",
  37,
  3,
  50,
  ".12191"
 ],
 [
  "cross620",
  "16791486797",
  "d5a1886166e69a104dc8011be5f3e7313c92755b1be9046940a9b9b9928e5bbe",
  "4375333d26aa21640dafc177c63a1c3c4cc954d94f8912e57ea923d48968a502",
  62,
  4,
  71,
  ".2408"
 ],
 [
  "nextSix0",
  "16790538201",
  "2a9bfa79c8c9e80dbc504067ec82985385c55ab055f8912b68c24e57c61707b8",
  "359167c5d40321cf9a5aa41f08d579b4dfe7ec2ea7f17781939c8cd02614cf3c",
  105,
  2,
  71,
  ".2408"
 ],
 [
  "nextSix1",
  "16791088950",
  "5f072c4f697316f5e15939ac987642ff3fc65a437d4085a02449f9bea2d762ab",
  "4c476515a5753510cb80f933ec8ebd2386f59fac2bb578b69a808c85ac995722",
  108,
  2,
  76,
  "auto"
 ],
 [
  "cross621",
  "16789358785",
  "b02e65c602e5edb955d6592e027a3a3683d5bac30b2e7eb1c41baad2f800aeed",
  "a5bb685c3dc5770de5647bfeccbe77db59dac7f674d63799fb0a10bf2970467c",
  62,
  2,
  50,
  ".12191"
 ],
 [
  "end1180",
  "16790394875",
  "5a47541a277a9150f3d5f6a93f217043c3fc575f4ec9e776f59ed49d0528f430",
  "054659c16484071265a4ed56d599f5df94c48745cd98443f3da2107da66677a4",
  116,
  2,
  78,
  "auto"
 ],
 [
  "nextSix2",
  "16792510692",
  "816fac9ed25b50e53dead8de48153048adcc3709a630d85ff12d9e41ffe731af",
  "15811240606df7a4f5c72811650b0b7047e5e0eb476304b1a26dcc742ea0e144",
  108,
  2,
  50,
  ".12191"
 ],
 [
  "cross622",
  "16791593981",
  "676780585a251924027c3ce38a68044a061b3837240e7e7336c9130d05c89450",
  "3d05f5011b03f8ce688853afa9f0052c3abb0eac2088ac58844397b112458980",
  97,
  2,
  50,
  ".12191"
 ],
 [
  "nextSix3",
  "16792787734",
  "5e925d701cc61a47a5ab4ef0c8cb003237b7a01beb770c3ad56dff845ec9aa85",
  "f4fefc935ab85af312c2eba07441f7fa66f268ee7fcc47fe65e7f256b7e57e73",
  106,
  2,
  58,
  "auto"
 ],
 [
  "nextSix4",
  "16792423965",
  "373c88d6652696bec78bf1edd26d7b54f13b0ffdf4f2ac4dc13c0cf4bc248662",
  "d52d3fffc728d4f0580123a4e38d653b22185decd52f4060e7467142e8af09ce",
  20,
  2,
  60,
  "auto"
 ]
]

def restore():
 out={}
 for p,arc,zsha,sha,c,w,k,center in patches:
  path=Path(p+'.zip')
  for delay in (0,10,25,60):
   time.sleep(delay)
   with path.open('wb') as fp:
    rc=subprocess.run(['gh','api','/repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/artifacts/'+arc+'/zip'],stdout=fp).returncode
   if not rc and hashlib.sha256(path.read_bytes()).hexdigest()==zsha:break
  else:raise RuntimeError(p)
  with zipfile.ZipFile(path) as z:lines=z.read('chosen.json')
  assert hashlib.sha256(lines).hexdigest()==sha
  out[p]=json.loads(lines)
 return out

def radial(V,S,k,n,target,order):
 a,b=S[k],S[k+1]
 center=.5*(a+b) if target=='auto' else float(target)
 h=.5*(b-a)
 P=Polynomial([-center,1.])**n
 if n:P=P*(2.25/(n*h**(n-1)))
 result=P.deriv(order)(V)
 H=(Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5]))
 for boundary,end,left in [(a,S[k-2],True),(b,S[k+3],False)]:
  idx=V<boundary if left else V>boundary
  d=end-boundary
  if np.any(idx):
   v=(V[idx]-boundary)/d
   result[idx]=sum(P.deriv(i)(boundary)*d**(i-order)*H[i].deriv(order)(v) for i in range(3))
 return result

def cylinders(D,records):
 # Coefficients in chosen.json use the unscaled position chart.
 # N.L and N.C convert the two derivative columns to the physical basis.
 N=D.N
 S=D.f.sites
 fields=[(1,0),(0,1),(2,0),(3,0),(1,1),(0,2),(1,2),(2,1)]
 blocks={}
 unit=480/np.pi
 for name,_,_,_,ctr,w,k,target in patches:
  band=np.flatnonzero((S[k-2]<N.v)&(N.v<S[k+3]))
  if not len(band):continue
  sl=slice(band.min(),band.max()+1)
  V=N.v[sl]
  for side in (0,1):
   a=240-N.phi*unit if side else N.phi*unit
   az=np.flatnonzero((ctr-w-2<a)&(a<ctr+w+2))
   if not len(az):continue
   ss=slice(az.min(),az.max()+1)
   U=a[ss]
   G=[]
   for n,m in fields:
    rows=[]
    for l,r in N.pairs:
     R=radial(V,S,k,n,target,l)/N.L**l
     J=np.zeros_like(U)
     for i in range(ctr-w,ctr+w+1):
      scale=(i-ctr)**m/(w**(m-1)*(150 if not n else w)) if m else 1.
      B=BSpline.basis_element(np.arange(-2,3)+i,extrapolate=False)
      J+=np.nan_to_num(B(U,r))*scale
     rows.append(R[:,None]*J[None,:]*(((-unit if side else unit)/(N.C*(1.-V[:,None])))**r))
    G.append(rows)
   G=np.array(G)
   for (which,t),integers in records[name]:
    if side!=which:continue
    C=np.asarray(integers,dtype=float)*D.f.scale*1.e-10
    H=np.einsum('nb,nkij->kbij',C,G)
    blocks.setdefault(t,[]).append((sl,ss,H))
 return blocks

def actual(D,G,plan,table,records,steps):
 patches_by_time=cylinders(D,records)
 for i,t,F,Z in corrected(D,G,plan,table,steps):
  for d,v in enumerate(blend(t)):
   if not v:continue
   for u,w,A in patches_by_time.get(4*i+d,[]):
    F[:,:,u,w]+=v*A
    Z[:,:,u,w]+=v*A
  yield i,t,F,Z

def inspect_all(D,grid,plan,table,records,az,n,steps,lo,threshold):
 G=basis(D,grid,False)
 m=len(D.N.v);h=az//2+1;nt=steps*71+1
 forms=np.empty((m,h,2*nt,3));visits=np.zeros(nt,dtype=bool)
 focus=0.;amp=0.
 for i,t,F,Z in actual(D,G,plan,table,records,steps):
  p=i*steps+int(round(steps*t));visits[p]=True
  forms[:,:,p],forms[:,:,p+nt]=pack(F,G.mult)
  if lo<84 and lo+3>=45:
   focus=max(focus,D.N.residual(G.X,F,False,False,True)['focus'][0])
   amp=max(amp,float(np.max(np.sqrt(dot(Z[0],Z[0])))))
 assert visits.all() and np.isfinite(forms).all()
 score=np.zeros((m,h,5))
 activate(forms.ctypes.data,m*h,2*nt,threshold,score.ctypes.data)
 ia,ib=np.where(score[:,:,2]>threshold)
 records_out={}
 for row,col in zip(ia,ib):
  j=min(119,int(col*240//az))
  k=min(lo+2,lo+int(row//n))
  e=float(score[row,col,2])
  if (j,k) not in records_out or e>records_out[j,k][0]:
   records_out[j,k]=(e,row,col)
 result=[]
 if records_out:
  ordered=sorted(records_out)
  rows,cols=np.array([records_out[q][1:] for q in ordered]).T
  vals=score[rows,cols]
  lower,clock,rays,weights=witness(forms[rows,cols],vals)
  for b,(j,k) in enumerate(ordered):
   row=int(rows[b]);col=int(cols[b])
   inside=next((name for name,_,_,_,c,w,s,_ in patches if c-w-2<=j<c+w+2 and s-2<=k<s+3),None)
   result.append(dict(angle=j,cell=k,price=float(vals[b,2]),lower=float(lower[b]*1.e6),
     theta=float(D.N.phi[col]),v=float(D.N.v[row]),az_id=col,rad_id=int(row+lo*n),key=inside,
     times=clock[b].tolist(),directions=rays[b].tolist(),weights=weights[b].tolist()))
 return result,focus,amp,len(ia),hashlib.sha256(score.astype('<f8').tobytes()).hexdigest()

def main():
 global activate,base,scan
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel as first_per_block
 scan_first=first_per_block()
 from concurrent.futures import ThreadPoolExecutor
 f=kernel()
 pool=ThreadPoolExecutor(max_workers=4)
 def parallel(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,750):
   fut.append(pool.submit(f,data+24*n*i,min(750,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 def line(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,1200):
   fut.append(pool.submit(scan_first,data+24*n*i,min(1200,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 scan=line
 activate=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 az,n,steps=map(int,sys.argv[6:9]);threshold=float(sys.argv[9])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'

 repairs=restore()
 report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
        total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
 assert len(setup.sites)==103 and az%240==0
 allrows=[];peak=0.;focus=0.;amp=0.;count=0;hashes=[]
 for l in range(0,102,3):
  D=Domain(setup,setup.sites[l:l+4],az,n)
  rows,fc,am,touched,digest=inspect_all(D,grid,plan,base,repairs,az,n,steps,l,threshold)
  focus=max(focus,fc);amp=max(amp,am);allrows.extend(rows);count+=touched;hashes.append(digest)
  peak=max(peak,max([r["price"] for r in rows]+[0.]))
  report("BLOCK",lo=l,n=len(rows),touched=touched,peak=peak,focus=float(focus),amp=amp,
         elapsed=time.monotonic()-start,memory=memory())
 allrows.sort(key=lambda r:-r['lower'])
 for k in (71.,72.,73.,73.5,74.,74.25,74.5):
  active=[r for r in allrows if r['price']>k]
  old=[r for r in active if r['key'] is None]
  report('LEVEL',level=k,total=len(active),untouched=len(old),
         old=[[r['angle'],r['cell'],round(r['price'],5)] for r in old[:45]])
 report('CONTACTS',first=allrows[:4],n=len(allrows),touched=count,
        summary=Counter([r['key'] or 'outside' for r in allrows]))
 data=json.dumps(dict(az=az,rad=n,time=steps,scores=hashes,active=allrows),sort_keys=True).encode()
 Path('sampled-contacts.json').write_bytes(data)
 report('HASH',sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
 pool.shutdown()
if __name__=='__main__':main()
