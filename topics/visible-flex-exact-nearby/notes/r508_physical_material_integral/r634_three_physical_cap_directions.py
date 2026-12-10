"""Local dual bounds for the measured cap-pressure errors and their full physical propagation."""
import json
from pathlib import Path
import math
import hashlib
from fractions import Fraction
from itertools import product
import numpy as np
import r634_critical_cap_residuals as critical

def recompute(base):
 p=Path(base);a=json.loads((p/'correlated-full-cap-actions.json').read_text());switch=json.loads((p/'critical-switches.json').read_text())
 for name,digest in (('correlated-full-cap-actions.json','e13468488747cf025ae951947481985cb46f4fae48a168d6b1b752c56fe1f7d1'),
                     ('critical-switches.json','be0dffbc3c39feef2d3ece34fc796abf843f02fbc3b1804619e2793b6d71fc20'),
                     ('all-local-physical-residuals.npz','242de9d3864057dc889fea3e82f2cd21b358e76a32c418bd6d15c18d681cc080')):
  assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest
 n=np.load(p/'all-local-physical-residuals.npz');hal=n['half'];zz=n['z'];ft=n['forcing'];couple=n['coupling']
 L=list(map(lambda k:np.asarray(a[k]),['matrixSouth','matrixNorth']))
 U=1.000001
 bcap=[np.asarray(v) for v in a['cap']['lowPressure']]
 g0=np.array(critical.G0,float);g1=np.array(critical.G1,float)
 widths=critical.FREQ; ends=critical.ENDS
 def contract(x,opts,head,ignore):
  # x[test,group] given operator norms for each incident pressure frequency group.
  out=np.zeros((x.shape[0],6))
  for j in range(6):
   upper=[np.sqrt((x*x)@(s*s)) for s in opts[j][0]]
   inp=opts[j][1]
   hcombine=[x[:,:5]@head[:,j]+np.sqrt((x[:,5:]**2)@(s*s)) for s in inp]
   out[:,j]=U*np.minimum(np.min(upper,axis=0),np.min(hcombine,axis=0))+ignore[:,j]+1e-65
  return out
 data=[]
 for e,side in enumerate(critical.SIDES):
  grp=np.nonzero(hal==e)[0];m=couple[grp];z=zz[grp];far=ft[grp,1-e];sw=np.array(switch[side]['sw'],float)
  pf=np.asarray(a['nearForcing']);nearOther=pf[1-e]
  el,k=sw.T;A=math.sqrt(19.7);D=math.sqrt(4.7)
  def switches(idx):
   def wgt(t):
    if t==0:return g0[e]*(el*A + (1+21*el if widths[idx]==0 else math.sqrt(52)/(3*widths[idx]))/np.sqrt(k))
    return g1[e]*(el*(D*(69000+3*ends[idx]*19.7)+2*A)+A/np.sqrt(k))
   w,s=wgt(0),wgt(1);s[el>=.000298999999999]=np.inf
   # The local bound for either conjugated energy gains at most max(z(t),sqrt(k_ell)).
   def local(values):
    return np.min(values[: ,None]*np.maximum(np.sqrt(k)[:,None],z[None,:]),axis=0)*U
   return local(w),local(s),np.min(w)*U,np.min(s)*U
  I=[];J=[];midWeak=[]
  for idx,_ in enumerate(widths):
   we,st,wm,sm=switches(idx);midWeak.append(wm)
   I.append(np.sum(m[:,None]*np.minimum(we[:,None]*far[:,1,:],st[:,None]*far[:,0,:]),axis=0)*U)
   J.append(.3951*np.minimum(wm*g1[1-e]*nearOther[1],sm*g0[1-e]*nearOther[0])*U)
  tens=np.array([float(critical.tent(e,j)) for j in ends]);rr=np.asarray(critical.E[e],float)@np.abs(L[e]);bb=(np.asarray(critical.B[e],float)+float(critical.EPS[e])+2.2e-11)@np.abs(L[e]);kd=np.asarray(critical.KD[e],float)
  opts=[]
  for r,b in zip(rr,bb):
   hi=[];full=[]
   for eta in [.1,.25,.4,.5,.7,1,1.5,2,4,8,16,32]:
    hi.append(np.sqrt((1+eta)*r*r*tens[5:]+(1+1/eta)*b*b))
    for ta in [.1,.2,.4,.7,1,2,4,8,16,32,64,128]:
     weights=np.r_[(1+ta)*kd,(1+1/ta)*tens[5:]];full.append(np.sqrt((1+eta)*r*r*weights+(1+1/eta)*b*b))
   opts.append((full,hi))
  tail=1e-15*np.sum(np.abs(L[e]),axis=0)
  df=(m[:,None]*far[:,1,:]).sum(axis=0)*switch[side]['zmax']*midWeak[-1]
  ij=contract(np.array(I).T,opts,bcap[e],np.outer(df,tail)*U)
  mj=contract(np.array(J).T,opts,bcap[e],np.outer(.3951*midWeak[-1]*g1[1-e]*nearOther[1],tail)*U)
  data.append((ij.T if e else ij,mj.T if e else mj))
 old=np.array(a['farSourceVolumeAndCap']);nr=np.asarray(a['newRadius']);mid=np.array(a['midVolumeCap'])
 oldfar=old[:,1].sum(axis=0)
 far=sum(np.minimum(s[0],old[e,1]) for e,s in enumerate(data))
 midNew=np.minimum(mid,sum(s[1] for s in data))
 change=.99995*(np.maximum(0,oldfar-far)+np.maximum(0,mid-midNew))-1e-12
 cost=nr-change
 center=np.asarray(a['signedCenter']);lo=np.maximum(a['lo'],center-cost);hi=np.minimum(a['hi'],center+cost)
 return lo[2:5,2:5],hi[2:5,2:5],change[2:5,2:5]

