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
export function metricPortBounds(data,withColumn=false){
 const specs=[data,data.amplitude.minus,data.amplitude.plus],nn=2048,end=hex(data.knots.at(-1)[0]),step=div(end,I(nn)),all=[];
 for(const spec of specs){
  const p=spec.knots.map(s=>s.map(hex)),cb=p.slice(0,-1).map(([a,v,dp,da],i)=>{const [b,z,dq,db]=p[i+1],hh=sub(b,a),d=mul(dp,hh),e=mul(dq,hh),m=sub(z,v);return {a,b,hh,l:sub(a,da),r:add(b,db),v,d,c:sub(sub(mul(I(3),m),mul(two,d)),e),f:add(add(d,e),mul(I(-2),m))};});
  const box=[];for(let j=0;j<nn;j++){const tt=hull(mul(step,I(j)),mul(step,I(j+1)));let U=null;const include=q=>U=U?hull(U,q):q;
   for(const q of cb){if(tt[1]<q.l[0]||tt[0]>q.r[1])continue;const x=div(sub(tt,q.a),q.hh);include(add(q.v,mul(x,add(q.d,mul(x,add(q.c,mul(x,q.f)))))));}
   if(tt[0]<=p[0][3][1])include([0n,I('.064')[1]]);
   if(tt[1]>=sub(p.at(-1)[0],p.at(-1)[3])[0])include([I('-.76')[0],I('-.74')[1]]);
   if(!U)throw Error('missing cubic');const bump=abs(hex(spec.bump[2]));box.push([U[0]-bump[1],U[1]+bump[1]]);
  }all.push(box);
 }
 let G=zero,peak=0n;for(let j=0;j<nn;j++){const a=all[0][j],d=abs(sub(all[1][j],all[2][j])),delta=mul(I('.024576'),d);peak=max(peak,d[1]);G=add(G,mul(step,[a[0]-delta[1],a[1]+delta[1]]));}
 const E=ex(I('10.4')),iv=div(one,E),co=div(add(E,iv),two),si=div(sub(E,iv),two),x=div(one,sqrt(add(I('.4175'),add(mul(I('.5825'),co),mul(I('.75'),si))))),rho=mul(x,sqrt(sub(I('.835'),mul(I('.3975'),sq(x))))),south=ex(I('-4'));
 const n=a=>[Number(a[0])/2**128-1e-15,Number(a[1])/2**128+1e-15];return {...(withColumn?{columnBound:Number(peak)*16384/2**128+1e-9}:{}),logNorthScale:n(G),northW:n(mul(ex(G),x)),northRho:n(rho),southW:n(south),southRho:n(mul(I('.998'),south))};
}
export function physicalTraceBudget(c) {
 const S=1n<<256n,N=256,a=0.43,view=new DataView(new ArrayBuffer(8));
 function dy(x){view.setFloat64(0,x);const t=view.getBigUint64(0),e=Number((t>>52n)&2047n),n=(t&((1n<<52n)-1n))+(e?1n<<52n:0n),shift=(e||1)-1075+256,sg=t>>63n?-1n:1n;if(shift<0 && (n% (1n<<BigInt(-shift))))throw Error('insufficient dyadic precision');return sg*(shift>=0?n<<BigInt(shift):n>>BigInt(-shift));}
 const A=dy(a),abs=n=>n<0n?-n:n;
 const co=c.slice(0,47).map(dy);let L=Array(N+1).fill(0n),P=Array(N+1).fill(0n);P[0]=S;
 for(let j=0;j<=46;j++){
  for(let k=0;k<=N;k++)L[k]+=(P[k]*co[j])/S;
  const G=Array(N+1).fill(0n);for(let k=0;k<=N;k++)G[k]=(k?P[k-1]:0n)+A*((k?G[k-1]:0n)-P[k])/S;P=G;
 }
 // Multiplication errors obey e_new <= ((1+a)e_old+1/S)/(1-a) in sup norm.
 let err=0n,obs=0n;for(let j=0;j<=46;j++){obs+=1n+(abs(co[j])*err+S-1n)/S;err=(143n*err+100n+56n)/57n;}
 const pow=(n,d,k)=>((n**BigInt(k))*S+d**BigInt(k)-1n)/d**BigInt(k);
 // Cauchy R=7/5, max |(z-a)/(1-az)|<2.44. Remove j=0 from the bound.
 let M=0n;for(let j=1;j<=46;j++)M+=(abs(co[j])*pow(244n,100n,j)+S-1n)/S;
 // tail sum n²(1.01/R)^j bounded by first term / (1−.74) at j>=257.
 const tail=(M*pow(101n,140n,N+1)*BigInt(9*(N+1)**2)*100n+26n*S-1n)/(26n*S);
 let U=tail;for(let j=1;j<=N;j++){const n=3*j;U+=((abs(L[j])+obs)*BigInt(n*(10000*n-9997))*pow(101n,100n,j)+10000n*S-1n)/(10000n*S);}
 return {physicalMean:Number(L[0])/Number(S),meanDyadicError:Number(obs)/Number(S),weightedUpper:Number(U)/Number(S)+1e-21,rawCos3:Number(L[1])/Number(S),weightedTail:Number(tail)/Number(S),commonFixedPointError:Number(obs)/Number(S)};
}
