#!/usr/bin/env node
'use strict';
// The 170-bit interval primitives and exact balanced-Laurent/Bernstein
// multiplication below reproduce the public R355 integer engine. This copy
// keeps the registered R355 source byte identity intact.
const crypto=require('node:crypto');
const {r327Meridian}=require('./3f95_strong_oblate_native.cjs');
const {waistTrace,motherGeom,waistBranch}=require('./3f95_strong_waist_neumann.cjs');
const {alignedReceiver,finiteSample}=require('./3f95_strong_waist_reflected.cjs');
const {D3H,poly}=require('./3f95_strong_oblate_positions.cjs');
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
function literalClosed(z,d){
 const {sp,nodes,ch,width}=z,ks=[...new Set([...nodes,...width.map(w=>1-w)])].sort((a,b)=>a-b),raw=finiteSample(sp,nodes,ks),
  last=sp.at(-1),md=sp[0].length-1,target=last.map((a,m)=>a.map((v,c)=>[c===2?m===0?.35:0:v[0],m===0&&c===2?-d.S:0,0])),
  df=last.map((a,m)=>a.map((v,c)=>v.map((x,i)=>target[m][c][i]-x)));
 for(let j=0;j<raw.length;j++){const t=ks[j];for(let m=0;m<=md;m++)for(let c=0;c<3;c++)for(let r=0;r<3;r++){
  for(let h=0;h<3;h++){const w=width[h],u=(t-1+w)/w;if(u>0)raw[j][m][c][r]+=df[m][c][h]*poly(D3H[3+h],Math.min(1,u),r)*w**(h-r);}}}
 raw[0]=sp[0].map(a=>a.map(v=>v.slice()));raw[raw.length-1]=target;
 const metric=ks.map(t=>{const g=motherGeom(t,d);return [g.B,d.S*g.fp,-(d.S**2)*g.K*g.B];});
 metric[0]=[0,d.S,0];metric[metric.length-1]=[1,0,0];
 return {ks,raw,metric,S:d.S};
}
function exactNumber(x){const [v,e]=dyadic(x);return e<0?[v,1n<<BigInt(-e)]:[v<<BigInt(e),1n];}
function exactSpan(data,j,m,M,t,numeric=false){
 const a=exactNumber(t[j]),b=exactNumber(t[j+1]),den=lcm(a[1],b[1]),an=a[0]*(den/a[1]),bn=b[0]*(den/b[1]),
  W=bn-an,Q=den,k=20n*Q*Q,length=[W,Q],rows=Array.from({length:6},()=>Array(2*m+1).fill(0n)),
  dataSet=[];for(let i=0;i<=M;i++)dataSet.push(...data(j,i),...data(j+1,i));const nat=literalIntegers(dataSet);
 for(let i=0;i<=M;i++){const [p0,v0,a0,p1,v1,a1]=nat.data.slice(6*i,6*i+6),p=k*p0,q=k*p1,
  v=4n*Q*W*v0,w=4n*Q*W*v1,bb=[p,p+v,p+2n*v+W*W*a0,q-2n*w+W*W*a1,q-w,q];
  for(let r=0;r<6;r++){if(i===0){if(!numeric)rows[r][m]=2n*bb[r];}
   else{rows[r][m+i]=numeric?-bb[r]:bb[r];rows[r][m-i]=bb[r];}}}
 return {sheet:{m,odd:numeric,den:2n*k*nat.scale,a:rows},t:{a:[[an],[bn]],m:0,den:Q,odd:false},length};
}
function embedZero(a,m){if(a.m!==0||a.odd)throw Error('Bad radial scalar');return {...a,m,a:a.a.map(q=>{const r=Array(2*m+1).fill(0n);r[m]=q[0];return r;})};}
function certifyLiteral(z,options={}){
 const {ks,raw,metric,S}=z,modes=raw[0].length-1,s=exactNumber(S),Smin=floor(s[0]*UNIT,s[1]),Smax=ceil(s[0]*UNIT,s[1]),ss={m:0,odd:false,den:s[1]*s[1],a:[[s[0]*s[0]]]},
  out={gram:0n,K:0n,W:10n*UNIT,norm:0n,mixed:0n,azimuth:100n*UNIT,entry:1},end=options.end??ks.length-1;
 for(let j=options.start||0;j<end;j++){const x=[0,1,2].map(c=>exactSpan((i,m)=>raw[i][m][c],j,modes,modes,ks,c===1)),
  P=x.map(q=>q.sheet),t=x[0].t,[w,Q]=x[0].length,dt0=a=>scale(dt(a,1),Q,w),
  T=P.map(dt0),U=angularVector(P),B=exactSpan((i,m)=>metric[i],j,0,0,ks,false).sheet,fmin=ratioRange(B,t,1)[0],fmax=ratioRange(B,t,1)[1];
  if(fmin<=0n)throw Error('Nonpositive warp/t');
  const E=dotExact(T,T),F=dotExact(T,U),G=dotExact(U,U),e=absI(range(added(E,embedZero(ss,E.m),-1n))),
  f=absI(ratioRange(F,t,1)),g=absI(ratioRange(added(G,embedZero(product(B,B),G.m),-1n),t,2));
  const eg=ceil(e*UNIT*UNIT,Smin*Smin),fg=ceil(f*UNIT*UNIT,Smin*fmin),gg=ceil(g*UNIT*UNIT,fmin*fmin),
  gram=(eg>gg?eg:gg)+fg;if(gram>out.gram){out.gram=gram;out.entry=j;}
  if(gram>=UNIT)throw Error('Not an immersion');
  if(options.geometry===false)continue;
  const PT=T.map(dt0),UT=U.map(dt0),UU=angularVector(U),A=vecNorm(PT,t),
   Bv=vecNorm(UT.map((v,i)=>added(product(t,v),U[i],-1n)),t,2),
   Cv=vecNorm(UU.map((v,i)=>added(v,product(t,T[i]))),t,2),
   an=ceil(A*UNIT*UNIT,Smin*Smin),bn=ceil(Bv*UNIT*UNIT,Smin*fmin),cn=ceil(Cv*UNIT*UNIT,fmin*fmin),
   K=ceil(((an>cn?an:cn)+bn)*UNIT,UNIT-gram);
  if(K>out.K)out.K=K;
  const nt=crossExact(T,U),sup=ratioRange(dotExact(nt,P),t,1)[0],
   W=floor(sup*UNIT*UNIT*UNIT,Smax*fmax*(UNIT+gram)),nn=sqrtUpper(range(dotExact(P,P))[1]),
   rrho=sqrtUpper(range(combine(product(P[0],P[0]),product(P[1],P[1])))[1]),
   zz=range(P[2]),mix=rootInt((rrho+rr(2197,1000)[1])**2n+absI(plus(zz,rr(233,1000)))**2n)+1n,
   det=combine(product(P[0],U[1]),product(P[1],U[0]),-1n),az=ratioRange(det,t,2)[0];
  if(W<out.W)out.W=W;if(K>out.K)out.K=K;if(nn>out.norm)out.norm=nn;if(mix>out.mixed)out.mixed=mix;if(az<out.azimuth)out.azimuth=az;
 }
 const numerical=Object.fromEntries(Object.entries(out).map(([k,v])=>[k,typeof v==='bigint'?Number(v)/Number(UNIT):v]));
 return {...numerical,gates:{gram:out.gram<rr(1036,10000000000)[0],K:out.K<rr(3807,1000)[0],W:out.W>rr(667,1000)[1],norm:out.norm<rr(1483,1000)[0]}};
}
function literalI(x){const [n,d]=exactNumber(x);return rr(n,d);}
function rootI(x){if(x[0]<0n)throw Error('Negative square root');return [rootInt(x[0]*UNIT),rootInt(x[1]*UNIT)+1n];}
function trigI(x){
 const m=(x[0]+x[1])>>1n,d=x[1]-m>m-x[0]?x[1]-m:m-x[0],M=[m,m];if(absI(M)>3n*UNIT)throw Error('trig Taylor range');
 let a=ONE,s=ZERO,c=ONE;for(let j=1;j<=84;j++){a=frac(prod(a,M),1,j);if(j%2)s=plus(s,j%4===1?a:minus(a));else c=plus(c,j%4===0?a:minus(a));}
 if(3n**85n*UNIT>=fact(85))throw Error('unpaid trig remainder');return [[s[0]-d-1n,s[1]+d+1n],[c[0]-d-1n,c[1]+d+1n]];
}
function acosR(p){let l=rr(3,2)[0],h=rr(2)[1];for(let it=0;it<156;it++){const m=(l+h)>>1n,c=trigI([m,m])[1];
 if(c[1]<p[0])h=m;else if(c[0]>p[1])l=m;else break;}
 if((h-l)*10n**30n>UNIT)throw Error('Wide meridian turning angle bracket');return [l,h];}
