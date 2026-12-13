'use strict';
const pi=3.141592653589793,B=2.011,b=1.005,F=2.02,L=3.115,P=1.554,H=1.765,G=0.9,h=.05;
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
function z(v){return Math.min(-b+v-h,b+W-h-v,2.7)}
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

// Upper equator. Each nonnegative index refers to a fixed label, not a fixed station.
const span=W-2*h, N=128;
const test=Array(8).fill(100);
function check(j,value){test[j]=Math.min(test[j],value)}
const labels=Array.from({length:N+1},(_,i)=>i/N);
const dist=(x,y)=>hypot(x[0]-y[0],x[1]-y[1]);
const parallel=m=>m-2*b*Math.max(0,Math.min(F,(m-P)/R));
const lower=(f,v)=>[hypot(Mi-f,Math.max(0,v-A)),hypot(Mi-f,Math.max(0,A-v))];
const M=labels.map(a=>[0,z(h+span*a)]),f=labels.map(a=>parallel(a*T));
const projection=[...labels.map(a=>lower(0,h+a*span)),
  ...f.map(x=>lower(x,h)),...labels.map(a=>lower(Mi*a,W-h))];
for(const q of labels){
 const t=G+(F-G)*q,ct=cos(t),st=sin(t);
 const O=labels.map(a=>place(a*T,t)),I=labels.map(a=>place(2*S+Q-a*Mi,t));
 const cap=labels.map(a=>place(T+a*Q,t)),start=place(3.3,t);
 const [x,y]=end(t),dx=D*(t*ct-st)/(t*t)-L*st,dy=D*(t*st-1+ct)/(t*t)+L*ct;
 for(const z0 of [-b,2.7]){
   check(0,-x*dx-(y-z0)*dy);
   for(const a of labels){
     const angle=G+(F-G)*a;
     check(0,-(x+b*sin(angle))*dx-(y-z0-b*cos(angle))*dy);
   }
 }
 const pts=[...M,...O,...I];
 for(let i=0;i<pts.length;i++)for(let j=0;j<pts.length;j++)
   check(1,projection[i][0]+projection[j][1]+Q-dist(pts[i],pts[j]));
 for(let j=0;j<=N;j++){
   const u=Q*labels[j],u2=Q-u;
   check(2,T-3.3-dist(start,cap[j]));
   for(let i=0;i<=N;i++){
     check(3,hypot(f[i]-Mi*labels[j],span)-dist(O[i],I[j]));
     check(4,hypot(Mi-f[i],span-u2)+u2-dist(O[i],cap[j]));
     check(5,hypot(Mi*(1-labels[i]),span-u)+u-dist(I[i],cap[j]));
     check(6,hypot(Mi,Math.max(0,span*(1-labels[i])-u2))+u2-dist(M[i],cap[j]));
   }
 }
}
for(let i=0;i<=2048;i++){
 const theta=pi*i/2048,s=b*(1-cos(theta)),j=H-h+b*theta;
 const gamma=(P+R*F-3.3)/R;
 check(7,Math.min(4*j*j+F*s*(F*s-2*T),j*j-gamma*gamma*s*(2*R-s)));
}
const cuts=[6,.61,.092,.37,.60,.66,.43,.12];
if(!test.every((v,i)=>v>cuts[i])) throw Error('grid '+test);
const n = 4096, step = (W-2*h)/n;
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

function terminal(m,v){
 let [x,y]=place(m,G);return hypot(x,y-z(v))
}
const capBound=v=>{const [x,y]=end(G);return hypot(x,y-z(v))+b;};
let boxes=0, leaves=0, low=100;
function box(pre,i,j,k,d) {
  if ((k+d)*step < H-h-1e-8) return;
  boxes++;
  const start = pre===2 ? T : pre ? P+R*F : P, size = pre===2 ? 0 : (pre?L:R*F)/n;
  const m0=start+i*size, mid=m0+size*d/2, vc=h+(j+d/2)*step;
  const target = (pre===2?capBound(vc):terminal(mid,vc))+(size+step)*d/2;
  const f = pre===2?L:pre?L*i/n:0, a = pre?F:F*i/n, q=k+d;
  const A=f+a*radii[q], z=k*step, z2=Math.max(0,z-(j+d)*step);
  let lower = hypot(A+P,Math.max(j,2*k-j-d)*step);
  if (z*P >= A*z2) lower = Math.max(lower,hypot(A,z)+hypot(P,z2));
  for (let j1=0; j1<scales.length && lower-target <= .002;j1++) {
    const {t,G} = setUp(q,j1);
    const g1 = pre?leg(f,0,0,G,q):G[0];
    const g2 = leg(P,j,j+d,G,q);
    lower = Math.max(lower,g1+g2+a*t-2*G[k]);
  }
  if (lower-target>.002) { leaves++; low=Math.min(low,lower-target); return; }
  if (d===1) throw Error('unpaid '+[pre,i,j,k,mid,vc,h+k*step,lower-target,boxes,packets]);
  for (const a of (pre===2?[0]:[0,d/2])) for (const b of [0,d/2]) for (const c of [0,d/2])
    box(pre,i+a,j+b,k+c,d/2);
}
box(false,0,0,0,n);
box(true,0,0,0,n);
box(2,0,0,0,n);

