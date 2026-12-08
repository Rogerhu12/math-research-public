'use strict';
// Rigorous BigInt interval certificate for one frozen centered Minkowski receiver.
// No sampled array, prior fit, external package, or floating point comparison enters a gate.
const S=1n<<80n;
const floor=(a,b)=>{if(b<=0n)throw Error('bad divisor');let q=a/b;if(a<0n&&a%b)q--;return q;};
const ceil=(a,b)=>-floor(-a,b);
const Q=(a,b=1n)=>[floor(BigInt(a)*S,BigInt(b)),ceil(BigInt(a)*S,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];let l=z[0],h=z[0];for(const v of z){if(v<l)l=v;if(v>h)h=v;}return [floor(l,S),ceil(h,S)];};
const div=(a,b)=>{if(b[0]<=0n)throw Error('interval divisor');return mul(a,[floor(S*S,b[1]),ceil(S*S,b[0])]);};
const sq=a=>{if(a[0]>=0n)return [floor(a[0]*a[0],S),ceil(a[1]*a[1],S)];if(a[1]<=0n)return sq(neg(a));const h=a[0]*a[0]>a[1]*a[1]?a[0]*a[0]:a[1]*a[1];return [0n,ceil(h,S)];};
function isqrt(a){if(a<0n)throw Error('negative sqrt');if(a<2n)return a;let x=1n<<BigInt((a.toString(2).length+1)>>1);for(;;){const y=(x+a/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=a=>{if(a[0]<0n)throw Error('sqrt interval');const l=isqrt(a[0]*S),h=isqrt(a[1]*S);return [l,h*h===a[1]*S?h:h+1n];};
const O=Q(1),Z=Q(0),A=Q(9,4),b=Q(33,10),eps2=Q(169,40000),k=sub(O,eps2),width=Q(307,100),m=Q(14,25);
const pow=(a,n)=>{let y=O;for(let j=0;j<n;j++)y=mul(y,a);return y;};
const show=x=>Number(x)/Number(S);
function shape(u,z,t){
 const omu=sub(O,u),d=mul(pow(omu,3),add(add(O,mul(Q(3),u)),mul(Q(6),sq(u))));
 const dq=neg(div(mul(Q(30),mul(sq(u),sq(omu))),width));
 const dqq=neg(div(mul(Q(60),mul(mul(u,omu),sub(O,mul(Q(2),u)))),sq(width)));
 const f=sqrt(add(eps2,mul(k,z))),g=sqrt(sub(O,mul(k,z))),omt=sub(O,t);
 const v=sub(add(mul(omt,f),mul(t,g)),m);
 const zp=mul(k,sqrt(mul(z,sub(O,z))));
 const vp=mul(zp,sub(div(t,g),div(omt,f)));
 const cf=div(eps2,pow(f,3)),cg=div(eps2,pow(g,3));
 const rho=add(b,mul(mul(A,d),sub(add(mul(omt,cf),mul(t,cg)),m)));
 const p=add(b,mul(mul(A,d),v)),pq=mul(mul(A,dq),v),pqq=mul(mul(A,dqq),v),pqt=mul(mul(A,dq),vp);
 const w2=add(O,sq(pq)),w=sqrt(w2),E=add(w2,sq(pqt)),w4=sq(w2),term=mul(w,sub(mul(rho,pqq),E)),base=sub(mul(rho,w4),pqq);
 const detPlus=add(base,term),detMinus=sub(base,term);
 const x=add(Q(3,100),mul(width,u)),supportGap=sub(sub(p,mul(x,pq)),w);
 return [detPlus,detMinus,supportGap,rho,sub(mul(rho,w),O)];
}
function splitBox(box,j){const l=box[j][0],h=box[j][1],mid=(l+h)>>1n;if(mid===l||mid===h)throw Error('interval depth exhausted');const a=box.map(x=>x.slice()),b=box.map(x=>x.slice());a[j]=[l,mid];b[j]=[mid,h];return [a,b];}
function decide(box,depth){const out=shape(...box);if(out.every(a=>a[0]>0n))return {ok:true,out};return {ok:false,out};}
function smallChecks(){
 const qmid=Q(31,20),umid=Q(152,307),omu=sub(O,umid),dm=mul(pow(omu,3),add(add(O,mul(Q(3),umid)),mul(Q(6),sq(umid))));
 if(dm[1]>=Q(13,25)[0])throw Error('midpoint d bound');
 const rad1=add(sq(qmid),sq(Q(429,100))),rad2=add(sq(Q(31,10)),sq(add(b,mul(Q(99,100),Q(13,25)))));
 if(rad1[1]>=25n*S||rad2[1]>=25n*S)throw Error('barrel radius');
 const mark=Q(1683,800);if(mark[0]<=2n*S)throw Error('material mark');
 return {dAtMidUpper:show(dm[1]),barrelRadiusSquaredUpper:show(rad1[1]>rad2[1]?rad1[1]:rad2[1]),markLower:show(mark[0])};
}
function J9(c){const c2=sq(c);return mul(c,add(O,mul(c2,add(Q(-4,3),mul(c2,add(Q(6,5),mul(c2,add(Q(-4,7),mul(c2,Q(1,9))))))))));}
function ears(N=1024){
 const cU=Q(6993,1280); // (3.3-1.08)*(315/128)=5.46328125
 let r2max=0n;
 for(let i=0;i<N;i++){const s=[floor(BigInt(i)*S,BigInt(N)),ceil(BigInt(i+1)*S,BigInt(N))],c=sqrt(sub(O,sq(s)));
 const x=add(add(add(Q(31,10),mul(Q(27,25),s)),Q(3,200)),div(mul(cU,pow(s,9)),Q(9)));
 // J9 is monotone, and its endpoint evaluation encloses the exact integral.
 const lo=J9([c[0],c[0]]),hi=J9([c[1],c[1]]),j=[lo[0],hi[1]];
 const r=add(add(mul(Q(27,25),c),mul(cU,j)),Q(3,500)); // .003*pi/2 < .006
 const rr=add(sq(x),sq(r));if(rr[1]>r2max)r2max=rr[1];if(rr[1]>=25n*S)throw Error('ear radius unresolved at '+i);
 }
 return {earIntervals:N,earRadiusSquaredUpper:show(r2max),earCurvatureUpper:25/27,earSupportLower:1.08};
}
async function run(emit=()=>{},maxBoxes=400000,maxDepth=45){
 const elementary=smallChecks(),ear=ears(1024),stack=[{box:[[0n,S],[0n,S],[0n,S/2n]],depth:0}],mins=Array(5).fill(null);
 let visited=0,accepted=0,deep=0;
 while(stack.length){if(visited>=maxBoxes)return {complete:false,reason:'declared budget exhausted',visited,accepted,pending:stack.length,deep,elementary,ear};
 const {box,depth}=stack.pop();visited++;deep=Math.max(deep,depth);const v=decide(box,depth);
 if(v.ok){accepted++;for(let j=0;j<5;j++)if(mins[j]===null||v.out[j][0]<mins[j])mins[j]=v.out[j][0];}
 else{if(depth>=maxDepth)return {complete:false,reason:'declared depth exhausted',visited,accepted,pending:stack.length,deep,box:box.map(a=>a.map(show)),ranges:v.out.map(a=>a.map(show)),elementary,ear};
 const widths=box.map((a,i)=>(a[1]-a[0])*(i===2?2n:1n));let j=widths[1]>widths[0]?1:0;if(widths[2]>widths[j])j=2;const halves=splitBox(box,j);stack.push({box:halves[1],depth:depth+1},{box:halves[0],depth:depth+1});
 }
 if(visited%4096===0)await emit({visited,accepted,pending:stack.length,deep});
 }
 return {complete:true,precisionBits:80,originalBudget:maxBoxes,originalDepth:maxDepth,visited,accepted,deep,lowerMargins:mins.map(show),elementary,ear,closedDiameterUpper:10,reachLower:1,materialLower:show(Q(1683,800)[0])};
}
module.exports={run,shape,smallChecks,ears};
if(require.main===module)run(x=>console.error(JSON.stringify(x))).then(x=>console.log(JSON.stringify(x)));
