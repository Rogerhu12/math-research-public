'use strict';
const band = require('./3f95_root_material_margin_d2_prefix.cjs');
const observer = require('./3f95_r262_d2_planar_band_observe.cjs');

function scaled(x) {
  const bits=new DataView(new ArrayBuffer(8));bits.setFloat64(0,x);
  const b=bits.getBigUint64(0),e=Number((b>>52n)&2047n),mant=b&((1n<<52n)-1n);
  if(e===2047)throw Error('non-finite physical coefficient');
  const n=e===0?mant:((1n<<52n)+mant)<<BigInt(e-1);
  return (b>>63n)?-n:n;
}
const abs=n=>n<0n?-n:n;
function witness(body) {
  if(observer.coefficientDigest(body)!==band.registered||body.knots[0]!==1)throw Error('different frozen outer equator');
  const row=body.rows[0],A=row[0][0].map(scaled),B=row[1][0].map(scaled);
  if(A.length!==41||B.length!==41||row[2][0].some(x=>x!==0))throw Error('not the registered planar finite ring');
  const C=Array(81).fill(0n);
  for(let k=1;k<=40;k++)for(let l=1;l<=40;l++){
    const aa=A[k]*A[l],bb=B[k]*B[l],w=BigInt(k*l);
    C[Math.abs(k-l)]+=w*(aa+bb);C[k+l]+=w*(bb-aa);
  }
  // C[n] / 2^2149 is the cosine coefficient of |P_u|^2.
  // A nonzero frequency is unchanged by subtracting the fixed angular target.
  let k=1;for(let j=2;j<C.length;j++)if(abs(C[j])>abs(C[k]))k=j;
  const sum=C.slice(1).reduce((s,z)=>s+z*z,0n),denominator=2n*C[0]*C[0]+sum;
  if(sum===0n||C[0]<=0n)throw Error('missing non-round equator witness');
  // Minimize the relative L2 error over every positive constant g. Parseval
  // gives its squared infimum as sum/(2*C[0]^2+sum).
  let power=0;while(sum*(10n**BigInt(2*power))<=denominator){
    if(++power>320)throw Error('no finite nonconstant witness');
  }
  const decimal=10n**BigInt(power+5),squaredNumerator=sum*decimal**2n;
  let lo=0n,hi=decimal;
  while(lo+1n<hi){const m=(lo+hi)/2n;if(m*m*denominator<squaredNumerator)lo=m;else hi=m;}
  const uGrid=2048,xy=body.rows[0],xRow=xy[0][0],yRow=xy[1][0];
  let high=-Infinity,low=Infinity,ih=0,il=0;
  for(let i=0;i<=uGrid;i++) {
    const u=2*Math.atan(i/uGrid);
    let dx=0,dy=0;for(let j=1;j<=40;j++){
      dx-=j*xRow[j]*Math.sin(j*u);dy+=j*yRow[j]*Math.cos(j*u);
    }
    const z=dx*dx+dy*dy;
    if(z<low){low=z;il=i;}if(z>high){high=z;ih=i;}
  }
  function chosen(i) {
    const a=BigInt(i),b=BigInt(uGrid),den=b*b+a*a,cos=b*b-a*a,si=2n*a*b;
    let re=1n,im=0n,dx=0n,dy=0n;
    for(let j=1;j<=40;j++){
      [re,im]=[re*cos-im*si,im*cos+re*si];
      dx=dx*den-BigInt(j)*A[j]*im;dy=dy*den+BigInt(j)*B[j]*re;
    }
    return [dx*dx+dy*dy,den**80n];
  }
  const [lowNum,lowDen]=chosen(il),[highNum,highDen]=chosen(ih);
  const range=highNum*lowDen-lowNum*highDen,total=highNum*lowDen+lowNum*highDen;
  if(!(range>0n&&total>range))throw Error('two material directions failed to separate');
  const pointLower=(range*decimal-1n)/total;
  return {field:band.registered,harmonic:k,low_tangent_half_angle:[il,uGrid],high_tangent_half_angle:[ih,uGrid],two_point_lower_numerator:String(pointLower),nonconstant_coefficients:C.slice(1).filter(x=>x!==0n).length,
    strict_lower_numerator:String(lo),strict_lower_decimal_denominator:String(decimal),power};
}
module.exports={scaled,witness};
if(require.main===module)console.log(JSON.stringify(witness(band.build())));
