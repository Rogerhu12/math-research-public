import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
/*
 * R490. Directed intervals have the exact integer scale 2^128. The four
 * trigonometric endpoint products are exact integers below 2^52. A complete
 * Fourier second-derivative bound pays interpolation between angular points.
 */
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

function floatHex(x){const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x,false);return v.getBigUint64(0,false).toString(16).padStart(16,'0');}
export function certifyChart(data,inNodes,times){
 const radii=supportMetricLadder(data,2048),N=512,P2=1n<<23n,unit=ONE/P2,oneBig=I(1),phiPi2=I(10),qmax=I('.000515'),wil=ex([I('-.000103')[0],I('.000103')[1]]),phi=Array(N+1);
 phi[0]=one;phi[N]=neg(one);
 const index=i=>{let j=i%(2*N);if(j<0)j+=2*N;return j>N?2*N-j:j;};
 function ci(j){j=index(j);if(j===N/2)return zero;if(j>N/2)return neg(ci(N-j));if(phi[j])return phi[j];const c=ci(2*j),s=sqrt(div(add(one,c),two));phi[j]=s;return s;}
 function imi(x){return [Number(fd(x[0],unit)),Number(cd(x[1],unit))];}
 const ct=Array.from({length:2*N},(_,i)=>imi(ci(i)));if(ct.some(q=>q[0]<-Number(P2)||q[1]>Number(P2)))throw Error("cosine range");
 const as=x=>hex(floatHex(x)),round=qr(1n,1n<<48n),lenRound=I('.000000000002');
 const J=a=>[a[0]-round[1],a[1]+round[1]],hull6=a=>a.reduce((v,q)=>hull(v,q)),fifth=qr(1n,5n),twentieth=qr(1n,20n);
 const rootLower=4.63176731631272,rootUpper=4.63176731631274,h0=I('.998'),vs=sqrt(sub(one,sq(h0))),L=ex(I(4)),target=add(L,sqrt(sub(sq(L),sq(h0))));
 if(mul(ex(as(rootLower)),add(one,vs))[1]>=target[0]||mul(ex(as(rootUpper)),add(one,vs))[0]<=target[1])throw Error('south join');
 const extrema={gHi:-1000,wLo:1000,gPanel:-1,wPanel:-1,panels:0,chunk:[]};let opsMax=0;
 for(let i=0;i<inNodes.length-1;i++){
  const ta=times[i]-rootUpper-1e-12,tb=times[i+1]-rootLower+1e-12;
  
  let ww=radii(ta,tb),uu=radii.u(ta,tb);
  const boost=!(tb<.132||ta>1.569),w=(boost?mul([as(ww[0])[0],as(ww[1])[1]],wil):[as(ww[0])[0],as(ww[1])[1]]);
  const u=[as(uu[0])[0]-(boost?qmax[1]:0n),as(uu[1])[1]+(boost?qmax[1]:0n)],w2=sq(w),h0=sub(as(times[i+1]),as(times[i])),h=[h0[0]-lenRound[1],h0[1]+lenRound[1]];
  if(h[0]<=0n||w[0]<=0n)throw Error('radial chart');
  const J0=[],J1=[],Jc=[];let thsum=0n,psum=0n,vvar=0n,csum=0n;
  for(let j=0;j<129;j++){
   const a=inNodes[i][j].map(z=>J(as(z))),b=inNodes[i+1][j].map(z=>J(as(z))),hp=mul(h,fifth),hh=mul(sq(h),twentieth);
   const d=mul(hp,a[1]),e=mul(hp,b[1]);
   // Keep the fourth-degree radial derivative in a translated frame, so endpoint constants cancel before interval operations.
   const dV=sub(b[0],a[0]),cp=[zero,d,add(mul(two,d),mul(hh,a[2])),add(sub(dV,mul(two,e)),mul(hh,b[2])),sub(dV,e),dV],
     vals=add(a[0],hull6(cp)),der=hull6(cp.slice(1).map((v,k)=>div(mul(I(5),sub(v,cp[k])),h)));
   J0.push(vals);J1.push(der);const n=3*j;
   const C=sub(div(sub(mul(u,der),mul(I(n*n),vals)),w2),j?zero:one);
   Jc.push(imi(C));csum+=BigInt(j*j)*abs(C)[1];
   if(j)vvar+=abs(vals)[1];psum+=abs(der)[1];thsum+=BigInt(n)*abs(vals)[1];
  }
  let lower=sub(mul(two,[J0[0][0]-vvar,J0[0][0]-vvar]),div(add(sq([psum,psum]),sq([thsum,thsum])),w2))[0];
  const angCols=[J0,J1.map(a=>div(a,w)),J0.map((a,j)=>div(mul(I(-3*j),a),w))];
  const ext=angCols.map((v,der)=>{
    const q=v.map(imi),mx=q.reduce((s,a)=>s+Math.max(Math.abs(a[0]),Math.abs(a[1])),0);
    if(mx*Number(P2)>=2**52)throw Error('W dot budget');
    let sec=0n;for(let j=0;j<129;j++)sec+=BigInt(j*j)*abs(v[j])[1];
    const err=Number(cd(10n*sec*P2,8n*BigInt(N*N)*ONE)),out=[];
    for(let l=0;l<=N;l++){let lo=0,hi=0;for(let j=0;j<129;j++){
      const x=q[j],k=der===2?((N/2-l*j)%(2*N)+2*N)%(2*N):(l*j)%(2*N),y=ct[k];
      const v0=x[0]*y[0],v1=x[0]*y[1],v2=x[1]*y[0],v3=x[1]*y[1];
      lo+=Math.min(v0,v1,v2,v3);hi+=Math.max(v0,v1,v2,v3);
    }out[l]=[Math.floor(lo/Number(P2))-err,Math.ceil(hi/Number(P2))+err];}return out;
  });
  let united=2**52;
  for(let l=0;l<N;l++){const m=Math.min(ext[0][l][0],ext[0][l+1][0]),ab=q=>Math.max(...ext[q][l].map(Math.abs),...ext[q][l+1].map(Math.abs)),p=ab(1),a=ab(2);
    if(2*Math.abs(m)*Number(P2)+p*p+a*a>=2**52)throw Error('W product budget');
    united=Math.min(united,2*m*Number(P2)-p*p-a*a);
  }
  lower=max(lower,fd(BigInt(united)*ONE,P2*P2));
  const budget=Jc.reduce((v,a)=>v+Math.max(Math.abs(a[0]),Math.abs(a[1])),0)*Number(P2);
  if(budget>=2**52)throw Error('integer dot product width');opsMax=Math.max(opsMax,budget);
  let top=-Infinity;for(let l=0;l<=N;l++){let s=0;for(let j=0;j<Jc.length;j++){
    const a=Jc[j],b=ct[(l*j)%(2*N)];s+=Math.max(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]);
  }top=Math.max(top,s);}
  const upper=cd(BigInt(top)*ONE,P2*P2)+cd(10n*csum,8n*BigInt(N*N));
  if(upper>=I('-.43918')[0]||lower<=I('.62989')[1])throw Error('failed uniform chart bound '+i+' '+Number(upper)/2**128+' '+Number(lower)/2**128);
  const g=Number(upper)/2**128+1e-12,W=Number(lower)/2**128-1e-12;extrema.panels++;if(g>extrema.gHi){extrema.gHi=g;extrema.gPanel=i;}if(W<extrema.wLo){extrema.wLo=W;extrema.wPanel=i;}if(extrema.panels%32===0)extrema.chunk.push([i,g,W]);
 }
 return {...extrema,exactIntegerAccumulatorUpper:opsMax,angularCells:N,radialLengthInflation:2e-12};
}
export async function run(){
 const base=new URL('./',import.meta.url),load=async n=>JSON.parse(await readFile(new URL(n,base),'utf8'));
 const [data,grid,nodes]=await Promise.all([load('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),load('2026-12-06-e68bc6c3-R487-46-scalar-material-time.json'),readScalarNodes()]);
 return certifyChart(data,nodes,grid.tau);
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url)console.log(JSON.stringify(await run(),null,2));
