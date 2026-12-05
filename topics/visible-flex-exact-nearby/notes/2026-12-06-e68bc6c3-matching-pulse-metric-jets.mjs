import fs from 'node:fs';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';
const source=fs.readFileSync(new URL('../results/R395-positive-cap-budget.mjs',import.meta.url),'utf8');
const sha=crypto.createHash('sha1').update('blob '+Buffer.byteLength(source)+'\0').update(source).digest('hex');
if(sha!=='0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f')throw Error('R395 metric arithmetic changed');
const names='S,interval,rational,range,lower,upper,sub,add,mul,div,neg,square,radical,minimum,maximum,absMax,rootMetric,requireBound';
export const fixed=Function(source.slice(0,source.indexOf('function expNegativePoint'))+'return {'+names+'};')();
const {S,interval:I,rational:R,sub,add,mul,div,neg,square,minimum:min,maximum:max,absMax,rootMetric,requireBound}=fixed;
const zero=I(0),one=I(1),unit=I('0.000000000001'),e=I('.05'),del=I('.1');
const hull=(a,b)=>[min(a[0],b[0]),max(a[1],b[1])],clamp=x=>[min(S,max(0n,x[0])),min(S,max(0n,x[1]))];
const scale=(a,k)=>a.map(x=>mul(x,k)),sum=(a,b)=>a.map((x,i)=>add(x,b[i])),zerojet=()=>[zero,zero,zero,zero];
const pop=(x)=>[x[0]-unit[1],x[1]+unit[1]];
const stepa=t=>mul(mul(t,square(t)),add(10,mul(t,add(-15,mul(6,t)))));
const ramp=t=>mul(del,mul(square(square(t)),add(R(5,2),mul(t,sub(t,3)))));
function smoothDerivatives(t){const j=clamp(t),v=mul(j,sub(1,j)),d=mul(30,square(v)),dd=mul(60,mul(v,sub(1,mul(2,j))));
 let ddd=add(60,mul(360,mul(j,sub(j,1))));if(t[0]<0n||t[1]>S)ddd=hull(ddd,zero);
 return [[stepa([j[0],j[0]])[0],stepa([j[1],j[1]])[1]],d,dd,ddd];}
function floorFour(y){const w=I('.395'),t=pop(div(sub(y,I('.005')),w));
 if(t[1]<=0n)return zerojet();if(t[0]>=S)return [one,zero,zero,zero];
 const s=smoothDerivatives(t);let fac=one;return s.map(v=>{const z=div(v,fac);fac=mul(fac,w);return z;});}
// Evaluate at one midpoint and add the argument radius using the two 1-Lipschitz bounds.
function trig(z){const mid=(z[0]+z[1])/2n,rd=max(mid-z[0],z[1]-mid),x=div([mid,mid],8);
 requireBound(absMax(x)<S,'sine range');const x2=neg(square(x));let sin=x,cos=one,st=x,ct=one;
 for(let i=1;i<=13;i++){st=div(mul(st,x2),(2*i)*(2*i+1));ct=div(mul(ct,x2),(2*i-1)*(2*i));sin=add(sin,st);cos=add(cos,ct);}
 // |x|<.625 on the interval used here. Both remainders are below 1e-30.
 requireBound(absMax(x)<=I('.625')[1],'angle domain');sin=add(sin,[-2n,2n]);cos=add(cos,[-2n,2n]);
 for(let i=0;i<3;i++){const prev=sin;sin=mul(2,mul(sin,cos));cos=sub(1,mul(2,square(prev)));}
 return [add(sin,[-rd,rd]),add(cos,[-rd,rd])];}
function rampFour(x){const w=pop(x);if(w[1]<=-e[1])return zerojet();if(w[0]>=e[1])return [x,one,zero,zero];
 const t=div(add(w,e),del),j=clamp(t),s=smoothDerivatives(t);
 const evalRaw=z=>z<=-e[1]?zero:z>=e[1]?[z,z]:ramp(clamp(div(add([z,z],e),del)));
 return [[evalRaw(w[0])[0],evalRaw(w[1])[1]],s[0],div(s[1],del),div(s[2],square(del))];}
