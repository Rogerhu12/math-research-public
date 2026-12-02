"""Certified shrinking-Wiener stability for the signed spatial Codazzi reference, across both curvature types."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_characteristic_windows import metric,absi,qround,boundstep
from keep_codazzi_collar import sha,read,root,en
from keep_wiener_cauchy import upper
from radial_exact_periodic_collar import CAP

def main(x):
 raw=read(x.raw);g=read(x.geometry);signed=read(x.initial);rim=read(x.rim);sp=read(x.spatial);assert signed['reference']==sha(x.ref) and signed['raw']==sha(x.raw)==rim['rim'] and rim['collar']==sha(x.spatial)
 assert sha(x.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
 R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'));windows=[(ty,Q(l),Q(h),Q(a)) for ty,l,h,a in g['macro_affine']['windows']]
 C=upper(rim,'c_Wiener');assert 1<=C<Q('1.000002');bands=[Q(k,200) for k in range(11,0,-1)]
 errB=upper(signed['b_error'],'full_error');errV=upper(signed['v_error'],'full_error');rho=Q(signed['s0']);D=None;prev=None;beta=None;last_s=0
 nz=Q(int(sp['upward_normal_vertical_lower']['lower']),10**30);xy=upper(sp,'horizontal_position_from_ideal_circle');tg=upper(sp,'horizontal_unit_tangent_from_ideal');z=np.load(x.ref);rs=z['r'];y=z['y'];dy=z['dy'];rad=[{float(Q(57,200)):Q(57,200),float(Q(7,25)):Q(7,25)}.get(v,Q(v)) for v in rs];assert rad[0]==R
 assert sha(x.ref)=='9d6c5714b75dbb1b2c6592757173fb3bd22be1cc8bb0f3152d7e232279c5f861' and sha(x.boxes)=='df7b8a55f7ba79b625e356a335e80d6ee147cc15d4dadfd16702e3fd97cba159'
 cells=[json.loads(l) for l in open(x.boxes)];rows=[];maxd=Q(0);max_b=Q(0);min_bl=Q(10);max_v=Q(0);max_r=Q(0);start=Q(2833,10000);stop=Q(533,2000)
 for j,(i,data) in enumerate(cells):
  assert i==j;hi,lo=rad[i:i+2];dr=lo-hi;dt=(hi-lo)/lo;assert lo<hi
  if j==140:break
  jj=max(k for k in range(len(bands)) if bands[k]>=rho);sigma=bands[jj];b,v,rb,rv=[[Q(n,10**15) for n in col[jj]] for col in data]
  B,B1,bosc=b[0],b[1],b[3];V,V1=v[0],v[1];sub=8;qs=[];ks=[];ws=[]
  for h in range(sub):
   ww,q,k,_=metric(R,W,windows,hi+dr*(h+1)/sub,hi+dr*h/sub);ws.append(absi(ww));qs.append(q);ks.append(k)
  qu=max(map(absi,qs));wh=max(ws);s=16*root(qu,True);qlo=min(Q(q.l,CAP) for q in qs);qhi=max(Q(q.r,CAP) for q in qs)
  RR=rb[0]+(C-1)*(V*B1+B*V1);RV=rv[0]+(C-1)*(V*V1+256*qu*B*B1);max_r=max(max_r,RR,RV)
  # The strict gate stays away from both simple zeros; every active metric subcell has fixed sign here.
  hyp=hi<=start and lo>=stop
  if hyp:
   assert qhi<0 and all(k is not None for k in ks);slo=16*root(-qhi);a=max(max(1+qu,Q(-k.l,CAP)) for k in ks)
   if not prev:D*=max(1,s/beta)
   base=V+s*B;dref=V1+s*B1;posref=V+s*bosc+(C-1)*base;res=RV+s*RR
   def rhs(E):return [(a+3*(base+E[0])**2+C*dref)*E[0]+res]
   (D,),box=boundstep([D],dt,rhs);eb=box[0];speed=posref+C*eb;er_b=eb/slo;er_v=eb;last_s=slo
  else:
   new_beta=max(Q(7,100) if hi>start else Q(1,5),s)
   if D is None:D=new_beta*errB+errV
   elif prev:D*=1+new_beta/last_s
   else:D*=max(1,new_beta/beta)
   beta=new_beta
   def rhs(E):
    e=E[0];bt=B+e/beta;vt=V+e;ell=vt**2+256*qu*bt**2;df=C*(V1+max(beta,256*qu/beta)*B1)
    lip=df+1+qu+ell+(beta*B+V)*max(vt+V,256*qu*(bt+B)/beta)
    return [lip*e+beta*RR+RV]
   (D,),box=boundstep([D],dt,rhs);eb=box[0];er_b=eb/beta;er_v=eb;speed=C*(V+er_v+max(beta,256*qu/beta)*(B+er_b))
  rho=qround(-(-rho+dt*(speed+Q(1,1000))))-Q(1,1<<69)
  # The stored mean is real and the following uses its exact cubic at all xi in [0,1].
  a,b0,c,d=(Q(y[i,0,0]),Q(dy[i,0,0]),Q(y[i+1,0,0]),Q(dy[i+1,0,0]));mlo=a-abs(dr*b0)-abs(3*(c-a)-dr*(2*b0+d))-abs(2*(a-c)+dr*(b0+d));bl=mlo-bosc-er_b
  assert bl>0 and rho>0
  n=1/(16*bl);nuB=B+er_b;vv=V+er_v;mm=n*vv;ww=vv**2+256*qu*nuB**2
  xy=qround(xy+(hi-lo)*root(1+wh**2,True));tg=qround(tg+dt*mm);nz=-qround(-nz+dt*(mm+n*ww));maxd=max(maxd,eb);max_b=max(max_b,nuB);max_v=max(max_v,vv);min_bl=min(min_bl,bl)
  rows.append(dict(i=i,r=float(lo),rho=float(rho),h=hyp,err=float(eb),err_b=float(er_b),err_v=float(er_v),norm_b=float(nuB),norm_v=float(vv),b_lower=float(bl),rq=float(qu)));prev=hyp
 assert len(cells)==len(rad)-1==153 and len(rows)==140 and lo<Q(261,1000) and rad[140]<Q(261,1000)
 assert rho>Q(27,100000) and nz>Q(7989,10000) and xy<R/2 and tg<Q(1,4)
 result=dict(source=sha(Path(__file__)),reference_generator=sha(Path(__file__).with_name('keep_angular_reference.py')),signed_initial_generator=sha(Path(__file__).with_name('keep_angular_reference_signed.py')),complete_residual_generator=sha(Path(__file__).with_name('keep_angular_reference_boxes.py')),
     original_rim=sha(x.raw),original_geometry=sha(x.geometry),spatial_rim=sha(x.spatial),initial_signed=sha(x.initial),rim_multiplier=sha(x.rim),reference=sha(x.ref),all_residual_rows=sha(x.boxes),verified_reference_cells=len(cells),certified_solution_cells=len(rows),zero_curvature_chart_radii=[str(start),str(stop)],terminal_dyadic_radius=str(rad[140]),rational_interior_radius='261/1000',
     entire_width_lower=en(R-Q(261,1000)),remaining_strip_lower=en(rho),global_b_real_part_lower=en(min_bl),global_b_norm_upper=en(max_b),global_v_norm_upper=en(max_v),largest_chart_error_upper=en(maxd),largest_original_reference_residual_upper=en(max_r),normal_vertical_lower=en(nz),horizontal_position_from_ideal=en(xy),horizontal_tangent_from_ideal=en(tg),
     samples=[rows[k] for k in (0,39,47,64,82,104,115,119,122,130,139)])
 x.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();[p.add_argument('--'+a,type=Path,required=True) for a in ('raw','geometry','ref','initial','rim','spatial','boxes')];p.add_argument('--out',type=Path,required=True);main(p.parse_args())
