"use strict";
/* Directed fixed-point enclosure for the C=1/4, a0=11/20 polar cap. All arithmetic in the proof uses BigInt. Decimal output is for display only. */
const scale=10n**30n;
const min=(a,b)=>a<b?a:b;
const max=(a,b)=>a>b?a:b;
function floorRatio(n,d){if(d<=0n)throw Error('denominator');return n>=0n?n/d:-((-n+d-1n)/d);}
const ceilRatio=(n,d)=>-floorRatio(-n,d);
const exact=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(a*scale%b)throw Error('inexact input');let x=a*scale/b;return [x,x];};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const hull=(a,b)=>[min(a[0],b[0]),max(a[1],b[1])];
function mul(a,b){let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floorRatio(v.reduce(min),scale),ceilRatio(v.reduce(max),scale)];}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive divisor');return [floorRatio(a[0]*scale,a[0]>=0n?b[1]:b[0]),ceilRatio(a[1]*scale,a[1]>=0n?b[0]:b[1])];}
function isqrt(n){if(n<0n)throw Error('negative radicand');if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)/2n;if(b>=a)return a;a=b;}}
function sqrt(a){let l=isqrt(a[0]*scale),r=isqrt(a[1]*scale);return [l,r*r===a[1]*scale?r:r+1n];}
const sq=a=>mul(a,a),one=exact(1),two=exact(2),zero=exact(0),C=exact(1,4),a0=exact(11,20),cut=exact(2359,2000);
function pointCos(x){let x2=mul([x,x],[x,x]),term=one,s=one,hi;for(let i=1;i<=9;i++){term=div(mul(term,x2),exact(2*i*(2*i-1)));s=i%2?sub(s,term):add(s,term);if(i===8)hi=s[1];}return [s[0],hi];}
function cosOn(a){if(a[0]<0n||a[1]>exact(26,10)[0])throw Error('cos monotonic interval');return [pointCos(a[1])[0],pointCos(a[0])[1]];}
function run(grid=50000,visit){
 const h=exact(1,grid),eight=exact(8),pad=mul(h,eight),maxRadius=exact(99,100)[0];
 let a=a0,b=sub(one,sq(a0)),s=zero,th0=zero,th1=zero,x=zero,y=zero,gap=zero;
 let crop=0n,lower=null,upper=null,amin=scale,msq=scale;
 for(let i=0;;i++){
   let r0=BigInt(i)*h[0],r1=r0+h[0];if(r1>maxRadius)throw Error('target arclength unreached');
   let R=[r0,r1],X=sq(R),U=div(one,sub(one,mul(C,X))),gamma=sqrt(U);
   let ab=[a[0]-pad[1],a[1]+pad[1]],G=mul(U,sub(U,sq(ab)));
   let X0=sq([r0,r0]),X1=sq([r1,r1]);
   let b1=div(add(mul(X0,b),mul(sub(X1,X0),G)),X1),bt=hull(b,b1);
   let P=sub(one,mul(X,bt)),p=sqrt(P),invp=div(one,p);
   if(ab[0]<=0n||ab[1]>=gamma[0]||P[0]<=0n)throw Error('ellipticity or monotonicity');
   let term1=div(mul(gamma,bt),mul(p,add(one,p)));
   let term2=div(mul(mul(sq(C),X),sq(U)),mul(two,sq(add(one,gamma))));
   let da=mul(mul(mul(two,R),ab),sub(term1,term2));
   if(da[0]<=-eight[0]||da[1]>=eight[0])throw Error('a first-exit bootstrap');
   if(visit)visit(i,r0,r1,U,gamma,ab,p);
   let next0=add(th0,mul(h,mul(mul(U,add(gamma,ab)),invp)));
   let next1=add(th1,mul(h,mul(mul(U,sub(gamma,ab)),invp)));
   let c0=cosOn([th0[0],next0[1]]),c1=cosOn([th1[0],next1[1]]);
   x=add(x,mul(h,mul(c0,invp)));y=add(y,mul(h,mul(c1,invp)));
   gap=add(gap,mul(h,mul(sub(c1,c0),invp)));s=add(s,mul(h,invp));
   crop=max(crop,mul(U,add(gamma,ab))[1]);amin=min(amin,sub(gamma,ab)[0]);msq=min(msq,P[0]);
   a=add(a,mul(h,da));b=b1;th0=next0;th1=next1;
   if(s[1]<cut[0])lower={i:i+1,r:r1,s:s.slice(),x:x.slice(),y:y.slice(),gap:gap.slice()};
   if(s[0]>cut[1]){upper={i:i+1,r:r1,s:s.slice(),theta0:th0.slice(),theta1:th1.slice()};break;}
 }
 if(!lower||lower.x[0]-(cut[1]-lower.s[0])<=0n||lower.y[0]-(cut[1]-lower.s[0])<=0n||lower.gap[0]<=exact(6203,10000)[0]||crop>=exact(2812814,1000000)[0])throw Error('target strict bounds');
 return {grid,lower,upper,crop,amin,msq};
}
function encode(value){if(typeof value==='bigint'){let s=value<0n?'-':'',v=value<0n?-value:value;return s+(v/scale).toString()+'.'+(v%scale).toString().padStart(30,'0');}if(Array.isArray(value))return value.map(encode);if(value&&typeof value==='object')return Object.fromEntries(Object.entries(value).map(([k,v])=>[k,encode(v)]));return value;}

