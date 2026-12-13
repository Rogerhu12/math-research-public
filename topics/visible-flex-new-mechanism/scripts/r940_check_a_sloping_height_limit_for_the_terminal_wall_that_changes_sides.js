'use strict';
const pi=3.141592653589793,B=2.005,b=1.002,F=2.01,L=2.946,P=1.444,H=1.9817,G=1.26,h=0.05;
const R=B+b,r=B-b,D=B*F,S=P+D+L,T=S+b*F,Mi=S-b*F,Q=pi*b,W=2*H+Q;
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

function end(t){return [P+D*sin(t)/t+L*cos(t),D*(1-cos(t))/t+L*sin(t)]}
function place(m,t){
 let sign=1;
 if(m>S+b*t+Q) {m=2*S+Q-m;sign=-1;}
 const S1=D/t+sign*b;
 if(m>S+b*t){
   let a=(m-S)/b,[x,y]=end(t);return[x+b*sin(a),y-b*cos(a)];
 }
 let angle=Math.max(0,Math.min(t,(m-P)/S1)),d=Math.max(0,m-P-S1*t);
 return [Math.min(m,P)+S1*sin(angle)+d*cos(t),D/t-S1*cos(angle)+d*sin(t)];
}

const per=2*S+Q;
function X(m,t){
 const r=m<=S+b*t?Math.min(t,Math.max(0,(m-P)/(D/t+b))):
         m<=S+b*t+Q?(m-S)/b:Math.min(t,Math.max(0,(per-m-P)/(D/t-b)));
 const [x,y]=place(m,t);
 return {x,y,r,c:cos(r),s:sin(r)};
}

const U=W-2*h,H0=H-h,a=.24;
function central(d){
 const u=Math.max(0,Math.min(pi,(d-H0)/b)),c=-cos(u),s=sin(u);
 return {c,s,z:b*c,y:Math.min(H0,d,U-d)+b*s};
}
function one(V,A) {
 const end=A+pi/2-1,d=V*V+A*(A-2);
 if(d< -1e-10 || (V<.999999 && A>1.000001))return end;
 const z=root(Math.max(0,d));
 const x=Math.max(0,1-A+V*z),y=Math.max(0,V-(1-A)*z);
 const m=Math.min(x,y)/Math.max(x,y);
 const t=m/(1+root(1+m*m));
 let val=t,w=t;
 for(let j=3;j<=23;j+=2){w *= -t*t;val+=w/j;}
 return Math.max(end,z+(x<y?pi/2-2*val:2*val));
}

const splits=[.5,.2,.8,.1,.9,.35,.65,.05,.95];
const clocks=24,dt=(F-G)/clocks,U0=Q-b*(F-G),U1=Q;
function angles(m,capU){
 const knots=Array.from({length:clocks+1},(_,j)=>G+j*dt);
 for(const u of [(m-P-D)/b,(m-S)/b,(P+D-(per-m))/b,F+(capU-Q)/b])
     if(u>G&&u<F)knots.push(u);
 return knots.sort((u,v)=>u-v);
}
function price(points,z){
 let bound=0;
 const prev=new Float64Array(splits.length);
 for(const [C,M] of points){
    const x=C.x-M.x,y=C.y-M.y,r=z-M.z;
    const q=Math.abs(x*C.s-y*C.c),w=Math.abs(x*M.l+y*M.m+r*M.n);
    const u=hypot(x*C.c+y*C.s,r),v=hypot(y*M.n-r*M.m,r*M.l-x*M.n,x*M.m-y*M.l);
    let best=1e9;
    for(let j=0;j<splits.length;j++){
       const f=splits[j],t=one(f*u,f*q)+one((1-f)*v,(1-f)*w);
       best=Math.min(best,Math.max(prev[j],t));prev[j]=t;
    }
    bound=Math.max(bound,best);
 }
 return bound+256*dt*dt/8;
}
const Vn=128,Rn=88,An=40,zn=5;
const dv=U/Vn,nu=(U1-U0)/An;
// Work with closed intervals for both the boundary label and the contact on V.
const row=()=>new Float64Array(Vn);

