/* Positive radial majorant for individual weighted material derivatives. */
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

function rate(row,m,supportsShell,energy,forcing){
 const r=row.map(x=>q((x*(1+4e-14)+1e-120).toPrecision(16)));
 const [di,x,mc,baseP,baseA,V,eta,wa,wi,abU,diff,j,d,s,xj,ak]=r;
 const E=energy?q(energy):q(m===3?'2.259053e-9':'4.439324e-9'),n=q(3*m),width=sq(wa);
 const H=q('1.006e-9'),dw=add(mul(q(2),q('2.849424e-12')),mul(q(2),q('1.514'),q('2.047814e-11')),
   mul(q(2),q('.514'),q('2.436719e-12')),q('1e-20'));
 const shellFree=add(mul(j,q('1.885e-9')),mul(add(d,xj,mul(q(2),s)),H),mul(j,q(2),sq(H)),mul(j,ak,dw));
 const F=supportsShell?mx(shellFree,q(m===3?'5.59948e-9':'5.52433e-9')):shellFree;
 const raw=mul(width,di,add(F,forcing?q(forcing):0n)),ep=div(mul(width,eta),q(16)),kp=mul(width,di,q(11));
 return {n,E,wi,wa,abU,diff,j,d,s,xj,raw,ep,kp,
   az:add(baseA,mul(n,x)),ap:add(baseP,mul(n,mc)),av:mult(width,V),x,baseA};
}
function prices(data,m,expose=false,loads=null){
 const {upper,groups}=data,N=upper.length;
 const rows=upper.map((r,i)=>rate(r,m,groups[i]<=6.230920331077982-.00097656249&&groups[i+1]>=6.230920331077975-.01806640626,loads?.energy,loads?.strong[i]));
 const w=q('1e-13'),lo=(a,b)=>q(groups[b]-groups[a])-w,hi=(a,b)=>q(groups[b]-groups[a])+w;
 const n=q(3*m),E=rows[0].E,hv=q('1.000008'),ha=q('.707108');
 const basis=root(q(2*m+1)),theta=root(q(2*Array.from({length:m},(_,j)=>(3*j+3)**2).reduce((a,b)=>a+b,0)));
 let cum=[0n,0n,0n];const pref=[cum];
 for(let i=0;i<N;i++){
  const e=hi(i,i+1),r=rows[i];cum=[...cum].map((v,k)=>v+mult(e,sq([r.raw,r.ep,r.kp][k])));pref.push(cum);
 }
 function accum(a,b,k){return pref[b][k]-pref[a][k];}
 const pbound=Array(N).fill(null); const origin=Array(N).fill(null);
 for(let a=0;a<N;a++){
  let b0=0n,bt=0n,ba=0n;
  for(let b=a+1;b<=N;b++){
   const r=rows[b-1];b0=mx(b0,r.av);bt=mx(bt,r.ap);ba=mx(ba,r.az);
   const k2=add(sq(b0),sq(bt),sq(ba),accum(a,b,1),accum(a,b,2));
   const L2=add(mult(E,root(k2)),root(accum(a,b,0))),ell=lo(a,b);
   const easy=root(add(div(sq(E),ell),mul(q(2),E,L2)));
   for(let i=a;i<b;i++){
    // P(t) = mean(P) + integral of P' against a triangular kernel.
    const x=hi(a,i+1),y=hi(i,b),z=hi(a,i),v=hi(i+1,b);
    const a3=add(mul(x,x,x),mul(v,v,v)),b3=add(mul(y,y,y),mul(z,z,z));
    const lin=add(div(E,root(ell)-2n),div(mul(root(div(mx(a3,b3),q(3))),L2),ell));
    const small=easy<lin?easy:lin;
    if(pbound[i]===null||small<pbound[i]){pbound[i]=small;origin[i]=[a,b];}
   }
  }
 }
 const L2ang=mul(ha,E,root(n)),L2tt=mult(n,L2ang);
 const ks=Array.from({length:m},(_,j)=>3*j+3);
 const supA=mul(ha,E,root(q(2*ks.reduce((a,b)=>a+b,0)))),supAA=mul(ha,E,root(q(2*ks.reduce((a,b)=>a+b**3,0))));
 const supV=mul(basis,hv,E);
 const cells=rows.map((r,i)=>{
  const {wi,abU}=r,p=pbound[i],w2=sq(wi),force=add(r.raw,mul(E,root(add(sq(r.ep),sq(r.kp)))));
  const accel=add(mult(r.ap,p),mult(r.x,L2tt),mult(r.baseA,L2ang),mul(r.av,hv,E),force);
  return [supV,mul(basis,wi,p),mult(wi,supA),mul(basis,w2,add(accel,mult(abU,p))),
     mul(w2,add(mult(theta,p),mult(abU,supA))),mul(w2,add(supAA,mul(abU,basis,p)))];
 });
 if(expose)return cells.map(x=>x.map(show));
 const hiJets=cells[0].map((_,k)=>show(cells.map(v=>v[k]).reduce(mx)));
 const worst=cells[0].map((_,k)=>cells.findIndex(v=>v[k]===cells.map(a=>a[k]).reduce(mx)));
 const normalized=show(rows.reduce((s,r,i)=>mx(s,mul(r.wi,r.wi,root(q(2*m+1)),pbound[i])),0n));
 return {m,cells:N,angleCells:data.physicalAngularBoxes,domain:[groups[0],groups[N]],middleTrueJets:hiJets,
  largestAt:worst.map(i=>[groups[i],groups[i+1]]),slopeWindows:worst.map(i=>origin[i]),supAbsZtOverW2:normalized,
  metricJet:show(div(mul(q('2499.092'),E),q(16)))};
}
export function middleDirectionalRows(data,m,loads=null){return prices(data,m,true,loads);}
export function middleRadialJets(data){return [3,7].map(m=>prices(data,m));}
if(process.argv[1]?.endsWith('R539-middle-radial-jet-prices.mjs')){
 const d=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify(middleRadialJets(d),null,2));
}
