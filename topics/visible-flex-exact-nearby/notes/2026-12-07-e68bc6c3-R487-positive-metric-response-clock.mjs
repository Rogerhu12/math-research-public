import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {I,U,Z,add,sub,mul,div,sq,scale,sqrt,exp,log,neg,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const ell=I('2.45'),uS=sqrt(sub(U,sq(I('.998')))),e4=exp(I(4)),S=log(div(add(e4,sqrt(sub(sq(e4),sq(I('.998'))))),add(U,uS)));
const prod=(...xs)=>xs.reduce(mul,U),sum=(...xs)=>xs.reduce(add,Z),sym=a=>[-abs(a),abs(a)],half=a=>scale(a,1,2);
function shape(t){const T=sub(t,S),x=div(add(T,I('2.5')),ell);
 if(x[1]<=0n||x[0]>=U[1])return [Z,Z,Z,Z];
 const et=exp(T),em=div(U,et),co=half(add(et,em)),si=half(sub(et,em)),w=div(U,sub(co,mul(uS,si))),u=mul(w,sub(mul(uS,co),si)),
  w2=sq(w),k=mul(w2,sq(I('.998'))),w21=prod(I(2),u,w2),w22=mul(sub(scale(sq(u),4),scale(k,2)),w2),
  w23=prod(w2,u,sub(scale(sq(u),8),scale(k,16)));
 let q,q1,q2,q3;
 if(x[1]<=I(1/32)[0]||x[0]>=I(31/32)[1]){
  // z=(x(1−x))^-1>=32. Each e^(4-z) z^k decreases there, k<=6.
  const E=exp(I(-28)),A=d=>{let v=E;for(let j=0;j<d;j++)v=mul(v,I(32));return v;};
  q=[0n,E[1]];q1=sym(div(A(2),ell));q2=sym(div(sum(A(4),scale(A(3),2),scale(A(2),2)),sq(ell)));
  q3=sym(div(sum(A(6),scale(A(5),6),scale(A(4),12),scale(A(3),12)),prod(ell,ell,ell)));
 }else{
  if(x[0]<=0n||x[1]>=U[0])throw Error('need a split in physical positive shape');
  const z=div(U,mul(x,sub(U,x))),r=sub(U,scale(x,2)),z2=sq(z),z3=mul(z2,z),z4=sq(z2),
   a=div(mul(r,z2),ell),b=neg(div(scale(add(z2,mul(z3,sq(r))),2),sq(ell))),
   c=div(sum(prod(I(6),z4,r,sq(r)),prod(I(12),z3,r)),prod(ell,ell,ell));
  q=exp(sub(I(4),z));q1=mul(q,a);q2=mul(q,add(sq(a),b));q3=mul(q,sum(prod(a,a,a),prod(I(3),a,b),c));
 }
 return [mul(w2,q),sum(mul(w21,q),mul(w2,q1)),sum(mul(w22,q),prod(I(2),w21,q1),mul(w2,q2)),
  sum(mul(w23,q),prod(I(3),w22,q1),prod(I(3),w21,q2),mul(w2,q3))];
}
function series(x,y,fee){const a=toFloat(x),b=toFloat(y),m=(a[0]+a[1])/2,n=(b[0]+b[1])/2;
 const err=add(add(sym(sub(x,I(m))),sym(sub(y,I(n)))),sym(fee))[1];return [m,n,0,toFloat([err,err])[1]];}
export function positiveMetricColumns(dir){
 const path=join(dir,'ritz-clock.json'),clock=JSON.parse(readFileSync(path,'utf8'));let peak=0;
 for(const r of clock){const l=I(r[0]),h=I(r[1]),d=half(sub(h,l)),v=shape(half(add(h,l))),all=shape([l[0],h[1]]),
   DS=series(v[1],mul(d,v[2]),half(mul(sq(d),sym(all[3])))),G=series(v[0],mul(d,v[1]),half(mul(sq(d),sym(all[2]))));
  r.splice(11,8,...DS,...G);peak=Math.max(peak,DS[3],G[3]);}
 writeFileSync(path,JSON.stringify(clock));console.log('POSITIVE_SHAPE_CLOCK '+JSON.stringify({cells:clock.length,peak}));
}
if(process.argv[1]?.endsWith('R487-positive-metric-response-clock.mjs'))positiveMetricColumns(process.argv[2]);