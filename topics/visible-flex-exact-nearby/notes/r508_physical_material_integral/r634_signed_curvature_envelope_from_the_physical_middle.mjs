import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {I,U,Z,add,sub,mul,div,sym,neg,toFloat,exp,sqrt,sq,min,max} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells} from '../2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const metric=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const get=amplitudeCells(metric,2),as=v=>[I(v[0])[0],I(v[1])[1]],upper=x=>toFloat(x)[1];
const eta=I('1.337e-10'),xi=I('6e-6'),tN=6.230920331077978;
const middle=5.45176731631273;
if(process.argv[2]){
 const bytes=readFileSync(process.argv[2]);
 if(createHash('sha256').update(bytes).digest('hex')!=='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec')throw Error('wrong R628 full material table');
 const g=JSON.parse(gunzipSync(bytes));const i=2268;
 if(!(g.nodes[i]<=middle&&middle<=g.nodes[i+1]&&g.rows[i].G.amin>=.301061&&g.rows[i].G.E<=.155168))throw Error('wrong initial cell');
}
const at=get(middle,middle),km=neg(as(at.k));
const kk=add(km,mul(eta,[0n,max(-as(at.eta[1])[0],as(at.eta[1])[1])]));
const initial=add(div(I('.155168'),I('.301061')),mul(sqrt(kk),mul(I('1.975133'),I('1.000230'))));
if(initial[1]>=I('1.297')[0])throw Error('initial amplitude');
const all=[];
for(const [dir,s,t] of [[-1,4.671418214811999,5.45176731631273],[1,5.45176731631273,6.230920331111001]]){
 const rows=[];
 function cell(l,r,depth){
  const cut=()=>{if(depth>38)throw Error('unresolved radial interval');const v=(l+r)/2;cell(l,v,depth+1);cell(v,r,depth+1);};
  let a;try{a=get(l,r);}catch(e){return cut();}
  const x0=(tN-r)*2048-1e-6,x1=(tN-l)*2048+1e-6;
  const on=x0<=31&&x1>=2,edge=[2,9,23,30].some(b=>x0<=b+1&&x1>=b);
  const fees=[on?mul(xi,I('.00342')):Z,on?xi:Z,edge?mul(xi,I('24207.37')):Z];
  const absolute=(z)=>[0n,z[1]>-z[0]?z[1]:-z[0]];
  const [uu,k,kp]=[a.u,a.k,a.kp].map((z,i)=>add(as(z),sym(add(mul(absolute(as(a.eta[i])),eta),fees[i]))));
  const q=neg(k),qt=neg(kp),pos=dir<0?-qt[0]:qt[1],dt=sub(I(r),I(l));
  if(q[0]<=0n&&!(pos<=0n&&(dir<0?r<4.67143:l>6.23090)))return cut();
  if(pos>0n){
   if(r-l>2e-7 && (q[1]>mul(I('1.03'),q)[0] ||
      mul(dt,[0n,qt[1]-qt[0]])[1]>mul(I('.00006'),q)[0]))return cut();

  }
  if(uu[0]<=0n||q[1]<=0n)throw Error("invalid input interval");
  rows.push({dt,u:uu,k:q,j:qt});
 }
 const subdivisions=1024;for(let i=0;i<subdivisions;i++)cell(s+(t-s)*i/subdivisions,s+(t-s)*(i+1)/subdivisions,0);
 all.push(bound(dir,rows));
}


function bound(dir,rows){
 const point=x=>[x,x], m0=I('1.297');
 const p0=div(U,sq(m0))[0];let p=p0,least=p,weak=Z,phase=Z,power=Z;
 for(const {dt,u,k,j} of dir<0?rows.reverse():rows){
  const n=dir<0?j[0]:-j[1],den=n<0n?k[0]:k[1];
  if(den<=0n)throw Error('adverse root variation');
  const e=div(point(n),point(den))[0],lo=2n*u[0],hi=2n*u[1];
  const f=dir<0?[[-hi,-hi],[e,lo]]:[[e,-hi],[lo,lo]];
  const h=div(dt,I(4)),growth=exp(mul(h,point(hi)));
  for(let iter=0;iter<4;iter++){
   const top=dir<0?p:sub(mul(add(U,point(p)),growth),U)[1];
   const down=f.map(([a,b])=>mul(point(min(0n,a)),point(top))[0]+b).reduce(min,0n);
   const low=p+mul(h,point(down))[0];if(low<=0n)throw Error('reciprocal envelope vanished');
   const derivative=f.map(([a,b])=>mul(point(a),point(a<0n?top:low))[0]+b).reduce(min);
   p+=mul(h,point(derivative))[0];least=min(least,min(low,p));
   const mm=div(U,point(low));
   power=add(power,mul(h,mul(u,mm)));
   phase=add(phase,mul(h,u));
   // Only the outward positive part of the real mixing is needed.
   const adverse=dir<0?max(0n,-2n*u[0]-e):max(0n,2n*u[1]-e);
   weak=add(weak,mul(h,div(point(adverse),I(2))));
  }
 }
 return {dir,cells:rows.length,maximum:upper(sqrt(div(U,point(least)))),zmin:toFloat(point(least))[0],intMu:upper(power),intU:upper(phase),mix:upper(weak)};
}
for(const a of all){
 const limits=a.dir<0?[5.769,1.044386,.174204,.802462]:[1.900,.599284,.289498,.411772];
 for(const [i,v] of [a.maximum,a.intMu,a.intU,a.mix].entries())if(!(v<limits[i]))throw Error('physical envelope gate');
}
console.log(JSON.stringify({initial:upper(initial),legs:all}));
