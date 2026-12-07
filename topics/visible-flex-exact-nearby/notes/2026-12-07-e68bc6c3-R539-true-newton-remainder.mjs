/* Signed full material residual after the actual R539 Newton direction. */
import {readFileSync} from 'node:fs';
const U=10n**42n,ceil=(a,b)=>(a+b-1n)/b;
function q(x){
 const [a,p='0']=String(x).toLowerCase().split('e'),[b,c='']=a.split('.');
 const n=BigInt(b+c),e=Number(p)-c.length;
 return e>=0?n*10n**BigInt(e)*U:ceil(n*U,10n**BigInt(-e));
}
const add=(...x)=>x.reduce((v,z)=>v+z,0n),mult=(a,b)=>ceil(a*b,U),mul=(...x)=>x.reduce(mult,U);
const div=(a,b)=>ceil(a*U,b),sq=a=>mult(a,a),mx=(a,b)=>a>b?a:b;
const show=x=>{const a=10n**25n,n=ceil(a*x,U);return String(n/a)+'.'+String(n%a).padStart(25,'0');};
function root(a){let l=0n,r=mx(a,U);while(l+1n<r){const t=(l+r)/2n;if(t*t>=a*U)r=t;else l=t;}return r;}


import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
const norm2=(...x)=>root(add(...x.map(sq)));
const up=x=>q((x*(1+2e-12)+1e-120).toPrecision(16));
function cubeRoot(a){let l=0n,r=mx(U,a);while(l+1n<r){const c=(l+r)/2n;if(c*c*c>=a*U*U)r=c;else l=c;}return r;}
function quote(m,mid,outer,tube=null){
 const E=tube?q(tube.energy):q(m===3?'2.259053e-9':'4.439324e-9'), eta=div(E,q(16)), gm=mult(q('1.234'),eta);
 const cm=mult(root(q(2*m+1)),q('1.000008'));
 const tRoot=q('3.461'),ampWidthRoot=q('1.454'),iw0=q('1.588'),p0=q('1.514'),a0=q('.514');
 const mesh=tube?tube.middle:middleDirectionalRows(mid,m);
 const rows=mesh.map((v,i)=>{
  const a=mid.upper[i].map(up),left=mid.groups[i],right=mid.groups[i+1];
  return {v,met:[a[11],a[14],a[12],a[13],a[7],mx(0n,a[15]<q('2.478')?a[15]:q('2.478'))],
    len:up(right-left+1e-12),active:left<6.757&&right>4.647};
 });
 const cuts=[];
 for(const n of [false,true]){
  const c=tube?tube.polar[+n]:polarDirectionalRows(outer,m,n);
  cuts.push(c.cut.map(q));for(const v of c.jets)rows.push({v,met:
   ['.156','.668','.603','.0111',n?'.207':'.200',n?'2.51':'.997'].map(q),
   len:div(q(n?'3.06':'2.4'),q(240)),active:false});
 }
 let op=0n,mass=0n,gradInt=0n,valueInt=0n,maxDw=0n;
 for(const {v,met,len,active} of rows){
  const [h,hp,ha,hss,hm,hcc]=v.map(q),[j,x,d,s,w,K]=met,iw=cubeRoot(sq(j));
  const gradChange=add(mul(q(2),p0,hp),mul(q(2),a0,ha),sq(hp),sq(ha));
  const dw=add(mult(q(2),h),gradChange,mul(q('2.00002'),gm,add(q('2.56'),gradChange)));
  maxDw=mx(maxDw,mult(dw,iw));const rel=mul(q('1.5002'),dw,iw),mb=active?mult(q(14),eta):0n;
  const transport=(H,base,b,p,diagonal)=>mult(q('1.0001'),add(mult(j,add(H,mult(mb,add(b,p)))),
       mul(q('2.00002'),gm,add(base,diagonal?j:0n)),mult(base,rel)));
  const cd=transport(hcc,d,p0,hp,true),xd=transport(hss,x,p0,hp,true),sd=transport(hm,s,a0,ha,false);
  const gap=cd>xd?cd-xd:xd-cd;
  op=mx(op,div(add(cd,xd,norm2(gap,mult(q(2),sd))),q(2)));
  const dk=active?mult(q('2499.092'),eta):0n;
  mass=mx(mass,mul(q('2.0001'),j,sq(w),add(dk,mult(K,rel))));
  const gc=active?mul(q('13.261'),q('.501'),rel,root(iw)):0n;
  const vc=active?mul(q('13.261'),w,add(mult(hp,add(d,cd)),mult(p0,cd),mult(ha,add(s,sd)),mult(a0,sd))):0n;
  const kj=add(mul(K,j,h),mul(j,add(q('2.213'),h),add(dk,mul(K,q('2.00002'),gm))),mul(K,q('2.213'),j,rel));
  const base=add(mul(q(2),add(x,d)),mul(q(4),K,j,q('2.213')));
  const val=add(vc,mul(q('1.2341'),sq(w),add(mul(q(2),add(xd,cd)),mult(q('4.0001'),kj),mul(q('2.00002'),gm,base))));
  gradInt+=mult(len,sq(gc));valueInt+=mult(len,sq(val));
 }
 if(maxDw>=q('.00004'))throw Error('W path margin');
 const first=div(mult(E,op),q(2)),second=div(mult(E,mass),q(2)),third=div(mult(eta,root(add(gradInt,valueInt))),q(2));
 // The coefficient of the all-mode density variation multiplies the test function.
 const gradI=q('17.8'),vmax=q('2.214'),shape=add(U,mul(q(6),vmax,iw0));
 const H0=add(mul(q(3),cm,iw0),mul(q('.077125'),shape));
 const HB=add(mul(q(3),add(iw0,gradI)),div(add(mul(ampWidthRoot,q('13.261'),shape),
    mul(q(6),q('1.234'),tRoot,add(mul(q('2.77'),iw0),mult(vmax,gradI)))),q(16)));
 const testG=add(H0,mult(cm,HB));
 const fourth=div(mul(sq(E),add(mult(q('5.55'),testG),mult(q('99.1'),H0))),q(2));
 // The N0 term includes only changes in 1/W or v/W; |N0|<.00001.
 const small=mul(q('.00001'),mx(q(1),tRoot),mult(E,add(mul(q(3),cm,iw0,maxDw),mul(q('.463'),iw0,add(mult(cm,E),mult(vmax,maxDw))))));
 let cap=0n,flux=0n;const capSummary=[];
 for(let b=0;b<2;b++){
  const [p,a,Y]=cuts[b],w=q(b?'.009734':'.018316'),rhow=q(b?'.635':'.999'),g=b?gm:0n;
  const factor=mul(q(m===3?'1.031':'1.073'),root(q(2*m))),A=mult(factor,Y);
  const trace=mult(q('1.000008'),E),W2=sq(w),hmax=mult(cm,E);
  const Pprime=mult(W2,add(mult(q('.366'),A),mult(q('.522'),trace),mult(q(16),g)));
  const aperture=add(q('.00131'),div(mul(q('1001.1'),A),mul(q('.633'),q('2.06'))));
  if(aperture>=q('.0029')||mult(q(1001),trace)>=q('.0001'))throw Error('complex cap slice');
  const complexFee=div(mult(q('.24'),Pprime),q(1998));
  const ht=mul(cm,p,W2),ha=mul(cm,a,W2),yc=mult(cm,Y),am=mult(cm,a);
  // The old cut's p mismatch incorporates q_m, unchanged there by the shells.
  const dD=add(mul(q('.60'),hmax),mul(q('.002'),am),mult(q('.121'),yc),mult(q(51),g));
  const ps=add(mult(q(b?'.00000722':'.0000690'),W2),ht,Pprime);
  const primitive=mul(q(2),ps,dD),drift=mult(q('.00002'),ha);
  cap+=add(complexFee,primitive,drift);
  const endpointFlux=mult(add(mult(q('.25'),ht),mult(q('.02'),ha)),mult(H0,E));
  flux+=endpointFlux;
  const rawD=add(dD,mul(q('.121'),cm,p));
  const rawCut=div(add(complexFee,primitive,mult(rawD,ht)),W2);
  capSummary.push({...(tube?{rawNormalized:show(mult(q('1.0003'),rawCut))}:{}),side:b?'north':'south',Y:show(Y),complexT:show(aperture),Pprime:show(Pprime),Cauchy:show(complexFee),primitive:show(primitive),drift:show(drift),flux:show(endpointFlux)});
 }
 const total=add(first,second,third,fourth,small,mul(q('1.00002'),add(cap,flux)));
 return {m,E:show(E),maximumRelativeWChange:show(maxDw),first:show(first),second:show(second),
 amplitudeWithoutF:show(third),unprojectedDensityVariation:show(fourth),baseDensity:show(small),cap:capSummary,total:show(total)};
}
export function tubeWeakRemainder(m,mid,outer,tube){return quote(m,mid,outer,tube);}
export function actualNewtonRemainder(mid,outer){return [3,7].map(m=>quote(m,mid,outer));}
if(process.argv[1]?.endsWith('R539-true-newton-remainder.mjs')){
 const get=n=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+n+'-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify(actualNewtonRemainder(get('middle-radial'),get('outer-polar')),null,2));
}
