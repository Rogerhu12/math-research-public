import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

function readChecked(name, sha) {
  const buf=readFileSync(new URL(name,import.meta.url));
  const actual=createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex');
  if(actual!==sha) throw Error('different source '+name);
  return buf.toString();
}
const algebra=readChecked('2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9');
const four=readChecked('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const forced=readChecked('2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs','ff2804e50887f3438575510a05ac57cdfaa7b84d');
function part(s,a,b) {
  const start=s.indexOf(a),end=s.indexOf(b,start);
  if(start<0||end<=start)throw Error('missing pinned expression '+a);
  return s.slice(start,end);
}
const A=Function(algebra.replaceAll('export ','')+';return {I,add,sub,mul,div,sq,sqrt,exp,log,toFloat};')();
const incoming=Function('four','A','part',part(forced,'const pre=part','const incoming=form(true)')+';return form(true);')(four,A,part);
let gates=0;
function check(v,m) {if(!v)throw Error(m);gates++;}
for(const side of [0,1]){
  const x=incoming(side,114688,354);
  for(const [key,bound] of [['eta','1.28e13'],['kap','3.17e10'],['cut','2.16e8']])
    check(x[key][1]<A.I(bound)[0],key);
}
function positive(x) {
  const [main,exp='0']=String(x).toLowerCase().split('e');
  const [q,r='']=main.split('.');
  const n=BigInt(q+r),k=Number(exp)-r.length;
  return k<0?[n,10n**BigInt(-k)]:[n*10n**BigInt(k),1n];
}
function add(a,b){return [a[0]*b[1]+b[0]*a[1],a[1]*b[1]];}
function sub(a,b){return [a[0]*b[1]-b[0]*a[1],a[1]*b[1]];}
function mul(a,b){return [a[0]*b[0],a[1]*b[1]];}
function div(a,b){return [a[0]*b[1],a[1]*b[0]];}
function pow(a,n){return [a[0]**BigInt(n),a[1]**BigInt(n)];}
function times(...v){return v.map(x=>Array.isArray(x)?x:positive(x)).reduce(mul);}
function plus(...v){return v.map(x=>Array.isArray(x)?x:positive(x)).reduce(add);}
function below(a,b,tag){b=Array.isArray(b)?b:positive(b);check(a[0]*b[1]<b[0]*a[1],tag);}
function norm2(...v){return plus(...v.map(x=>pow(Array.isArray(x)?x:positive(x),2)));}
const J=positive('3e13'),one=positive(1),N=add(J,one),s=div(one,N),l=positive('1e-9'),M=positive('.000167703350');
below(N,pow(times(401,'.44'),6),'slow coefficient');
below(s,'.00075','shift');
const g=times(3,401,3),gp=times(401,3,plus(30000,times(9,J)));
const base=add(div(one,l),div(l,positive(3)));
const tent=(v,vp)=>add(mul(base,pow(v,2)),times(5,pow(l,2),pow(vp,2)));
const Tin2=tent(g,gp),Tout2=tent(one,times('1.5',N));
const pe2=div(times(2,pow(positive(1034),2),Tin2,Tout2),positive('.14'));
const he2=plus(times('3.4',pow(times(3,401),2)),div(pow(times(401,plus(30000,times(9,J))),2),positive('.14')));
below(plus(pe2,he2),pow(positive('5e17'),2),'both complete physical cap data');
below(norm2('1143.018','5649.542'),pow(positive(5800),2),'arbitrary height read');
const tau=positive('1.561'),tr=times(5800,'5e17'),pp=positive('40000');
below(norm2(times(82,'1.94'),times(82,'1.94',200),plus(189,times(200,plus(times('6.11','1.94'),'.026')))),pow(pp,2),'each bulk physical parameter impulse');
const parameter=times(5800,plus(times('5.74','1.28e13'),times(tau,pp)));
const cut=times(5800,2,'5.74','2.16e8'),point=times(6,'5649.542');
const deriv=times(3,'5.74',50000),f1=times(20000,plus(1,deriv)),yp=times(82,f1);
below(norm2(yp,times(deriv,yp),plus(20000,times(deriv,f1,'7.10'))),pow(positive('1.25e18'),2),'phase physical impulse');
const phase=times(tau,5800,'1.25e18');
const hr=positive('3.3e21'),hl=positive('1.2e22');
below(norm2(tr,parameter,parameter,parameter),pow(hr,2),'joint actual input heights');
below(norm2(tr,cut,point,phase),pow(hl,2),'joint actual testing heights');
const t=times(115,M),theta=plus('.005998749','.000005317');
const e=x=>div(one,sub(one,x)); // exp(x)<=1/(1-x), 0<=x<1.
function factorial(n){let f=1n;for(let i=2n;i<=BigInt(n);i++)f*=i;return [f,1n];}
const factor=div(times(hl,hr,3090),pow(positive(115),2));
function error(f,x,k){return div(times(f,pow(x,k+1),e(x)),factorial(k+1));}
for(const [k,v] of [[16,'.19'],[18,'2.1e-7'],[20,'1.9e-13'],[22,'1.4e-19'],[24,'9e-26'],[30,'9e-45']])
  below(error(factor,t,k),v,'entire bordered direct '+k);
for(const [k,v] of [[1,'.0561'],[3,'1.7e-7'],[5,'2.1e-13'],[8,'9e-23']])
  below(error(positive('3089.379'),theta,k),v,'full endpoint impulse '+k);
console.log(JSON.stringify({gates,appliesTo:'physical pressure-to-height and the unreduced 61385 trace plus three physical ports only; exact exterior feedback retained'}));