function table(type,m0,m1){
 const dm=(m1-m0)/Rn;
 return Array.from({length:Rn},(_,i)=>{
   let m=m0+dm*(i+1);
   return Float64Array.from(row(),(_,j)=>{
    if(type==='middle')return Math.max(Mi-a+Math.max(0,Math.min(.82,.58*(4-m)-.23)),hypot(Mi-a,Math.max(0,dv*j-m,m-dm-dv*(j+1))));
    const delta=2*b*Math.max(0,Math.min(F,(T-L-m+dm)/R)-1.93);
    const qi=m<T-L?P+(m-P)*r/R:m-2*b*F;
    return Math.max(T-m-delta,hypot(Mi-qi,j*dv));
   });
 });
}
function acos(v){
 let x=root(Math.max(0,1+v)),y=root(Math.max(0,1-v));
 const m=Math.min(x,y)/Math.max(x,y),t=m/(1+root(1+m*m));
 let val=t,w=t;
 for(let j=3;j<=23;j+=2){w *= -t*t;val+=w/j;}
 return x<y?pi-4*val:4*val;
}
function cost(i,j,low,high){
 const outer=j<Vn/2,k=outer?j:Vn-j-1;
 const u=outer?U0+nu*i:Q-U0-nu*(i+1);
 const h0=dv*k,h1=h0+dv;
 let best=h0<=H0+1e-8?hypot(u,Math.max(0,h0-high,low-h1)):100;
 if(h1<H0-1e-8)return best;
 const c=cos(Math.max(0,h0-H0)/b),d=cos(Math.min(pi/2,(h1-H0)/b));
 const N=64;
 for(let r=0;r<N;r++){
    const w=cos((1-(r+1)/N)*u/b);
    best=Math.min(best,hypot(u*r/N,H0-high)+b*acos(Math.max(c*w,d*w)));
 }
 return best;
}
function wall(m,t){const w=X(m,t);return {x:w.x,y:w.y,z:0,l:w.s,m:-w.c,n:0};}
const down=x=>Math.floor(x*1e6);
// The last two rows split at the start of the terminal straight.
function certify(type,m0,m1){
 const dm=(m1-m0)/Rn,depth=type==='middle'?zn:1;
 const side=table(type,m0,m1);
 let best=[100],raw=100;
 for(let i=0;i<An;i++){
  const u=U0+(i+.5)*nu;
  const ymax=1.92+u+nu/2-Q;
  const cols=Array.from({length:depth},(_,j)=>Float64Array.from(row(),(_,k)=>
    cost(i,k,ymax*j/depth,ymax*(j+1)/depth)));
  for(let j=0;j<Rn;j++){
   const m=m0+(j+.5)*dm;
   const d=central(m),M={x:a,y:d.z,z:d.y,l:0,m:d.c,n:d.s};
   const marker=type==='outer'?m:0;
   const points=angles(marker,u).map(t=>[X(T+u,t),type==='middle'?M:wall(marker,t)]);
   let left=depth>1?price(points,0):0;
   for(let l=0;l<depth;l++){
    const right=price(points,ymax*(l+1)/depth);
    let val=100,k0;
    for(let k=0;k<Vn;k++){
       if(type==='middle'&&k>=Vn/2)continue;
       if(type==='outer'&&m0>=T-L-1e-8&&k<Vn/2&&(k+1)*dv<H0-1e-8)continue;
       const t=cols[l][k]+side[j][k];
       if(!(t>0&&t<100))throw Error('length');
       if(t<val){val=t;k0=k;}
    }
    const target=Math.max(left,right),gap=val-target-nu-dm;
    if(!(gap>.003))throw Error([type,m,u,gap]);
    if(gap<best[0])best=[gap,u,m,l,k0,val,target];
    raw=Math.min(raw,val-target);
    left=right;
   }
  }
 }
 return [down(best[0]),down(raw),...best.slice(1,3).map(down),best[3],best[4]];
}
const tests=[['middle',0,U],['outer',P,T-L],['outer',T-L,T]].map(p=>certify(...p));

function lead(){
 let low=100,dz=(Q-U0)/256;
 for(let i=0;i<256;i++){
   const u=U0+(i+.5)*dz;
   const p=price(angles(0,u).map(t=>[X(T+u,t),{x:P,y:-b,z:0,m:1,n:0,l:0}]),1.92);
   low=Math.min(low,Mi-P+1.12+Q/2-p-dz);
 }
 if(!(low>.003))throw Error('outer lead');
 return down(low);
}
function sphere(){
 const e=.0049,g=root((1+e)/(1-e)),r0=.9989;
 const c=cos(.474/b)*cos(.366/b)-cos((.60502-hypot(.0117,.009))/b);
 const h=2*r0*sin(.4857/(2*r0*g));
 const gap=hypot(h,.375)-.60502*g;
 if(!(c>1e-7&&gap>1e-5))throw Error('sphere');
 return [Math.floor(1e8*c),Math.floor(1e8*gap)];
}
console.log(JSON.stringify({tests,lead:lead(),sphere:sphere()}));
