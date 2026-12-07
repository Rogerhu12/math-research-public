/* Positive radial majorant for individual weighted material derivatives. */
import {readFileSync} from 'node:fs';
const U=10n**42n,ceil=(a,b)=>(a+b-1n)/b;
function q(x){
 const [a,p='0']=String(x).toLowerCase().split('e'),[b,c='']=a.split('.');
 const n=BigInt(b+c),e=Number(p)-c.length;
 return e>=0?n*10n**BigInt(e)*U:ceil(n*U,10n**BigInt(-e));
}
const add=(...x)=>x.reduce((v,z)=>v+z,0n),mult=(a,b)=>ceil(a*b,U),mul=(...x)=>x.reduce(mult,U);
const div=(a,b)=>ceil(a*U,b),sq=a=>mult(a,a),mx=(a,b)=>a>b?a:b;
const show=x=>{const a=10n**25n,n=ceil(a*x,U);return String(n/a)+'.'+String(n%a).padStart(25,'0');};
function root(a){let l=0n,r=mx(a,U);while(l+1n<r){const t=(l+r)/2n;if(t*t>=a*U)r=t;else l=t;}return r;}
function expSeries(z,k){
 const a=[U];for(let j=1;j<=k;j++)a.push(a.at(-1)*z/(U*BigInt(j)));
 return add(...a);
}
function expNeg(z){return div(U,expSeries(z,7));}
function powers(x,N){const a=[U];for(let i=1;i<=N;i++)a.push(mult(a.at(-1),x));return a;}
function capForcing(m,north,E,shell,restored=false){
 const wc=q(north?'.00973327':'.01831563'),n=q(3*m),T=q('2.849424e-12');
 const old=(north?[2.834e-11,1.614e-14,.932e-14,.793e-14,.716e-14,.666e-14,.630e-14,.603e-14]:
     [6.883e-13,7.930e-14,4.077e-14,2.857e-14,2.200e-14,1.789e-14,1.507e-14,1.303e-14]).map(q);
 if(north&&restored){[2.578e-14,1.116e-14,4.390e-15,3.045e-15,2.321e-15,1.869e-15,1.560e-15,1.335e-15].forEach((a,i)=>old[i]=q(a));}
 const modes=old.slice(1,m+1).map((x,i)=>mult(x,q(3*(i+1))));
 const yq=div(mul(n,q('2.437e-12')),wc);
 const polarShift=add(mul(q('.23'),add(div(q('2.2918e-11'),wc),mult(q('.098'),yq),mult(q('.482'),T))),q('2e-11'));
 const c=add(old[0],root(mult(q(2),add(...old.slice(1,m+1).map(sq)))));
 const cg=root(mult(q(2),add(...modes.map(sq))));
 const para=north?div(mult(q(3),E),q(16)):0n;
 return {total:add(para,shell?0n:add(div(c,sq(wc)),polarShift)),angular:add(mult(n,para),shell?0n:add(div(cg,sq(wc)),mult(n,polarShift)))};
}
function prices(records,m,north,shell,N=240,restored=false,expose=false,loads=null){
 const rows=records.filter(x=>x.side===(north?'north':'south'));
 const T=q(north?'3.0599999999':'2.3999999999'),h=div(T,q(N)),w=q(north?'.20':'.19'),wh=q(north?'.207':'.200');
 const E=loads?q(loads.energy):q(shell?(m===3?'5.628e-10':'4.644e-10'):(restored?(m===3?'2.259053e-9':'4.439324e-9'):(m===3?'2.976e-8':'2.352e-8'))),tr=mult(q('1.000008'),E);
 const body=restored?add(shell?0n:q('1.70e-9'),mult(q('.70'),E)):add(shell?0n:q('4.017e-8'),mult(q(20),E));
 const cut=capForcing(m,north,E,shell,restored);
 if(loads){cut.total+=q(loads.cut);cut.angular+=mult(q(3*m),q(loads.cut));}
 const eg=add(mult(q('.09'),tr),mult(q('7.25'),cut.angular),mult(q('.62'),cut.total)),em=add(mult(q('.50'),tr),mult(q('7.4'),cut.total));
 const lam=q('2.004'),mu=q('1.94'),one=Array(N).fill(U),zero=Array(N).fill(0n);
 const stepDown=k=>k*T/(U*BigInt(N));
 const arrays=[];
 for(let j=1;j<=m;j++){
  const n=q(3*j),pid=k=>powers(expNeg(stepDown(k)),2*N+5);
  arrays.push({n,pid:pid(n),plus:pid(n+mu),minus:pid(n-lam)});
 }
 const ePlus=powers(div(U,U-mult(lam,h)),N+5),eMinus=powers(expNeg(stepDown(mu)),N+5);
 const sourceBounds=[];for(let i=0;i<N;i++){
  const endpoint=T*BigInt(i+1)/BigInt(N);const r=rows.find(s=>q(s.length)-q('1e-12')>=endpoint);
  const [a,b,c,d,e,g]=r.ellipticCoefficients.map(y=>q((y*(1+1e-12)+1e-16).toPrecision(15)));
  sourceBounds.push([add(a,div(d,q(3))),add(b,div(c,q(3))),c,e,g]);
 }
 const dir=[],ref=[],mean=[];
 for(let i=0;i<N;i++){
  const d=[],e=[],f=[];
  for(let j=0;j<N;j++){
   const p=Math.max(0,Math.abs(j-i)-1),R=2*N-i-j-2;
   const wRatio=j+1>=i?ePlus[j+1-i]:eMinus[i-j-1];
   d.push(div(mult(h,arrays.map(a=>mult(a.n,(j<i?a.plus:a.minus)[p])).reduce(mx)),q(2)));
   e.push(add(d.at(-1),div(mul(h,wRatio,arrays.map(a=>mult(a.n,a.pid[R])).reduce(mx)),q(2))));
   f.push(j<=i?mult(h,eMinus[Math.max(0,i-j-1)]):0n);
  }
  dir.push(d);ref.push(e);mean.push(f);
 }
 const trPrice=Array.from({length:N},(_,i)=>div(arrays.map(a=>mul(a.n,root(a.n),a.minus[N-i-1])).reduce(mx),sq(w)));
 const gy=Array.from({length:N},(_,i)=>div(arrays[0].plus[i],q(2)));
 const gz=Array.from({length:N},(_,i)=>div(add(arrays[0].plus[i],mult(arrays[0].pid[2*N-i-1],eMinus[i])),q(2)));
 function dot(a,b){let sum=0n;for(let i=0;i<N;i++)sum+=a[i]*b[i];return ceil(sum,U);}
 function apply(g,hom,detail=false){
  const t=hom?0n:tr,G1=hom?0n:eg,G0=hom?0n:em,F=hom?0n:body;
  const y0=div(add(dot(dir[0],g),mult(trPrice[0],restored?mult(t,q(".707108")):t),mult(gy[0],G1)),U-mult(gy[0],q('.15')));
  const theta=add(mult(q('.15'),y0),G1),constant=add(mult(q('.060'),y0),G0),out=[];
  for(let i=0;i<N;i++){
   const z0=mult(trPrice[i],restored?mult(t,q(".707108")):t),Y=add(dot(dir[i],g),z0,mult(gy[i],theta)),Z=add(dot(ref[i],g),z0,mult(gz[i],theta)),
    P=add(dot(mean[i],g),mult(eMinus[i],constant)),p=add(P,div(Z,q(3))),a=div(Y,q(3));
   const [ay,az,ap,qv,qf]=sourceBounds[i];const G=add(mult(ay,Y),mult(az,Z),mult(ap,P),mult(qv,t),mult(qf,add(F,loads&&!hom?q(loads.strong[i]):0n)));
   out.push(detail?[t,mult(wh,p),mult(wh,a),add(G,Y,mult(q('1.002'),p)),add(Z,mult(q('1.002'),a)),add(Y,mult(q('1.002'),p)),p,a,Y,Z]:G);
  }
  return out;
 }
 const ratio=apply(one,true).reduce(mx);if(ratio>=U)throw Error('unclosed whole collar');
 let v=zero;for(let i=0;i<14;i++)v=apply(v,false);
 const wv=apply(v,false),tail=div(wv.map((z,i)=>z-v[i]).reduce(mx),U-ratio);
 const bounds=apply(v.map(x=>x+tail),false,true),scale=root(q(2*m+1));
 if(expose)return {jets:bounds.map(row=>row.slice(0,6).map(x=>show(mult(scale,x)))),cut:bounds[0].slice(6).map(show)};
 const collect=k=>bounds.slice(0,k).reduce((a,r)=>a.map((x,i)=>mx(x,r[i])),Array(6).fill(0n)).map(x=>show(mult(x,scale)));
 const inner=Math.floor(N*(north?1.8:1.25)/(north?3.06:2.4));
 return {m,side:north?'north':'south',source:shell?'two compact increments':'whole physical load',subintervals:N,
  positiveMajorantNorm:show(ratio),linearTail:show(tail),field:show(E),cut:show(cut.total),cutAngular:show(cut.angular),
  realJets:collect(N),interiorRealJets:collect(inner),interiorTimeAtLeast:show(T*BigInt(inner)/BigInt(N))};
}
export function polarDirectionalRows(data,m,north,loads=null){return prices(data.rows,m,north,false,240,true,true,loads);}
export function prove(data){return [3,7].flatMap(m=>[false,true].flatMap(n=>[false,true].map(s=>prices(data.rows,m,n,s))));}
export function proveWithRestoredParameterSeed(data){return [3,7].flatMap(m=>[false,true].map(n=>prices(data.rows,m,n,false,240,true)));}
if(process.argv[1]?.endsWith('R539-outer-polar-green-prices.mjs')){
 const d=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify(process.argv.includes("--restored-parameters")?proveWithRestoredParameterSeed(d):prove(d),null,2));
}