function polynomialJet(P,x,N){return Array.from({length:N+1},(_,j)=>isum(i=>frac(prod(P[i+j],ipow(x,i)),choose(i+j,j)),Math.max(0,P.length-j)));}
function trigJet(P,x,N){const v=polynomialJet(P,x,N),[s,c]=trigI(v[0]),sn=[s],cs=[c];for(let j=1;j<=N;j++){
 sn.push(frac(isum(i=>frac(prod(v[i+1],cs[j-1-i]),i+1),j),1,j));
 cs.push(minus(frac(isum(i=>frac(prod(v[i+1],sn[j-1-i]),i+1),j),1,j)));}return [sn,cs];}
function cosIntegral(P,x){
 const n=18,N=16,H=frac(x,1,2*n),s=absI(H);let sum=ZERO;
 for(let j=0;j<n;j++){const mid=frac(x,2*j+1,2*n),cs=trigJet(P,mid,N)[1],
  r=trigJet(P,[mid[0]-s,mid[1]+s],N)[1][N];let v=ZERO;for(let k=0;k<N;k+=2)v=plus(v,frac(prod(cs[k],ipow(H,k)),1,k+1));
  const error=absI(prod(r,ipow(H,N)));v=[v[0]-error,v[1]+error];sum=plus(sum,frac(prod(H,v),2));}
 return sum;
}
function exactReference(p){
 const a=literalI(.11),Y=literalI(p.Y),L=literalI(p.L),b=literalI(p.bend),q=plus(a,Y),f0=plus(ONE,frac(ipow(a,4),10)),p0=frac(ipow(a,3),40),
  mu2=prod(frac(ipow(a,2),120),inv(f0)),mu=rootI(mu2),Z=prod(mu,Y),xp=iexp(Z),xm=iexp(minus(Z)),sh=frac(plus(xp,minus(xm)),1,2),cs=frac(plus(xp,xm),1,2),
  f=plus(prod(f0,cs),prod(prod(p0,inv(mu)),sh)),vel=plus(prod(p0,cs),prod(prod(mu,f0),sh)),
  en=acosR(minus(vel)),k=prod(prod(mu2,f),inv(rootI(plus(ONE,minus(prod(vel,vel)))))),c=frac(prod(k,L),1,2),T=plus(en,c),P=Array.from({length:8},()=>ZERO),n=p.order;
 function add(i,v){P[i]=plus(P[i],v);}add(1,frac(prod(T,plus(ONE,minus(b))),3,2));add(3,frac(prod(T,plus(ONE,minus(b))),-1,2));add(n,frac(prod(T,b),n+2,2));add(n+2,frac(prod(T,b),-n,2));
 const Q=[T,ZERO,minus(c)],i=cosIntegral(P,ONE),o=cosIntegral(Q,ONE),S0=prod(plus(f,minus(prod(L,o))),inv(i)),
  S=plus(plus(S0,L),q),r0=prod(S0,i);return {a,q,Y,L,mu,mu2,f0,p0,PP:[P,Q],S0,S,r0,
  break:[prod(S0,inv(S)),prod(plus(S0,L),inv(S)),plus(ONE,minus(prod(a,inv(S))))]};}
