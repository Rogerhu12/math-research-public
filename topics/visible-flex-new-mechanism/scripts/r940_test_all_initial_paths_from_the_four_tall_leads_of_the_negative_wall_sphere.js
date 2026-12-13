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

function radius(v){return B+b*cos(Math.max(0,Math.min(pi,(v-H)/b)))}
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

// Fixed material arclengths on the equator and lower sums on the turn.
const n = 2048, step = (W-2*h)/n;
const radii = Array.from({length:n+1},(_,i)=>radius(h+i*step));
const scales = [1,.97,.915,.87,.82,.75,.70,.6,.5,.4,.3,.2,.1,.988,.946,.933,.899,
 .887,.86,.84,.8,.78,.725,.66,.55,.475,.45,.35,.25,.15,.05,0];
const tables = new Map();
let packets = 0;
function setUp(k,j) {
  const key = j+scales.length*k;
  if (tables.has(key)) return tables.get(key);
  const t = scales[j]*radii[k], G = new Float64Array(k+1);
  let slope = 0;
  for (let a=k;a>0;a--) {
    const x = t/radii[a];
    slope = Math.max(slope,root(Math.max(0,1-x*x)));
    G[a-1] = G[a]+step*slope;
  }
  const val = {t,G};
  if (tables.size>3000) tables.clear();
  tables.set(key,val); packets++;
  return val;
}
function leg(length,lo,hi,G,k) {
  function cost(u) { return G[u]+hypot(length,Math.max(0,u-hi,lo-u)*step); }
  let l=0, r=k;
  while (r>l+1) {
    const m = (r+l)>>1;
    if (cost(m)<cost(m+1)) r=m;
    else l=m;
  }
  const best = cost(l)<cost(r)?l:r;
  const y = cost(best);
  if ((best && cost(best-1)<y-1e-10) || (best<k && cost(best+1)<y-1e-10))
    throw Error('nonconvex minimum');
  return y-step;
}

const per=2*S+Q;
function X(m,t){
 const r=m<=S+b*t?Math.min(t,Math.max(0,(m-P)/(D/t+b))):
         m<=S+b*t+Q?(m-S)/b:Math.min(t,Math.max(0,(per-m-P)/(D/t-b)));
 const [x,y]=place(m,t);
 return {x,y,r,c:cos(r),s:sin(r)};
}

const U=W-2*h,H0=H-h,a=.24;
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
const clocks=24,dt=(F-G)/clocks;
const profiles=new Map();
function price(m,x0,inner=0,rule=0){
 let points=profiles.get(m);
 if(!points){
   const knots=Array.from({length:clocks+1},(_,j)=>G+j*dt);
   for(const u of [(m-P-D)/b,(m-S)/b,(m-S-Q)/b,(P+D-(per-m))/b])
     if(u>G&&u<F)knots.push(u);
   points=knots.sort((u,v)=>u-v).map(t=>X(m,t)); profiles.set(m,points);
 }
 const M={z:inner?b:-b,y:1.92,c:inner?1:-1,s:0};
 let bound=0;
 const prev=new Float64Array(splits.length);
 for(const p of points){
    const x=p.x-x0,y=p.y-M.z,z=-M.y;
    const q=Math.abs(x*p.s-y*p.c),w=Math.abs(y*M.c+z*M.s);
    const u=hypot(x*p.c+y*p.s,z),v=hypot(x,y*M.s-z*M.c);
    let best=1e9;
    if(rule)best=one(v,w)+pi/2-1;
    else for(let j=0;j<splits.length;j++){
       const f=splits[j],t=one(f*u,f*q)+one((1-f)*v,(1-f)*w);
       best=Math.min(best,Math.max(prev[j],t));prev[j]=t;
    }
    bound=Math.max(bound,best);
 }
 return bound+64*dt*dt/8;
}

const e=1.92,down=x=>Math.floor(x*1e6);
function boxes(type,inner){
 let visits=0, leaves=0, low=100;
 const cache=new Map(),dx=(P-a)/n;
 function box(i,j,k,d){
  if (!inner&&type<=2&&(k+d)*step < H0-1e-8) return;
  visits++;
  const start=type===0?P:type===1?P+R*F:T;
  const size=(type===0?R*F:type===1?L+Q:Q)/n;
  const mid=start+size*(i+d/2), vc=a+(j+d/2)*dx;
  const ix=(2*i+d)*(2*n)+(2*j+d);
  if(!inner&&!type&&mid+size*d/2<P+2.80-1e-8)return;
  if(!cache.has(ix))cache.set(ix,price(mid,vc,inner));
  const target=cache.get(ix)+(2*size+dx)*d/2;
  const w=Q*(n-i-d)/n;
  const f=type===0?0:type===1?(L+Q)*i/n:type===3?L+w:L, th=type?F:F*i/n,q=k+d;
  const z=type===2?H0:type===3?U:type===4?U/2:0,z1=type===4?U-H0:z;
  const v=inner?U-e:0,v1=inner?U:e,p=(n-j-d)*dx;
  const extra=type===2?H0:type===4?Math.min(hypot(w,H0),U/2):0;
  let lower=hypot(p+f+th*radii[q],Math.max(0,v-z1,z-v1,2*k*step-z1-v1));
  for (let j1=0; j1<scales.length && lower+extra-target <= .003;j1++) {
    const {t,G} = setUp(q,j1);
    const g1 = type?leg(f,Math.floor(z/step),Math.ceil(z1/step),G,q):G[0];
    const g2 = leg(p,Math.floor(v/step),Math.ceil(v1/step),G,q);
    lower = Math.max(lower,g1+g2+th*t-2*G[k]);
  }
  const margin=lower+extra-target;
  if(margin>.003){leaves++;low=Math.min(low,margin);return;}
  if(d===1)throw Error('unpaid '+[type,inner,i,j,k,mid,vc,k*step,margin,visits,packets]);
  for (const b1 of [0,d/2])for (const b2 of [0,d/2])for (const b3 of [0,d/2])
    box(i+b1,j+b2,k+b3,d/2);
 }
 box(0,0,0,n);
 return [visits,leaves,cache.size,down(low)];
}

function direct(){
 let gap=100;
 const du=(Mi-P)/128,dx=(P-a)/32;
 for(let i=0;i<128;i++)for(let j=0;j<32;j++){
  const m=P+(i+.5)*du,x=a+(j+.5)*dx;
  gap=Math.min(gap,hypot(m-x,U-e)-price(per-m,x)-1.5*du-dx);
 }
 const list=[gap];
 for(const start of [0,1])for(const marker of [T,per-Mi]){
   list.push(Mi-P+Q+(start?0:.98)-price(marker,P,start,1));
 }
 if(!(Math.min(...list)>.003))throw Error('direct '+list);
 return list.map(down);
}
const checks=direct();
const tests=[[0,0],[1,0],[2,0],[0,1],[1,1],[2,1],[3,0],[4,0]].map(p=>boxes(...p));
console.log(JSON.stringify({checks,tests,profiles:profiles.size,packets}));
