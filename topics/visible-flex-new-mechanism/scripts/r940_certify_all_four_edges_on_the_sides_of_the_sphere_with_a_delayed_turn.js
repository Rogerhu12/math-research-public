'use strict';
const pi=3.141592653589793,B=2.015,b=1.005,F=1.95,L=3.35,P=1.4,H=1.7,h=0.05;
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

function radius(v){return B+b*cos(Math.max(0,Math.min(pi,(v-H)/b)))}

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


const move=2.20,lead=P-a;
function info(type) {
 const outer=type!==2;
 return {s:type===0?lead:L,E:type===0?L:lead,
         rho:outer?R:r,sign:outer?1:-1,
         sm:type===0?lead:L-move,sM:type===0?lead+move:L};
}
function priceAt(type,m,d,theta,f){
 const {rho,sign}=info(type);
 const c=cos(theta),s=sin(theta),M=central(d);
 const x=m-rho*(theta-s)-f*(1-c),z=rho*(1-c)+f*s-sign*(M.z+b),y=-M.y;
 const A=Math.abs(x*s-z*c),V=hypot(x*c+z*s,y);
 const B=Math.abs(sign*z*M.c+y*M.s),Y=hypot(x,z*M.s-sign*y*M.c);
 return splits.map(t=>one(t*V,t*A)+one((1-t)*Y,(1-t)*B));
}
function priceMax(type,m,d){
 const {rho,sm,sM}=info(type);
 let o=0;
 for(let j=0;j<=12;j++){
  let s=sm+move*j/12,t=Math.max(0,Math.min(F,(m-s)/rho)),f=Math.max(0,m-s-F*rho);
  o=Math.max(o,Math.min(...priceAt(type,m,d,t,f)))
 }
 return o;
}
// Fixed material arclengths on the equator and lower sums on the turn.
const n = 4096, step = (W-2*h)/n;
const radii = Array.from({length:n+1},(_,i)=>radius(h+i*step));

const alphas=[];
function prepare(q,t=radii[q]) {
 const G=new Float64Array(q+1);
 let slope=0;
 for(let j=q;j>=1;j--){
  slope=Math.max(slope,root(Math.max(0,1-(t/radii[j])**2)));
  G[j-1]=G[j]+step*slope;
 }
 alphas.push({G,t,q});
}
for(let q=Math.floor(H0/step);q*step<U-H0;q+=4)prepare(q);
prepare(n);
for(let j=1;j<=24;j++)prepare(n,r*(1-j/24));
const scale=[1,.94,.83,.75,.66,.5,.4,.3,.2,.1,.97,.90,.80,.72,.6,.55,.98,.96,.92,.88,.85,.77,.7,.63,.58,.46,.35,.25,.15,.05,0];
const active=Array.from({length:n+1},(_,j)=>{
 let lo=0;while(alphas[lo].q<j)lo++;
 const cand=scale.map(v=>{let k=lo;while(k+1<alphas.length&&alphas[k].t>v*radii[j])k++;
 return k;});
 return [...new Set(cand)];
});
const legs=new Map();
function leg(length,d){
 if(!legs.has(length))legs.set(length,new Map());
 const row=legs.get(length);
 if(row.has(d))return row.get(d);
 const mem=new Float64Array(alphas.length).fill(NaN);
 const loc=new Uint16Array(alphas.length);
 function f(k,end){
   if(loc[k]>end)return alphas[k].G[end]+hypot(length,end*step-d)-step;
   if(mem[k]===mem[k])return mem[k];
   const {G,q}=alphas[k];
   if(length===0){if(d!==0)throw Error('zero leg');return mem[k]=G[0];}
   function val(i){return G[i]+hypot(length,i*step-d);}
   let a=0,b=q;
   while(a+1<b){
    const m=(a+b)>>1;
    if(val(m)<val(m+1))b=m;else a=m;
   }
   const i=val(a)<val(b)?a:b,v=val(i);
   if((i>0&&val(i-1)<v-1e-10)||(i<q&&val(i+1)<v-1e-10))throw Error('not convex');
   loc[k]=i;mem[k]=v-step;
   return i>end?G[end]+hypot(length,end*step-d)-step:v-step;
 }
 row.set(d,f);return f;
}
let scans=0;
function side(s,d,f,e,omega,bound,first=0){
 const g=leg(s,d),h=leg(f<.00001?0:f,e);
 function visit(i,j){
   scans++;
   let l=hypot(s+f+omega*radii[j],Math.max(Math.abs(d-e),2*i*step-d-e));
   if(l>=bound)return l;
   for(const k of active[j]){
    const a=alphas[k];
    l=Math.max(l,a.t*omega+g(k,j)+h(k,j)-2*a.G[i]);
    if(l>=bound)return l;
   }
   if(j===i+1)return l;
   const m=(i+j)>>1;
   return Math.min(visit(i,m),visit(m,j));
 }
 return visit(first,n);
}
function lower(type,m,d,bound){
 if(type===3)return side(lead,m,L,d,F,bound);
 const {s,rho}=info(type);
 if(m<=s||type===2)return hypot(m,d);
 return side(s,d,Math.max(0,m-s-F*rho),0,Math.min(F,(m-s)/rho),bound);
}

