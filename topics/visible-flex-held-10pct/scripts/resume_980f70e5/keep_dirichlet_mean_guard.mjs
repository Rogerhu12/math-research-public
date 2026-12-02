/** Directed original metric guard for the R236 exact radial mean. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
function metricGuard(a) {
 const one=1n<<120n, floor=(p,q)=>p/q-(p<0n&&p%q!==0n?1n:0n),ceil=(p,q)=>-floor(-p,q);
 const rat=(n,d=1n)=>[floor(BigInt(n)*one,BigInt(d)),ceil(BigInt(n)*one,BigInt(d))];
 function float(x){let v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);let t=v.getBigUint64(0),k=Number(t>>52n&2047n)-1075,m=(t>>63n?-1n:1n)*((1n<<52n)+(t&((1n<<52n)-1n)));return k>=0?rat(m<<BigInt(k)):rat(m,1n<<BigInt(-k))}
 function hex(h){const [p,e]=h.split('p'),s=p[0]==='-'?-1n:1n;const [l,r='']=p.replace(/^[+-]?0x/,'').split('.');const n=s*BigInt('0x'+l+r),k=+e-4*r.length;return k>=0?rat(n<<BigInt(k)):rat(n,1n<<BigInt(-k))}
 const plus=(x,y)=>[x[0]+y[0],x[1]+y[1]],neg=x=>[-x[1],-x[0]],sub=(x,y)=>plus(x,neg(y));
 const min=s=>s.reduce((a,b)=>a<b?a:b),max=s=>s.reduce((a,b)=>a>b?a:b);
 const mul=(x,y)=>{let z=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [floor(min(z),one),ceil(max(z),one)]};
 const inv=x=>{if(x[0]<=0n)throw Error('positive inverse');return [floor(one*one,x[1]),ceil(one*one,x[0])]};
 const div=(x,y)=>mul(x,inv(y)),I=rat(1),R=float(a.R),W=float(a.W),A=a.coefficients_hex.map(hex);
 const win=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]].map(v=>v.map(x=>x*1000));
 const a0=18000,b=256600,cuts=Array.from(new Set([a0,b,...win.flat().filter(q=>a0<q&&q<b)])).sort((x,y)=>x-y);
 let E_min=2n*one,E_max=0n,kr_min=one,count=0;const kBase=mul(rat(15,8),W);
 for(let d=1;d<cuts.length;d++)for(let i=cuts[d-1];i<cuts[d];i+=20){
  let j=Math.min(i+20,cuts[d]),r=[rat(i,1000000)[0],rat(j,1000000)[1]],u=div(r,R),g=mul(u,u);
  let w0=mul(mul(kBase,u),plus(sub(I,mul(rat(2,3),g)),mul(rat(1,5),mul(g,g))));
  let wp0=mul(div(kBase,R),mul(sub(I,g),sub(I,g))),w=w0,wp=wp0;
  for(let m=0;m<13;m++){
   let [l,h]=win[m];if(j<=l||i>=h)continue;if(i<l||j>h)throw Error('support end');
   let width=rat(h-l,1000000),t=div(sub(r,rat(l,1000000)),width),k=mul(t,sub(I,t)),k2=mul(k,k);
   let B=mul(rat(64),mul(k2,k)),Bp=mul(div(rat(192),width),mul(k2,sub(I,mul(rat(2),t))));
   if(m===1){Bp=neg(plus(mul(wp0,B),mul(w0,Bp)));B=neg(mul(w0,B))}
   w=plus(w,mul(A[m],B));wp=plus(wp,mul(A[m],Bp));
  }
  let E=plus(I,mul(w,w)),kr=div(mul(w,wp),mul(r,E));
  E_min=min([E_min,E[0]]);E_max=max([E_max,E[1]]);kr_min=min([kr_min,kr[0]]);count++;
 }
 if(!(E_min>rat(1000053,1000000)[1]&&E_max<rat(1005,1000)[0]&&kr_min>rat(27,1000)[1]))throw Error('metric assertion');
 return {cells:count,scale:one.toString(),E_lower:E_min.toString(),E_upper:E_max.toString(),q_over_r2_lower:kr_min.toString()};
}
const [input,out]=process.argv.slice(2);
const bytes=readFileSync(input),h=createHash('sha256').update(bytes).digest('hex');
if(h!=='acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5')throw Error('physical inputs');
const a=JSON.parse(bytes);if(a.metric!=='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159'||a.geometry_file_sha256!=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30')throw Error('geometry binding');
writeFileSync(out,JSON.stringify({original:h,metric:a.metric,...metricGuard(a)},null,2)+'\n');