def rational_gate(lo,hi):
 # The displayed decimal enclosure deliberately absorbs the old print precision.
 Q=Fraction
 lower=[['3.4469','2.8956','1.9698'],['4.7112','-4.0777','-5.5529'],['.5384','-4.0264','-.5121']]
 upper=[['4.7311','4.1924','3.4822'],['6.1408','-2.6123','-3.8171'],['2.1936','-2.2896','1.5401']]
 box=[]
 for i in range(3):
  for j in range(3):
   a,b=Q(lower[i][j]),Q(upper[i][j])
   assert a<Q(float(lo[i,j]))<=Q(float(hi[i,j]))<b,(i,j,a,lo[i,j],hi[i,j],b)
   box.append((a,b))
 smallest=None;largest=None;worst=Q(0)
 for M in product(*box):
  a,b,c,d,e,f,g,h,i=M
  determinant=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
  assert Q('-282')<determinant<Q('-38.34')
  adj=(e*i-f*h,c*h-b*i,b*f-c*e,f*g-d*i,a*i-c*g,c*d-a*f,d*h-e*g,b*g-a*h,a*e-b*d)
  squared=sum(x*x for x in adj)/determinant**2
  assert squared<Q('1.22')**2
  smallest=determinant if smallest is None else min(smallest,determinant)
  largest=determinant if largest is None else max(largest,determinant)
  worst=max(worst,squared)
 # Aggregate the two full exterior arms, including their tail--tail interaction.
 S=[Q(x) for x in ('1.74524','1.70730','1.72081')]
 N=[Q(x) for x in ('85.65185','87.15860','88.36411')]
 sh=Q('2.06e-24');nh=Q('7.49e-23')
 fees=[Q('.000858')*n*z+29*(n*sh+nh*z+nh*sh) for n in N for z in S]
 assert sum(x*x for x in fees)<Q('.387')**2
 assert worst*(1+Q('2.311')*Q('.387'))**2<Q('2.311')**2
 # Exact rational upper bounds for the restricted arms of the exterior inverse.
 assert sum(x*x for x in S)<Q('2.987')**2
 assert sum(x*x for x in N)<Q('150.802')**2
 g=Q(50,3)*(Q(1,680)+Q('.016505')**2/20)
 assert g*Q('2.987')**2<(Q('.470')-Q('1e-19'))**2
 assert g*Q('150.802')**2<(Q('23.719')-Q('1e-19'))**2
 t=Q('28.868');a=Q('2.311');s=Q('.470');n=Q('23.719')
 D=t+a*s*n
 assert a*a+(a*n)**2+(a*s)**2+D**2<Q('77.44')**2
 for u,v,upper in [(n,s,465),(s,n,627)]:
  matrix=[a,a*u,Q('7.727839')*a*v+Q('1e-190'),Q('7.727839')*D+Q('39.093')+Q('1e-190')]
  assert sum(k*k for k in matrix)<upper**2
 print('All 512 corners bound the inverse; full complex feedback also included.')
 print('Bare determinant limits, largest inverse squared, complete Schur inverse:',
       str(smallest),str(largest),str(worst),'2.311')

if __name__=='__main__':
 import sys
 lo,hi,gain=recompute(sys.argv[1])
 print('Local reductions',gain.tolist())
 print('Bare enclosures',lo.tolist(),hi.tolist())
 rational_gate(lo,hi)

