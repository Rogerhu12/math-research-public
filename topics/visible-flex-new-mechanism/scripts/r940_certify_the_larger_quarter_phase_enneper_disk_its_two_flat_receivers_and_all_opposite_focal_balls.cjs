"use strict";
// Complete exact integer proof on the barycentric simplex x+y+z<=529/400.
function oppositeCertificate(){
 const add=(p,q)=>{const r=new Map(p);for(const[k,v]of q)r.set(k,(r.get(k)||0n)+v);return new Map([...r].filter(([k,v])=>v!==0n));};
 const scale=(p,a)=>new Map([...p].map(([k,v])=>[k,v*a]));
 const mul=(p,q)=>{let r=new Map();for(const[k,v]of p)for(const[l,w]of q){const a=k.split(",").map(Number),b=l.split(",").map(Number),h=a.map((x,i)=>x+b[i]).join(",");r.set(h,(r.get(h)||0n)+v*w);}return new Map([...r].filter(([k,v])=>v!==0n));};
 const pow=(p,n)=>{let r=new Map([["0,0,0",1n]]);for(let i=0;i<n;i++)r=mul(r,p);return r;};
 const one=new Map([["0,0,0",1n]]),x=new Map([["1,0,0",1n]]),y=new Map([["0,1,0",1n]]),z=new Map([["0,0,1",1n]]);
 const U=add(one,add(x,y)),mu=add(pow(add(U,z),2),scale(mul(x,z),-4n));
 const nineD=add(pow(add(scale(U,3n),scale(z,-1n)),2),scale(mul(x,z),12n));
 const M9=add(mul(mu,nineD),scale(one,-9n));
 const base=add(mul(mu,M9),scale(mul(y,pow(add(U,z),2)),-12n));
 const split=scale(mul(mu,mul(add(x,z),add(U,scale(z,-1n)))),12n);
 const factorial=n=>{let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v;};
 const fall=(i,a)=>a>i?0n:factorial(i)/factorial(i-a);
 function certificate(p,n){
  const rows=[];for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)for(let k=0;k<=n-i-j;k++){
   let sum=0n;for(const[key,c]of p){const[a,b,d]=key.split(",").map(Number),degree=a+b+d;if(degree>n)throw Error("degree");sum+=c*529n**BigInt(degree)*400n**BigInt(n-degree)*fall(i,a)*fall(j,b)*fall(k,d)*factorial(n-degree);}
   rows.push([i,j,k,n-i-j-k,sum.toString()]);
  }
  return {degree:n,denominator:(400n**BigInt(n)*factorial(n)).toString(),coefficients:rows,negative:rows.filter(r=>BigInt(r[4])<0n).length,zero:rows.filter(r=>BigInt(r[4])===0n).length,minimumPositive:rows.map(r=>BigInt(r[4])).filter(v=>v>0n).reduce((a,v)=>v<a?v:a).toString()};
 }
 return [certificate(add(base,split),6),certificate(add(base,scale(split,-1n)),6)];
}

