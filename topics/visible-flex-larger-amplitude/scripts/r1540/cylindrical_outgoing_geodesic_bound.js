// Exact witnesses for the first six published fine words in c8f01023....
'use strict';
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a<0n?-a:a;}
function rat(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
const add=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a);
function dyadic(x){
  const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x,false);
  const u=d.getBigUint64(0,false),e=Number((u>>52n)&2047n),m=(1n<<52n)+(u&((1n<<52n)-1n));
  if(e<=0||e>=2047)throw Error('invalid normalized input');const n=(u>>63n)?-m:m,k=e-1075;
  return k>=0?rat(n<<BigInt(k)):rat(n,1n<<BigInt(-k));
}
function bounds(x,sin){
  let term=sin?x:rat(1),sum=term;
  const zz=neg(sq(x));
  for(let j=1;j<=20;j++){
    const n=2*j+Number(sin);
    term=div(mul(term,zz),rat(n*(n-1)));sum=add(sum,term);
  }
  const n=42+Number(sin),lo=add(sum,div(mul(term,zz),rat(n*(n-1))));
  return [lo,sum];
}
const rows=[[2.290738455820829,0.890353552531451,0.3458233474195004,1.7265289361868055,3026],[2.2695034870877864,0.9253118334710598,0.31635234847664834,1.8304111687652767,3095],[2.22091984461993,0.9138581157010048,0.33257275402545927,1.7323309697303921,3038],[2.251728626266122,0.8915536535903812,0.3440445819497109,1.9001809296850114,3138],[2.26980710699223,1.0482372968364506,0.328283316642046,1.7346007697936145,3152],[2.310098513197154,0.93563103267923,0.3316590675711632,1.759648795183748,3073]];
const lowerHardware=[[1.069703189637512,0.3749477064050734,0.3413717564987019,0.08239349386561662],[0.9443635692819953,0.3542596902884543,0.33160951127298177,0.05544618711248041]];
function lowerRadii(){return lowerHardware.map(row=>{const [r,b,bl,delta]=row.map(dyadic);const margin=sub(div(add(r,mul(rat(43,40),b)),rat(5)),sub(mul(rat(277,250),bl),mul(rat(2),delta)));if(margin[0]<=0n)throw Error("radius witness failed");return String(margin[0]*1000000n/margin[1]);});}
function run(){
 const one=rat(1),two=rat(2),s=rat(19,100),eps=rat(7,20),pi=rat(22,7);
 const out=[];
 for(const [rawA,rawR,rawB,rawH,mill] of rows){
   const [A,R,b,H]=[rawA,rawR,rawB,rawH].map(dyadic);
   const tau=rat(mill,10000),w=add(R,mul(rat(43,40),b));
   const sin=bounds(A,true),cos=bounds(A,false);
   const zlo=add(div(sin[0],A),mul(s,cos[0])),zhi=add(div(sin[1],A),mul(s,cos[1]));
   const first= sub(add(sq(sub(add(one,w),tau)),sq(sub(H,tau))),mul(rat(64),sq(tau)));
   const second=sub(mul(two,tau),add(mul(two,zhi),div(sq(s),tau)));
   const third=sub(mul(rat(4),div(sub(one,eps),add(one,eps))),sq(add(mul(pi,tau),mul(two,s))));
   const vals=[first,second,third,zlo,sub(H,tau),sub(one,tau)];
   if(vals.some(v=>v[0]<=0n))throw Error('open certificate');
   out.push(vals.slice(0,4).map(v=>String(v[0]*1000000n/v[1])));
 }
 return {strictFloorUnits:'1e-6',order:['diameter squared condition','near-chord margin','far-intrinsic squared margin','signed first-order horizontal half-chord'],rows:out,lowerHardwareRadiusMargin1e6:lowerRadii()};
}
if(typeof module!=='undefined')module.exports={run};
