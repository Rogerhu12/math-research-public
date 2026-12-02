"""Analytic complex-characteristic and local Taylor error bounds for the complete signed spatial keep field."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_characteristic_windows import metric,absi,qround,boundstep
from keep_codazzi_collar import sha,read,root,en
from keep_wiener_cauchy import upper
from radial_exact_periodic_collar import CAP

def main(x):
 raw=read(x.raw);g=read(x.geometry);rim=read(x.rim);old=read(x.cauchy);z=np.load(x.ref);rs=z['r'];y=z['y'];dy=z['dy'];R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'));windows=[(ty,Q(l),Q(h),Q(a)) for ty,l,h,a in g['macro_affine']['windows']]
 C=upper(rim,'c_Wiener');C1=(C-1)/Q(2,100);bands=[Q(k,200) for k in range(11,0,-1)];rad=[{float(Q(57,200)):Q(57,200),float(Q(7,25)):Q(7,25)}.get(v,Q(v)) for v in rs];cells=[json.loads(l) for l in open(x.boxes)]
 supplement=read(x.supplement);more=np.load(x.extended);assert supplement['new_reference']==sha(x.extended) and supplement['old_reference']==sha(x.ref)
 extra=[Q(n) for n in supplement['radii']];assert rad[-1]==extra[0] and y[-1].tobytes()==more['y'][0].tobytes() and dy[-1].tobytes()==more['dy'][0].tobytes();rad+=extra[1:];y=np.concatenate((y,more['y'][1:]),axis=0);dy=np.concatenate((dy,more['dy'][1:]),axis=0)
 cells.extend([[153+i,[[v]*len(bands) for v in row]] for i,row in enumerate(supplement['cells'])]);
 assert old['reference']==sha(x.ref) and old['all_residual_rows']==sha(x.boxes) and old['original_rim']==sha(x.raw)==supplement['raw'] and old['original_geometry']==sha(x.geometry)==supplement['geometry'] and old['initial_signed']==sha(x.initial) and old['rim_multiplier']==sha(x.rim)
 assert sha(x.cauchy)=='c847be5c1f0ee69543504157c8f691ed2e2efa0e40dff22b3028922f528934d4' and sha(x.supplement)=='ffcfe1c153f3ed47458b7779d1293ffa45d653e50dce0786f8fb61e63301ee41' and supplement['strip']=='1/100' and supplement['scale']=='1e-15'
 j0=47;b1=117;b2=124;beta=Q(4,25);cf=Q(37,40)
 context=None;rows=[];end_s=Q(0);wider=Q(1,20);signed=read(x.initial);from keep_wiener_rim import upper_exp_decay
 # Charge only the actual sharpened tail at the smaller entering weight.
 eg=upper_exp_decay((Q('.055')-wider)*913);eb0=upper(signed['b_error'],'retained_error')+eg*upper(signed['b_error'],'all_omitted_raw_tail');ev0=upper(signed['v_error'],'retained_error')+eg*upper(signed['v_error'],'all_omitted_raw_tail');rho=wider;beta0=None;D=None
 for i,data in cells[:j0+1]:
  lo,hi=rad[i+1],rad[i];dt=(hi-lo)/lo;dr=lo-hi;qs=[absi(metric(R,W,windows,hi+dr*(j+1)/8,hi+dr*j/8)[1]) for j in range(8)];qu=max(qs);s=16*root(qu,True);nb=max(Q('.07'),s);jj=max(k for k in range(len(bands)) if bands[k]>=rho);b,v,rb,rv=[[Q(n,10**15) for n in col[jj]] for col in data];B,B1,bosc=b[0],b[1],b[3];V,V1=v[0],v[1];RR=rb[0]+(C-1)*(V*B1+B*V1);RV=rv[0]+(C-1)*(V*V1+256*qu*B*B1)
  D=nb*eb0+ev0 if D is None else max(1,nb/beta0)*D;beta0=nb
  def rhs(Y):
   e=Y[0];bt=B+e/nb;vt=V+e;ell=vt**2+256*qu*bt**2;df=C*(V1+max(nb,256*qu/nb)*B1);lip=df+1+qu+ell+(nb*B+V)*max(vt+V,256*qu*(bt+B)/nb);return [lip*e+nb*RR+RV]
  (D,),box=boundstep([D],dt,rhs);eb=box[0];berr=eb/nb;verr=eb;speed=C*(V+verr+max(nb,256*qu/nb)*(B+berr));rho=-qround(-rho+dt*(speed+Q('.001')))
 entrance=dict(radius=str(rad[j0+1]),strip=en(rho),b_error=en(berr),v_error=en(verr),initial_b_error=en(eb0),initial_v_error=en(ev0));maxerr=Q(0);bmin=Q(10);nz=Q(int(old['normal_vertical_lower']['lower']),10**30);xy=upper(old,'horizontal_position_from_ideal');tg=upper(old,'horizontal_tangent_from_ideal');assert Q(old['terminal_dyadic_radius'])==rad[140]
 for i,data in cells[j0+1:]:
  if i==167:break
  if i>=153:assert rho<=Q('.01')
  lo,hi=rad[i+1],rad[i];dt=(hi-lo)/lo;dr=lo-hi;sub=8;qs=[];ks=[];ws=[]
  for h in range(sub):
   w,q,k,_=metric(R,W,windows,hi+dr*(h+1)/sub,hi+dr*h/sub);qs.append(q);ks.append(k);ws.append(absi(w))
  qlo=min(Q(q.l,CAP) for q in qs);qhi=max(Q(q.r,CAP) for q in qs);qu=max(map(absi,qs));s=16*root(qu,True);kind='H' if i<b1 else 'T' if i<b2 else 'E'
  if i==j0+1:D=verr+s*berr
  if kind=='T' and context=='H':
   D=(1+beta/end_s)*D/root(1-cf*cf);rho*=cf
  if kind=='E' and context=='T':D*=max(1,s/beta)
  jj=max(k for k in range(len(bands)) if bands[k]>=rho);b,v,rb,rv=[[Q(n,10**15) for n in col[jj]] for col in data];B,B1,bosc=b[0],b[1],b[3];V,V1=v[0],v[1];RR=rb[0]+(C-1)*(V*B1+B*V1);RV=rv[0]+(C-1)*(V*V1+256*qu*B*B1)
  if kind in ('H','E'):
   assert all(k is not None for k in ks) and ((kind=='H' and qhi<0) or (kind=='E' and qlo>0));slo=16*root(-qhi if kind=='H' else qlo);adm=max(max(1+qu,Q(-k.l,CAP)) for k in ks)
   base=V+s*B;dref=V1+s*B1;res=RV+s*RR
   def rhs(Y):return [(adm+3*(base+Y[0])**2+C*dref)*Y[0]+res]
   (D,),box=boundstep([D],dt,rhs);eb=box[0];er_b=eb/slo;er_v=eb;end_s=slo
   speed=rho*(C1*base+C*dref)+C*eb if kind=='H' else rho*(C1*V+C*V1)+C*s*B+C*eb
  else:
   def rhs(Y):
    e=Y[0];bt=B+e/beta;vt=V+e;ell=vt**2+256*qu*bt**2;df=C*(V1+max(beta,256*qu/beta)*B1)
    lip=df+1+qu+ell+(beta*B+V)*max(vt+V,256*qu*(bt+B)/beta);return [lip*e+beta*RR+RV]
   (D,),box=boundstep([D],dt,rhs);eb=box[0];er_b=eb/beta;er_v=eb;speed=C*(V+er_v+max(beta,256*qu/beta)*(B+er_b))
  rho=-qround(-rho+dt*(speed+Q('.001')))
  a,ap,c,cp=(Q(y[i,0,0]),Q(dy[i,0,0]),Q(y[i+1,0,0]),Q(dy[i+1,0,0]));mlo=a-abs(dr*ap)-abs(3*(c-a)-dr*(2*ap+cp))-abs(2*(a-c)+dr*(ap+cp));bl=mlo-bosc-er_b
  assert rho>0 and bl>0;maxerr=max(maxerr,eb);bmin=min(bmin,bl)
  if i>=140:
   n=1/(16*bl);vt=V+er_v;bt=B+er_b;xy=qround(xy+(hi-lo)*root(1+max(ws)**2,True));tg=qround(tg+dt*n*vt);nz=-qround(-nz+dt*n*(vt+vt*vt+256*qu*bt*bt))
  rows.append((i,float(lo),kind,float(rho),float(D),float(er_b),float(bl)));context=kind
 assert rad[167]==Q(1283,5000) and len(rows)==119 and rho>Q('.00023') and bmin>Q('.46') and nz>Q('.79') and xy<R/2 and tg<Q(1,4)
 res=dict(source=sha(Path(__file__)),source_extension=supplement['source'],original_rim=sha(x.raw),original_geometry=sha(x.geometry),original_metric=rim['metric'],R219=sha(x.cauchy),original_signed_reference=sha(x.ref),original_residuals=sha(x.boxes),signed_initial=sha(x.initial),extension=sha(x.extended),extension_residuals=sha(x.supplement),complete_reference_cells=len(cells),certified_solution_cells=167,
     outer_weight=str(wider),outer_entrance=entrance,local_Taylor_initial_radius_fraction=str(cf),Taylor_relative_weight=str(beta),negative_chart_ends=str(rad[b1]),positive_chart_starts=str(rad[b2]),exact_endpoint=str(rad[167]),fixed_material_width=en(R-rad[167]),final_strip=en(rho),minimum_complex_real_b_after_first_characteristic=en(bmin),maximum_characteristic_or_local_error=en(maxerr),normal_vertical_lower=en(nz),horizontal_position_from_ideal=en(xy),horizontal_tangent_from_ideal=en(tg),
     samples=[r for r in rows if r[0] in (48,90,116,117,123,124,139,152,160,166)],sample_columns=['cell','inner_radius','chart','strip','endpoint_error','cell_b_error','cell_real_b_lower'])
 x.out.write_text(json.dumps(res,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();[p.add_argument('--'+a,type=Path,required=True) for a in ('raw','geometry','ref','rim','cauchy','boxes','extended','supplement','initial')];p.add_argument('--out',type=Path,required=True);main(p.parse_args())