// The projected end-normal cost at either mirror, minimizing over the whole initial cut.
function horizontal(m) {
 const s1=D/G+b;
 const angle=m>S+b*G ? (m-S)/b : Math.max(0,Math.min(G,(m-P)/s1));
 const phi=Math.min(angle,pi-angle);
 return place(m,G)[0]+phi-sin(phi);
}
const peak=end(G)[0]+b+pi/2-1;
let payBoxes=0,payLow=100;
function mirror(pre,i,k,d) {
  if((k+d)*step < H-h-1e-8) return;
  payBoxes++;
  const size=(pre?L:R*F)/n, c=pre?P+R*F:P;
  const m=c+(i+d/2)*size, q=k+d;
  let target=horizontal(m)+size*d;
  if(m+size*d/2>=S+b*G) target+=.07;
  if(pre&&i+d===n)target=Math.max(target,peak);
  const f=pre?i*size:0, angle=pre?F:i*size/R;
  let lower=P+hypot(f+angle*radii[q],k*step);
  for(let j=0;j<scales.length && lower-target<=.003;j++){
    const {t,G}=setUp(q,j);
    const v=pre?leg(f,0,0,G,q):G[0];
    lower=Math.max(lower,P+angle*t+v-G[k]);
  }
  if(lower-target>.003){payLow=Math.min(payLow,lower-target);return;}
  if(d===1)throw Error('mirror '+[pre,m,h+k*step,lower,target]);
  for (const a of [0,d/2])for (const e of [0,d/2])mirror(pre,i+a,k+e,d/2);
}
mirror(false,0,0,n);
mirror(true,0,0,n);

// The old constant-height comparison, using the earlier parameter set.
const oldStations=[4.78,4.75,4.63,4.37,3.70];
const oldLast=2.84-1.02*(2.02-pi/2);
let old=1.46+hypot(oldLast,3.70-.05);
for(let i=0;i<4;i++){
  const a=oldStations[i], d=(oldStations[i+1]-a)/256;
  for(let j=1;j<=256;j++){
    const R=2.045+1.02*cos((a+j*d-1.84)/1.02);
    old+=hypot(d,R*2.02/1024);
  }
}
if(!(old<8.7))throw Error('old path '+old);

// Horizontal support including both end-normal costs.
function penalty(m,t){
 let alpha;
 if(m<S+b*t) alpha=Math.max(0,Math.min(t,(m-P)/(D/t+b)));
 else if(m>S+b*t+Q) alpha=Math.max(0,Math.min(t,(2*S+Q-m-P)/(D/t-b)));
 else alpha=(m-S)/b;
 alpha=Math.abs(alpha-pi*Math.round(alpha/pi));
 return alpha-sin(alpha);
}
const tp=Array(5).fill(100);
for(const q of labels){
 const t=G+(F-G)*q;
 const point=m=>[place(m,t)[0],penalty(m,t)];
 const O=labels.map(a=>point(a*T)),I=labels.map(a=>point(2*S+Q-a*Mi));
 const cap=labels.map(a=>point(T+a*Q)),start=point(3.3),pts=O.concat(I);
 const price=(x,y)=>Math.abs(x[0]-y[0])+x[1]+y[1];
 for(let i=0;i<pts.length;i++) for(let j=0;j<pts.length;j++)
   tp[0]=Math.min(tp[0],projection[i+N+1][0]+projection[j+N+1][1]+Q-price(pts[i],pts[j]));
 for(let j=0;j<=N;j++){
   const u=Q*labels[j],v=Q-u;
   tp[1]=Math.min(tp[1],T-3.3-price(start,cap[j]));
   for(let i=0;i<=N;i++){
     tp[2]=Math.min(tp[2],hypot(f[i]-Mi*labels[j],span)-price(O[i],I[j]));
     tp[3]=Math.min(tp[3],hypot(Mi-f[i],span-v)+v-price(O[i],cap[j]));
     tp[4]=Math.min(tp[4],hypot(Mi*(1-labels[i]),span-u)+u-price(I[i],cap[j]));
   }
 }
}
if(!tp.every(x=>x>.38))throw Error('price '+tp);
console.log(JSON.stringify({price1e5:tp.map(x=>Math.floor(x*1e5)),old1e6:Math.floor(old*1e6),payBoxes,payLow1e6:Math.floor(payLow*1e6),grid1e5:test.map(x=>Math.floor(1e5*x)),n,boxes,leaves,packets,minimum1e6:Math.floor(1e6*low)}));
