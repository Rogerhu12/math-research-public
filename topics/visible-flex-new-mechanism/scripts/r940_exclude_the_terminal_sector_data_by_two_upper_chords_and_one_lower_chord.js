'use strict';
const pi=3.141592653589793,B=2.005,b=1.002,F=2.01,L=2.946,P=1.444,H=1.9817,G=1.26,h=0.05;
const R=B+b,r=B-b,D=B*F,S=P+D+L,T=S+b*F,Mi=S-b*F,Q=pi*b,W=2*H+Q,A=W/2;
function root(x) {
  const y = Math.sqrt(x);
  if (!(y >= 0 && Math.abs(y*y-x) <= 2e-14*(1+x))) throw Error('root');
  return y;
}
function hypot(x,y,z=0) { return root(x*x+y*y+z*z); }
function trig(x,m) {
  if (!(x >= -1e-9 && x <= 5.17)) throw Error('angle');
  let a = m ? x : 1, value = a;
  for (let j=2+m;j<=36+m;j+=2) {
    a *= -x*x/(j*(j-1));
    value += a;
  }
  return value;
}
const sin = x=>trig(x,1), cos = x=>trig(x,0);


const r0=.9989,H0=H-h,a=.24,d=3.075,u=1.13,v=2.39;
const p=[3.91,4.19,4.35,4.45,4.49,4.49,4.45,4.35,4.19];
const N=512;
function side(j){
 let total=hypot(P-a,p[0]-d)+hypot(L,p[8]-j);
 for(let k=0;k<8;k++){
   const m=Math.min(p[k],p[k+1]),w=Math.abs(p[k]-p[k+1]);
   for(let l=0;l<N;l++){
     const rho=B+b*cos((m+l*w/N-H0)/b);
     total+=hypot(w,rho*F/8)/N;
   }
 }
 return total;
}
function position(t,r,z){
 const alpha=F+r/b;
 return [P+D*sin(t)/t+L*cos(t)+b*sin(alpha),
         D*(1-cos(t))/t+L*sin(t)-b*cos(alpha),z];
}
const M=[a,-b*cos((d-H0)/b),H0+b*sin((d-H0)/b)];
const norm2=a=>a.reduce((s,x)=>s+x*x,0);
const up=x=>Math.ceil(1e7*x),down=x=>Math.floor(1e7*x);
const beta=(2.4-H0)/b;
const ca=cos(1.18042/b)-cos(beta)*cos(u/b);
const ck=cos(2.28205/b)-cos(beta)*cos(v/b);
if(!(ca< -1e-6&&ck>1e-6&&side(2.4)<7.655&&side(1.45)<8.231))throw Error('paths');
function test(t,z,g,w,s,l,q){
 const A=position(t,u,z),K=position(t,v,z);
 const c=hypot(...A.map((y,i)=>(1-w)*y+w*M[i]-K[i]));
 const y=w*(1-w)*norm2(A.map((x,i)=>x-M[i]));
 const H=2*r0*sin(q/(2*r0*g));
 const bnd=c+root(g*g*((1-w)*l*l+w*s*s)-y);
 return [c,H,bnd,y];
}
const gamma=e=>root((1+e)/(1-e));
const row=([c,H,m])=>[up(c),down(H),up(m),down(H-m)];
const g=gamma(.000001),l=1.18042,q=2.28205,s=7.656;
const A1=test(G,H0,gamma(.055),.114,s,l,q);
const A2=test(G,.60,gamma(.00035),.109,8.232,hypot(u,.85),hypot(v,.85));
const w=.12,[c,Hc,m,y]=test(G,H0,g,w,s,l,q);
const Y=((Hc-c)*(Hc-c)+y)/(g*g);
const needed=[down(root((Y-(1-w)*l*l)/w)),down(root((Y-w*s*s)/(1-w))),
 down(2*r0*sin(1.49/(2*r0*g))-m)];
if(!(A1[1]>A1[2]&&A2[1]>A2[2]&&needed[2]>1000))throw Error('separation');
let delta=100,clear=100;
for(let i=0;i<=1024;i++){
 const [c,h,b,y]=test(G+.33*i/1024,H0,g,.105,s,l,q);
 clear=Math.min(clear,h-c);
 delta=Math.min(delta,(h-b)*(h+b-2*c));
}
if(!(clear>1&&delta>.02))throw Error('angle interval');
console.log(JSON.stringify({arms:[up(side(2.4)),up(side(1.45)),up(ca),down(ck)],
 high:row(A1),low:row(A2),ppm:row([c,Hc,m]),needed,angle:[down(clear),down(delta)]}));
