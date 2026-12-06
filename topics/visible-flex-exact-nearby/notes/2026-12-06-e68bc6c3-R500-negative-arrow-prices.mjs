import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {priceTwoTurningHalves} from './2026-12-06-e68bc6c3-R500-whole-negative-cauchy.mjs';
const {ONE,I,as,qr,fd,cd,add,sub,mul,neg,div,sq,abs,hull,ep,zero,one,two,min,max,upper}=pairedFieldPrimitives();
const point=n=>[n,n],real=n=>Number(n)/2**128;
function integerRoot(n){if(!n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[integerRoot(a[0]*ONE),integerRoot(a[1]*ONE)+1n];
function arrow(d1,d2,d3,a,b){
 const D=[d1,d2,d3].map(real),x=real(a),y=real(b);
 let l=Math.max(...D),r=l+x+y+1e-9;
 for(let j=0;j<25;j++){const m=(l+r)/2;if(m-D[2]>=x*x/(m-D[0])+y*y/(m-D[1]))r=m;else l=m;}
 let q=max(as(r+.000005)[1],d1+1n,d2+1n,d3+1n),bump=I('.00001')[1];
 for(let j=0;j<30;j++){const A=q-d1,B=q-d2,C=q-d3;if(A*B*C>=a*a*B+b*b*A)return q;q+=bump;bump*=2n;}throw Error('cannot enclose the arrow matrix');
}
const small=I('.000000001885'),f=[-small[1],small[1]],mu=I('.65'),sm=rt(mu),dyScale=1n<<32n;
const lift128=a=>[fd(a[0],dyScale),cd(a[1],dyScale)];
export function priceWholeAngularEnergy(runtime,data,rootReceipt,update=()=>{}){
 const rows=[],rr=priceTwoTurningHalves(data,rootReceipt,o=>rows.push(o)),T=rootReceipt.southJoinQ160.map(BigInt),src=physicalRadiusOracle(data,runtime.state.gamma,runtime.state.lambda_metric);
 const mid=Number(rr.switchRelativeTimeQ160)/2**160+Number(T[0])/2**160;
 const aCut=Number(rootReceipt.roots[0].upperQ160)/2**160+.000100000001,bCut=Number(rootReceipt.roots[1].lowerQ160)/2**160-.000100000001;
 const faces=[aCut,mid,bCut],packet=packBalancedJets(runtime),fields=trueAngularWeakRows(14,256,'.045'),pieces=[];let cells=0;
 function find(t){let l=0,r=rows.length-1;while(l<r){let m=(l+r)>>1;if(rows[m].r<t)l=m+1;else r=m;}return l;}
 visitBalancedElements(packet,faces,(i,l,r,lic)=>{
  if(r<=aCut||l>=bCut)return;
  const zlo=as(l)[0]*dyScale-T[1],zhi=as(r)[1]*dyScale-T[0];
  const gs=src.atMaterial(l,r);let ka=null,kp=null;
  for(let j=find(zlo);j<rows.length&&rows[j].l<=zhi;j++){ka=ka?hull(ka,rows[j].kappa):rows[j].kappa;kp=kp?hull(kp,rows[j].kPrime):rows[j].kPrime;}
  if(!ka||zlo<rows[0].l||zhi>rows.at(-1).r)throw Error('uncovered trimmed radial cell');
  const kappa=lift128(ka),prime=lift128(kp),klog=div(prime,kappa),sr=r<=mid,dk=sr?klog:neg(klog);
  if((l===mid||r===mid)&&kappa[1]>=I('.16')[0])throw Error('middle transfer exceeds .4');
  const w=gs.w,u=gs.u,w2=sq(w),rk=rt(kappa);let m=0n,sF=0n,dall=0n;
  fields.observeFields(lic,gs,(j,ps,rd)=>{
    const [v,P,A,X,Y,C]=ps.map((p,k)=>[p[0]-rd[k],p[1]+rd[k]]);
    let W=sub(mul(two,v),add(sq(P),sq(A)));W=[max(W[0],I('.6315')[0]),min(W[1],I('7.001')[1])];
    const b0=neg(C),b=[max(b0[0],I('.3882')[0]),min(b0[1],I('7.525')[1])];if(b[1]<b[0]||W[1]<W[0])throw Error('empty final coefficient intersect');
    const p=mul(P,w),g=neg(add(u,div(mul(mul(two,p),add(neg(kappa),div(mul(w2,f),W))),mul(w2,b)))),
      h=sub(div(mul(u,X),neg(b)),div(mul(f,p),mul(W,b))),d1=add(sub(neg(g),h),sr?dk:zero),d2=add(sub(g,h),sr?zero:dk),d3=sr?zero:dk;
    const wr=rt(W),x=mul(wr,rt(wr)),sB=rt(b),L=add(div(mul(sm,x),sB),div(two,mul(mul(x,sm),sB))),eF=div(mul(I(3),mul(w2,small)),mul(mul(mul(mul(W,sB),x),sm),rk));
    const vXZ=add(mul(rk,L),eF)[1],vYZ=div(mul(mul(mul(sm,w),rt(wr)),abs(Y)),sB)[1];
    const eig=arrow(d1[1],d2[1],d3[1],vXZ,vYZ);
    // The R499 first-order discrepancy can be charged separately in the
    // same energy. Take the complete per-cell coefficient bound here.
    const drift=add(mul(mul(div(mul(w,W),rk),I('.000000009683')),add(I('253.13'),div(abs(Y),b))),
      mul(I('.000000019366'),div(mul(W,wr),b)))[1];
    m=max(m,eig+drift);dall=max(dall,drift);sF=max(sF,div(w2,mul(sB,x))[1]);
  },true);
  const length=sub(as(r),as(l))[1];pieces.push({l,r,rate:m,width:length,source:sF,kmin:kappa[0],south:sr});cells++;
 });
 pieces.sort((a,b)=>a.l-b.l);
 if(pieces[0].l!==aCut||pieces.at(-1).r!==bCut||pieces.some((p,i)=>i&&p.l!==pieces[i-1].r))throw Error('radial gap');
 // Each omitted extremal sliver is shorter than .00010000001. Its adverse
 // term vanishes by the signed root jet already used in the R500 certificate.
 const endWidth=I('.00010000001')[1],slope=[I('18'),I('1.8')],topSlope=[I('23'),I('2.7')];
 // Strict slopes above are checked on the whole extra rounding sliver just below.
 const wholeEnd=[I('.020'),I('.670')],endInv=[];
 for(let i=0;i<2;i++){
  if(rr.turn[i].derivativeLowerQ160&&BigInt(rr.turn[i].derivativeLowerQ160)<slope[i][1]*dyScale)throw Error('lower slope guard');
  if(BigInt(rr.turn[i].derivativeUpperQ160)>topSlope[i][0]*dyScale)throw Error('upper slope guard');
  // The part of the omitted sliver beyond the certified .0001 endpoint lies
  // inside the first/last interior cover; include the same signed guard there.
  for(const p of rows){if(i?p.r<as(bCut)[0]*dyScale-T[1]:p.l>as(aCut)[1]*dyScale-T[0])continue;
    const d=i?p.kPrime:neg(p.kPrime);if(d[0]<slope[i][1]*dyScale||d[1]>topSlope[i][0]*dyScale)throw Error('extension slope');}
  const inv=mul(two,rt(div(point(endWidth),slope[i])))[1];endInv.push(inv);
  const u=I('.39'),w=I('1.722'),b=I('.3882'),lo=I('.9987'),W=I('7.001'),wl=I('.6315'),
    kmax=mul(point(endWidth),topSlope[i]),g0=div(I('4.21'),mul(lo,b)),f0=mul(small,add(add(div(mul(g0,sq(w)),wl),div(u,sq(b))),div(mul(I('2.105'),w),mul(b,wl)))),
    base=add(add(u,mul(g0,kmax)),add(div(mul(mul(u,kmax),W),mul(sq(lo),sq(b))),f0));
  wholeEnd[i]=add(mul(point(endWidth),add(base,add(I('4.13601'),mul(I('6.538'),rt(kmax))))),
      mul(point(inv),I('.000031')))[1];
 }
 let gainS=wholeEnd[0],gainN=wholeEnd[1],integral=0n;
 for(const p of pieces){const e=mul(point(p.width),point(p.rate))[1];if(p.south)gainS+=e;else gainN+=e;}
 const amplitude=(g)=>ep(cd(g,2n))[1],G=amplitude(gainS+gainN),switchV=I('.4')[1];
 let fy=mul(point(amplitude(wholeEnd[0])),mul(I('6.72'),point(endInv[0])))[1],switched=false;
 for(const p of pieces){
   if(!p.south&&!switched){fy=mul(point(fy),point(switchV))[1];switched=true;}
   let cost=p.source;if(p.south)cost=div(point(cost),rt(point(p.kmin)))[1];
   const h=point(p.width),e=mul(h,point(p.rate))[1];fy=mul(point(amplitude(e)),add(point(fy),mul(h,point(cost))))[1];
 }
 fy=mul(point(amplitude(wholeEnd[1])),add(point(fy),mul(point(endWidth),I('6.72'))))[1];
 return{status:'complete directed angular arrow-matrix propagation on both actual turning halves',state:rootReceipt.stateSha256,cells,halfAngularCells:256,
  endLogUpper:wholeEnd.map(x=>upper(x)),logSqEnergySouth:upper(gainS),logSqEnergyNorth:upper(gainN),globalNorm:upper(G),rootToRootZeroDataForcedNorthMomentum:upper(mul(point(fy),small)[1]),integer:{globalNormQ128:String(G),forcedUnitPhysicalFQ128:String(fy)}};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const out=resolve(process.argv[2]),P=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs'),R=P.makePhysicalRuntime(),
 rr=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json',import.meta.url),'utf8'));
 if(P.current.Z.length!==7232||P.current.gamma!==rr.eta||P.current.lambda_metric!==rr.lambdaMetric)throw Error('wrong physical state');
 const r=priceWholeAngularEnergy(R,P.metricData,rr),name=resolve(out,'2026-12-06-e68bc6c3-R500-negative-arrow-receipt.json');writeFileSync(name+'.tmp',JSON.stringify(r,null,2)+'\n');renameSync(name+'.tmp',name);console.log(JSON.stringify(r));
}
