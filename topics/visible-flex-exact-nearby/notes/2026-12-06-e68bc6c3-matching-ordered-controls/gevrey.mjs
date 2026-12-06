import fs from 'node:fs';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
const upstream=fs.readFileSync(new URL('../2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.js',import.meta.url),'utf8');
assert.equal(crypto.createHash('sha256').update(upstream).digest('hex'),'6546ed0c4c59f44d5e981f5340bcd41790b00cd66ab01785121a4144983c059e');
// Retain precisely the original meridian and first-jet ODE. Skip the separate
// waist, shape, injectivity, focus and polar certificates.
let core=upstream.slice(0,upstream.indexOf('function kernel'))+
 upstream.slice(upstream.indexOf('const waistFloor'),upstream.indexOf('  let dist=mul(dx,ss)'));
function change(old,next){if(core.split(old).length!==2)throw Error('ambiguous observer hook '+old);core=core.replace(old,next);}
change('for(let i=0;i<N;i++){','let geom={max0:zero,max1:zero,maxV:zero,first:zero,second:zero,switch:zero};\nfor(let i=0;i<N;i++){');
change('  if(i+1===im)G=hi(mul(G,n));','  const beforeSwitch=G;\n  if(i+1===im){geom.switch=hi(n);G=hi(mul(G,n));}');
core+=" const early=i<im;\n const m0=early?wm:U, m1=div(early?beforeSwitch:G,mul(rat(2),w));\n const velocity=mul(ss,z), adv=early?mul(velocity,n):velocity, reactionZ=early?pow(n,2):one;\n const qlog=early?neg(sub(sub(sub(div(one,mul(rat(2),x1)),div(mul(rat(3),x2),mul(rat(2),q))),mul(rat(2),b)),mul(rat(2),b2))):\n   sub(sub(sub(div(one,mul(rat(2),x0)),div(mul(rat(3),pow(x0,2)),mul(rat(2),hi(q)))),mul(rat(2),lo(b))),mul(rat(2),lo(b2)));\n const A2=max(one,pow(m0,2)),Z=pos(qlog);\n const L=add(add(Z,mul(b,add(one,mul(rat(9),mul(reactionZ,A2))))),mul(adv,add(rat(8),mul(rat(3),m1))));\n const L2=add(mul(velocity,add(rat(15),mul(rat(2),m1))),mul(rat(2),mul(b,add(one,mul(rat(3),A2)))));\n geom.first=hi(add(geom.first,mul(dx,L)));\n if(!early)geom.second=hi(add(geom.second,mul(dx,L2)));\n geom.max0=max(geom.max0,m0);geom.max1=max(geom.max1,m1);geom.maxV=max(geom.maxV,wm);\n}\nreturn Object.fromEntries(Object.entries(geom).map(([k,v])=>[k,String(v[1])]));\n";
const values=Function(core)(),D=10n**90n;
const upper=(k,n,d)=>assert(BigInt(values[k])*BigInt(d)<BigInt(n)*D);
upper('max0',1751,1000);upper('max1',57430,1000);upper('maxV',2469,1000);
upper('first',20289,1000);upper('second',12817,1000);upper('switch',1408,1000);
const ceil=(a,b)=>(a+b-1n)/b;
function expUpper(p,q){let z=D,t=D;for(let i=1n;i<=110n;i++){t=ceil(t*p,q*i);z+=t;}
 return z+ceil(t*p,111n*q-p);}
assert(expUpper(20289n,1000n)<650000000n*D);
assert(expUpper(12817n,1000n)<370000n*D);
const B=4000000000n*1408n*650000000n/1000n,P=2n*B*370000n;
assert(3n*P<10n**25n&&4n*31500n**2n<4000000000n);
console.log(JSON.stringify({scale:String(D),values,upperB:String(B),upperP:String(P),reciprocalUpper:'1e25',fourierRate:'0.0000000000002'}));