function sideV(t,d,e){
 let M=central(d),V=central(e);
 const x=P+t+B*sin(F)+(L-t)*cos(F)-V.z*sin(F)-a,y=B*(1-cos(F))+(L-t)*sin(F)+V.z*cos(F)-M.z,z=V.y-M.y;
 const q=Math.abs(-x*V.c*sin(F)+y*V.c*cos(F)+z*V.s),w=Math.abs(y*M.c+z*M.s);
 const h0=x*cos(F)+y*sin(F),h1=-x*sin(F)+y*cos(F);
 const u=hypot(h0,h1*V.s-z*V.c),v=hypot(x,y*M.s-z*M.c);
 return splits.map(f=>one(f*u,f*q)+one((1-f)*v,(1-f)*w));
}

function row(type){
 const {s,E,rho,sm,sM}=info(type);
 const tEnd=s+rho*F,cache=new Map();
 let least=[100],visits=0,leaves=0,nodes=0,samples=0;
 function cell(m,d){
   if(!cache.has(m))cache.set(m,new Map());
   const table=cache.get(m);
   if(!table.has(d)){
     const q=type===3?Math.max(Math.min(...sideV(move,m,d)),Math.min(...sideV(0,m,d))):priceMax(type,m,d);
     const base=lower(type,m,d,q+.10);
     const lo=Math.min(F,Math.max(0,(m-sM)/rho)),hi=Math.min(F,Math.max(0,(m-sm)/rho));
     nodes++;
     const data=new Map();
     function sample(mode,w){
       const tag=mode===2?w:mode+2;
       if(!data.has(tag)){
        samples++;
        const r=type===3?sideV(mode*move,m,d):
          mode===2?priceAt(type,m,d,lo+w*(hi-lo),0):
          priceAt(type,m,d,F,Math.max(0,m-F*rho-(mode?sm:sM)));
        data.set(tag,r.map(v=>base-v));
       }
       return data.get(tag);
     }
     table.set(d,{sample,lo,hi});
   }
   return table.get(d);
 }
 function bisect(m0,m1,d0,d1,mode,w0=0,w1=0,depth=0){
  visits++;
  const dx=m1-m0,dy=d1-d0,dw=w1-w0;
  const yerr=19*dy*dy/8;
  let xerr=(type===3?19:type===2?18:3)*dx*dx/8;
  if(type!==3){
    if(m1<=s||type===2)xerr+=dx*dx/(8*sm);
    else{
      const len=m0>=tEnd?m0-tEnd:m0-s;
      xerr+=len>1e-8?Math.min(dx/2,.39*dx*dx/(8*len)):dx/2;
    }
  }
  let span=0;
  const y=new Float64Array(splits.length).fill(100);
  for(const m of [m0,m1])for(const d of [d0,d1]){
    const c=cell(m,d);span=Math.max(span,c.hi-c.lo);
    for(const w of (mode===2?[w0,w1]:[0])){
      const val=c.sample(mode,w);
      for(let k=0;k<y.length;k++)y[k]=Math.min(y[k],val[k]);
    }
  }
  const terr=30*span*span*dw*dw/8;
  const gap=Math.max(...y)-xerr-yerr-terr;
  if(gap>.0017){
    leaves++;if(gap<least[0])least=[gap,m0,d0,mode,w0];return;
  }
  if(depth>=34||Math.max(xerr,yerr,terr)<.00002)throw Error([type,m0,m1,d0,d1,mode,w0,w1,depth,gap,xerr,yerr,terr,visits,nodes,samples]);
  if(yerr>=xerr&&yerr>=terr){
     const d=(d0+d1)/2;
     bisect(m0,m1,d0,d,mode,w0,w1,depth+1);bisect(m0,m1,d,d1,mode,w0,w1,depth+1);
  }else if(xerr>=terr){
     const m=(m0+m1)/2;
     bisect(m0,m,d0,d1,mode,w0,w1,depth+1);bisect(m,m1,d0,d1,mode,w0,w1,depth+1);
  }else{
     const w=(w0+w1)/2;
     bisect(m0,m1,d0,d1,mode,w0,w,depth+1);bisect(m0,m1,d0,d1,mode,w,w1,depth+1);
  }
 }
 const hd=type===0?2.15:2.10,split=s+(type===0?3.05:2.0);
 const ys=[0,H0,hd,U-H0,U];
 const xs=type===3?[0,H0,U-H0,U]:[sm,s,sM,sm+rho*F,sM+rho*F,tEnd,split,tEnd+E].sort((a,b)=>a-b);
 for(let i=1;i<xs.length;i++)for(let j=1;j<ys.length;j++){
  const m=xs[i-1],u=xs[i],d=ys[j-1],z=ys[j];
  if(u-m<1e-8||type!==3&&u<=split&&z<=hd)continue;
  if(type===3||m+1e-8>=sm+rho*F)for(const mode of [0,1])bisect(m,u,d,z,mode);
  if(type!==3&&u<=sM+rho*F+1e-8)bisect(m,u,d,z,2,0,1);
 }
 return [type,visits,leaves,nodes,samples,Math.floor(least[0]*1e6)];
}

