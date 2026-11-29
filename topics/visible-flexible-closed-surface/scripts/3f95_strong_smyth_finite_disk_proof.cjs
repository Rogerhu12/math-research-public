#!/usr/bin/env node
'use strict';

// Fixed-point intervals and scalar radial metric. The ODE and the
// quaternion-free real-frame comparison are proved in the companion notes.
const PREC=170n, UNIT=1n<<PREC;
const ZERO=[0n,0n],ONE=[UNIT,UNIT];
function floor(p,q) {let w=p/q;if(p<0n&&p%q)w-=1n;return w;}
function ceil(p,q){return -floor(-p,q);}
function rr(p,q=1n){p=BigInt(p);q=BigInt(q);return [floor(p*UNIT,q),ceil(p*UNIT,q)];}
function plus(a,b){return [a[0]+b[0],a[1]+b[1]];}
function minus(a){return [-a[1],-a[0]];}
function absI(a){return a[1]>-a[0]?a[1]:-a[0];}
function prod(a,b) {
 const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];
 let lo=p,hi=p;for(const z of [q,r,s]){if(z<lo)lo=z;if(z>hi)hi=z;}
 return [lo>>PREC,-((-hi)>>PREC)];
}
function frac(a,n,d=1) {
 let x=BigInt(n),y=BigInt(d);
 return x<0n?[floor(a[1]*x,y),ceil(a[0]*x,y)]:[floor(a[0]*x,y),ceil(a[1]*x,y)];
}
function inv(a){if(a[0]<=0n)throw Error('Division by a nonpositive interval');return [floor(UNIT*UNIT,a[1]),ceil(UNIT*UNIT,a[0])];}
function isum(fn,n){let x=ZERO;for(let i=0;i<n;i++)x=plus(x,fn(i));return x;}
function ipow(a,n){let x=ONE;for(let i=0;i<n;i++)x=prod(x,a);return x;}
function fact(n){let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v;}
function iexp(a){
 if(absI(a)>3n*UNIT)throw Error('exp interval outside proven Taylor range');
 let term=ONE,sum=ONE;
 for(let i=1;i<=90;i++){term=frac(prod(term,a),1,i);sum=plus(sum,term);}
 if(3n**91n*UNIT*92n>=fact(91)*89n)throw Error('Unpaid exponential tail');
 return [sum[0]-1n,sum[1]+1n];
}
function choose(n,k) {
 if(k<0||k>n)return 0n;
 let c=1n;for(let i=1;i<=Math.min(k,n-k);i++)c=c*BigInt(n+1-i)/BigInt(i);
 return c;
}
function eseries(a,mult=1) {
 const out=[iexp(frac(a[0],mult))];
 for(let n=1;n<a.length;n++)out.push(frac(isum(j=>frac(prod(a[j+1],out[n-j-1]),(j+1)*mult),n),1,n));
 return out;
}
const ETA=rr(-93,50),XI=rr(129,2000),R=rr(997,500);
const E2=prod(ETA,ETA),Q4=frac(prod(XI,XI),4),R2=prod(R,R);
function originCoefficients(){
 const lam=[ZERO],pos=[ONE],neg=[ONE];
 for(let i=1;i<=48;i++){
  let v=minus(prod(E2,pos[i-1]));
  if(i>=2)v=plus(v,prod(Q4,neg[i-2]));
  lam.push(frac(v,1,4*i*i));
  for(const [seq,sign] of [[pos,1],[neg,-1]])seq.push(frac(isum(j=>frac(prod(lam[j+1],seq[i-j-1]),2*(j+1)*sign),i),1,i));
 }return lam;
}
const origin=originCoefficients();
function originJets(t,d) {
 const tail=rr(64n*25n**49n,390n*64n**49n)[1],power=[ONE];
 for(let i=1;i<=96;i++)power.push(prod(power[i-1],t));
 const z=[];
 for(let k=0;k<=d;k++){
  let v=ZERO;for(let n=Math.ceil(k/2);n<=48;n++)v=plus(v,frac(prod(origin[n],power[2*n-k]),choose(2*n,k)));
  const err=tail*32n**BigInt(k);z.push([v[0]-err,v[1]+err]);
 }return z;
}
function ode(t,l,p,d) {
 const lam=[l],vel=[p],ep=[iexp(frac(l,2))],en=[iexp(frac(l,-2))],inverse=[inv(t)];
 for(let k=0;k<d;k++){
  if(k){
   ep.push(frac(isum(j=>frac(prod(lam[j+1],ep[k-j-1]),2*(j+1)),k),1,k));
   en.push(frac(isum(j=>frac(prod(lam[j+1],en[k-j-1]),-2*(j+1)),k),1,k));
   inverse.push(minus(prod(inverse[k-1],inverse[0])));
  }
  let f=minus(plus(isum(j=>prod(inverse[j],vel[k-j]),k+1),prod(E2,ep[k])));
  let b=prod(prod(t,t),en[k]);
  if(k)b=plus(b,frac(prod(t,en[k-1]),2));if(k>=2)b=plus(b,en[k-2]);
  f=plus(f,prod(Q4,b));
  lam.push(frac(vel[k],1,k+1));vel.push(frac(f,1,k+1));
 }return [lam,vel];
}
function evaluate(a,h) {let v=a[a.length-1];for(let i=a.length-2;i>=0;i--)v=plus(a[i],prod(h,v));return v;}
function radialMetric(spans) {
 const N=Math.max(256,spans),sub=N/spans,h=rr(1,N),width=rr(1,spans);
 if(!Number.isInteger(sub))throw Error('Nonuniform radial source');
 const data=[];let l,p;
 function jetRange(i,len,d) {
  const t=rr(i,N),cell=[t[0],rr(i+len,N)[1]];
  if(i<N/8) {
   if(i+len>N/8)throw Error('Origin interval crossed');
   return [originJets(t,d),originJets(cell,d+1)];
  }
  const rad=rr(len,N),tl=plus(l,prod(rr(-2),rad)),tr=plus(l,prod(rr(2),rad));
  const pl=plus(p,prod(rr(-6),rad)),pr=plus(p,prod(rr(6),rad));
  return [ode(t,l,p,d)[0],ode(cell,[tl[0],tr[1]],[pl[0],pr[1]],d+1)[0]];
 }
 for(let i=0;i<N;i++){
  if(i===N/8)[l,p]=originJets(rr(i,N),1);
  if(i%sub===0){
   const [at,vl]=jetRange(i,sub,10),t=rr(i,N),cell=[t[0],rr(i+sub,N)[1]];
   const ea=eseries(at,2).map(v=>prod(R2,v)),eb=eseries(vl,2).map(v=>prod(R2,v));
   data.push({at:ea,range:eb,velocity:vl[1],t,cell,width});
  }
  if(i>=N/8){
   const t=rr(i,N),cell=[t[0],rr(i+1,N)[1]];
   const [a,b]=ode(t,l,p,14),r1=2n*h[1],r2=6n*h[1];
   const [ar,br]=ode(cell,[l[0]-r1,l[1]+r1],[p[0]-r2,p[1]+r2],15);
   l=plus(evaluate(a,h),prod(ar[15],ipow(h,15)));
   p=plus(evaluate(b,h),prod(br[15],ipow(h,15)));
  }
 }return data;
}
function targetBernstein(q,d,weight) {
 function coefficient(arr,t,j) {
  if(!weight)return arr[j];
  let a=prod(prod(t,t),arr[j]);if(j)a=plus(a,frac(prod(t,arr[j-1]),2));
  if(j>=2)a=plus(a,arr[j-2]);return a;
 }
 const terms=[];for(let j=0;j<=d;j++)terms.push(prod(coefficient(q.at,q.t,j),ipow(q.width,j)));
 const rem=absI(prod(coefficient(q.range,q.cell,d+1),ipow(q.width,d+1)));
 return Array.from({length:d+1},(_,i)=>{
  let a=ZERO;for(let j=0;j<=i;j++)a=plus(a,frac(terms[j],choose(i,j),choose(d,j)));
  return [a[0]-rem,a[1]+rem];
 });
}
// A sheet stores exact balanced Laurent coefficients and exact Bernstein
// coefficients. The denominator is shared by every entry. Odd trigonometric
// functions carry their purely imaginary Fourier coefficients as signed
// integers; a product of two odd rows contributes a minus sign.
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a;}
function lcm(a,b){return a/gcd(a,b)*b;}
function absolute(x){return x<0n?-x:x;}
function bitlen(x){return x===0n?0:absolute(x).toString(2).length;}
const binary=new DataView(new ArrayBuffer(8));
function dyadic(v){
 if(!Number.isFinite(v))throw new Error('Non-finite native coefficient');
 binary.setFloat64(0,v,true);const b=binary.getBigUint64(0,true),e=Number((b>>52n)&2047n);
 const m=(b&((1n<<52n)-1n))+(e?1n<<52n:0n);
 return [b>>63n?-m:m,e?e-1075:-1074];
}
function literalIntegers(values){
 const words=Array.from(values,dyadic);
 let power=0;for(const [m,e] of words)if(m!==0n)power=Math.max(power,-e);
 return {scale:1n<<BigInt(power),data:words.map(([m,e])=>m===0n?0n:m<<BigInt(power+e))};
}
function nativeSpan(native,n,modes,j) {
 const cols=modes+1,N=BigInt(n),k=20n*N*N,den=2n*k*native.scale;
 function word(i,d,c,m){return native.data[((i*3+d)*3+c)*cols+m];}
 let all=[];
 for(let c=0;c<3;c++){
  const rows=Array.from({length:6},()=>Array(2*modes+1).fill(0n));
  for(let m=0;m<=modes;m++){
   const p=k*word(j,0,c,m),q=k*word(j+1,0,c,m),v=4n*N*word(j,1,c,m),w=4n*N*word(j+1,1,c,m);
   const a=[p,p+v,p+2n*v+word(j,2,c,m),q-2n*w+word(j+1,2,c,m),q-w,q];
   for(let r=0;r<6;r++){
    if(m===0){if(c!==1)rows[r][modes]=2n*a[r];}
    else{rows[r][modes+m]=c===1?-a[r]:a[r];rows[r][modes-m]=a[r];}
   }
  }all.push({a:rows,den,m:modes,odd:c===1});
 }return all;
}
function combine(a,b,sign=1n) {
 if(a.odd!==b.odd||a.m!==b.m||a.a.length!==b.a.length)throw Error('Incompatible polynomial types');
 const den=lcm(a.den,b.den),s=den/a.den,t=sign*(den/b.den);
 return {m:a.m,odd:a.odd,den,a:a.a.map((r,i)=>r.map((v,j)=>s*v+t*b.a[i][j]))};
}
function dt(a,n) {
 const k=BigInt(n*(a.a.length-1));
 return {...a,a:a.a.slice(0,-1).map((r,i)=>r.map((v,j)=>k*(a.a[i+1][j]-v)))};
}
function du(a){
 const sign=a.odd?-1:1;
 return {...a,odd:!a.odd,a:a.a.map(r=>r.map((v,i)=>BigInt(sign*3*(i-a.m))*v))};
}
function angularVector(p){return [combine(du(p[0]),p[1],-1n),combine(du(p[1]),p[0]),du(p[2])];}
function removeZero(a,n){
 if(a.a[0].some(x=>x!==0n))throw Error('Expected a removable factor t at the pole');
 const d=a.a.length-1,k=BigInt(d*n);
 let mul=1n;for(let i=1;i<=d;i++)mul=lcm(mul,BigInt(i));
 return {...a,den:a.den*mul,a:a.a.slice(1).map((r,i)=>r.map(v=>v*k*(mul/BigInt(i+1))))};
}
function product(a,b){
 const d=a.a.length-1,e=b.a.length-1,h=d+e,m=a.m+b.m,rows=Array(h+1).fill(0n);
 let A=0n,B=0n;for(const r of a.a)for(const x of r)if(absolute(x)>A)A=absolute(x);
 for(const r of b.a)for(const x of r)if(absolute(x)>B)B=absolute(x);
 const coefMax=A*B*BigInt(Math.min(2*a.m+1,2*b.m+1))*BigInt(Math.min(d+1,e+1))*
               choose(d,Math.floor(d/2))*choose(e,Math.floor(e/2));
 const bits=BigInt(bitlen(coefMax)+3),radix=1n<<bits,mask=radix-1n,half=radix/2n;
 function pack(xs){let z=0n;for(let i=xs.length-1;i>=0;i--)z=(z<<bits)+xs[i];return z;}
 const ap=a.a.map((r,i)=>pack(r)*choose(d,i)),bp=b.a.map((r,i)=>pack(r)*choose(e,i));
 for(let i=0;i<=d;i++)for(let j=0;j<=e;j++)rows[i+j]+=ap[i]*bp[j];
 let scale=1n;for(let i=0;i<=h;i++)scale=lcm(scale,choose(h,i));
 const sign=a.odd&&b.odd?-1n:1n;
 const values=rows.map((z,i)=>{
  const r=[],f=sign*(scale/choose(h,i));
  for(let k=0;k<2*m+1;k++){let v=z&mask;if(v>=half)v-=radix;r.push(v*f);z=(z-v)>>bits;}
  if(z!==0n)throw Error('Incomplete balanced convolution');return r;
 });
 return {a:values,m,den:a.den*b.den*scale,odd:a.odd!==b.odd};
}
function dotExact(a,b){return combine(combine(product(a[0],b[0]),product(a[1],b[1])),product(a[2],b[2]));}
function range(a,target=null){
 let lo,hi;
 for(let i=0;i<a.a.length;i++){
  const r=a.a[i],c=r[a.m]*UNIT,t=target?target[i]:ZERO;
  let osc=0n;for(let k=0;k<r.length;k++)if(k!==a.m)osc+=absolute(r[k]);
  const l=floor(c-osc*UNIT,a.den)-t[1],h=ceil(c+osc*UNIT,a.den)-t[0];
  if(i===0||l<lo)lo=l;if(i===0||h>hi)hi=h;
 }return [lo,hi];
}
function exactGram(native,n,modes,state,j) {
 const P=nativeSpan(native,n,modes,j),T=P.map(a=>dt(a,n)),rawU=angularVector(P);
 const U=j===0?rawU.map(a=>removeZero(a,n)):rawU;
 const E=dotExact(T,T),F=dotExact(T,U),G=dotExact(U,U);
 const et=targetBernstein(state,E.a.length-1,false),gt=targetBernstein(state,G.a.length-1,j!==0);
 const min=et.reduce((a,b)=>a<b[0]?a:b[0],et[0][0]);
 if(min<=0n)throw Error('Degenerate radial metric bound');
 const e=absI(range(E,et)),f=absI(range(F)),g=absI(range(G,gt));
 const N=BigInt(n),J=BigInt(j),div=j?J:1n,num=j?N:1n;
 const a=ceil(e*UNIT,min),b=ceil(f*UNIT*num,min*div),d=ceil(g*UNIT*num*num,min*div*div);
 return {bound:(a>d?a:d)+b,components:[a,b,d],P,T,U,rawU};
}
function elevate(a,D){
 const degree=a.a.length-1;if(degree===D)return a;
 if(degree>D)throw Error('Cannot lower a Bernstein degree here');
 let den=1n;for(let i=0;i<=D;i++)den=lcm(den,choose(D,i));
 const rows=[];
 for(let i=0;i<=D;i++){
  const r=Array(2*a.m+1).fill(0n),f=den/choose(D,i);
  for(let j=Math.max(0,i-D+degree);j<=Math.min(degree,i);j++){
   const w=f*choose(degree,j)*choose(D-degree,i-j);
   for(let k=0;k<r.length;k++)r[k]+=w*a.a[j][k];
  }rows.push(r);
 }return {...a,den:a.den*den,a:rows};
}
function added(a,b,sign=1n) {
 const d=Math.max(a.a.length,b.a.length)-1;return combine(elevate(a,d),elevate(b,d),sign);
}
function scale(a,p,q=1n) {return {...a,den:a.den*q,a:a.a.map(r=>r.map(v=>p*v))};}
function addConst(a,p,q=1n){
 if(a.odd)throw Error('Cannot shift an odd channel');
 return {...a,den:a.den*q,a:a.a.map(r=>r.map((v,j)=>q*v+(j===a.m?a.den*p:0n)))};
}
function tpoly(j,N){
 return {a:[[BigInt(j)],[BigInt(j+1)]],den:BigInt(N),m:0,odd:false};
}
function ratioRange(a,t,div) {
 if(!div)return range(a);
 let w=div===1?t:product(t,t);w=elevate(w,a.a.length-1);
 let lo=null,hi=null;
 for(let i=0;i<a.a.length;i++){
  const den=w.a[i][0]*a.den;
  if(den<0n)throw Error('Negative Bernstein denominator');
  if(den===0n){if(a.a[i].some(v=>v!==0n))throw Error('Pole numerator did not cancel');continue;}
  const r=a.a[i],c=r[a.m];let d=0n;
  for(let k=0;k<r.length;k++)if(k!==a.m)d+=absolute(r[k]);
  const l=floor((c-d)*w.den*UNIT,den),h=ceil((c+d)*w.den*UNIT,den);
  if(lo===null||l<lo)lo=l;if(hi===null||h>hi)hi=h;
 }if(lo===null)throw Error('Empty rational Bernstein partition');
 return [lo,hi];
}
function rootInt(n){
 if(n<0n)throw Error('Square root of a negative bound');if(n===0n)return 0n;
 let a=1n<<BigInt(Math.ceil(bitlen(n)/2));
 for(;;){const b=(a+n/a)/2n;if(b>=a)return a;a=b;}
}
function sqrtUpper(x){return rootInt(x*UNIT)+1n;}
function vecNorm(v,t,k=0) {
 let a=0n;for(const f of v){const r=absI(ratioRange(f,t,k));a+=r*r;}
 return rootInt(a)+1n;
}
function crossExact(a,b){
 return [0,1,2].map(i=>combine(product(a[(i+1)%3],b[(i+2)%3]),
                               product(a[(i+2)%3],b[(i+1)%3]),-1n));
}
function shapeBounds(g,state,j,N) {
 const {P,T,rawU}=g,t=tpoly(j,N),tt=product(t,t);
 const nt=crossExact(T,rawU);
 const z=range(P[2]);
 if(z[0]<=rr(4,5)[1])throw Error('The axial field needs its transition pieces');
 const angularDet=combine(product(P[0],rawU[1]),product(P[1],rawU[0]),-1n);
 const azimuth=ratioRange(angularDet,t,2)[0];
 const offset=[P[0],P[1],addConst(P[2],-79n,100n)];
 const support=ratioRange(dotExact(nt,offset),t,1)[0];
 const metric=targetBernstein(state,8,false);
 const amin=metric.reduce((a,b)=>a<b[0]?a:b[0],metric[0][0]);
 const amax=metric.reduce((a,b)=>a>b[1]?a:b[1],metric[0][1]);
 const W=floor(support*UNIT*UNIT,amax*(UNIT+g.bound));
 const norm=sqrtUpper(range(dotExact(P,P))[1]);
 const rho=sqrtUpper(range(combine(product(P[0],P[0]),product(P[1],P[1])))[1]);
 const h=rho+rr(2197,1000)[1],v=absI(plus(z,rr(233,1000)));
 const mixed=rootInt(h*h+v*v)+1n;
 const p=(state.velocity[0]+state.velocity[1])>>1n,err=absI(plus(state.velocity,[-p,-p]));
 const PT=T.map(f=>dt(f,N)),UT=rawU.map(f=>dt(f,N)),UU=angularVector(rawU);
 const A=PT.map((a,i)=>added(a,scale(T[i],p,UNIT),-1n));
 const B=UT.map((a,i)=>added(added(product(t,a),rawU[i],-1n),scale(product(t,rawU[i]),p,UNIT),-1n));
 const C=UU.map((a,i)=>added(added(a,product(t,T[i])),scale(product(tt,T[i]),p,UNIT)));
 const t1=vecNorm(T,t),tu=vecNorm(rawU,t,1);
 const aa=vecNorm(A,t)+ceil(err*t1,UNIT),bb=vecNorm(B,t,2)+ceil(err*tu,UNIT);
 const cc=vecNorm(C,t,2)+ceil(err*t1,UNIT);
 const K=ceil(((aa>cc?aa:cc)+bb)*UNIT*UNIT,amin*(UNIT-g.bound));
 return {W,K,norm,mixed,z:z[0],azimuth};
}