function refJets(R,t,index,forBound=false){
 const {S,S0,L,a,f0,p0,mu,mu2,PP,r0}=R,s=prod(t,S);
 if(index<2){const w=index===0?S0:L,y=prod(index===0?s:plus(s,minus(S0)),inv(w)),P=PP[index],
   u=prod(S,inv(w));if(forBound)return frac(prod(prod(S,ipow(u,5)),trigJet(P,y,5)[1][5]),1,6);
  const jet=polynomialJet(P,y,1),[sn,cs]=trigI(jet[0]);
  return [plus(index===0?ZERO:r0,prod(w,cosIntegral(P,y))),prod(S,cs),minus(prod(prod(prod(S,u),sn),jet[1]))];}
 const q=plus(S,minus(s));if(index===3){if(forBound)return ZERO;
  return [plus(ONE,frac(ipow(q,4),10)),minus(prod(S,frac(ipow(q,3),40))),prod(ipow(S,2),frac(ipow(q,2),120))];}
 const X=prod(mu,plus(q,minus(a))),xp=iexp(X),xm=iexp(minus(X)),sh=frac(plus(xp,minus(xm)),1,2),cs=frac(plus(xp,xm),1,2),
  f=plus(prod(f0,cs),prod(prod(p0,inv(mu)),sh));if(forBound)return frac(prod(prod(ipow(S,6),ipow(mu2,3)),f),1,720);
 return [f,minus(prod(S,plus(prod(p0,cs),prod(prod(mu,f0),sh)))),prod(prod(ipow(S,2),mu2),f)];}
