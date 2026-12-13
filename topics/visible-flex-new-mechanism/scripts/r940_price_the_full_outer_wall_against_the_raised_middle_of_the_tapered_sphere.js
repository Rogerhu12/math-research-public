'use strict';
// Two-turn carrier with the concave taper. M to O on one upper arm.
// The first-seam distance routine follows r940_raise_the_inner_walls_to_unit_height_in_the_two_turn_sphere.js.
const pi=3.141592653589793,D=3.25,b=1.004,F=1.95,A=1.605,J=F-A,P=.97,L=.78,H=2.50,h=.70,hi=1;
const B=D/A,C=D/J,R=B+b,r=B-b,S=P+2*D+L,T=S+b*F,Mi=S-b*F,Q=pi*b,W=2*H+Q;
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

const U=W-2*h,H0=H-h,a=.10,Hi=H-hi,Ua=U+h-hi;
function central(d,type){
 const H0=H-(type===1?hi:h);
 const u=Math.max(0,Math.min(pi,(d-H0)/b)),c=-cos(u),s=sin(u);
 return {c,s,z:b*c,y:Math.min(H0,d,2*H0+Q-d)+b*s};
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

const lead=P-a;
const n=1024,step=U/n,ratio=16,N=n/ratio,du=U/N;
const radii=Array.from({length:n+1},(_,i)=>radius(h+i*step));
// Distances for the first and second initial turns, cut at a shared meridian.
function solver(B,s){
 const R=B+b,r=B-b,radii=Array.from({length:n+1},(_,i)=>radius(h+i*step)-D/A+B);
 // Use the larger transverse endpoint for the dual domain.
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
 const scale=[1,.97,.93,.89,.84,.78,.71,.63,.55,.45,.35,.25,.15,.05,0];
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
    if(loc[k]>end)return alphas[k].G[end]+hypot(length,end*step-d)-step*step/(8*s);
    if(mem[k]===mem[k])return mem[k];
    const {G,q}=alphas[k];
    function val(i){return G[i]+hypot(length,i*step-d);}
    let a=0,b=q;
    while(a+1<b){
     const m=(a+b)>>1;
     if(val(m)<val(m+1))b=m;else a=m;
    }
    const i=val(a)<val(b)?a:b,v=val(i);
    if((i>0&&val(i-1)<v-1e-10)||(i<q&&val(i+1)<v-1e-10))throw Error('not convex');
    loc[k]=i;mem[k]=v-step*step/(8*s);
    return i>end?G[end]+hypot(length,end*step-d)-step*step/(8*s):v-step*step/(8*s);
  }
  row.set(d,f);return f;
 }

 function side(d,eIndex,omega,bound=100,first=0){
  const g=leg(s,d),e=eIndex*step;
  function visit(i,j){
    scans++;
    let l=hypot(s+omega*radii[j],Math.max(Math.abs(d-e),2*i*step-d-e));
    if(l>=bound)return l;
    for(const k of active[j]){
      const a=alphas[k];
      l=Math.max(l,a.t*omega+g(k,j)+a.G[eIndex]-2*a.G[i]);
      if(l>=bound)return l;
    }
    if(j===i+1){bound=Math.min(bound,l);return l;}
    const m=(i+j)>>1;
    return Math.min(visit(i,m),visit(m,j));
  }
  return visit(Math.max(first,Math.max(0,eIndex-1)),n);
 }
 return side;
}
let scans=0;
const first=solver(B,lead),breakM=D+b*A;
function table(side,t){
 return Array.from({length:N+1},(_,i)=>Float64Array.from({length:N+1},(_,j)=>side(i*du,j*ratio,t)));
}
const left=table(first,A);
// The ordinary seam distance has an upper second derivative bound of 1.1.
function entry(t,d,j){
 const i=Math.min(N-1,Math.max(0,Math.floor(d/du))),u=d/du-i;
 return t[i][j]*(1-u)+t[i+1][j]*u-1.1*du*du/8;
}
function tail(x,j){
 const t=Math.min(J,x/(C+b)),f=Math.max(0,x-J*(C+b));

 const q=j*du,r=radii[j*ratio]-B+C,Z=hypot(f+t*r,q);
 if(x<.2||q<=H0)return Z;
 const tau=Math.min(C-b,r*(f+t*r)/Z);
 let cost=tau*(t+f/(C+b));
 const a0=root(Math.max(0,1-(tau/(C+b))**2));
 cost+=H0*a0;
 for(let k=1;k<=24;k++){
  const s=H0+(q-H0)*k/24;
  cost+=(q-H0)/24*root(Math.max(0,1-(tau/(C+b*cos(Math.min(pi,(s-H0)/b))))**2));
 }
 return Math.max(Z,cost);

}
const tailTable=new Map();
function extended(x,d){
 if(!tailTable.has(x))tailTable.set(x,Array.from({length:N+1},(_,j)=>tail(x,j)));
 const curve=tailTable.get(x);
 let best=100;
 for(let j=0;j<=N;j++)best=Math.min(best,entry(left,d,j)+curve[j]);
 const base=x*(C-b)/(C+b);
 return best-Math.min(1.1*du,(3+1.2/Math.max(base,1e-9))*du*du/8);
}
// Point on the two turns in the local frame from either cut.
function arc(m,sign,t){
 const r=D/t+sign*b,q=D/(F-t)+sign*b,cut=D+t*sign*b;
 const u=Math.min(t,m/r),v=Math.min(F-t,Math.max(0,(m-cut)/q)),angle=u+v;
 const f=Math.max(0,m-2*D-F*sign*b),c=cos(angle),s=sin(angle);
 return {x:(r-q)*sin(u)+q*s+f*c,z:r+(q-r)*cos(u)-q*c+f*s,s,c};
}
function pair(x,y,z,N,V){
 const A=Math.abs(x*N[0]+y*N[1]+z*N[2]),B=Math.abs(x*V[0]+y*V[1]+z*V[2]);
 function orth(v){return hypot(x*v[1]-y*v[0],y*v[2]-z*v[1],z*v[0]-x*v[2]);}
 const C=orth(N),D=orth(V);
 return splits.map(t=>one(t*C,t*A)+one((1-t)*D,(1-t)*B));
}
function price(type,m,d,t){
 const M=central(d,type);
 const sign=type===0?1:-1,lead0=type===0?lead:L,e=arc(m,sign,t);
 return pair(lead0+e.x,e.z-sign*(M.z+b),-M.y,
             [e.s,-e.c,0],[0,sign*M.c,M.s]);
}

