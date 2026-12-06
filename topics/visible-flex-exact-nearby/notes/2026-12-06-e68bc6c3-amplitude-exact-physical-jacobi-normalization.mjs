/** Directed costs for the first-order difference between the type-fixed
 * self-adjoint model and the exact normalized nonlinear derivative. */
const U=1n<<128n,up=(x,y)=>(x+y-1n)/y,loMul=(x,y)=>x*y/U,hiMul=(x,y)=>up(x*y,U),hiDiv=(x,y)=>up(x*U,y);
function decimal(x,ceiling=false){const [l,r='']=x.split('.'),n=BigInt((l||'0')+r)*U,d=10n**BigInt(r.length);return ceiling?up(n,d):n/d;}
function sqrtFloor(x){if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
function binaryUpper(x){
  if(!Number.isFinite(x)||x<0)throw Error('expected nonnegative binary input');
  const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,x);const b=a.getBigUint64(0),p=Number((b>>52n)&2047n),
    m=(b&((1n<<52n)-1n))+(p?1n<<52n:0n),e=BigInt((p?p-1023:-1022)-52+128);return e>=0n?m<<e:up(m,1n<<(-e));
}
function exponential(x){let k=0;while(x>U/100n){x=up(x,2n);k++;}let p=U,z=p;
  for(let n=1;n<=24;n++){p=up(p*x,U*BigInt(n));z+=p;}z+=p;
  for(let j=0;j<k;j++)z=hiMul(z,z);return z;
}
const fmt=(x,n=16)=>{const s=up(x*10n**BigInt(n),U).toString().padStart(n+1,'0');return s.slice(0,-n)+'.'+s.slice(-n);};
export function priceExactPhysicalJacobi(receipt){
 const q=receipt.parts.residual;
 if(receipt.identity.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||q.degree!==96||q.coefficientwiseWholeRadialBounds.length!==195)throw Error('wrong final certificate');
 const o={};const env=q.coefficientwiseWholeRadialBounds.map(binaryUpper),m=decimal('.56890'),b=decimal('.24325'),mr=decimal('.63157'),br=decimal('.38823'),
  D=decimal('19.164',true),umax=decimal('1.001',true),J=decimal('7.54',true),
  den=(h,n)=>loMul(loMul(h,sqrtFloor(h*U)),n),
  shape=up(125n*sqrtFloor(5n*U*U/7n)+125n,343n),
  // shape bounds (5/7)^(7/2) from above.
  PI=up(22n*U,7n),Q0=hiDiv(U,den(m,b)),ceilK=decimal('.00000001',true);
 for(const [rs,har,cos] of [['0','1','1'],['.004','.86','.99'],['.035','.17','.34']]){
  const r=decimal(rs,true),H=decimal(har),rW=m+loMul(mr-m,H),rC=b+loMul(br-b,H),
   T=hiDiv(U,den(rW,rC)),Ty=hiDiv(hiMul(hiMul(PI,Q0),shape),loMul(decimal('.09'),decimal(cos)));
  let f=0n,fy=0n;for(let j=0;j<env.length;j++){const a=hiMul(exponential(r*BigInt(j)),env[j]);f+=a;fy+=BigInt(j)*a;}
  if(!r){f=binaryUpper(q.maxF);const s=binaryUpper(q.maximumPerSliceMoments[1]);if(s<fy)fy=s;}
  const ar=hiMul(umax,hiMul(T,f)),arC=hiMul(umax,hiMul(T,D)),
    ath=hiMul(J,hiMul(T,fy)+hiMul(Ty,f)),athC=hiMul(J,hiMul(Ty,D));
  o[rs]={radius:rs,angularInverseFactor:fmt(T),firstYDerivativeInverseFactor:fmt(Ty),
   baseAngularDrift:fmt(ath),baseRadialDrift:fmt(ar),additionalAngularPerConstant:fmt(athC),
   additionalRadialPerConstant:fmt(arC),fullConstantWindowAngular:fmt(ath+hiMul(athC,ceilK)),fullConstantWindowRadial:fmt(ar+hiMul(arC,ceilK))};
 }
 const V=decimal('.58741'),W=decimal('.63157'),sqrtMax=sqrtFloor(decimal('7.002',true)*U)+1n,
   B=hiDiv(sqrtMax,2n*loMul(V,V)),bez=hiMul(B,hiDiv(U,W)+hiDiv(2n*U,V)),
   beg=hiMul(B,hiDiv(decimal('2.105',true),W)),kw=decimal('.00000000000004362',true),
   kwNorm=hiMul(kw,sqrtFloor(bez*bez+beg*beg)+1n);
 return {state:receipt.identity.stateSha256,baseResidualRun:receipt.run,scope:'full cut-to-cut, any fixed 0<=chi<=1, fixed physical constant |c|<=1e-8',rows:o,
  strippedRealKWColumnUpper:fmt(B),strippedRealKWDerivativeValue:fmt(bez),strippedRealKWDerivativeGradient:fmt(beg),physicalH1WeakKWError:fmt(kwNorm,20)};
}

if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-exact-physical-jacobi-normalization.mjs')){
  const {readFileSync}=await import('node:fs');
  const data=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json',import.meta.url),'utf8'));
  console.log(JSON.stringify(priceExactPhysicalJacobi(data),null,2));
}