function referenceMismatch(z,p){
 const R=exactReference(p),kn=z.ks.map(literalI),S=literalI(z.S);let joinGap=0n;
 for(const c of R.break){const e=kn.reduce((v,t)=>{const d=absI(plus(c,minus(t)));return d<v?d:v;},UNIT);if(e>joinGap)joinGap=e;}
 if(joinGap*10n**12n>UNIT)throw Error('True join not represented');
 let error=0n,loc=null,jetMax=[0n,0n,0n];const cache=new Map();
 for(let j=0;j+1<kn.length;j++){const a=kn[j],b=kn[j+1],mid=(a[1]+b[0])/2n,idx=R.break.filter(c=>c[1]<mid).length,w=plus(b,minus(a));
  function get(i){const key=i+','+idx;if(!cache.has(key))cache.set(key,refJets(R,kn[i],idx));return cache.get(key);}
  const v=get(j),u=get(j+1),eps=v.map((t,k)=>{const a=absI(plus(t,minus(literalI(z.metric[j][k])))),b=absI(plus(u[k],minus(literalI(z.metric[j+1][k]))));return a>b?a:b;});
  eps.forEach((val,k)=>{if(val>jetMax[k])jetMax[k]=val;});const e=eps.map(x=>[0n,x]),
  d=absI(refJets(R,[a[0],b[1]],idx,true)),f=[0n,d];
  let er;if(j===0){const jet=plus(plus(frac(prod(e[0],inv(w)),10),frac(e[1],5)),prod(w,e[2]));
    er=plus(jet,prod(f,ipow(w,5)));}
  else{const jet=plus(plus(frac(e[0],2),prod(w,e[1])),frac(prod(ipow(w,2),e[2]),1,10));
    const bound=plus(jet,frac(prod(f,ipow(w,6)),1,64)),near=R.break.some(c=>absI(plus(a,minus(c)))<=joinGap||absI(plus(b,minus(c)))<=joinGap);
    er=prod(plus(bound,[0n,near?5n*joinGap:0n]),inv(a));}
  if(er[1]>error){error=er[1];loc=j;}}
 const es=absI(plus(R.S,minus(S)));return {gates:{warp:error<rr(706,10000000000000)[0],speed:es<rr(12,10000000000000)[0],S:R.S[0]>rr(18,10)[1]&&R.S[1]<rr(183,100)[0]},warpOverT:Number(error)/Number(UNIT),unitsWarp:error.toString(),speed:Number(es)/Number(UNIT),
  unitsSpeed:es.toString(),joinGap:Number(joinGap)/Number(UNIT),rawJets:jetMax.map(q=>Number(q)/Number(UNIT)),worstSpan:loc};
}
function waistBounds(z){
 const i=z.ks.length-2,m=z.raw[0].length-1,P=[0,1,2].map(c=>{const b=exactSpan((j,h)=>z.raw[j][h][c],i,m,m,z.ks,c===1).sheet;return {...b,a:[b.a.at(-1)]};}),
  U=angularVector(P),UU=angularVector(U),G=dotExact(U,U),g=range(G),e=absI(range(addConst(G,-1n))),
  det=range(combine(product(P[0],U[1]),product(P[1],U[0]),-1n))[0],
  k=absI(range(combine(product(U[0],UU[1]),product(U[1],UU[0]),-1n))),Smin=rootInt(g[0]*UNIT),
  curv=ceil(k*UNIT*UNIT,g[0]*Smin),support=floor(det*UNIT,sqrtUpper(g[1])),
  W=range(dotExact(P,P)),radii=[];
 for(const sign of [1n,-1n]){const f=P[0],r=f.a[0];let v=0n;for(let j=0;j<r.length;j++)v+=r[j]*(sign<0n&&(j-f.m)%2!==0?-1n:1n);
  radii.push([floor(v*UNIT,f.den),ceil(v*UNIT,f.den)]);}
 let fm=2n*UNIT;for(let j=0;j<z.ks.length-1;j++){const a=exactSpan((i,m)=>z.metric[i],j,0,0,z.ks,false),f=ratioRange(a.sheet,a.t,1)[0];if(f<fm)fm=f;}
 const axes=[1n,-1n].map(s=>{let v=0n;for(let j=0;j<G.a[0].length;j++)v+=G.a[0][j]*(s<0n&&(j-G.m)%2!==0?-1n:1n);return floor(absolute(v-G.den)*UNIT,G.den);});
 return {minimumWarpOverT:Number(fm)/Number(UNIT),gram:Number(e)/Number(UNIT),K:Number(curv)/Number(UNIT),W:Number(support)/Number(UNIT),
  norm:Number(sqrtUpper(W[1]))/Number(UNIT),radii:radii.map(q=>q.map(v=>Number(v)/Number(UNIT))),axisLower:axes.map(v=>Number(v)/Number(UNIT)),
  gates:{warp:fm>rr(99,100)[1],gram:e<rr(85341,1000000000000)[0],norm:sqrtUpper(W[1])<rr(1484,1000)[0],K:curv<rr(2)[0],W:support>rr(9,10)[1],coarseWitness:axes.some(a=>a>rr(11164,100000000)[1]),noncircular:radii[0][0]-radii[1][1]>rr(1,25)[1]||radii[1][0]-radii[0][1]>rr(1,25)[1]}};
}

