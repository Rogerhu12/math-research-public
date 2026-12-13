'use strict';
// Run in Node. The neighboring script supplies the old radial constants only.
const path = require('node:path');
const source = require('node:fs').readFileSync(path.join(__dirname,
    'r940_certify_a_common_jacobi_solution_for_the_two_mirror_arcs.js'),'utf8');
const data = name => JSON.parse(source.match(new RegExp('const '+name+'=(\\[.*?\\]);'))[1]);
const control=data('control'), piv=data('piv');
function check(ok){if(!ok)throw Error('bound')}
const {abs,max,min}=Math;
const iv=(x,y=x)=>[x-(1+abs(x))*1e-13,y+(1+abs(y))*1e-13];
const I=x=>Array.isArray(x)?x:iv(x);
const add=(x,y)=>iv(I(x)[0]+I(y)[0],I(x)[1]+I(y)[1]);
const neg=x=>[-I(x)[1],-I(x)[0]];
const sub=(x,y)=>add(x,neg(y));
function mul(x,y,...rest){
 const [a,b]=I(x),[c,d]=I(y);
 const r=iv(min(a*c,a*d,b*c,b*d),max(a*c,a*d,b*c,b*d));
 return rest.length?rest.reduce((v,w)=>mul(v,w),r):r
}
function div(x,y){const [a,b]=I(y);check(a>0);return mul(x,iv(1/b,1/a))}
const sq=x=>mul(x,x);
function sqrt(x){
 const [a,b]=I(x),u=iv(Math.sqrt(a),Math.sqrt(b));
 check(u[0]>0&&sq([u[0]-1e-10,u[0]-1e-10])[1]<a&&sq([u[1]+1e-10,u[1]+1e-10])[0]>b);
 return iv(u[0]-1e-10,u[1]+1e-10);
}
const halfpi=iv(1.57079632679489,1.57079632679490);
function trig(t,d){
 check(max(...I(t).map(abs))<1.8);
 let a=d?t:1,b=a;
 for(let i=1;i<=18;i++){
   a=div(neg(mul(a,t,t)),(2*i+d)*(2*i+d-1));b=add(b,a)
 }
 return add(b,iv(-1e-20,1e-20))
}
function logRatio(y,x){
 let z=div(sub(y,x),add(y,x)),z2=sq(z),u=z,p=z;
 check(max(...z.map(abs))<.61);
 for(let i=1;i<=72;i++){u=mul(u,z2);p=add(p,div(u,2*i+1))}
 return add(mul(2,p),iv(-1e-22,1e-22))
}
function old(i){return piv.includes(i)?iv(control[i]-.00004,control[i]+.00004):iv(control[i])}
let R=0,p=1;
for(let i=0;i<=21;i++){
 let k=sqrt(old(3*i+2)),x=mul(k,i===21?.0285:.057),c=trig(x,0),s=trig(x,1);
 [R,p]=[add(mul(R,c),div(mul(p,s),k)),sub(mul(p,c),mul(k,R,s))]
}
let K=old(65),q=j=>sqrt(add(sq(p),sq(div(mul(R,K),old(j)))));
const qx=q(63),qy=q(64);
console.log({R,p,K,qx,qy});
const inside=(x,a,b)=>x[0]>a&&x[1]<b;
check(inside(R,1.05894,1.05900)&&inside(p,.06621,.06627)&&inside(K,.00709,.00710));
check(inside(qx,2.19595,2.19607)&&inside(qy,.44855,.44860));

const knots=[1/3.25,.38,1.4,2.65,4.2,5.5,1/.15],speeds=[9,18,14,11,9.5,8];
const M=3.25;
for(let j=0;j<6;j++){
 const w=iv(knots[j]-1e-12,knots[j+1]+1e-12);
 const n=div(sqrt(sub(div(1,sq(w)),sq(p))),R);
 check(n[1]<M);
 // The quadratic in n is concave. Use the smaller endpoint value.
 const b=x=>mul(sub(M,x),sub(x,div(K,M)))[0];
 const low=mul(sq(R),sub(1,sq(mul(p,w))),min(...n.map(b)))[0];
 check(low>sq(mul(p,speeds[j]))[1]);
}
let hi=3.25,lo=.15,w0=div(1,hi),w1=div(1,lo),X=div(1,qx),Y=div(1,qy);
check(inside(X,.38,1.4)&&inside(Y,1.4,2.65));
let segments=[
 [X,.38,-18],[.38,w0,-9],null,
 [w0,.38,9],[.38,1.4,18],[1.4,2.65,14],[2.65,4.2,11],[4.2,5.5,9.5],[5.5,w1,8],null,
 [w1,5.5,-8],[5.5,4.2,-9.5],[4.2,2.65,-11],[2.65,Y,-14]
];
let length=halfpi,turn=halfpi;
for(let arc of segments){
 if(!arc)continue;
 let [x,y,s]=arc;
 length=sub(length,mul(sub(y,x),1/s));let angle=mul(logRatio(y,x),1/s);
 arc.push(angle);turn=sub(turn,angle)
}
let H=div(sub(turn,mul(lo,length)),hi-lo),L=sub(length,H);
check(inside(H,.35992,.35993)&&inside(L,.16743,.16746));
segments[2]=[w0,w0,0,mul(H,hi)];segments[9]=[w1,w1,0,mul(L,lo)];
let u=0,A=0,B=0;
for(let [x,y,s,h] of segments){
 let v=add(u,h),a=sub(mul(y,trig(v,0)),mul(x,trig(u,0))),b=sub(mul(y,trig(v,1)),mul(x,trig(u,1)));
 A=add(A,div(sub(mul(s,b),a),1+s*s));B=add(B,div(add(mul(s,a),b),1+s*s));u=v;
}
let gap=mul(R,sub(A,B));
console.log({H,L,A:mul(R,A),B:mul(R,B),gap});
check(gap[0]>.9845 && inside(mul(R,A),1.46250,1.46319) && inside(mul(R,B),.47732,.47799));
