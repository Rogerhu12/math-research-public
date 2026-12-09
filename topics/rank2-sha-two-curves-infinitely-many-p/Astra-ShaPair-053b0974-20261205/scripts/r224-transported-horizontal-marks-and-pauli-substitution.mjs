// Independent finite check of horizontal transport in R224, at l=101.
// Four integers (a,b,c,d) mean X=(a+bi)/2, Y=(c+di)/2.
const l=101, m=l*l;
const mod=(x,t=m)=>(x%t+t)%t;
function power(x,n,t){let y=1;for(;n;n=Math.floor(n/2),x=x*x%t)if(n%2)y=y*x%t;return y;}
const inv=x=>{if(mod(x,l)===0)throw Error('nonunit');return power(mod(x),l*(l-1)-1,m);};
const I=Array.from({length:l},(_,k)=>10+k*l).find(x=>mod(x*x+1)===0);
const v=(a,b)=>mod((a+b*I)*inv(2));
function shell(n){const out=[],h=Math.floor(Math.sqrt(4*n));
 for(let a=-h;a<=h;a++)for(let b=-h;b<=h;b++)for(let c=-h;c<=h;c++){
    const d2=(4*n-a*a-b*b-3*c*c)/3,d=Math.sqrt(d2);if(!Number.isInteger(d))continue;
    for(const e of(d?[d,-d]:[0]))if((a+c)%2===0&&(b+e)%2===0)out.push([a,b,c,e]);}
 return out;}
const mat=([a,b,c,d])=>[[v(a,b),mod(-3*v(c,d))],[v(c,-d),v(a,-b)]];
const adj=x=>[[x[1][1],mod(-x[0][1])],[mod(-x[1][0]),x[0][0]]];
const act=(x,w)=>x.map(r=>mod(r[0]*w[0]+r[1]*w[1]));
const norm=w=>mod(w[0]*w[0]+3*w[1]*w[1],l);
const line=w=>mod(w[1],l)===0?l:mod(w[0]*power(mod(w[1],l),l-2,l),l);
const gmul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
const plus=(x,y)=>x.map((z,k)=>z+y[k]),minus=(x,y)=>x.map((z,k)=>z-y[k]);
const conj=x=>[x[0],-x[1]],scale=(x,k)=>x.map(z=>z*k);
const ga=([a,b,c,d])=>[[a,b],[c,d]];
function prod(g,h){const [x,y]=ga(g),[s,t]=ga(h);return [...scale(minus(gmul(x,s),scale(gmul(y,conj(t)),3)),1/2),...scale(plus(gmul(x,t),gmul(y,conj(s))),1/2)];}
const pi=[-1,-10],pibar=conj(pi);
const edges=new Map();for(const b of shell(l)){const M=mat(b);for(const w of [[M[0][0],M[1][0]],[M[0][1],M[1][1]]])if(w.some(x=>mod(x,l)!==0)){edges.set(line(w),b);break;}}
if(edges.size!==l+1)throw Error('incomplete sphere');
let counts=[];
for(const n of [7,13,25]){const all=shell(n),aSet=new Set(all.map(String)),jcnt=[0,0];
 for(let i=0;i<2;i++)for(const g of all){const G=adj(mat(g)),w=[G[0][i],G[1][i]],eta=i?1:-1;
  const V=[G[0][1-i],G[1][1-i]].map(x=>mod(-eta*x*inv(n)));
  if(mod(w[0]*V[1]-w[1]*V[0])!==1)throw Error('wrong frame');
  const b=edges.get(line(w)),B=adj(mat(b)),Aw=act(B,w),BV=act(B,V);
  if(Aw.some(x=>x%l))throw Error('wrong matched line');
  const ab=prod(g,b),y=ga(ab),inverseNumerator=i?pibar:pi;
  const a=y.flatMap(z=>scale(gmul(inverseNumerator,z),1/l).map(x=>Math.round(x)));
  if(!aSet.has(String(a)))throw Error('horizontal quotient not integral');
  for(let j=0;j<2;j++)if(gmul(inverseNumerator,y[j]).some((w,k)=>w!==l*a[2*j+k]))throw Error('inexact quotient');
  const A=adj(mat(a)),e0=[A[0][0],A[1][0]],e1=[A[0][1],A[1][1]];
  if(mod(n*n*norm(Aw.map(x=>x/l))*norm(BV)-norm(e0)*norm(e1),l))throw Error('binary transport');
  jcnt[i]++;}
 counts.push([n,...jcnt]);}
const adtrace=(x,p)=>mod(1+x+power(x,p-2,p),p);let bad=0;
for(const p of [7,13,19,31,37,43])for(let x=1;x<p;x++)if(adtrace(x,p)===0){if(adtrace(p-x,p)!==2)throw Error('bad translation');bad++;}
if(bad!==12)throw Error('witness count');
console.log(JSON.stringify({l,I,counts,checkedBadRatios:bad}));