function embedScalar(a,m){
 if(a.m!==0||a.odd)throw Error('Expected a radial scalar');
 return {...a,m,a:a.a.map(r=>{const v=Array(2*m+1).fill(0n);v[m]=r[0];return v;})};
}
function extraGeometry(g,j,N){
 const P=g.P,t=tpoly(j,N),tt=product(t,t);
 const one={m:0,odd:false,den:1n,a:[[1n]]};
 const D=added(one,scale(tt,8649n,10000n));
 const p=[added(product(P[0],D),embedScalar(scale(t,997n,500n),P[0].m),-1n),
          product(P[1],D),
          added(product(addConst(P[2],-93n,50n),D),embedScalar(scale(tt,997n*93n,500n*100n),P[2].m))];
 const gap=ceil(vecNorm(p,t)*UNIT,range(D)[0]);
 let rim=null;
 if(j===N-1){
  const end=a=>({...a,a:[a.a[a.a.length-1]]}),T=g.T.map(end),U=g.rawU.map(end),UU=angularVector(U);
  const B=combine(product(dotExact(T,U),dotExact(UU,U)),product(dotExact(U,U),dotExact(UU,T)),-1n);
  rim=range(B)[0];
 }
 return {gap,rim};
}
function lowerWitness(g,state,j,N) {
 if(j===0)return null;
 function angularValue(a,axis){
  if(a.odd)return 0n;const row=a.a[0];
  let sum=0n;for(let k=0;k<row.length;k++)sum+=(axis&&((k-a.m)%2!==0))?-row[k]:row[k];
  return sum;
 }
 let best={bound:0n,axis:0,component:'E'};
 for(const axis of [0,1])for(const [vec,weighted,component] of [[g.T,false,'E'],[g.rawU,true,'G']]){
  let num=0n;const den=vec[0].den**2n;
  if(vec.some(v=>v.den!==vec[0].den))throw Error('Point scales differ');
  for(const a of vec){const w=angularValue(a,axis);num+=w*w;}
  let target=state.at[0];if(weighted)target=prod(target,ipow(state.t,2));
  const x=num*UNIT,dL=target[0]*den-x,dH=x-target[1]*den,sep=dL>dH?dL:dH;
  const lb=sep>0n?floor(sep*UNIT,den*target[1]):0n;
  if(lb>best.bound)best={bound:lb,axis,component};
 }return best;
}
function verify(data,n,m) {
 const metric=radialMetric(n),nat=literalIntegers(data),upper={gram:0n,K:0n,norm:0n,mixed:0n};
 const lower={W:10n*UNIT,z:10n*UNIT,azimuth:10n*UNIT};
 let gap=0n,rim=null,witness={bound:0n,j:0,axis:0,component:"E"};
 for(let j=0;j<n;j++) {
  const g=exactGram(nat,n,m,metric[j],j);
  if(g.bound>=UNIT)throw Error('Relative metric does not give an immersion');
  const v=shapeBounds(g,metric[j],j,n);v.gram=g.bound;
  const e=extraGeometry(g,j,n),w=lowerWitness(g,metric[j],j,n);
  if(e.gap>gap)gap=e.gap;if(e.rim!==null)rim=e.rim;
  if(w&&w.bound>witness.bound)witness={...w,j};
  for(const k of Object.keys(upper))if(v[k]>upper[k])upper[k]=v[k];
  for(const k of Object.keys(lower))if(v[k]<lower[k])lower[k]=v[k];
 }
 const all={...upper,...lower,gap,rim,witness:witness.bound};
 function outward(x,low) {
  const digits=19n,pow=10n**digits,a=low?floor(x*pow,UNIT):ceil(x*pow,UNIT);
  return (a/pow).toString()+'.'+(a%pow).toString().padStart(Number(digits),'0');
 }
 const decimal=Object.fromEntries(Object.entries(all).map(([k,v])=>[k,outward(v,k in lower||k==="rim"||k==="witness")]));
 return {denominator:UNIT.toString(),dyadic:Object.fromEntries(Object.entries(all).map(([k,v])=>[k,v.toString()])),
         outward:decimal,nativeDenominatorBits:bitlen(nat.scale)-1,spans:n,threefoldHarmonics:m,
         closedAngularDomain:true,regularPoleIncluded:true,
         lowerWitness:{component:witness.component,t:[witness.j,n],u:witness.axis?"pi/3":"0"},
         reachAtLeast059:gap*1000n<43n*UNIT&&rim>0n&&lower.W>0n&&lower.azimuth>0n&&lower.z*100n>79n*UNIT&&upper.K*1000n<1667n*UNIT&&upper.gram*1000000n<UNIT,
         reachAtLeast063:gap*1000n<43n*UNIT&&rim>0n&&lower.W>0n&&lower.azimuth>0n&&lower.z*100n>79n*UNIT&&upper.K*1000n<1565n*UNIT&&upper.gram*1000000n<UNIT,
         localGeometryPassed:upper.K*100n<884n*UNIT&&lower.W*1000n>113n*UNIT
          &&upper.norm*1000n<1873n*UNIT&&upper.mixed*1000n<3759n*UNIT,
         radiallyEmbedded:lower.W>0n&&lower.z*100n>79n*UNIT&&lower.azimuth>0n,
         gramThresholdPassed:upper.gram*1000000n<=UNIT};
}
function main(argv) {
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const source=path.resolve(argv[0]);
 const spec=JSON.parse(fs.readFileSync(source,'utf8')),args=spec.parameters,shape=spec.shape;
 if(spec.schema!=='physical-polar-quintic-disk-v1'||spec.dtype!=='<f8'||shape.length!==4||
      shape[1]!==3||shape[2]!==3||args.eta!==-1.86||args.xi!==.0645||args.R!==1.994)throw Error('Unknown disk or metric');
 const file=fs.readFileSync(path.join(path.dirname(source),spec.filename));
 const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
 if(sha(file)!==spec.sha256||(argv[1]&&spec.sha256!==argv[1]))throw Error('Finite disk identity changed');
 const n=shape[0]-1,m=shape[3]-1;
 if(n<32||n>512||(n&(n-1))!==0||m<1||m>64||file.length!==(n+1)*9*(m+1)*8)
  throw Error('Invalid complete radial/angular shape');
 const v=new DataView(file.buffer,file.byteOffset,file.byteLength);
 const data=Array.from({length:file.length/8},(_,i)=>v.getFloat64(8*i,true));
 for(let i=0;i<9*(m+1);i++){
  if(i===2*(m+1)||i===3*(m+1)||i===8*(m+1))continue;
  if(data[i]!==0)throw Error('The pole does not have a Cartesian two-jet');
 }
 if(data[3*(m+1)]<=0)throw Error('Degenerate central tangent');
 const proof=verify(data,n,m);
 console.log(JSON.stringify({stage:'entire-regular-finite-Darboux-disk',fieldSHA:spec.sha256,
                             consumerSHA:sha(fs.readFileSync(__filename)),...proof}));
}
module.exports={verify};
if(require.main===module)main(process.argv.slice(2));
