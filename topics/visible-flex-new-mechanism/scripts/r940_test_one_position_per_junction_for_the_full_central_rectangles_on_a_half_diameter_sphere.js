'use strict';
const pi=3.141592653589793,B=2.005,b=1.002,F=2.01,L=2.946,P=1.444,H=1.9817,G=0.8325,h=0.05;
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
function shift(d){return d>pi/2?d-pi/2+1:1-cos(d)}
function z(v){return Math.min(2.7,-b+shift(v-h),b+shift(W-h-v))}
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

// One assignment z(v) for every direction. Stop the arm at x=P.
const U=W-2*h;
const NT=96,NA=128,NZ=128;
const da=pi/NA,dt=(F-G)/NT,eps=17*da*da/8+46*dt*dt/8;
const rays=Array.from({length:NA+1},(_,i)=>{
 const u=da*i,c=cos(u),s=sin(u);
 return {u,c,s};
});
const profiles=new Map();
function outerProfile(m){
 if(profiles.has(m))return profiles.get(m);
 const line=Float64Array.from(rays,()=>-1e5),minus=Float64Array.from(rays,()=>-1e5);
 const sweep=[];
 // Include clock values where the label changes pieces.
 const Tm=Array.from({length:NT+1},(_,i)=>G+i*dt);
 for(const t of [(m-P-D)/b,(m-S)/b])if(t>G&&t<F)Tm.push(t);
 for(const t of Tm){
  const [x0,y]=place(m,t), x=x0-P,a=m>S+b*t?(m-S)/b:Math.min(t,(m-P)/(D/t+b)),cs=cos(a),sn=sin(a);
  for(let j=0;j<=NA;j++){
    const {c,s,u}=rays[j],q=Math.abs(a-u),phi=Math.min(q,pi-q);
    const lam=phi-Math.abs(sn*c-cs*s);line[j]=Math.max(line[j],x*c+y*s+lam);minus[j]=Math.max(minus[j],-x*c-y*s+lam);
  }
  // A cusp of the angular price, at the normal line.
  const sign=cs>0?1:-1;
  const p=sign*(-sn*x+cs*y)+pi/2-1;
  sweep.push([p,-Math.abs(cs)]);
  sweep.push([-p+pi-2,Math.abs(cs)]);
 }
 for(let j=0;j<=NA;j++){
   const {s}=rays[j];sweep.push([line[j],-s]); sweep.push([minus[j],s]);
 }
 const zt=Array.from({length:NZ+1},(_,i)=>-b+i*(b+U/2)/NZ);
 const values=zt.map(z0=>{
  let c=-1e5;
  for(const [p,s] of sweep)c=Math.max(c,p+s*z0);
  return c;
 });
 profiles.set(m,values);return values;
}
function terminal(m,v){
 const p=outerProfile(m), u=(z(v)+b)*NZ/(b+U/2),j=Math.min(NZ-1,Math.max(0,Math.floor(u)));
 return (p[j]+(u-j)*(p[j+1]-p[j]))+eps;
}
const capBound=v=>{let [x,y]=end(G),u=Math.min(2.7,z(v));return hypot(x-P,y-u)+b+pi/2-1};
let boxes=0, leaves=0, low=100;
// Certify both the outer label price and the stronger terminal cost.
function box(pre,i,j,k,d) {
  if ((k+d)*step < H-h-1e-8) return;
  boxes++;
  const start = pre===2 ? T : pre ? P+R*F : P, size = pre===2 ? 0 : (pre?L:R*F)/n;
  const m0=start+i*size, mid=m0+size*d/2, vc=h+(j+d/2)*step;
  if(!pre&&m0+size*d<=P+1-1e-8)return;
  const target = (pre===2?capBound(vc):terminal(mid,vc))+(2*size+step)*d/2;
  const f = pre===2?L:pre?L*i/n:0, a = pre?F:F*i/n, q=k+d;
  const A=f+a*radii[q];
  let lower = hypot(A,Math.max(j,2*k-j-d)*step);
  for (let j1=0; j1<scales.length && lower-target <= .002;j1++) {
    const {t,G} = setUp(q,j1);
    const g1 = pre?leg(f,0,0,G,q):G[0];
    const g2 = leg(0,j,j+d,G,q);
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

const per=2*S+Q;
function X(m,t){
 const r=m<=S+b*t?Math.min(t,Math.max(0,(m-P)/(D/t+b))):
         m<=S+b*t+Q?(m-S)/b:Math.min(t,Math.max(0,(per-m-P)/(D/t-b)));
 const [x,y]=place(m,t);
 return {x,y,r,c:cos(r),s:sin(r)};
}
// Prices on one extended arm. The normal directions supplement the regular rays.
function charge(X,Y){
 const x=X.x-Y.x,y=X.y-Y.y;
 const ker=Math.abs(X.c*Y.c+X.s*Y.s),q=Math.abs(X.r-Y.r);
 const lambda=pi/2-Math.abs(q-pi*Math.round(q/pi))-ker;
 function at(r,a){
   const b=Math.abs(r-a); return Math.abs(b-pi*Math.round(b/pi));
 }
 let a=Math.abs(x*X.s-y*X.c)+pi/2-1;
 if(Y.p)a=Math.max(a,Math.abs(x*Y.s-y*Y.c)+pi/2-1)+lambda;
 for(let j=0;j<NA;j+=2){
   const {u,c,s}=rays[j];
   let val=Math.abs(x*c+y*s)+at(X.r,u)-Math.abs(X.c*s-X.s*c);
   if(Y.p)val+=at(Y.r,u)-Math.abs(Y.c*s-Y.s*c);
   if(val>a)a=val;
 }
 return a+hypot(x,y)*da*da/2;
}
const parallel=m=>m-2*b*Math.max(0,Math.min(F,(m-P)/R));
const loss=m=>Math.min(2.30,Math.max(0,P-m)+2*b*Math.max(0,Math.min(F,(T-L-m)/R)-1.93));
const uplift=(m,u)=>Math.max(0,.14+.12*m-.17*u);
function direct(type,m0,m1,n0,n1){
 let count=0,gap=100,worst=100,depth=0;
 function cell(m,i,d,mw,iw,dw,l){
   count++;
   const v=Q-i,t=d;
   let X0,Y,cost,target=0;
   switch(type){
    case 'side':
    case 'extra':
     X0=X(m,t);Y=X(per-i,t);
     cost=hypot(parallel(m)-i,U)+(type==='extra'?uplift(-i,0):0);break;
    case 'outer':
     X0=X(m,t);Y=X(T+i,t);
     cost=T-m+Math.max(0,i-loss(m));break;
    case 'middle':
     X0=X(m,t);Y=X(T+i,t);
     cost=v+Math.max(T-m-loss(m),hypot(Mi-parallel(m),U-v));break;
    case 'inner':
    case 'cross':
     X0=X(per-m,t);Y=X(T+i,t);
     cost=i+hypot(Mi-m,U-i)+(type==='cross'?uplift(-m,i):0);break;
    case 'cap':
     X0=X(T+i,t);
     cost=hypot(Mi-P,Math.max(0,W-h-m-v))+v;
     const z0=Math.min(2.7,z(m));
     for(const y of [z0])target=Math.max(target,charge(X0,{x:P,y,r:0,c:1,s:0}));
     break;
   }
   if(Y){Y.p=true;target=charge(X0,Y);}
   const res=cost-target;
   const x=(type==='cap'?2:3.13)*mw,y=3.18*iw,w=(type==='cap'?7.16:14.32)*dw;
   const low=res-x-y-w;
   if(low>.002){gap=Math.min(gap,low);worst=Math.min(worst,res);depth=Math.max(depth,l);return}
   if(l>=42||res<0)throw Error('direct '+[type,m,i,t,mw,iw,dw,low,res,count]);
   if(x>=y&&x>=w)for(const s of [-1,1])cell(m+s*mw/2,i,d,mw/2,iw,dw,l+1);
   else if(y>=w)for(const s of [-1,1])cell(m,i+s*iw/2,d,mw,iw/2,dw,l+1);
   else for(const s of [-1,1])cell(m,i,d+s*dw/2,mw,iw,dw/2,l+1);
 }
 cell((m0+m1)/2,(n0+n1)/2,(G+F)/2,(m1-m0)/2,(n1-n0)/2,(F-G)/2,0);
 return [type,count,gap,worst,depth];
}
const runs=[['side',-P,T,0,Mi],['side',0,T-L,-P,0],['extra',T-L,T,-P,0],['outer',-P,1.83,0,Q],['middle',-P,T,0,Q],['inner',0,Mi,0,Q],['cross',-P,0,0,Q],['cap',h,W-h,0,Q]];

// Extra cost for the extended inner straight and the terminal approach from it.

function stiffen(cap){
 const packs=[3,4,2,16,18].map(j=>setUp(n,j));
 let count=0,min=100;
 function step3(i,j,k,d){
   count++;
   const u=cap?Q*(i+d)/n:0, u0=cap?Q*i/n:0, f=cap?L:L*i/n, f1=cap?L:L*(i+d)/n;
   const leg1=P*(1+j/n),leg2=P*(1+(j+d)/n),q=k+d;
   const reach=.14+.12*(leg2-P)-.17*u0;
   if(reach< -1e-8)return;
   const target=hypot(r*F+leg2+f1,U-u0)+reach;
   let lower=hypot(f+radii[q]*F,Math.max(0,step*k-u));
   const last=hypot(leg1,step*(n-q));
   for(const {t,G} of packs){
      if(lower+last-target>.003)break;
      lower=Math.max(lower,t*F-G[k]+leg(f,0,Math.ceil(u/step),G,n));
   }
   const margin=lower+last-target;
   if(margin>.003){min=Math.min(min,margin);return}
   if(d===1)throw Error('stiffen '+[cap,i,j,k,f,u,leg1,step*k,margin]);
   for (const a of [0,d/2])for (const b of [0,d/2])for(const c of [0,d/2])step3(i+a,j+b,k+c,d/2);
 }
 step3(0,0,0,n);
 return [count,min];
}

// Uniform costs for outer labels, including an extra central straight.

function first(){
 let len=100,ratio=100,outer=100;
 for(let k=0;k<n;k++){
   if((k+1)*step<H-h-1e-8)continue;
   const s=k*step,q=k+1,y=radii[q]*F;
   len=Math.min(len,hypot(2*P+y,s)-2*P-R*F+2.30);
   if((k+1)*step>H-h+.15-1e-8){
     const {G}=setUp(k,0);
     ratio=Math.min(ratio,G[0]-1.93*(R-radii[q]));
   }
   let charge=hypot(2*P+L+y,2*s);
   for(let j=0;j<12&&charge<T+P+.01;j++){
     const {t,G}=setUp(q,j);
     charge=Math.max(charge,t*F+leg(L,0,0,G,q)+leg(2*P,0,0,G,q)-2*G[k]);
   }
   outer=Math.min(outer,charge-T-P);
 }
 if(Math.min(len,ratio,outer)<.003)throw Error('wall '+[len,ratio,outer]);
 return [len,ratio,outer];
}


// Upper sums for the short-turn estimate, terminal distance monotonicity and side transfer.
function links(){
 const breaks=[1.92,2.7,3.5,4.31],sums=[];
 let integral=0,derivative=100,capGap=100;
 for(let j=1;j<=n;j++){
   integral+=step/(radii[j]*radii[j]);
   while(sums.length<4&&j*step>breaks[sums.length]+1e-9)sums.push(integral);
 }
 for(let j=0;j<=256;j++){
   const t=G+(F-G)*j/256,[x,y]=end(t),dx=D*(t*cos(t)-sin(t))/(t*t)-L*sin(t);
   const dy=D*(t*sin(t)-1+cos(t))/(t*t)+L*cos(t);
   for(const k of [-b,2.7])derivative=Math.min(derivative,-(x-P)*dx-(y-k)*dy);
   const d=j*U/256;
   capGap=Math.min(capGap,Q+hypot(Mi-P,Math.max(0,U/2-d))-capBound(h+d));
 }
 if(!(derivative>.45&&capGap>.09&&sums.length===4&&sums.every((v,j)=>v<[.213,.306,.45,.772][j])))throw Error('links');
 return [sums.map(x=>Math.ceil(x*1e6)),Math.floor(1e6*derivative),Math.floor(1e6*capGap)];
}
const down=x=>Math.floor(x*1e6);
const walls=first().map(down),extra=[0,1].map(x=>{const [n,g]=stiffen(x);return [n,down(g)];});
const checks=runs.map(p=>{const [,count,gap,raw,depth]=direct(...p);return [count,down(gap),down(raw),depth];});
console.log(JSON.stringify({links:links(),walls,extra,checks,boxes,leaves,profiles:profiles.size,packets,minimum:down(low)}));