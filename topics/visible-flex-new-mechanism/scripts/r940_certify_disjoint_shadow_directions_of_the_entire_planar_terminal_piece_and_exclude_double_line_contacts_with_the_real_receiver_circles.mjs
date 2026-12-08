#!/usr/bin/env node
{
const Q=10n**26n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ceil=(a,b)=>-floor(-a,b);
const box=(a,b=a)=>[a,b],rat=(a,b=1)=>box(floor(Q*BigInt(a),BigInt(b)),ceil(Q*BigInt(a),BigInt(b)));
const plus=(a,b)=>box(a[0]+b[0],a[1]+b[1]),minus=(a,b)=>box(a[0]-b[1],a[1]-b[0]);
const mul=(a,b)=>{let v=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]].sort((x,y)=>x<y?-1:x>y?1:0);return box(floor(v[0],Q),ceil(v[3],Q))};
const div=(a,b)=>{if(b[0]<=0n)throw Error('nonpositive denominator');return mul(a,box(floor(Q*Q,b[1]),ceil(Q*Q,b[0])))};
function isqrt(x){if(x<0n)throw Error('negative sqrt');if(x<2n)return x;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(x/y+y)>>1n;if(z>=y)return y;y=z;}}
const sqrt=a=>box(isqrt(Q*a[0]),isqrt(Q*a[1])+1n),one=rat(1),zero=rat(0);
const sq=a=>a[0]<=0n&&a[1]>=0n ?box(0n,ceil((a[0]**2n>a[1]**2n?a[0]:a[1])**2n,Q)):mul(a,a);
const dot=(a,b)=>a.map((v,i)=>mul(v,b[i])).reduce(plus,zero);
const cross=(a,b)=>a.map((_,i)=>minus(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
const norm=a=>sqrt(a.map(sq).reduce(plus,zero)),unit=a=>a.map(x=>div(x,norm(a))),scale=(a,k)=>a.map(x=>mul(x,k)),add=(a,b)=>a.map((x,i)=>plus(x,b[i])),sub=(a,b)=>a.map((x,i)=>minus(x,b[i]));
function trig(z,odd){let term=odd?z:one,result=term;for(let j=1;j<19;j++){let p=2*j+Number(odd);term=mul(term,div(sq(z),rat(p*(p-1))));result=j%2?minus(result,term):plus(result,term);}return plus(result,box(-1n,1n));}
const W=unit([rat(58,100),rat(-325,1000),rat(75,100)]),C=add([rat(-19,20),rat(-5,4),rat(-1,10)],scale(W,rat(135,1000)));
const O=[rat(8,100),rat(-1965,1000),rat(525,1000)],z=div(minus(rat(498,1000),C[2]),rat(169,100)),ph=rat(977802,1000000),h=sqrt(minus(one,sq(z))),D=[mul(h,trig(ph,false)),mul(h,trig(ph,true)),z],k=unit(cross(D,W)),B=rat(98,100),r=rat(267,100);
// Any signed transverse latitude with absolute value at most .0002.
const H=10n**53n;
function atanProof(q){let lo=0n,hi=0n;for(let j=0;j<64;j++){let den=(2n*BigInt(j)+1n)*q**(2n*BigInt(j)+1n),l=H/den,h=(H+den-1n)/den;
 if(j%2){lo-=h;hi-=l;}else{lo+=l;hi+=h;}}return [lo,hi+1n];}
const qa=atanProof(5n),qb=atanProof(239n),pl=16n*qa[0]-4n*qb[1],phigh=16n*qa[1]-4n*qb[0];
if(pl*Q<314159265358979323846264338n*H||phigh*Q>314159265358979323846264339n*H)throw Error('pi enclosure');
const pi=box(314159265358979323846264338n,314159265358979323846264339n),L=div(pi,rat(4)),scaleS=rat(92,100),ka=rat(3,4),kb=rat(-3,400),cx=sqrt(minus(one,sq(ka))),cy=sqrt(minus(one,sq(kb))),A=rat(3,40),HH=sqrt(minus(one,sq(sq(A))));
const u0=[cx,zero,ka],v0=[zero,cy,kb],basis=[u0,scale(add(v0,scale(u0,sq(A))),div(one,HH)),scale(cross(u0,v0),div(one,HH))],mv=a=>basis.map(e=>dot(e,a));
const np=128;function integ(k){let sum=zero;for(let i=0;i<np;i++){let a=mul(L,rat(2*i+1,np));sum=plus(sum,sqrt(minus(one,sq(mul(k,trig(a,true))))));}
 let e=div(mul(rat(8),mul(sq(L),L)),rat(24*np*np));return plus(mul(L,div(sum,rat(np))),box(-e[1],e[1]));}
const ix=integ(ka),iy=integ(kb);
const normal=mv(scale([mul(minus(zero,ka),cy),mul(minus(zero,kb),cx),minus(zero,mul(cx,cy))],div(one,HH)));
const half=rat(49,100),eps=mul(r,rat(12,100000)),padding=box(-eps[1],eps[1]);
function source(s,v){let tx=minus(minus(zero,plus(s,v)),L),ty=minus(minus(zero,minus(s,v)),L);
 const a=scale([minus(zero,plus(mul(rat(2),ix),mul(cx,tx))),minus(zero,plus(mul(rat(2),iy),mul(cy,ty))),plus(mul(ka,tx),mul(kb,ty))],scaleS);
 return sub(add(mv(a),scale(normal,half)),O);
}
function staticSource(t){let n=unit(add(scale(D,minus(one,t)),scale(W,t)));return sub(add(C,scale(n,r)).map(a=>plus(a,padding)),O);}
const cube=(i,j,base,span)=>plus(rat(base,100),mul(rat(span,100),box(floor(Q*BigInt(i),65536n),ceil(Q*BigInt(j),65536n))));
let count=0,maxDepth=0,leaves=0,lower=null;const st=[[0,65536,0,65536,0,65536,0]];
while(st.length){let p=st.pop(),dep=p[6];count++;maxDepth=Math.max(maxDepth,dep);
 let a=source(cube(...p.slice(0,2),-135,45),cube(...p.slice(2,4),-5,10));let ti=cube(...p.slice(4,6),0,100);
 // Normalize an interval segment only after its norm is separated from zero.
 let chord=add(scale(D,minus(one,ti)),scale(W,ti)),ok=false;
 if(norm(chord)[0]>0n){let b=staticSource(ti),a2=minus(a.map(sq).reduce(plus,zero),sq(B)),b2=minus(b.map(sq).reduce(plus,zero),sq(B)),h=plus(dot(a,b),sq(B)),f=minus(mul(a2,b2),sq(h));
 if(a2[0]>0n&&b2[0]>0n&&(h[1]<0n||f[0]>0n)){ok=true;leaves++;if(h[1]>=0n&&(lower===null||f[0]<lower))lower=f[0];}}
 if(ok)continue;
 const weights=[.45,.1,2.7];let i=0;for(let j=1;j<3;j++)if((p[2*j+1]-p[2*j])*weights[j]>(p[2*i+1]-p[2*i])*weights[i])i=j;
 let k=2*i,mid=(p[k]+p[k+1])>>1;if(mid===p[k]||count>4000000)throw Error('unresolved '+p);
 let q=p.slice(),w=p.slice();q[k+1]=w[k]=mid;q[6]=w[6]=dep+1;st.push(q,w);
}
console.log(JSON.stringify({grid:String(Q),source_domain:[[-1.35,-.9],[-.05,.05],[0,1]],counts:count,certified:leaves,depth:maxDepth,positive_discriminant_lower:String(lower)}));

}
{
const Q=10n**26n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ceil=(a,b)=>-floor(-a,b);
const box=(a,b=a)=>[a,b],rat=(a,b=1)=>box(floor(Q*BigInt(a),BigInt(b)),ceil(Q*BigInt(a),BigInt(b)));
const plus=(a,b)=>box(a[0]+b[0],a[1]+b[1]),minus=(a,b)=>box(a[0]-b[1],a[1]-b[0]);
const mul=(a,b)=>{let v=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]].sort((x,y)=>x<y?-1:x>y?1:0);return box(floor(v[0],Q),ceil(v[3],Q))};
const div=(a,b)=>{if(b[0]<=0n)throw Error('nonpositive denominator');return mul(a,box(floor(Q*Q,b[1]),ceil(Q*Q,b[0])))};
function isqrt(x){if(x<0n)throw Error('negative sqrt');if(x<2n)return x;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(x/y+y)>>1n;if(z>=y)return y;y=z;}}
const sqrt=a=>box(isqrt(Q*a[0]),isqrt(Q*a[1])+1n),one=rat(1),zero=rat(0);
const sq=a=>a[0]<=0n&&a[1]>=0n ?box(0n,ceil((a[0]**2n>a[1]**2n?a[0]:a[1])**2n,Q)):mul(a,a);
const dot=(a,b)=>a.map((v,i)=>mul(v,b[i])).reduce(plus,zero);
const cross=(a,b)=>a.map((_,i)=>minus(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
const norm=a=>sqrt(a.map(sq).reduce(plus,zero)),unit=a=>a.map(x=>div(x,norm(a))),scale=(a,k)=>a.map(x=>mul(x,k)),add=(a,b)=>a.map((x,i)=>plus(x,b[i])),sub=(a,b)=>a.map((x,i)=>minus(x,b[i]));
function trig(z,odd){let term=odd?z:one,result=term;for(let j=1;j<19;j++){let p=2*j+Number(odd);term=mul(term,div(sq(z),rat(p*(p-1))));result=j%2?minus(result,term):plus(result,term);}return plus(result,box(-1n,1n));}
const W=unit([rat(58,100),rat(-325,1000),rat(75,100)]),C=add([rat(-19,20),rat(-5,4),rat(-1,10)],scale(W,rat(135,1000)));
const O=[rat(8,100),rat(-1965,1000),rat(525,1000)],z=div(minus(rat(498,1000),C[2]),rat(169,100)),ph=rat(977802,1000000),h=sqrt(minus(one,sq(z))),D=[mul(h,trig(ph,false)),mul(h,trig(ph,true)),z],k=unit(cross(D,W)),B=rat(98,100),r=rat(267,100);
// Any signed transverse latitude with absolute value at most .0002.
const w=rat(2,10000),sinw=box(-w[1],w[1]),cosw=box(minus(one,div(sq(w),rat(2)))[0],one[1]);
const v=sub(O,add(C,scale(k,mul(r,sinw)))),g=dot(v,k),rho=mul(r,cosw),A=sq(rho),V=v.map(sq).reduce(plus,zero),S=plus(minus(A,V),sq(B)),disc=plus(sq(S),mul(rat(4),mul(A,minus(sq(g),sq(B)))));
const root=[minus(S,sqrt(disc)),plus(S,sqrt(disc))].map(x=>div(x,mul(rat(2),A)));
// The low root would make the squared length of the projected vector negative.
// The high root would require the cosine of the angle on the ellipse to exceed one.
const low=minus(sq(g),mul(root[0],V));
const high=minus(minus(V,div(sq(g),root[1])),mul(A,sq(minus(one,root[1]))));
if(low[0]<=0n||high[0]<=0n)throw Error('undecided');
const show=a=>a.map(x=>String(x));console.log(JSON.stringify({scale:String(Q),z:root.map(show),low_projection_impossible:show(low),high_cosine_impossible:show(high)}));
}
