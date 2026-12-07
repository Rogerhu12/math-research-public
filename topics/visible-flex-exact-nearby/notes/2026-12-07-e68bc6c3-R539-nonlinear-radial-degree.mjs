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

import {tubeWeakRemainder} from './2026-12-07-e68bc6c3-R539-true-newton-remainder.mjs';
function normalizedStrong(v,met,E,active){
 const [h,hp,ha,hss,hm,hcc]=v.map(q),[j,x,d,s,K]=met,iw=cubeRoot(sq(j)),eta=div(E,q(16)),gm=mult(q('1.234'),eta);
 const gb=active?mult(q(14),eta):0n,gk=active?mult(q('2499.092'),eta):0n;
 const p0=q('1.514'),a0=q('.514'),pd=add(mult(p0,hp),mult(a0,ha)),quad=add(sq(hp),sq(ha));
 const dw=add(mult(q(2),h),mult(q(2),pd),quad,mul(q('2.0001'),gm,add(q('2.56'),mult(q(2),pd),quad)));
 const rw=add(mult(q('1.0001'),quad),mul(q('4.0001'),gm,pd),mul(q('2.0001'),sq(gm),q('2.56')));
 const dk=add(mult(q('1.0001'),gk),mul(q('2.0001'),gm,K)),rk=mul(q('2.0001'),gm,add(mult(gm,K),gk));
 function cofactor(H,base,grad,gz){
  const d=add(mul(q('1.0001'),add(H,mult(gb,add(grad,gz)))),mul(q('2.0001'),gm,base));
  const rem=add(mul(q('2.0001'),sq(gm),base),mul(q('2.0001'),gm,add(H,mult(gb,grad))),mul(q('1.0001'),gb,gz));
  return [d,rem];
 }
 const [xc,xr]=cofactor(hss,q(22),p0,hp),[mc,mr]=cofactor(hm,q('4.5'),a0,ha),[cc,cr]=cofactor(hcc,q(34),p0,hp);
 const w0=q('4.43'),f2=add(mul(x,cr),mul(d,xr),mul(q(2),s,mr),mult(j,add(mult(xc,cc),sq(mc),mult(K,rw),mult(w0,rk),mult(dk,dw))));
 const f1=add(mult(x,cc),mult(d,xc),mul(q(2),s,mc),mult(j,add(mult(xc,cc),sq(mc),mult(K,dw),mult(w0,dk),mult(dk,dw))));
 const ew=mult(iw,dw),ej=add(mult(q('2.0001'),gm),mult(q('1.5003'),ew)),
 rj=add(mult(q('2.0001'),sq(gm)),mul(q('1.5003'),iw,rw),mult(q('1.877'),sq(ew)),mul(q('3.001'),gm,ew));
 if(ew>=q('.00004')||gm>=q('1e-6'))throw Error('Taylor margin');
 return show(add(f2,mult(ej,f1),mult(q('.0001'),rj)));
}
function scaled(a,k){return a.map(x=>show(mult(q(x),k)));}
function estimate(m,mid,outer,energy,scale,base,config={}){
 const E=q(energy),k=q(scale),middle=base.middle.map(r=>scaled(r,q(config.middleScale ?? scale))),polar=base.polar.map(d=>({jets:d.jets.map(r=>scaled(r,k)),cut:scaled(d.cut,k)}));
 const weak=tubeWeakRemainder(m,mid,outer,{energy,middle,polar}),newE=add(q(config.reference ?? (m===3?'2.259053e-9':'4.439324e-9')),mult(q(m===3?'8452.69':'7000.82'),q(weak.total)));
 const cm=mid.upper.map((r,i)=>normalizedStrong(middle[i],[r[11],r[14],r[12],r[13],Math.min(2.478,r[15])].map(up),E,mid.groups[i]<6.757&&mid.groups[i+1]>4.647));
 const cp=polar.map((d,b)=>d.jets.map(row=>normalizedStrong(row,['.156','.668','.603','.0111',b?'2.51':'.997'].map(q),E,false)));
 for(const [i,value] of Object.entries(config.extraStrong ?? {}))cm[i]=show(add(q(cm[i]),q(value)));
 const mr=middleDirectionalRows(mid,m,{strong:cm,energy});
 const pr=[false,true].map((n,b)=>polarDirectionalRows(outer,m,n,{strong:cp[b],energy,cut:weak.cap[b].rawNormalized}));
 const ratios=(a,b)=>a.map((r,i)=>r.map((x,j)=>div(q(x),q(b[i][j])-1n)));
 const max=(a)=>show(a.flat(Infinity).reduce(mx));
 return {m,energy,scale,fieldAfterInverse:show(newE),energyRatio:show(div(newE,E)),rawWeak:weak,
  forcedMiddleSup:max([cm.map(q)]),forcedCollarSup:cp.map(v=>max([v.map(q)])),
  middleJetRatio:max(ratios(mr,middle)),polarJetRatios:pr.map((d,i)=>max(ratios(d.jets,polar[i].jets))),
  polarCutRatios:pr.map((d,i)=>max(ratios([d.cut],[polar[i].cut])))};
}
export function nonlinearRadialDegree(mid,outer,choice=3,config={}){
 const base={middle:middleDirectionalRows(mid,choice),polar:[false,true].map(n=>polarDirectionalRows(outer,choice,n))};
 return estimate(choice,config.coefficients ?? mid,outer,choice===3?'3.63e-9':'7.1e-9','2',base,config);
}
if(process.argv[1]?.endsWith('R539-nonlinear-radial-degree.mjs')){
 const get=n=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+n+'-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify(nonlinearRadialDegree(get('middle-radial'),get('outer-polar')),null,2));
}
