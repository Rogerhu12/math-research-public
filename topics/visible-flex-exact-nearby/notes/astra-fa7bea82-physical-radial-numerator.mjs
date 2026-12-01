import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';

// Every jet product and quotient uses directed integer arithmetic with 72 decimal places.
function paid(path, sha, gzip) {
  const bytes=readFileSync(path);
  if(createHash('sha256').update(bytes).digest('hex')!==sha)throw Error('original input identity');
  return JSON.parse(gzip?gunzipSync(bytes):bytes);
}
const [p,r,b,old]=process.argv.slice(2);
const src=paid(p,'1622d39f6f7591d8b1c661b134744961590938a5c530772c205add5ac5a6bd35',true);
const ref=paid(r,'8b0b34617bf2f4532bd8fab3adec8e064248a1b5f610b92f60b8847e75d13d99',true);
const full=paid(b,'d001c65ba6ae5b2a21ca4f5116bffa414debb227f0e989e1725448d269c47014',true);
const fees=paid(old,'ca83bd1d3db27f207a33fc643548e90e4385b541e7e09c354e6ae3bdb612eec1',false);
if(!src.complete||!ref.complete||!full.complete||src.payload.piece!==2548||src.payload.side!=='negative'||ref.payload.exact_physical_rho_cover!==src.payload.exact_max_root_distance||full.payload.exact_physical_rho_cover!==src.payload.exact_max_root_distance)throw Error('physical support');
const bound=(p,ref,oldn,prior)=>{
const unit=10n**72n, ceilDiv=(x,y)=>(x+y-1n)/y;
function dec(s){s=String(s).trim();let mm=s.match(/^([+-]?)(\d*\.?\d*)(?:e([+-]?\d+))?$/i);if(!mm||mm[1]==='-')throw Error(s);let [a,b='']=mm[2].split('.');let n=BigInt((a+b)||0),pow=72+Number(mm[3]||0)-b.length;return pow>=0?n*10n**BigInt(pow):ceilDiv(n,10n**BigInt(-pow))}
function en(s){if(s==='0')return 0n;let v=s.replace(/^\[|\]$/g,'').split(' +/- ');return dec(v[0])+(v.length==2?dec(v[1]):0n)}
const mul=(a,b)=>ceilDiv(a*b,unit);
const add=(a,b)=>(r,f)=>{let x=a(r,f),y=b(r,f);return [x[0]+y[0],x[1]+y[1]]};
function product(a,b){return (r,f)=>{let v=0n,z=0n;for(let i=0;i<=r;i++)for(let j=0;j<=f;j++){let x=a(i,j),y=b(r-i,f-j);v+=mul(x[0],y[0]);z+=mul(x[0],y[1])+mul(x[1],y[0])+mul(x[1],y[1]);}return[v,z]}}
const num=(x)=>(r,f)=>[(r+f?0n:BigInt(x)*unit),0n];
const deriv=(x,i,j)=>(r,f)=>{let v=x(r+i,f+j),m=1;for(let k=1;k<=i;k++)m*=r+k;for(let k=1;k<=j;k++)m*=f+k;return v.map(z=>z*BigInt(m))};
const saved=(x,onlyBar=false)=>(r,f)=>[en(x.reference[r+','+f]),onlyBar?0n:en(x.difference[r+','+f])];
const sum=(...a)=>a.reduce(add),prod=(...a)=>a.reduce(product),times2=x=>product(num(2),x);
let x=saved(p.phase.x),y=saved(p.phase.y),q=saved(p.phase.Q),t=saved(p.phase.T),w=p.correction.w.map(v=>saved(v,true)),c=Object.fromEntries(Object.entries(p.forcing.operator).filter(([k,v])=>v.normalization).map(([k,v])=>[k,saved(v)]));
let kap=prod(saved(p.complete_background_difference_jets.eta),saved(p.complete_background_difference_jets.eta),saved(p.complete_background_difference_jets.K));
let H=[[x,prod(y,t)],[y,x]],hd=prod(q,t,y),off=prod(q,x),HD=[[hd,prod(off,t)],[off,hd]],D=z=>sum(deriv(z,1,0),prod(c.d,deriv(z,0,1)));
let tr=[],local=[];for(let j=0;j<2;j++){let out=num(0);for(let k=0;k<2;k++){let z=w[k];out=sum(out,times2(prod(HD[j][k],D(z))),times2(prod(kap,H[j][k],deriv(z,0,1))),prod(sum(D(HD[j][k]),prod(kap,deriv(H[j][k],0,1)),prod(c.T0,HD[j][k])),z));}tr.push(out);
let z=w[j];local.push(sum(deriv(z,2,0),times2(prod(c.d,deriv(z,1,1))),prod(c.c2,deriv(z,0,2)),prod(c.c1,deriv(z,0,1)),prod(c.T0,deriv(z,1,0)),prod(c.V0,z),prod(c.vartheta,q,j? w[0]:prod(t,w[1]))))}
function up(x){let n=ceilDiv(x,10n**57n);return n/10n**15n+'.'+String(n%10n**15n).padStart(15,'0')}

const get=(a,i=0,j=0)=>{let v=a(i,j);return v[0]+v[1]},div=(x,y)=>ceilDiv(x*unit,y),half=x=>ceilDiv(x,2n);
function lower(s){let v=s.replace(/^\[|\]$/g,'').split(' +/- '); if(v.length!=2)throw Error(s);return dec(v[0])-1n-dec(v[1]);}
function ratio(s){let [a,b]=s.split('/').map(BigInt);return [a*unit/b,ceilDiv(a*unit,b)]}
const L=(ratio(p.interval[1])[1]-ratio(p.interval[0])[0]);
const h=ratio(p.exact_min_root_distance)[0],end=h+ratio(p.interval[1])[0]-ratio(p.interval[0])[1];
const amag=lower(p.phase.A_gap_actual.ball),mugap=lower(p.forcing.mu_gap_actual.ball);
const a=dec('2.113'), e=dec('.007970'), b=dec('.003384'), tau=e*a/unit, T=end*(a*a/unit)/unit;
if(T<=dec('.00028320') || a*a*a>amag*unit*unit || e*e>end*unit || b*b>h*unit || tau==0n || T==0n)throw Error('gaps');
const DG=tr.map((z,j)=>z(0,0)[1]+saved(p.forcing.complete_unnormalized_leading_difference[j])(0,0)[0]);
const apply=(M,z)=>M.map(row=>row.reduce((v,x,i)=>v+mul(get(saved(x)),z[i]),0n));
const fa=apply(p.forcing.leading_inverse,DG.map(z=>div(z,mugap))).reverse();
const C=mul(get(q),get(x)+mul(get(saved(p.phase.tau)),get(y)));
const D1=get(saved(p.complete_background_difference_jets.d),0,1);
if(mul(D1,L)>dec('.00001'))throw Error('characteristics');
const strip=unit*5n/2048n,width=unit*3n/1024n;
if(div(strip,unit-mul(D1,L))>=width)throw Error('forcing strip');

const ap=(v,i=0,j=0)=>get(saved(v),i,j);
const plus=(a,b)=>a.map((x,i)=>x+b[i]);
const vmul=(u,z)=>u.map(row=>row.reduce((v,x,j)=>v+mul(x,z[j]),0n));
const vscale=(u,z)=>z.map(x=>mul(x,u));
const g0=DG,gx=tr.map((z,j)=>z(0,1)[1]+saved(p.forcing.complete_unnormalized_leading_difference[j])(0,1)[0]),gr=tr.map((z,j)=>z(1,0)[1]+saved(p.forcing.complete_unnormalized_leading_difference[j])(1,0)[0]);
const make=(m,i,j)=>m.map(row=>row.map(z=>ap(z,i,j))),lead=p.forcing.leading_matrix,inv=p.forcing.leading_inverse;
const invmu=div(unit,mugap), gg=vscale(invmu,g0);
function fd(i,j,sg){const dm=mul(ap(p.phase.mu,i,j),invmu);return plus(vmul(make(inv,i,j),gg),vmul(make(inv,0,0),vscale(invmu,plus(sg,vscale(dm,g0))))).reverse();}
const fs=fa, fr=fd(1,0,gr),fp=fd(0,1,gx);
const ell_low=ratio(p.interval[1])[0]-ratio(p.interval[0])[1],Hmax=ratio(p.exact_max_root_distance)[1],Hmin=end,hmax=Hmax-ell_low;
const K=256n,A3=dec('2.113');
function rootfloor(a){if(a==0n)return 0n;let s=1n<<BigInt(Math.ceil(a.toString(2).length/2));for(;;){let r=(s+a/s)/2n;if(r>=s)return s;s=r}}
const Qx=prod(q,x),Qy=prod(q,y),Qt=prod(q,t),avg=[0n,0n],peak=[0n,0n];
for(let k=0n;k<K;k++){
 const h0=h+ell_low*k/K, zmax=ceilDiv(L*(k+1n),K);
 const bsqrt=rootfloor(h*unit), usqrt=rootfloor((h+zmax)*unit);
 const vv=half(mul(C,mul(zmax,fs[0])+mul(div(2n*zmax,(A3*(bsqrt+usqrt)/unit)),fs[1])));
 const z0=[vv,div(vv,mul(A3,rootfloor(h0*unit))-1n)];
 const zp=vscale(2048n*unit,z0),zpp=vscale(2n*2048n**2n*unit,z0);
 const tlo=h0*(A3*A3/unit)/unit, ti=div(unit,tlo);
 const tij=(r,j)=>r+j==0?[ti,0n]:[mul(mul(get(t,r,j),ti),ti),0n];
 const QxTi=prod(Qx,tij), matrix=(r,j)=>{
  const v=z=>get(z,r,j);return [
   [[v(c.d),v(Qt)],[v(q),v(c.d)]],
   [[0n,half(v(Qy))],[0n,half(v(QxTi))]],
   [[half(v(Qx)),half(v(Qy))],[half(v(Qy)),half(v(QxTi))]]]};
 const [C0,M0,N0]=matrix(0,0),[Cr,Mr,Nr]=matrix(1,0),[Cp,Mp,Np]=matrix(0,1);
 const sum=(...z)=>z.reduce(plus);
 const zr=sum(vmul(C0,zp),vmul(M0,z0),vmul(N0,fs));
 const zrp=sum(vmul(Cp,zp),vmul(C0,zpp),vmul(Mp,z0),vmul(M0,zp),vmul(Np,fs),vmul(N0,fp));
 const zrr=sum(vmul(Cr,zp),vmul(C0,zrp),vmul(Mr,z0),vmul(M0,zr),vmul(Nr,fs),vmul(N0,fr));
 const lj=(i,j)=>make(lead,i,j),L00=lj(0,0);
 const w0=vmul(L00,z0),wp=sum(vmul(lj(0,1),z0),vmul(L00,zp));
 const wr=sum(vmul(lj(1,0),z0),vmul(L00,zr));
 const wrp=sum(vmul(lj(1,1),z0),vmul(lj(1,0),zp),vmul(lj(0,1),zr),vmul(L00,zrp));
 const wpp=vscale(2n*unit,sum(vmul(lj(0,2),z0),vmul(lj(0,1),zp),vmul(L00,zpp.map(v=>half(v)))));
 const wrr=vscale(2n*unit,sum(vmul(lj(2,0),z0),vmul(lj(1,0),zr),vmul(L00,zrr.map(v=>half(v)))));
 const caps=sum(wrr,vscale(2n*get(c.d),wrp),vscale(get(c.c2),wpp),vscale(get(c.c1),wp),vscale(get(c.T0),wr),vscale(get(c.V0),w0),vscale(get(prod(c.vartheta,q)),[mul(get(t),w0[1]),w0[0]]));
 for(let i=0;i<2;i++){avg[i]+=caps[i];if(caps[i]>peak[i])peak[i]=caps[i]}
}
const stage=ref.budgets.find(x=>x.exact_output_phi_width=='1/512');
const R=stage.complete_Nraw_finite_and_tail_parts.strip_sup;
const fac=div(Hmax,12n*ell_low);
const newP=avg.map((a,i)=>{const s=R[i?'b':'a']['0'];return ceilDiv(a,K)+en(s.complete_original_correlated_finite_norm_sum.ball)+mul(fac,en(s.complete_full_tail.ball))+local[i](0,0)[1]});
const old=oldn.budgets.find(x=>x.exact_output_phi_width=='1/512').complete_Nraw_derivative_budgets.strip_sup;
const weighted=newP[0]+ceilDiv(newP[1],128n), oldweight=lower(old.a[0].ball)+lower(old.b[0].ball)/128n;
const rat=div(weighted,oldweight),price=mul(rat,dec('22.852382309'));
return {new_az_radial_average:avg.map(x=>up(ceilDiv(x,K))),new_az_slab_peak:peak.map(up),
 signed_leading_swapped:fs.map(up),signed_leading_r:fr.map(up),new_true_numerator_radial_average:newP.map(up),
 revised_R307:Object.fromEntries(Object.entries(prior.reordered).map(([d,r])=>[d,up(mul(rat,dec(r[2]))+dec(r[3])+dec("1e-69"))])),
 included_reference_tail_scalar:up(fac),local_relative:up(rat),same_original_normalized_local:up(price),
 original_whole_infinite:up(price+dec('.01295726')+dec('1e-69'))};};
console.log(JSON.stringify(bound(src.payload,ref.payload,full.payload,fees)));