function replay(){const ch=waistTrace(r327Meridian(768),128);let p=null,d;
 for(const [M,L,iterations] of [[6,3,14],[9,5,12],[13,7,12],[17,9,12]]){
  const z=waistBranch(ch,{M,J:11+4*L,elements:L,amp:.025,design:true,iterations,cg:75},p);p=z.p;d=z.d;}
 const a=alignedReceiver(p,d),fine=literalClosed(a,d),coarse=waistBranch(ch,{M:6,J:23,elements:3,amp:.025,design:false,
  iterations:14,cg:85,startY:p.Y}),b=alignedReceiver(coarse.p,coarse.d);
 if(coarse.p.Y!==p.Y)throw Error('Coarse candidate changed the frozen meridian');
 return {p,d,fine,coarse:literalClosed(b,coarse.d)};}
function main(argv){
 const fs=require('node:fs'),get=key=>{const i=argv.indexOf(key);return i<0?null:argv[i+1];},cached=get('--consume'),prepare=get('--prepare');
 const fields=cached?JSON.parse(fs.readFileSync(cached,'utf8')):replay();
 if(prepare){fs.writeFileSync(prepare,JSON.stringify({p:fields.p,fine:fields.fine,coarse:fields.coarse}));console.log(JSON.stringify({stage:'prepared-local-temporary',path:prepare}));return;}
 const {p,fine,coarse}=fields,hash=a=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(a).buffer)).digest('hex'),
  identity={fine:hash(fine.raw.flat(4)),coarse:hash(coarse.raw.flat(4)),knots:hash(fine.ks),metricProxy:hash(fine.metric.flat())},
  expected={fine:'20c7647bf53efcf89f3b87f278737d4748d1695ee397433a17e78feb469fca7f',coarse:'89600ce521ebdd7ce5d154d924857c430b1231c72da4093fd02153c740c83c69',knots:'e3e32026e25599728bcf4621394b48689959538fe1916ea1b168fe5aadbbe095',metricProxy:'293f3edebf0cf0363a84e0780266c34c50e030326166d85e050898700bd658e7'},
  same=Object.keys(expected).every(k=>identity[k]===expected[k]),transfer=referenceMismatch(fine,p),waist=waistBounds(fine),witness=waistBounds(coarse);
 console.log(JSON.stringify({stage:'actual-input',identity,historicalEqual:same,Y:p.Y,S:fine.S,spans:fine.ks.length-1,transfer,waist,witness}));
 if(fine.S!==coarse.S||hash(fine.ks)!==hash(coarse.ks)||hash(fine.metric.flat())!==hash(coarse.metric.flat()))throw Error('Different coarse and fine reference data');
 let ok=Object.values(transfer.gates).every(Boolean)&&waist.gates.warp&&waist.gates.gram&&waist.gates.norm&&waist.gates.K&&waist.gates.W&&waist.gates.noncircular&&witness.gates.coarseWitness;
 const first=Number(get('--start')||0),stop=Math.min(fine.ks.length-1,Number(get('--stop')||fine.ks.length-1));if(first<0||stop<=first||!Number.isInteger(first)||!Number.isInteger(stop))throw Error('Bad span interval');
 for(let j=first;j<stop;j+=12){const q=certifyLiteral(fine,{start:j,end:Math.min(j+12,stop)});
  ok=ok&&Object.values(q.gates).every(Boolean);console.log(JSON.stringify({stage:'full-span-block',begin:j,...q}));}
 console.log(JSON.stringify({stage:'whole-closed-mother',historicalEqual:same,allDirectedGates:ok,first,stop,reachQuarter:ok&&first===0&&stop===fine.ks.length-1,Gram104eMinus9:ok&&first===0&&stop===fine.ks.length-1,
  noMovingArms:true}));if(!ok)process.exitCode=1;}
module.exports={literalClosed,certifyLiteral,referenceMismatch,waistBounds,replay};
if(require.main===module)main(process.argv.slice(2));