function embedding(grid=50000,group=180,angular=48) {
 const base=[],pos=(x)=>[x,x],neg=a=>[-a[1],-a[0]],mag=a=>max(a[0]<0n?-a[0]:a[0],a[1]<0n?-a[1]:a[1]),mid=a=>(a[0]+a[1])/2n,
 upperMul=(a,b)=>ceilRatio(a*b,scale),abs=x=>x<0n?-x:x;
 const cert=run(grid,(i,r0,r1,U,gamma,ab,p)=>{let k=Math.floor(i/group);
 if(!base[k])base[k]={r0,r1,U,gamma,ab,p};else{let z=base[k];z.r1=r1;for(let [s,v] of [['U',U],['gamma',gamma],['ab',ab],['p',p]])z[s]=hull(z[s],v);}});
 const Z=exact(1,2)[0],I=one[0],smallLimit=exact(16,100)[0];let support=2n*scale,orient=2n*scale,radius=2n*scale,radial=2n*scale,maxF=0n,maxX=0n;
 for(let b=0;b<angular;b++)for(let sign of [-1,1]){
 let t=[floorRatio(BigInt(b)*scale,BigInt(angular)),ceilRatio(BigInt(b+1)*scale,BigInt(angular))],tt=sq(t),d=add(one,tt),c=div(sub(one,tt),d),sin=div(mul(two,t),d);
 if(sign<0)c=neg(c);
 let M=[[I,0n,0n],[0n,I,0n],[0n,0n,-I]],X=[0n,0n,0n],ef=0n,ex=0n;
 for(let z of base){let h=z.r1-z.r0,inv=div(one,z.p),K=neg(mul(mul(z.U,add(z.gamma,mul(z.ab,c))),inv)),V=neg(mul(mul(mul(z.gamma,z.ab),sin),inv)),k=mid(K),v=mid(V),av=mid(inv),
 dK=max(k-K[0],K[1]-k)+max(v-V[0],V[1]-v),om=mag(K)+mag(V),inF=ef+upperMul(h,om),inX=ex+upperMul(h,inv[1]);maxF=max(maxF,inF);maxX=max(maxX,inX);
 let proj=zero;for(let i=0;i<3;i++)proj=add(proj,mul(pos(X[i]-(i===2?Z:0n)),pos(M[i][2])));
 let bound=proj[0]-inX-upperMul(abs(X[0])+abs(X[1])+abs(X[2]-Z),inF);support=min(support,bound);
 if(z.r0<smallLimit){radial=min(radial,M[0][0]-inF);}else{radius=min(radius,X[0]-inX);}
 if(z.r1>=cert.lower.r){let area=sub(mul(pos(X[0]),pos(M[1][1])),mul(pos(X[1]),pos(M[0][1])));orient=min(orient,area[0]-inX-upperMul(abs(X[0])+abs(X[1]),inF));}
 let A=mul(pos(h),pos(k)),B=mul(pos(h),pos(v)),as=sq(A),bs=sq(B),sum=add(as,bs),beta=div(one,add(one,div(sum,exact(4)))),oa=mul(beta,A),ob=mul(beta,B),cross=div(mul(beta,mul(A,B)),two);
 let R=[[sub(one,div(mul(beta,as),two)),cross,neg(oa)],[cross,sub(one,div(mul(beta,bs),two)),ob],[oa,neg(ob),sub(one,div(mul(beta,sum),two))]];
 let next=M.map((row,i)=>row.map((val,j)=>{let a=zero;for(let k=0;k<3;k++)a=add(a,mul(pos(row[k]),R[k][j]));return a;})),roundF=0n,roundP=0n,ds=mul(pos(h),pos(av));
 let newPos=X.map((x,i)=>{let a=add(pos(x),mul(ds,pos(M[i][0]))),m=mid(a);roundP=max(roundP,max(m-a[0],a[1]-m));return m;});
 M=next.map(row=>row.map(a=>{let m=mid(a);roundF=max(roundF,max(m-a[0],a[1]-m));return m;}));X=newPos;
 let omegaH=upperMul(h,abs(k)+abs(v)),third=ceilRatio(upperMul(upperMul(omegaH,omegaH),omegaH),12n),da=max(av-inv[0],inv[1]-av);
 ex+=upperMul(h,da+upperMul(av,inF))+2n*roundP;ef+=upperMul(h,dK)+third+3n*roundF;
 }}
 if(support<=0n||orient<=0n||radius<=0n||radial<=0n)throw Error('embedding gate '+JSON.stringify(encode({support,orient,radius,radial,maxF,maxX})));
 return {grid,radialGroups:base.length,angularHalfBins:angular,support,orient,radius,radial,maxF,maxX};
}

if(require.main===module)console.log(JSON.stringify(encode(process.argv[2]==='embedded'?embedding():run(Number(process.argv[2]||50000))),null,2));
module.exports={run,encode,embedding};
