import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {certifyMass} from './2026-12-06-e68bc6c3-amplitude-two-control-log-radius-primitive.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {readPositiveScalarNodes} from './2026-12-06-e68bc6c3-R487-46-positive-scalar-nodes.mjs';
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
export function chordChartPrices(data,base,plus,times){
 const radii=supportMetricLadder(data,2048),as=x=>hex(floatHex(x)),maxima=Array(7).fill(0n);
 const len=I('.000000000002')[1],fifth=qr(1n,5n),twentieth=qr(1n,20n);
 const rootLower=4.63176731631272,rootUpper=4.63176731631274;
 function poly(a,b,h){
  const d=mul(mul(h,fifth),a[1]),e=mul(mul(h,fifth),b[1]),hh=mul(sq(h),twentieth),dv=sub(b[0],a[0]),
   q=[zero,d,add(mul(two,d),mul(hh,a[2])),add(sub(dv,mul(two,e)),mul(hh,b[2])),sub(dv,e),dv],
   vo=add(a[0],q.reduce(hull)),p=q.slice(1).map((x,j)=>div(mul(I(5),sub(x,q[j])),h)).reduce(hull);
  return [abs(vo)[1],abs(p)[1]];
 }
 for(let i=0;i+1<times.length;i++){
  const ubox=radii.u(times[i]-rootUpper-1e-12,times[i+1]-rootLower+1e-12);if(Math.max(-ubox[0],ubox[1])>1.000352)throw Error('radial slope budget '+i);const ww=radii(times[i]-rootUpper-1e-12,times[i+1]-rootLower+1e-12),w=as(ww[0]),w2=sq(w),dh=sub(as(times[i+1]),as(times[i])),h=[dh[0]-len,dh[1]+len],m=Array(7).fill(0n);
  for(let j=0;j<129;j++){
   const a=base[i][j].map(as),b=base[i+1][j].map(as),da=plus[i][j].map((v,k)=>sub(as(v),a[k])),db=plus[i+1][j].map((v,k)=>sub(as(v),b[k])),
    [v0,p0]=poly(a,b,h),[v,p]=poly(da,db,h),n=BigInt(j*3);
   m[0]+=v0;m[1]+=p0;m[2]+=v;m[3]+=p;m[4]+=n*v;m[5]+=n*n*v;m[6]+=p;
  }
  for(let j=0;j<7;j++){const d=[one,w2,one,w,w,w2,w2][j];
   maxima[j]=max(maxima[j],div([m[j],m[j]],d)[1]);}
 }
 const [v0,p0w2,dv,dpw,dtw,dttw2,dpw2]=maxima,eps=I('.00011534'),bexp=ex(mul(two,eps)),
  du=I('.000648'),ub=I('1.001'),grad=sqrt([2n*v0,2n*v0]),dn=sqrt(add(sq([dpw,dpw]),sq([dtw,dtw]))),
  W=sub(sub(I('.62989'),[2n*dv,2n*dv]),add(mul(sub(bexp,one),sq(grad)),mul(bexp,add(mul(two,mul(grad,dn)),sq(dn))))),
  B=sub(mul(bexp,add(I('.56082'),add([dttw2,dttw2],add(mul(ub,[dpw2,dpw2]),mul(du,[p0w2,p0w2]))))),one);
 return {scale:'2^-128',panels:times.length-1,absoluteNumerators:maxima.map(String),WLower:String(W[0]),BttUpper:String(B[1])};
}
export async function runChord(){
 const read=n=>readFile(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url),'utf8').then(JSON.parse);
 const [data,base,plus,clock]=await Promise.all([read('amplitude-frozen-conformal-metric-data.json'),readScalarNodes(),readPositiveScalarNodes(),read('R487-46-scalar-material-time.json')]);
 const mass=certifyMass(data);
 if(BigInt(mass.pointBound)>=I('13.261')[0]||BigInt(mass.primitiveBound)>=I('1.234')[0])throw Error('control column');
 const prices=chordChartPrices(data,base,plus,clock.tau);
 if(BigInt(prices.WLower)<=I('.62827')[1]||BigInt(prices.BttUpper)>=I('-.43721')[0])throw Error('optical chart comparison');
 return {mass,prices};
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url)console.log(JSON.stringify(await runChord(),null,2));