function pulse(z,base){if(z[0]>=I('3.3')[1]||!base&&z[1]<=I('-.07')[0])return zerojet();
 const [s,c]=trig(z);if(base&&z[1]<=I('1.6')[1])return [s,c,neg(s),neg(c)];
 // In every cell crossing 1.6 the ramp equals its exactly linear branch.
 if(base&&z[0]<I('1.6')[1]&&s[0]<=I('.051')[1])throw Error('subdivide the initial-pulse switch');
 let [v,d,dd,ddd]=rampFour(s);const q=[v,mul(d,c),sub(mul(dd,square(c)),mul(d,s)),
   sub(sub(mul(ddd,mul(c,square(c))),mul(3,mul(dd,mul(c,s)))),mul(d,c))];
 if(z[1]>I('3.3')[1]||!base&&z[0]<I('-.07')[0])return q.map(x=>hull(x,zero));return q;}
export function profileFour(y,t,s){const om=add(I('5.3'),mul(I('.8'),t)),c=add(I('.0196'),add(mul(I('.0377'),t),mul(I('.005'),s)));
 const a=pulse(mul(om,y),true),b=pulse(mul(om,sub(y,c)),false),f=scale(floorFour(y),I('.025'));let w=one;
 for(let j=0;j<4;j++){a[j]=mul(div(2,om),mul(w,a[j]));b[j]=mul(w,b[j]);w=mul(w,om);}return [sum(f,a),b];}
const combine=(f,a)=>sum(f[0],scale(f[1],a));
function derivatives(a,v,k){const [K,Kp,Kpp,Kppp]=k,K2=square(K);
 return [neg(mul(K,a)),neg(add(mul(Kp,a),mul(K,v))),sub(mul(sub(K2,Kpp),a),mul(2,mul(Kp,v))),
  add(mul(sub(mul(4,mul(K,Kp)),Kppp),a),mul(sub(K2,mul(3,Kpp)),v))];}
export function energies(t,s,amps,n){if(!(Number.isSafeInteger(n)&&n>0))throw Error('invalid step count');
 const h=R(72,100*n),fac=[one,h];for(let j=2;j<=4;j++)fac[j]=div(mul(fac[j-1],h),j);
 const rim=rootMetric(sub(R(2,3),R('993993685275221','10000000000000000000'))),states=amps.map(()=>rim.slice());
 for(let i=0;i<n;i++){const l=R(72*i,100*n),r=R(72*(i+1),100*n),f0=profileFour(l,t,s),fw=profileFour([l[0],r[1]],t,s);
  for(let j=0;j<amps.length;j++){const [a,v]=states[j],k0=combine(f0,amps[j]),kw=combine(fw,amps[j]),aw=add(a,mul(h,[I(-2)[0],I(2)[1]])),vw=add(v,mul(h,[I(-8)[0],I(8)[1]]));
   requireBound(aw[0]>0n&&absMax(vw)<2n*S&&absMax(mul(kw[0],aw))<8n*S,'metric continuation');
   const d=derivatives(a,v,k0),e=derivatives(aw,vw,kw);
   states[j]=[add(add(a,mul(h,v)),add(mul(fac[2],d[0]),add(mul(fac[3],d[1]),mul(fac[4],e[2])))),
              add(add(v,mul(h,d[0])),add(mul(fac[2],d[1]),add(mul(fac[3],d[2]),mul(fac[4],e[3]))))];
  }}
 return states.map(([a,v])=>add(square(v),mul(I('.025'),square(a))));}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url){
 const [t0='0',t1='0',s0='0',s1='0',lo='2.994436987',hi='2.994436995',count='3000']=process.argv.slice(2);
 const t=[I(t0)[0],I(t1)[1]],s=[I(s0)[0],I(s1)[1]],amps=[I(lo),I(hi)];
 if(t[0]<0n||t[1]>S||s[0]<-S||s[1]>S||t[0]>t[1]||s[0]>s[1]||amps[0][1]>=amps[1][0])throw Error('invalid parameter family');
 const z=energies(t,s,amps,Number(count));console.log(z.map(x=>x.map(String)));
 requireBound(z[0][1]<S&&z[1][0]>S,'energy endpoints');
}
