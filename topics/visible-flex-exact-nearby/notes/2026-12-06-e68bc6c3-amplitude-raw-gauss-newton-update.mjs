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
export function rawGaussNewtonBudget(receipt){
  const q=receipt.parts.residual;
  if(q.degree!==96||receipt.identity.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||q.coefficientwiseWholeRadialBounds.length!==195)throw Error('wrong Gauss residual');
  const l=x=>decimal(x),h=x=>decimal(x,true),J=h('7.54'),U0=h('1.001'),D=h('19.164'),gW=h('5.091'),
   gC=h('18.562'),K=h('9.582'),sqHi=x=>hiMul(x,x),pi=up(22n*U,7n),
   div=hiDiv,mul=hiMul,rows={};
  if(gW<mul(2n*U,sqHi(h('1.511'))+sqHi(h('.512')))||gC<2n*(h('7.525')+U)+h('1.511'))throw Error('metric constants');
  for(const [r,H,cos] of [['0','1','1'],['.004','.86','.99'],['.035','.17','.34']]){
    const rr=h(r),HH=l(H),mW=l('.56890')+loMul(l('.63157')-l('.56890'),HH),
     mC=l('.24325')+loMul(l('.38823')-l('.24325'),HH);
    let f=0n,fy=0n;for(const [i,x] of q.coefficientwiseWholeRadialBounds.entries()){
      const b=mul(binaryUpper(x),exponential(BigInt(i)*rr));f+=b;fy+=BigInt(i)*b;
    }
    if(!rr){f=binaryUpper(q.maxF);fy=[fy,binaryUpper(q.maximumPerSliceMoments[1])].reduce((a,b)=>a<b?a:b);}
    const mLog=div(mul(J,pi),loMul(l('.09'),l(cos))),
     // On the real line, the normalized half-plane estimate gains 1-m/d at the evaluation point.
     // (2.5-1.5*mW0/Wmax)/d - mC0/d^2 decreases for d>=real mC.
     logWeighted=rr?div(mul(h('2.5'),mLog),mC):
       mul(mLog,div(h('2.5')-loMul(l('1.5'),l('.5689')*U/h('7.002'))-l('.24325')*U/h('.38823'),mC)),
     scalar=logWeighted+div(h('2.001'),mC)+div(h('9.069'),mW),
     metric=2n*U+div(mul(h('1.5'),gW),mW)+div(gC,mC),fyPart=div(mul(J,fy),mC);
    rows[r]={F:fmt(f,20),dyF:fmt(fy,20),scalarBase:fmt(fyPart+mul(f,scalar),16),scalarPerConstant:fmt(mul(D,scalar)),
      simultaneousBase:fmt(fyPart+mul(f,scalar+metric),16),simultaneousPerConstant:fmt(mul(D,scalar+metric))};
  }
  const vPrice={};for(const r of ['0','.004','.035','.045']) {
    // The physical derivative of inverse Mobius is bounded by .84 on width .045.
    // a is exactly binary64 .43, enclosed here by a=.43 +/- 1e-15.
    const ah=h('.430000000000001'),al=l('.429999999999999'),rt=h('.045');
    // Sharper cosh upper by its positive even Taylor series, x<=.045001, geometric tail.
    const cx=U+hiDiv(sqHi(rt),2n*(U-sqHi(rt)));
    const D=U+loMul(al,al)-2n*mul(ah,cx);
    if(div(U-loMul(al,al),3n*D)>=h('.84'))throw Error('dy/dtheta inverse');
    const v=h('2.21212')+mul(mul(mul(h('.84'),h('.512')),h('1.722')),h(r));
    const e=h('.00001'),ee=h('2.0001'),delta=h('2.00003'),qT1=h('4.511'),qT2=U+ee,
    det=sqHi(qT1+mul(qT2,e))+sqHi(h('1.512')+e),
    Q=mul(h('15.677'),qT2)+h('2.282')+det+
      mul(K,2n*U+mul(2n*v,ee)+2n*delta)+h('6.046')+2n*e+mul(2n*(v+e),delta);
  if(Q>=231n*U&&r==='0')throw Error('quadratic budget exceeded');vPrice[r]={vUpper:fmt(v),scaledRawQuadraticJoint:fmt(Q)};}
  return {rows,rawQuadraticScalar:'21.164',jointByMobiusWidth:vPrice,correction:'replaces obsolete common 229.123 from the unjustified v<=2.212'};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-raw-gauss-newton-update.mjs')){
 const {readFileSync}=await import('node:fs'); const src=new URL('./2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json',import.meta.url);
 console.log(JSON.stringify(rawGaussNewtonBudget(JSON.parse(readFileSync(src,'utf8'))),null,2));
}
