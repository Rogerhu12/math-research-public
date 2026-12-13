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
const scales = [.4,.5,.6,.66,.70,.75,.8,.84];
const tables = new Map();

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
  tables.set(key,val);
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


const e=1.92;
function pair(m,x0,icc=0){
 const knots=Array.from({length:clocks+1},(_,j)=>G+j*dt);
 for(let u of [(m-P-D)/b,(m-S)/b,(m-S-Q)/b,(P+D-(per-m))/b,(D-x0)/b])if(u>G&&u<F)knots.push(u);
 let bound=0;
 const prev=new Float64Array(splits.length);
 for(const t of knots.sort((x,y)=>x-y)){
    const p=X(m,t),M=X(per-P-x0,t);
    const x=p.x-M.x,y=p.y-M.y,z=-e;
    const q=Math.abs(x*p.s-y*p.c),w=Math.abs(x*M.s-y*M.c);
    const u=hypot(x*p.c+y*p.s,z),v=hypot(x*M.c+y*M.s,z);
    let best=1e9;
    if(icc)best=one(v,w)+pi/2-1;
    else for(let j=0;j<splits.length;j++){
       const f=splits[j],t=one(f*u,f*q)+one((1-f)*v,(1-f)*w);
       best=Math.min(best,Math.max(prev[j],t));prev[j]=t;
    }
    bound=Math.max(bound,best);
 }
 return bound+256*dt*dt/8;
}

const vals=scales.map((_,j)=>setUp(n,j));
function lbound(c,f){
  let p=hypot(c+f,U-e);
  for(const {t,G} of vals)p=Math.max(p,c*t/r+leg(f,0,0,G,n)-G[Math.floor((U-e)/step)]);
  return p;
}

const mt=P+R*F,cut=.7;
function scan(type){
 const start=[P,mt,mt,T,T-cut,T-cut][type];
 const count=[48,160,80,60,20,1][type];
 const dm=([R*F,L+Q,L+Q,Q,cut,0][type])/count;
 let low=100,visits=0;
 for(const tail of (type===1?[false]:type===2?[true]:[false,true])){
  const size=type===1?128:type===2?40:64;
  const du=(tail?L:r*F)/size;
  for(let i=0;i<size;i++)for(let j=0;j<count;j++){
   box((tail?r*F:0)+i*du,start+j*dm,du,dm,0);
  }
  function box(ua,ma,du,dm,level){
   const u=ua+du/2,m=ma+dm/2,c=Mi-P-u;
   const price=pair(m,u,type===5);
   let bound;
   if(type===0)bound=hypot((m-P)*r/R-u,U-e);
   if(type===1)bound=lbound(c-L,m-mt);
   if(type===2)bound=hypot(m-mt-(u-r*F),U-e);
   if(type===3)bound=Math.min(hypot(c,U-e-H0)+H0,c+U/2);
   if(type===4)bound=c+U/2;
   if(type===5)bound=c+Q+cut;
   visits++;
   const gap=bound-price-1.5*(du+dm);
   if(gap>.004||level>=5){low=Math.min(low,gap);return;}
   for(const p of [0,.5])for(const q of (dm?[0,.5]:[0]))
     box(ua+p*du,ma+q*dm,du/2,dm/2,level+1);
  }
 }
 if(low<=.004)throw Error('unpaid '+[type,low]);
 return [visits,Math.floor(1e6*low)];
}
console.log(JSON.stringify([0,1,2,3,4,5].map(scan)));
