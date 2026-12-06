const ONE=1n<<128n;
function fd(n,d){if(d<0n)return fd(-n,-d);const q=n/d;return n<0n&&n%d?q-1n:q;}
function cd(n,d){return -fd(-n,d);}
const min=(...v)=>v.reduce((a,b)=>a<b?a:b),max=(...v)=>v.reduce((a,b)=>a>b?a:b),hull=(x,y)=>[min(x[0],y[0]),max(x[1],y[1])];
const qr=(n,d=1n)=>[fd(n*ONE,d),cd(n*ONE,d)],I=x=>{if(Array.isArray(x))return x;let s=String(x),neg=s[0]==='-';if(neg)s=s.slice(1);let p=s.split('.'),ne=BigInt(p.join(''));return qr(neg?-ne:ne,10n**BigInt(p[1]?.length||0));};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>{let p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fd(min(...p),ONE),cd(max(...p),ONE)];},div=(a,b)=>{if(b[0]<=0n&&b[1]>=0n)throw Error('zero divisor');return mul(a,[fd(ONE*ONE,b[1]),cd(ONE*ONE,b[0])]);};
const sq=a=>a[0]>=0n?mul(a,a):a[1]<=0n?mul(neg(a),neg(a)):[0n,cd(max(a[0]*a[0],a[1]*a[1]),ONE)],abs=a=>[a[0]>=0n?a[0]:a[1]<=0n?-a[1]:0n,max(-a[0],a[1])],zero=I(0),one=I(1),two=I(2),four=I(4);
const hex=s=>{const v=BigInt('0x'+s),sg=v>>63n?-1n:1n,e=Number(v>>52n&2047n),m=e?(1n<<52n)+(v&((1n<<52n)-1n)):v&((1n<<52n)-1n),p=(e||1)-1075;if(!m)return zero;return p>=0?qr(sg*m*(1n<<BigInt(p))):qr(sg*m,1n<<BigInt(-p));};
function expPos(x){if(x===0n)return one;let a=[fd(x,256n),cd(x,256n)],b=one,s=one;for(let k=1;k<=33;k++){b=div(mul(b,a),I(k));s=add(s,b);}s=[s[0],s[1]+2n*b[1]];for(let j=0;j<8;j++)s=sq(s);return s;}
function ep(x){if(x<=-96n*ONE)return [0n,1n];if(x>96n*ONE)throw Error('exp range');return x<0n?div(one,expPos(-x)):expPos(x);}
const ex=a=>[ep(a[0])[0],ep(a[1])[1]];
function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n],pt=a=>{let x=(a[0]+a[1])>>1n;return [x,x];};

const bits=new DataView(new ArrayBuffer(8));function floatHex(x){const v=bits;v.setFloat64(0,x,false);return v.getBigUint64(0,false).toString(16).padStart(16,'0');}

