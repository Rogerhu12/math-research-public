/* R468 reads only the physical intake boxes of the signed R464 computation. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read=n=>readFileSync(new URL(n,import.meta.url),'utf8'),hash=s=>createHash('sha256').update(s).digest('hex');
const r464=read('./2026-12-06-e68bc6c3-amplitude-large-regular-negative-shoulder.mjs'),primary=read('./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs');
if(hash(r464)!=='d932e4e542a3a5b9f7f3872a5d62e50a402b4f83919f12026088bfbbab8e9f09'||hash(primary)!=='29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add')throw Error('source digest');
const rutil=new Function(primary.slice(0,primary.indexOf('function need(c,m)'))+';return rutil')();
const tw=new Function(rutil+';let x=roots(65536);return [x[0].map(num),x[1].map(num)];')();
const {donor,makeInput}=new Function(r464.slice(r464.indexOf('const donor='),r464.indexOf('function compute('))+';return {donor,makeInput};')();
const mesh=makeInput(donor,...tw,4096,32768,.14)[0],sha=hash(mesh);
if(sha!=='bca6043f7146490504ea6f591d4d77657ea897834b22916754068a6c548f3952')throw Error('mesh digest');
let M=0n;for(const row of mesh.trim().split('\n').slice(1))for(const key of row.split(' ').slice(2,6)){let v=BigInt(key);if(v<0n)v=-v;if(v>M)M=v;}
const ra=(p,q=1n)=>[BigInt(p),BigInt(q)];
const add=(a,b)=>[a[0]*b[1]+a[1]*b[0],a[1]*b[1]],sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],div=(a,b)=>{if(b[0]<=0n)throw Error('division');return [a[0]*b[1],a[1]*b[0]]},sq=a=>mul(a,a),less=(a,b)=>a[0]*b[1]<b[0]*a[1];
const dec=s=>{let [p,t='']=s.split('.');return ra((p||'0')+t,10n**BigInt(t.length));},one=ra(1),n=(v)=>ra(v),d=dec;
function ck(a,b,key){if(!less(a,b))throw Error(key);}
function bounds(M){
 ck(ra(M,2n**40n),d('.72322'),'initial mesh');ck(sq(d('.1664')),mul(sq(d('.14')),ra(17,12)),'initial c lower');ck(mul(sq(d('.14')),ra(17,12)),sq(d('.167')),'initial c upper');ck(d('.72322'),mul(d('4.35'),d('.1664')),'initial tangent bound');
 const t=d('.141232064418'),ux=d('.645498'),y=ra(119,600);ck(ra(5,12),sq(ux),'x0 upper');const x=add(mul(ux,add(sub(one,div(sq(t),n(2))),div(sq(sq(t)),n(24)))),mul(y,t)),ratio=div(add(one,sq(x)),ra(17,12));
 ck(ratio,d('1.020'),'integrating factor');ck(div(one,sq(d('5.52'))),sub(one,mul(sub(one,div(one,sq(d('4.35')))),d('1.020'))),'tangent majorant');ck(mul(d('.167'),d('5.52')),d('.923'),'physical ratio');
 ck(d('.57'),sub(d('.789'),mul(d('.923'),d('.237'))),'Gauss yaw');
 ck(sub(one,sq(d('.789'))),sq(d('.615')),'U horizontal');ck(sub(one,sq(d('.422'))),sq(d('.907')),'N horizontal');ck(d('.400'),sub(mul(d('.789'),d('.879')),mul(d('.615'),d('.476'))),'U projected');ck(sub(mul(d('.907'),d('.476')),mul(d('.422'),d('.879'))),d('.061'),'N projected');ck(d('.061'),mul(d('.179'),d('.400')),'convex projection');ck(d('.347'),add(mul(d('.36994'),d('.87963')),mul(d('.18538'),sub(d('.4700'),mul(d('.4'),d('.88262'))))),'distance');
 return {meshMaximumInteger:String(M),initialTangentUpper:4.35,integratingFactorUpper:1.020,stripTangentUpper:5.52,physicalShearRatioUpper:.923,gaussYawNumeratorOverQLower:.57,limitingUpperCapPlaneDistanceLower:.347};
}
console.log(JSON.stringify({meshSha256:sha,...bounds(M)}));