// Closed intervals at one fixed denominator. All outward rounding is integer directed.
const unit=10n**12n;
function floorDiv(x,y){return x>=0n?x/y:-((-x+y-1n)/y);}
function ceilDiv(x,y){return -floorDiv(-x,y);}
const min=(...a)=>a.reduce((x,y)=>x<y?x:y);
const max=(...a)=>a.reduce((x,y)=>x>y?x:y);
const point=(n,d=1n)=>[floorDiv(n*unit,d),ceilDiv(n*unit,d)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
function mul(a,b){const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[floorDiv(min(...z),unit),ceilDiv(max(...z),unit)];}
function reciprocal(a){if(a[0]<=0n)throw Error('Nonpositive divisor');return[floorDiv(unit*unit,a[1]),ceilDiv(unit*unit,a[0])];}
function sq(a){const n=(a[0]<=0n&&a[1]>=0n)?0n:min(a[0]*a[0],a[1]*a[1]);return[floorDiv(n,unit),ceilDiv(max(a[0]*a[0],a[1]*a[1]),unit)];}
function isqrt(a){if(a<=1n)return a;let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));for(;;){const y=(x+a/x)/2n;if(y>=x)return x;x=y;}}
function sqrt(a){if(a[1]<0n)throw Error('negative radicand');const x=max(0n,a[0])*unit,y=a[1]*unit,r=isqrt(y);return[isqrt(x),r*r===y?r:r+1n];}
const one=point(1n),zero=point(0n),three=point(3n),r=point(49n,100n),q=point(23n,20n);
function certifyReceiver(name,inner,outer,height,requiredClearance,diameterBound,receiverSense=1){
 const orientedR=mul(point(BigInt(receiverSense)),r);
 const stack=[[[0n,q[1]],[-unit,unit],0]], radius=2n*r[1];
 let nodes=0,leaves=0,maxDepth=0,minClearance=null,maxCrossD=0n;
 while(stack.length){
  const [p,v,depth]=stack.pop();nodes++;maxDepth=Math.max(maxDepth,depth);
  const pp=sq(p),den=add(one,pp),fr=mul(pp,reciprocal(three)),pminus=mul(p,sub(one,fr)),pplus=mul(p,add(one,fr));
  const nabs=mul(mul(point(2n),p),reciprocal(den)),nz=mul(sub(one,pp),reciprocal(den));
  let slack=null,diam=0n;
  for(const b of [-1,0,1]){
   const scale=mul(point(BigInt(b)),r);
   const rho=sqrt(add(sq(sub(mul(pminus,v),mul(scale,nabs))),mul(sq(pplus),sub(one,sq(v)))));
   const z=add(mul(pp,v),mul(scale,nz));
   const distanceToInterval=max(0n,inner[0]-rho[1],rho[0]-outer[1]);
   for(const c of [-1,0,1]){
    if(b===c&&b!==0)continue;
    const dz=sub(z,add(height,mul(point(BigInt(c)),orientedR))),value=sqrt(add(sq([distanceToInterval,distanceToInterval]),sq(dz)))[0]-BigInt(Math.abs(b)+Math.abs(c))*r[1];
    slack=slack===null?value:min(slack,value);
   }
   if(b===-1)diam=sqrt(add(sq(add(rho,outer)),sq(sub(z,sub(height,orientedR)))))[1]+radius;
  }
  if(slack>requiredClearance[1]&&diam<diameterBound[0]){leaves++;minClearance=minClearance===null?slack:min(minClearance,slack);maxCrossD=max(maxCrossD,diam);continue;}
  if(depth>=48)throw Error('Unresolved box '+[p,v,slack,diam].toString());
  if(p[1]-p[0]>v[1]-v[0]){let m=(p[0]+p[1])/2n;stack.push([[p[0],m],v,depth+1],[[m,p[1]],v,depth+1]);}
  else{let m=floorDiv(v[0]+v[1],2n);stack.push([p,[v[0],m],depth+1],[p,[m,v[1]],depth+1]);}
 }
 return {name,nodes,leaves,maxDepth,denominator:unit.toString(),slackLower:minClearance.toString(),crossDiameterUpper:maxCrossD.toString(),receiverSelfDiameterUpper:(2n*outer[1]+radius).toString()};
}
function evaluate(){
 const opposite=oppositeCertificate();
 for(const half of opposite){if(half.negative!==0||half.coefficients.length!==84)throw Error('opposite sign certificate');}
 const p2=sq(q),v=mul(q,add(one,mul(p2,reciprocal(three))));
 const rad2=max(add(sq(point(4n,3n)),mul(point(4n),sq(r)))[1],add(sq(v),mul(point(7n,3n),sq(r)))[1]);
 const diskDiameter=2n*sqrt([rad2,rad2])[1]+2n*r[1];
 const macro2=mul(sq(p2),add(one,mul(point(4n,9n),p2)));
 const receivers=[
  certifyReceiver('full flat disk',zero,point(95n,100n),point(28n,10n),point(6n,100n),point(485n,100n)),
  certifyReceiver('open annulus',point(160n,100n),point(162n,100n),point(23n,10n),point(25n,1000n),point(49n,10n))
 ];
 return {opposite:opposite.map(a=>({count:a.coefficients.length,degree:a.degree,denominator:a.denominator,negative:a.negative,zero:a.zero,zeroIndices:a.coefficients.filter(r=>r[4]==='0').map(r=>r.slice(0,4)),positiveMinimum:a.minimumPositive})),diskDiameterUpper:diskDiameter.toString(),materialRmsLower:sqrt(macro2)[0].toString(),intervalDenominator:unit.toString(),receivers};
}

function lowerPole(){return certifyReceiver('positively wound complete lower polar disk',zero,point(1n,4n),point(-5n,2n),point(7n,100n),point(47n,10n),-1);}
console.log(JSON.stringify(process.argv.includes('--lower-pole')?lowerPole():evaluate(),null,2));