const theta=(6-4.22)/C, outer=breakM+(C+b)*theta;
const pre2=Array.from({length:N+1},(_,i)=>Float64Array.from({length:N+1},(_,j)=>{
 const u=du*Math.min(i,j),v=du*Math.max(i,j);
 const r=C+b*cos(Math.max(0,Math.min(pi,(v-H0)/b)));
 const tau=Math.min(C-b,r*r*theta/hypot(r*theta,v-u));
 let y=theta*tau;
 for(let q=1;q<=48;q++){
  const w=u+q/48*(v-u),z=C+b*cos(Math.max(0,Math.min(pi,(w-H0)/b)));
  y+=(v-u)/48*root(Math.max(0,1-(tau/z)**2));
 }
 return Math.max(hypot(theta*(C-b),v-u),y);
}));
const main=Array.from({length:N+1},(_,i)=>Float64Array.from({length:N+1},(_,j)=>{
 let best=100;
 for(let k=0;k<=N;k++)best=Math.min(best,left[i][k]+pre2[k][j]);
 return best-2.2*du*du/8;
}));
const micro=1024,scale=micro/N;
const cut=arc(outer,1,A);
const crossCache=new Map();
function crossing(m){
 if(crossCache.has(m))return crossCache.get(m);
 const a=arc(m,1,A),sd=Math.max(0,(Math.min(m,2*D+b*F)-outer)*C/(C+b))+Math.max(0,m-2*D-b*F),low=1-b/C;
 const n=128,end=2.25;
 const costs=Float64Array.from({length:n+1},(_,i)=>{
  const x=end*i/n;
  return hypot(low*(sd-x),b,H+b-h-5*x/9);
 });
 const arr=Float64Array.from({length:micro+1},(_,i)=>{
  const u=U*i/micro,z=central(u,0);
  let val=hypot(a.x-cut.x+(z.z+b)*cut.s,a.z-cut.z-(z.z+b)*cut.c,z.y);
  if(u>=H0+Q/2+U/(2*micro)+1e-8){
   let best=100;
   for(let j=0;j<=n;j++){
    const x=end*j/n;
    best=Math.min(best,costs[j]+hypot(low*x,z.z,Math.max(0,H+b-h-5*x/9-z.y)));
   }
   val=Math.max(val,best-2.12*end/(2*n));
  }
  return val;
 });
 const out=Float64Array.from({length:N+1},(_,k)=>{
  let best=100;
  for(let i=0;i<=micro;i++){
    const j=Math.min(N-1,Math.floor(i/scale)),t=i/scale-j;
    best=Math.min(best,arr[i]+main[k][j]*(1-t)+main[k][j+1]*t);
  }
  return best-1.1*du*du/8-U/micro;
 });
 crossCache.set(m,out);return out;
}
function initial(type,m,d){
 if(!type){
  if(m<breakM+1e-10)return first(d,0,Math.min(m/R,A));
  return extended(m-breakM,d);
 }
 const row=crossing(m),k=Math.min(N-1,Math.floor(d/du)),u=d/du-k;
 return row[k]*(1-u)+row[k+1]*u-1.1*du*du/8;
}
const boxes=[[[0.52,4.04],[0.9,3.15],[1.7,2.64],[2.5,2.40],[3.3,2.23]]];
function analytic(type,m,d){
 return boxes[type].some(([x,y])=>m<=x+1e-10&&d<=y+1e-10);
}
function analyticCheck(){
 const step=.002;
 let gap=100;
 for(const [u,cap] of boxes[0]){
    const Z=u*(lead+u)/(b*R);
    for(let d=H0;d<cap;d+=step){
      const p=R*(lead+u)/hypot(lead+u,d);
      for(let q=H0;q<U;q+=step){
        if(4*q*(q-d-step)>Z*(q+step-H0)**2+.00002)continue;
        const margin=radius(q+h+step)/hypot(1,Math.max(0,d+step-q)/lead)-p;
        if(margin<.0001)throw Error('analytic '+[u,cap,d,q,margin]);
        gap=Math.min(gap,margin);
      }
    }
 }
 return gap;
}
function knot(type,mode,m){
 const sign=1;
 const c=Math.max(J,Math.min(A,(m-D)/(sign*b)));
 return mode===0?[J,c]:[c,A];
}
function row(type){
 const cache=new Map();
 let least=[100],visits=0,leaves=0,nodes=0,samples=0;
 function cell(m,d){
   if(!cache.has(m))cache.set(m,new Map());
   const line=cache.get(m);
   if(!line.has(d)){
      nodes++;
      const base=initial(type,m,d),data=new Map();
      line.set(d,t=>{
       if(!data.has(t)){samples++;data.set(t,price(0,m,d,t).map(v=>base-v));}
       return data.get(t);
      });
   }
   return line.get(d);
 }
 function recur(m,u,d,e,mode,w,z,depth){
  visits++;
  const dx=u-m,dy=e-d,dw=z-w;
  let xerr=(4)*dx*dx/8;
  let yerr=19*dy*dy/8;
  const [s0,s1]=knot(type,mode,m),[t0,t1]=knot(type,mode,u),span=Math.max(s1-s0,t1-t0);
  if(span<1e-10)return;
  if(Math.abs(t0-s0)+Math.abs(t1-s1)>1e-10)xerr=255*dx*dx/8;
  let Hess=40;
  if(u<=D+(b*J)+1e-10){
    const x0=D+b*J;
    const c=u*D/(x0*x0),q=2*b/x0;
    Hess=u*(c*c/3+q*c/2)+u*c*c+(q*c+c*c)*14;
  }
  if(type)xerr+=dx/2;
  const terr=Hess*span*span*dw*dw/8;
  const y=new Float64Array(splits.length).fill(100);
  for(const x of [m,u]){
    const [l,r]=knot(type,mode,x);
    for(const v of [d,e]){const c=cell(x,v);
      for(const a of [w,z]){
        const vals=c(l+a*(r-l));
        for(let j=0;j<vals.length;j++)y[j]=Math.min(y[j],vals[j]);
      }
    }
  }
  const gap=Math.max(...y)-xerr-yerr-terr;
  if(gap>.0026){
    leaves++;if(gap<least[0])least=[gap,m,d,mode,w];
    return;
  }
  if(depth>42||Math.max(xerr,yerr,terr)<.00002)throw Error([type,m,u,d,e,mode,w,z,depth,gap,xerr,yerr,terr,visits,nodes,samples]);
  if(yerr>=xerr&&yerr>=terr){
     const h=(d+e)/2;
     recur(m,u,d,h,mode,w,z,depth+1);recur(m,u,h,e,mode,w,z,depth+1);
  }else if(xerr>=terr){
     const h=(m+u)/2;
     recur(m,h,d,e,mode,w,z,depth+1);recur(h,u,d,e,mode,w,z,depth+1);
  }else{
     const h=(w+z)/2;
     recur(m,u,d,e,mode,w,h,depth+1);recur(m,u,d,e,mode,h,z,depth+1);
  }
 }
 const sign=1;
 const xs=[0,...boxes[0].map(x=>x[0]),D+b*J,breakM,outer]; if(type)xs.push(2*D+b*F,2*D+b*F+(8.1-7.47));
 const ys=[0,H0,H0+Q,Ua,...boxes[0].map(x=>x[1])].sort((a,b)=>a-b);
 for(let i=1;i<xs.length;i++)for(let j=1;j<ys.length;j++){
    const m=xs[i-1],u=xs[i],d=ys[j-1],e=ys[j];
    if(u-m<1e-9||e-d<1e-9||(!type&&analytic(0,u,e)))continue;
    for(const mode of [0,1])recur(m,u,d,e,mode,0,1,0);
 }
 return [type,visits,leaves,nodes,samples,Math.floor(least[0]*1e6)];
}


console.log(JSON.stringify({rectangles:Math.floor(1e6*analyticCheck()),inside:row(0),cross:row(1),stations:crossCache.size,scans}));