// Each packet contains only dyadic definitions. Its arrays are transient.
export function packBalancedTrial(runtime) {
 const {state,times}=runtime,t=runtime.makeTrial(),e=state.degree+1,N=times.length-1;
 if(t.panels!==N||t.balance.interval[0]!==5.05||t.balance.interval[1]!==6||state.warp!==.43)throw Error('different scalar family');
 const jets=new Float64Array((N+1)*e*3),powers=new Float64Array(N*e*6);
 for(let i=0;i<=N;i++)for(let j=0;j<e;j++){
  const k=3*(i*e+j),g=t.nodalJets[i];jets[k]=g.q[j];jets[k+1]=g.q1[j];jets[k+2]=g.q2[j];
  if(i<N)powers.set(t.qpolys[i][j],6*(i*e+j));
 }
 return {times,e,jets,powers,start:state.Z[0],end:state.Z[N],balance:t.balance,eta:state.gamma,lambdaMetric:state.lambda_metric??0};
}
const as=x=>hex(floatHex(x)),upper=x=>Number(x)/2**128*(1+4e-15)+1e-34;
const choose=(n,k)=>{let x=1;for(let i=1;i<=k;i++)x=x*(n+1-i)/i;return x;};
const weights=Array.from({length:6},(_,i)=>Array.from({length:i+1},(_,j)=>qr(BigInt(choose(i,j)),BigInt(choose(5,j)))));
const scalar=(a,k)=>[a[0]*BigInt(k),a[1]*BigInt(k)];
const clip01=x=>[max(0n,x[0]),min(ONE,x[1])];
const bezZero=Array.from({length:6},()=>zero);
function originals(s,i) {
 const h=sub(as(s.times[i+1]),as(s.times[i])),d1=div(h,I(5)),d2=div(sq(h),I(20));
 return Array.from({length:s.e},(_,j)=>{
  const k=3*(i*s.e+j),r=k+3*s.e,q=as(s.jets[k]),Q=as(s.jets[r]),d=mul(d1,as(s.jets[k+1])),D=mul(d1,as(s.jets[r+1]));
  const coeff=[q,add(q,d),add(add(q,scalar(d,2)),mul(d2,as(s.jets[k+2]))),add(sub(Q,scalar(D,2)),mul(d2,as(s.jets[r+2]))),sub(Q,D),Q],p=Array.from({length:6},(_,l)=>as(s.powers[2*k+l]));
  return coeff.map((a,l)=>{let x=zero;for(let j=0;j<=l;j++)x=add(x,mul(weights[l][j],p[j]));return hull(a,x);});
 });
}
function split(a,x) {
 const l=[a[0]],r=[a.at(-1)],y=sub(one,x);
 while(a.length>1){a=Array.from({length:a.length-1},(_,i)=>add(mul(y,a[i]),mul(x,a[i+1])));l.push(a[0]);r.push(a.at(-1));}
 return [l,r.reverse()];
}
function cutMatrix(t0,t1,l,r) {
 if(l===t0&&r===t1)return null;
 const d=sub(as(t1),as(t0)),right=clip01(div(sub(as(r),as(t0)),d)),left=clip01(div(sub(as(l),as(t0)),sub(as(r),as(t0))));
 return Array.from({length:6},(_,k)=>{
  let c=Array.from({length:6},(_,j)=>k===j?one:zero);
  if(r!==t1)c=split(c,right)[0];if(l!==t0)c=split(c,left)[1];
  return c;
 });
}
function restrict(c,m) {
 if(!m)return c;
 return Array.from({length:6},(_,j)=>{let x=zero;for(let k=0;k<6;k++)if(m[k][j][1])x=add(x,mul(m[k][j],c[k]));return x;});
}
const absTop=a=>max(-a[0],a[1]),cube=x=>cd(x,ONE);
function endpointDiff(A,B,key,e) {
 const get=(s,off,j)=>j<s.e?as(s[key][off*s.e+j]):zero;
 return [0,1].map(off=>Array.from({length:e},(_,j)=>sub(get(B,off,j),get(A,off,j))));
}
function assertPacket(s) {
 if(!(s.times.length>=2&&s.times.every((t,i)=>Number.isFinite(t)&&(i===0||t>s.times[i-1]))&&Math.abs(s.eta)<=1e-5&&Math.abs(s.lambdaMetric)<=.000103))throw Error('invalid input packet');
}
export function balancedDifference(A,B,radii,tag='.045') {
 assertPacket(A);assertPacket(B);
 if(A.times[0]!==B.times[0]||A.times.at(-1)!==B.times.at(-1))throw Error('end clocks differ');
 const e=Math.max(A.e,B.e),T=A.times.at(-1),L=5.05,R=6,ell=sub(as(R),as(L)),ell2=sq(ell),
 times=Array.from(new Set([...A.times,...B.times,L,R])).sort((a,b)=>a-b),
 weightsY=Array.from({length:e},(_,j)=>ex(mul(I(tag),I(j)))[1]),
 [v,p]=endpointDiff(A,B,'start',e),target=endpointDiff(A,B,'end',e),rows=[];
 let ia=-1,ib=-1,oa,ob;
 for(let i=0;i<times.length-1;i++){
  const l=times[i],r=times[i+1],h=sub(as(r),as(l)),h6=div(h,I(6)),h7=div(h,I(7));
  if(ia<0||l===A.times[ia+1])oa=originals(A,++ia);
  if(ib<0||l===B.times[ib+1])ob=originals(B,++ib);
  const ma=cutMatrix(A.times[ia],A.times[ia+1],l,r),mb=cutMatrix(B.times[ib],B.times[ib+1],l,r),total=[0n,0n,0n,0n,0n,0n];
  for(let j=0;j<e;j++){
   const qa=j<A.e?restrict(oa[j],ma):bezZero,qb=j<B.e?restrict(ob[j],mb):bezZero;
   let pd=p[j],vd=v[j],qmax=0n,pmax=absTop(pd),vmax=absTop(vd);
   vd=add(vd,mul(h7,pd));vmax=max(vmax,absTop(vd));
   for(let k=0;k<=5;k++){const z=sub(qb[k],qa[k]);qmax=max(qmax,absTop(z));pd=add(pd,mul(h6,z));pmax=max(pmax,absTop(pd));vd=add(vd,mul(h7,pd));vmax=max(vmax,absTop(vd));}
   p[j]=pd;v[j]=vd;const w=weightsY[j],V=cube(vmax*w),P=cube(pmax*w),Q=cube(qmax*w),J=BigInt(j);
   total[0]+=V;total[1]+=J*V;total[2]+=J*J*V;total[3]+=P;total[4]+=J*P;total[5]+=Q;
  }
  rows.push(total);
 }
 if(ia!==A.times.length-2||ib!==B.times.length-2)throw Error('incomplete clock cover');
 const ca=[],cb=[],bubble=Array.from({length:2},()=>[0n,0n,0n]);
 const readBubble=(s,key,j)=>j<s.e?as(s.balance[key][j]):zero;
 for(let j=0;j<e;j++){
  const dp=sub(p[j],target[1][j]),dv=sub(v[j],target[0][j]),da=div(mul(I(-140),dp),ell),db=div(mul(I(2520),sub(dv,mul(sub(as(T),div(add(as(L),as(R)),two)),dp))),ell2);
  ca[j]=hull(da,sub(readBubble(B,'accelerationA',j),readBubble(A,'accelerationA',j)));
  cb[j]=hull(db,sub(readBubble(B,'accelerationB',j),readBubble(A,'accelerationB',j)));
  for(let k=0;k<2;k++){const z=cube(absTop(k?cb[j]:ca[j])*weightsY[j]),n=BigInt(j);bubble[k][0]+=z;bubble[k][1]+=n*z;bubble[k][2]+=n*n*z;}
 }
 const warp=as(.43),A0=div(mul(I(3),add(one,sq(warp))),sub(one,sq(warp))),B0=div(mul(I(6),warp),sub(one,sq(warp))),et=ex(I(tag)),ch=div(add(et,div(one,et)),two),J=add(A0,mul(B0,ch))[1],Jy=mul(B0,ch)[1],
 keys=['v','pW','aW','ss','st','tt'],prices=Object.fromEntries(keys.map(k=>[k,0n])),integrals=Object.fromEntries(keys.map(k=>[k,0n])),polar={...prices},log=I('.00011536')[1],uPrice=I('.000648')[1],winv=ep(log)[1];
 let minSupportW=null;
 for(let i=0;i<rows.length;i++){
  const l=times[i],r=times[i+1],h=sub(as(r),as(l)),s0=l-4.63176731631274-1e-12,s1=r-4.63176731631272+1e-12,
   wBox=radii(s0,s1),uBox=radii.u(s0,s1),supp=s1>=.015625&&s0<=2.125,inv=div([winv,winv],as(wBox[0]))[1],inv2=cube(inv*inv),
   U=max(absTop(as(uBox[0])),absTop(as(uBox[1])))+(supp?uPrice:0n);
  if(supp)minSupportW=minSupportW===null?as(wBox[0])[0]:min(minSupportW,as(wBox[0])[0]);
  const m=rows[i].slice(),t=[as(l)[0],as(r)[1]];
  for(let k=0;k<3;k++){
   let vCorr=0n,pCorr=0n,qCorr=0n;
   const a=bubble[0][k],b=bubble[1][k];
   if(l>=R){vCorr=cube(a*add(div(ell2,I(280)),div(mul(sub(t,as(R)),ell),I(140)))[1]+b*div(ell2,I(2520))[1]);pCorr=cube(a*div(ell,I(140))[1]);}
   else if(r>L){qCorr=cd(a+b,64n);pCorr=cube(qCorr*ell[1]);vCorr=cube(pCorr*ell[1]);}
   m[k]+=vCorr;if(k<2)m[3+k]+=pCorr;if(k===0)m[5]+=qCorr;
  }
  const a=cube(J*m[1]),aa=cube(cube(J*J)*m[2])+cube(cube(J*Jy)*m[1])+2n,pa=cube(J*m[4]);
  const sample={v:m[0],pW:cube(m[3]*inv),aW:cube(a*inv),ss:cube((m[5]+cube(U*m[3]))*inv2),st:cube((pa+cube(U*a))*inv2),tt:cube((aa+cube(U*m[3]))*inv2)};
  for(const k of keys){prices[k]=max(prices[k],sample[k]);integrals[k]+=cube(h[1]*sample[k]);if(l<.50000001||r>T-.50000001)polar[k]=max(polar[k],sample[k]);}
 }
 const encode=o=>Object.fromEntries(Object.entries(o).map(([k,x])=>[k,upper(x)]));
 if(minSupportW===null||minSupportW<=0n)throw Error('missing positive bridge radius');
 return {mergedIntervals:rows.length,firstIntervals:A.times.length-1,secondIntervals:B.times.length-1,firstDegree:A.e-1,secondDegree:B.e-1,strip:tag,commonMetric:'R487-wide-control',whole:encode(prices),integral:encode(integrals),polar:encode(polar),inverseBaseRadiusOnSlopeSupports:upper(div(one,[minSupportW,minSupportW])[1]),bubbleA:upper(bubble[0][0]),bubbleB:upper(bubble[1][0])};
}

export function pairedFieldPrimitives(){return {ONE,I,qr,as,hex,floatHex,fd,cd,add,sub,mul,div,sq,abs,absTop,zero,one,two,hull,min,max,neg,ex,ep,upper,scalar,weights,originals,restrict,split,cutMatrix};}
