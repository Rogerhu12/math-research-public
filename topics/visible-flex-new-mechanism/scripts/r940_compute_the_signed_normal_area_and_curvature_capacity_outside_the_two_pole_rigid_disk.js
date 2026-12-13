'use strict';

// Scale common to all intervals. Multiplication, division, and square root round outward.
const W=10n**28n;
const floor=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
const ceil=(x,y)=>-floor(-x,y);
const lo=(x,y)=>x<y?x:y, hi=(x,y)=>x>y?x:y;
const I=k=>[BigInt(k)*W,BigInt(k)*W];
const Q=(n,d)=>[floor(BigInt(n)*W,BigInt(d)),ceil(BigInt(n)*W,BigInt(d))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
function mul(a,b){
 const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
 return [floor(v.reduce(lo),W),ceil(v.reduce(hi),W)];
}
function div(a,b){
 if(b[0]<=0n)throw Error('nonpositive denominator');
 return mul(a,[floor(W*W,b[1]),ceil(W*W,b[0])]);
}
const scale=(a,k)=>mul(a,I(k)), sq=a=>mul(a,a);
const ab=a=>hi(-a[0],a[1]);
const pad=(a,t)=>[a[0]-t,a[1]+t];
function isqrt(n){
 if(n<0n)throw Error('negative root'); if(n<2n)return n;
 let x=1n<<BigInt((n.toString(2).length+1)>>1);
 while(true){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}
}
const sqrtI=a=>[isqrt(a[0]*W),isqrt(a[1]*W)+1n];
function atanInv(n){
 const x=Q(1,n),x2=neg(sq(x));let p=x,sum=I(0);
 for(let k=0;k<42;k++){sum=add(sum,div(p,I(2*k+1)));p=mul(p,x2);}
 return pad(sum,ab(div(p,I(85))));
}
const pi=sub(scale(atanInv(5),16),scale(atanInv(239),4));
const deg=k=>div(scale(pi,k),I(180));
function cs(x,cosine){
 if(ab(x)>9n*W)throw Error('trigonometric range');
 let k=cosine?0:1,term=cosine?I(1):x,sum=I(0);
 const xx=neg(sq(x));
 for(let j=0;j<47;j++){sum=add(sum,term);term=div(mul(term,xx),I((k+1)*(k+2)));k+=2;}
 return pad(sum,ab(term)+1n);
}
const sin=x=>cs(x,false), cos=x=>cs(x,true);
const sum=v=>v.reduce(add,I(0));
const vecsum=xs=>[0,1,2].map(i=>sum(xs.map(x=>x[i])));
const vscale=(x,c)=>x.map(z=>mul(z,c));
const norm=x=>sqrtI(sum(x.map(sq)));
const quad=(x,y)=>add(div(sub(y,x),I(2)),div(sub(sin(scale(y,2)),sin(scale(x,2))),I(4)));
function constants(){
 const S=Q(198,100),t=div(sq(S),I(10));let u=I(1),v=div(S,I(10)),H=u,G=v;
 for(let k=1;k<=16;k++){
   u=div(mul(u,t),I(2*k*(2*k-1)));v=div(mul(v,t),I(2*k*(2*k+1)));
   H=add(H,u);G=add(G,v);
 }
 H=pad(H,ab(u));G=pad(G,ab(v));
 const c=sqrtI(sub(I(1),sq(G))),a=div(H,c),g2=sq(G);
 let tAs=G,as=G;
 for(let k=1;k<=24;k++){tAs=div(scale(mul(tAs,g2),(2*k-1)**2),I(2*k*(2*k+1)));as=add(as,tAs);}
 as=pad(as,ab(div(mul(tAs,g2),sub(I(1),g2))));
 return {S,H,G,c,a,as};
}
function budget(r) {
 const {S,H,G,c,a,as}=constants(),one=I(1),r2=sq(r),vs=[],us=[];
 let x=deg(58),y=deg(260),dx=sub(y,x),cn=sub(sin(y),sin(x)),ss=sub(cos(x),cos(y)),B=deg(87),b=neg(as);
 // Negative neck and its spherical continuation, including the whole polar disk.
 vs.push([mul(sub(mul(H,c),one),dx),mul(sub(S,mul(H,G)),cn),mul(sub(S,mul(H,G)),ss)]);
 const w=scale(add(mul(G,c),as),5);
 us.push(vscale([div(mul(dx,sub(sq(H),one)),I(2)),mul(w,cn),mul(w,ss)],sub(one,div(r2,I(10)))));
 const vcap=[neg(mul(a,add(mul(dx,sub(sq(sin(B)),sq(G))),mul(scale(pi,2),sub(one,sq(sin(B))))))),
             mul(scale(mul(a,quad(b,B)),2),cn),mul(scale(mul(a,quad(b,B)),2),ss)];
 vs.push(vcap);us.push(vscale(vcap,div(add(sq(a),r2),scale(a,2))));
 let K=add(mul(dx,sin(B)),mul(scale(pi,2),sub(one,sin(B))));
 // Positive elbow. Its area density is 2-sin(x), its signed Gauss density is -sin(x).
 x=deg(80);y=deg(230);dx=sub(y,x);
 const s1=sub(cos(x),cos(y)),s2=sub(dx,quad(x,y)),sd=sub(sin(y),sin(x)),sd2=sub(sq(sin(y)),sq(sin(x)));
 const ze=scale(sub(s1,s2),2),zu=sub(scale(s1,2),mul(add(one,r2),s2));
 vs.push([neg(ze),mul(pi,sub(sd,div(sd2,I(2)))),ze]);
 us.push([neg(zu),mul(div(pi,I(2)),sub(scale(sd,2),div(mul(add(one,r2),sd2),I(2)))),zu]);
 K=sub(K,mul(div(pi,I(2)),s1));
 // Positive unit hemisphere with its complete high polar disk.
 x=deg(84);y=deg(254);dx=sub(y,x);B=deg(84);
 const vpos=[neg(mul(scale(quad(I(0),B),2),sub(cos(x),cos(y)))),
               mul(scale(quad(I(0),B),2),sub(sin(y),sin(x))),
               add(mul(dx,sq(sin(B))),mul(scale(pi,2),sub(one,sq(sin(B)))))];
 vs.push(vpos);us.push(vscale(vpos,div(add(one,r2),I(2))));
 K=add(K,add(mul(dx,sin(B)),mul(scale(pi,2),sub(one,sin(B)))));
 const U=vecsum(us),V=vecsum(vs),m=Q(69,10),
   necessary=add(add(mul(r2,K),norm(U)),div(mul(r2,sq(m)),scale(pi,2)));
 return {K,U,V,areaOutside:necessary};
}
function fmt(a){
 const g=10n**16n;
 function str(k){const sign=k<0n?'-':'';if(k<0n)k=-k;return sign+String(k/10n**12n)+'.'+String(k%10n**12n).padStart(12,'0');}
 return [str(floor(a[0],g)),str(ceil(a[1],g))];
}
function report(){
 const ans={};
 for(const j of [83,87]){const s=budget(Q(j,100));ans[j]={signedGauss:fmt(s.K),weightedNormal:s.U.map(fmt),meanCurvatureVector:s.V.map(fmt),outsideArea:fmt(s.areaOutside)};}
 return ans;
}

function supportCapacity(N=1024,M=2048){
 if(!Number.isInteger(N)||!Number.isInteger(M)||N<16||M<32||N>4096||M>8192)throw Error('unsupported grid');
 const F=2**20, FB=BigInt(F), lower=x=>Number(floor(x[0]*FB,W)),upper=x=>Number(ceil(x[1]*FB,W));
 // Integer trigonometric representatives have absolute error at most one unit.
 function unit(x){
  const lo=lower(x);if(upper(x)-lo!==1&&upper(x)!==lo)throw Error('grid trigonometry too wide');
  return lo;
 }
 const {S,H,G,c,a}=constants(), nZ=128;
 let projectionLow=I(0),projectionHigh=I(0);
 for(let i=0;i<=nZ;i++){
  const v=div(scale(S,i),I(nZ)), t=div(sq(v),I(10));let term=div(v,I(10)),g=term;
  for(let k=1;k<=16;k++){term=div(mul(term,t),I(2*k*(2*k+1)));g=add(g,term);}
  const gBox=pad(g,ab(term)), proj=sqrtI(sub(I(1),sq(gBox)));
  if(i>0)projectionLow=add(projectionLow,proj);
  if(i<nZ)projectionHigh=add(projectionHigh,proj);
 }
 const axialZ=mul(div(S,I(nZ)),[projectionLow[0],projectionHigh[1]]);
 const center=neg(add(axialZ,mul(a,G))), tip=sub(center,a);
 const cl=lower(center),cu=upper(center),tl=lower(tip),tu=upper(tip);
 if(Math.max(-cl,cu)>=3*F||Math.max(-tl,tu)>=4*F)throw Error('pole image bound');
 const au=upper(a),growth=upper(G),negFull=-lower(sin(deg(87))),posFull=lower(sin(deg(84))),elbowY=upper(cos(deg(230)));
 const c84=unit(cos(deg(84))),s84=unit(sin(deg(84))),c254=unit(cos(deg(254))),s254=unit(sin(deg(254)));
 // Angular half-width plus rounding in the integer Cartesian center. π<22/7.
 const D=Math.ceil(F*(22*M+44*N)/(14*N*M))+7;
 const longitude=Array.from({length:M},(_,j)=>{
  const b=div(scale(pi,2*j+1),I(M));
  return [unit(cos(b)),unit(sin(b)),360*j<=260*M&&360*(j+1)>=58*M];
 });
 const circ=div(scale(pi,2),I(M));
 let count=0,solid=I(0),weighted=I(0),prev=neg(I(1));
 for(let i=0;i<N;i++){
  const b=mul(pi,Q(2*i+1-N,2*N)),q=unit(sin(b)),rho=unit(cos(b));
  const next=i+1===N?I(1):sin(mul(pi,Q(2*i+2-N,2*N)));
  const cellArea=mul(circ,sub(next,prev)); prev=next;
  const negativeMax=Math.ceil(Math.max(cl*q,cu*q)/F)+au+3*D;
  const tipMin=Math.floor(Math.min(tl*q,tu*q)/F)-4*D;
  let countRow=0,weightRow=0;
  for(const [co,si,oldSector] of longitude){
   const n=Math.floor(rho*co/F),j=Math.floor(rho*si/F);
   const ballMin=Math.floor((500*F+277*q+4017*n+2780*j)/1000)-5*D;
   const knownMin=Math.max(ballMin,tipMin,2*q+3*j-4*D);
   if(q-D<=growth&&(oldSector||q-D<=negFull)&&negativeMax>=knownMin)continue;
   const posSector=-c84*q-s84*n>=-(D+3)*F && s254*n+c254*q>=-(D+3)*F;
   if(j+D>=0&&(j+D>=posFull||posSector)&&F+2*(q+j)+3*D>=knownMin)continue;
   if(q+D>=0&&j-D<=0&&n-D<=elbowY){
    const z=q*q+j*j;let rad=Math.ceil(Math.sqrt(z));while(rad*rad<z)rad++;
    if(F+2*(j+rad)+4*D>=knownMin)continue;
   }
   countRow++;
   weightRow+=Math.max(0,1000*(F-D)-164*q-915*n+368*j);
  }
  count+=countRow;solid=add(solid,scale(cellArea,countRow));
  weighted=add(weighted,mul(cellArea,Q(weightRow,1000*F)));
 }
 const ans={};
 for(const index of [83,87]){
  const r=Q(index,100),r2=sq(r),{K,U}=budget(r);
  const dot=div(sum(U.map((u,i)=>scale(u,[164,915,-368][i]))),I(1000));
  ans[index]=fmt(add(sub(mul(r2,K),dot),scale(mul(r2,weighted),2)));
 }
 return {N,M,count,solidAngleLower:fmt(solid)[0],weightedLower:fmt(weighted)[0],necessaryAreaLower:ans,negativeSphereCenter:fmt(center)};
}

if(require.main===module)console.log(JSON.stringify({flux:report(),support:supportCapacity()},null,2));
module.exports={report,supportCapacity};