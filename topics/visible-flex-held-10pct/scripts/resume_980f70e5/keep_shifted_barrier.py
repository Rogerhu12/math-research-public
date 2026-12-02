"""A posteriori continuation of the two complete physical Fourier/quintic keep references."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import numpy as np,json
from keep_codazzi_collar import en,sha,read,root
from keep_characteristic_windows import metric,absi,qround,boundstep
from keep_wiener_cauchy import upper
from radial_exact_periodic_collar import CAP
p=argparse.ArgumentParser(description='Signed, moving-center keep collar on the original periodic metric')
for k in ('raw','geometry','rim','initial','ref','boxes','old','out'):
 p.add_argument('--'+k,type=Path,required=True)
p.add_argument('--start',required=True,type=Q)
p.add_argument('--h',required=True,type=int)
p.add_argument('--bridge',required=True,type=int)
p.add_argument('--elliptic',required=True,type=int)
p.add_argument('--beta',required=True,type=Q)
p.add_argument('--fraction',required=True,type=Q)
p.add_argument('--count',required=True,type=int)
p.add_argument("--multiplier",type=Path,required=True)
p.add_argument("--signed-cubic",action="store_true")
x=p.parse_args();g=read(x.geometry);raw=read(x.raw);base=read(x.rim);si=read(x.initial);old=read(x.old)
assert sha(x.old)=='93658436f1620ebc100f3bde04d4342997f652bc60baaa626ac49e988f004b8e'
assert old['original_rim']==sha(x.raw)==si['raw'] and old['original_geometry']==sha(x.geometry)
assert si['reference']==sha(x.ref) and si['true_domain']=='1205fafe118555fb45ad8b7cce5eb4df2b7ee27d830b0757bbe7c511fc6399ba'
assert sha(x.rim)=='6bd677fb78821dbfd56272a8f24ab7e3b7c37375ab502f122ba81bc338e94c90'
z=np.load(x.ref);rad=list(map(Q,z['rational']));y=z['y'];assert len(rad)==361 and y.shape[0]==len(rad) and y.shape[1]==2 and y.shape[2] in (225,385)
R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'));assert rad[0]==R and rad[-1]==Q(1,4)
windows=[(k,Q(l),Q(h),Q(v)) for k,l,h,v in g['macro_affine']['windows']];C=upper(base,'c_Wiener')
c3=read(x.multiplier)
assert sha(x.multiplier)=='547de1aabaf8c332e9d3fb306a989948924135254bda860f63773b01b049dc99' and c3['base']==sha(x.raw)
small=Q(int(c3['full_multiplier_error_upper_e30']),10**30)
bank_inputs={
 (224,False):('5e7d424777fc4e1fe0127b13021532d006b84be6d8b0e676faed9e333887e9bf','da9674bb24b678d75bc85bfddaab76086ae924ce4b95533a749bab4d1584a247'),
 (224,True):('5e7d424777fc4e1fe0127b13021532d006b84be6d8b0e676faed9e333887e9bf','ad88f5089c961b21af97f250301fee22554d721947391123517104d91be42a6e'),
 (384,True):('ae0553d6f098196afbfd6f0441ab1c3e064ff88db8ee1dfbd7eccf2bd897d1fd','ac50901566ceec6f694e206138542de9db96b52609c13cba79de36dd12398c45'),
}
assert (sha(x.ref),sha(x.boxes))==bank_inputs[y.shape[2]-1,x.signed_cubic]
cells=[json.loads(l) for l in x.boxes.read_text().splitlines()]
assert [row[0] for row in cells]==list(range(180)) and 0<x.count<=len(cells)
bands=[Q(k,400) for k in range(30,0,-1)]
rho=x.start;eb0=upper(si['errors']['b'][str(rho)],'total');ev0=upper(si['errors']['v'][str(rho)],'total')
b1,b2,first,BETA,cf=x.bridge,x.elliptic,x.h,x.beta,x.fraction
assert 0<first<b1<b2<x.count and 0<BETA and 0<cf<1 and rho<=Q('.075')
margin=Q('.0005');e=None;rows=[];prev=None;oldbeta=None;hlo=Q(1)
bmin=Q(10);min_deep=Q(10);nz=Q(int(old['normal_vertical_lower']['lower']),10**30);xy=upper(old,'horizontal_position_from_ideal');tg=upper(old,'horizontal_tangent_from_ideal');rr_old=Q(old['exact_endpoint'])
for i,mean,parts in cells[:x.count]:
 lo,hi=rad[2*i+2],rad[2*i];dr=lo-hi;dt=(hi-lo)/lo;kind='O' if i<first else 'H' if i<b1 else 'T' if i<b2 else 'E';qq=[];kk=[];ww=[]
 for j in range(8):
  w,q,k,_=metric(R,W,windows,hi+dr*(j+1)/8,hi+dr*j/8);qq.append(q);kk.append(k);ww.append(absi(w))
 qlo=min(Q(q.l,CAP) for q in qq);qhi=max(Q(q.r,CAP) for q in qq);qu=max(map(absi,qq));hu=16*root(qu,True);beta0=max(Q('.07'),hu) if kind=='O' else BETA
 if prev is None:e=beta0*eb0+ev0
 elif kind=='O':e*=max(1,beta0/oldbeta)
 elif kind=='H' and prev=='O':e*=max(1,hu/oldbeta)
 elif kind=='T' and prev=='H':e*=(1+BETA/hlo)/root(1-cf*cf);rho*=cf
 elif kind=='E' and prev=='T':e*=max(1,hu/BETA)
 j=max(k for k in range(len(bands)) if bands[k]>=rho);C=1+Q(int(c3['original_multiplier_minus_one_by_strip_e30'][str(30-j)+'/400']),10**30);delta=small if x.signed_cubic else C-1;b,v,rb,rv=[[Q(z,10**16) for z in row[j]] for row in parts];B,B1,Bo,Bi,Bc=b;V,V1,Vo,Vi,Vc=v;RR=rb[0]+delta*(V*B1+B*V1);RV=rv[0]+delta*(V*V1+hu*hu*B*B1)
 if kind in ('H','E'):
  assert (qhi<0 if kind=='H' else qlo>0) and all(k is not None for k in kk);hlo=16*root(-qhi if kind=='H' else qlo);adm=max(max(1+qu,Q(-k.l,CAP)) for k in kk);u=V+hu*B;d=V1+hu*B1
  def rhs(Y):return [(adm+3*(u+Y[0])**2+C*d)*Y[0]+RV+hu*RR]
  (e,),box=boundstep([e],dt,rhs);E=box[0];eb=E/hlo;ev=E;speed=Vi+hu*(Bi if kind=='H' else Bc)+(C-1)*u+C*E
 else:
  def rhs(Y):
   de=Y[0];bt=B+de/beta0;vt=V+de;ell=vt**2+hu*hu*bt**2;df=C*(V1+max(beta0,hu*hu/beta0)*B1);return [(df+1+qu+ell+(beta0*B+V)*max(vt+V,hu*hu*(bt+B)/beta0))*de+beta0*RR+RV]
  (e,),box=boundstep([e],dt,rhs);E=box[0];eb=E/beta0;ev=E;real=sum(map(abs,map(Q,y[2*i,1,1:])))*2+abs(Q(y[2*i,1,0]));local=min(2*Vi,V-real)+2*(C-1)*V+C*ev;speed=local+C*max(beta0,hu*hu/beta0)*(B+eb)
 rho=-qround(-rho+dt*(speed+margin));bl=Q(mean)-Bo-eb
 if rho<=0 or bl<=0:raise ArithmeticError((i,float(rho),float(bl)))
 bmin=min(bmin,bl)
 if lo<rr_old:
  min_deep=min(min_deep,bl);n=1/(16*bl);vt=V+ev;bt=B+eb
  excess=min(hi,rr_old)-lo;dtime=excess/lo
  xy=qround(xy+excess*root(1+max(ww)**2,True));tg=qround(tg+dtime*n*vt);nz=-qround(-nz+dtime*n*(vt+vt*vt+hu*hu*bt*bt))
 if i in (0,first-1,b1-1,b2-1,139,153,159,163,167,171,175,x.count-1):
  rows.append(dict(cell=i,lower_radius=str(lo),chart=kind,strip=en(rho),endpoint_error=en(e),cell_b_lower=en(bl),cell_b_error=en(eb),cell_v_error=en(ev),imaginary_or_relative_speed=en(speed)))
 prev=kind;oldbeta=beta0
assert lo<rr_old and xy<R/2 and tg<Q(1,4) and nz>Q('.75')
out=dict(source=sha(Path(__file__)),references_generator=sha(Path(__file__).with_name('keep_shifted_reference.py')),true_initial_source=si['source'],signed_residual_source=sha(Path(__file__).with_name('keep_quintic_residual.py')),kernel_source=sha(Path(__file__).with_name('keep_kronecker_product.c')),original_rim=sha(x.raw),original_geometry=sha(x.geometry),original_metric=old['original_metric'],fixed_initial_signed=sha(x.initial),signed_full_quintic=sha(x.ref),original_residuals=sha(x.boxes),signed_cubic=x.signed_cubic,material_multiplier_R231=sha(x.multiplier),R221=sha(x.old),true_multiplier=sha(x.rim),positive_even_modes=y.shape[2]-1,reference_cells=len(cells),certified_cells=x.count,exact_endpoint=str(lo),config=dict(entrance_weight=str(x.start),first_characteristic=first,bridge=b1,elliptic=b2,beta=str(BETA),strip_fraction=str(cf),speed_margin=str(margin)),initial_b_error=en(eb0),initial_v_error=en(ev0),fixed_material_width=en(R-lo),terminal_strip=en(rho),minimum_real_b=en(bmin),minimum_new_cells_real_b=en(min_deep),normal_vertical_lower=en(nz),horizontal_position_error=en(xy),horizontal_tangent_error=en(tg),samples=rows)
x.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