function wall(m,w,t){
 const p=P+t,u=Math.max(0,Math.min(F,(m-p)/w)),v=Math.max(0,m-p-F*w);
 return {x:Math.min(m,p)+w*sin(u)+v*cos(u),y:B-w*cos(u)+v*sin(u),s:sin(u),c:cos(u)};
}
function mixed(){
 let gap=100;
 const dm=(T-a)/80,dn=(Mi-a)/48,dt=move/24;
 for(let i=0;i<80;i++)for(let j=0;j<48;j++){
   const m=a+(i+.5)*dm,n=a+(j+.5)*dn;
   const l=m<=P?m:m<T-L?P+r*(m-P)/R:m-2*b*F;
   for(let k=0;k<24;k++){
     const t=(k+.5)*dt,p=wall(m,R,t),q=wall(n,r,t);
     const x=p.x-q.x,y=p.y-q.y;
     const u=Math.abs(x*p.c+y*p.s),v=Math.abs(x*q.c+y*q.s);
     const A=Math.abs(x*p.s-y*p.c),B=Math.abs(x*q.s-y*q.c);
     let price=100;
     for(const f of splits)price=Math.min(price,one(f*u,f*A)+one((1-f)*v,(1-f)*B));
     gap=Math.min(gap,hypot(l-n,U)-price-1.5*(dm+dn)-1.67*dt);
   }
 }
 if(gap<=.01)throw Error('mixed');
 return gap;
}
const ox=side(lead,0,L,0,F,T-a+.1,Math.floor(H0/step))-(T-a);
if(ox<.01)throw Error('outer');
const tests=[0,1,2,3].map(row),extra=[ox,mixed()].map(x=>Math.floor(x*1e6));
console.log(JSON.stringify({tests,extra,scans,duals:alphas.length}));
