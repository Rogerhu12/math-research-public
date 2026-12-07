// All arithmetic in the gates is outward rounded, with decimal inputs exact.
const U=1n<<144n;
const q=s=>{const [a,b='']=String(s).split('.');return [BigInt((a||'0')+b)*U,10n**BigInt(b.length)]};
const dn=s=>{const [n,d]=q(s);return n/d};
const up=s=>{const [n,d]=q(s);return (n+d-1n)/d};
const prod=(a,b)=>(a*b+U-1n)/U, div=(a,b)=>(a*U+b-1n)/b;
const idiv=(a,b)=>(a+b-1n)/b;
function sqrtI(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y}}
const sqrt=x=>sqrtI(x*U)+1n, sqrtLo=x=>sqrtI(x*U);
function expLo(x){let t=U,y=U;for(let k=1n;k<=180n;k++){t=(t*x)/(U*k);y+=t}return y}
function expHi(x){let t=U,y=U;for(let k=1n;k<=180n;k++){t=idiv(prod(t,x),k);y+=t}if(x>=12n*U)throw Error('large exponent');return y+t}
function logHi(x){let l=0n,r=40n*U;if(x<U||expLo(r)<x)throw Error('log range');while(r-l>1n){const m=(r+l)>>1n;if(expLo(m)>=x)r=m;else l=m}return r}
const fmt=x=>String(x/U)+'.'+String(x%U*10n**12n/U+1n).padStart(12,'0');
const gate=(x,s)=>{if(x>=dn(s))throw Error(s+' failed, upper='+fmt(x));return fmt(x)};
const R=div(up('1.38518'),dn('.80624')), t=up('.0008'),L=up('.69');
const den=q=>sqrtLo(dn(q)*dn('.0008')/U);
const rPrime=div(prod(prod(up('7.56'),up('1.81')),up('1.898'))+prod(up('1.0258'),div(up('2.168'),dn('.038'))),dn('.9744'));
const V=logHi(div(up('.396'),den('20.35')))+logHi(div(up('.396'),den('2.1964')))+2n*(up('.933661')+up('.3501011'));
let k=0n,inner=0n;const collar=[];
for(const [mu,M,d,h,g] of [['20.35','20.54','115.62','.009282','.119864'],['2.1964','2.27355','47.861','.024094','.394009']]){
  const lin=div(up(d),2n*dn(mu)),z=sqrt(prod(up(M),t));
  const ky=lin+up(h)+prod(6n*up('88'),prod(R,z));
  const delta=prod(prod(R,t),prod(prod(up('.1'),ky),expHi(prod(2n*ky,t)))+idiv(lin+up(g)+prod(up('23'),z),2n))
    +div(prod(prod(up('4.59'),z),t),9n*dn('.80624'));
  inner+=delta;collar.push([fmt(ky),fmt(delta)]);
  k+=idiv(logHi(div(prod(prod(3n*L,up('1.38518')),U),4n*(den(mu)*dn('.0008')/U))),6n);
}
const D=prod(R,up('2.715')+idiv(V,2n))+k+inner;
const G=prod(up('1.38518'),div(2n*up('.669'),dn('.385'))+div(
  prod(prod(3n*prod(up('1.724'),up('1.724')),up('.00061')),up('5.156')),dn('.385')*dn('.627')/U));
const loProd=(a,b)=>a*b/U;
const pow=(f,x,n)=>{let y=U;for(let j=0;j<n;j++)y=f(y,x);return y};
for(const [l,u] of [['20.35','20.54'],['2.1964','2.27355']]){
 if(prod(prod(pow(prod,up('.0344'),6),prod(R,R)),up(u))>=loProd(pow(loProd,loProd(dn(l),dn('.0008')),3),dn(l)))throw Error('overlap');
 if(prod(R,pow(prod,div(up(u),dn(l)),2))>=pow(loProd,dn('1.226'),3))throw Error('collar ratio');
}
const radialWeight=pow(prod,div(up('.96'),loProd(dn('.992'),dn('.627'))),2);
const radialPotential=prod(pow(prod,div(up('1.38518'),loProd(dn('.992'),dn('.627'))),2),
 div(prod(2n*up('.96'),up('.96')),dn('.385'))+div(prod(prod(3n*prod(up('1.724'),up('1.724')),up('.00061')),up('784')),loProd(dn('.627'),dn('.385'))));
const depth=div(prod(up('1.56'),prod(up('1.724'),up('7.04'))),dn('.80624'));
const os=2n*D+G;
const meanConst=prod(up('2.442052'),expHi(up('2.715')));
const geometric=prod(meanConst,expHi(prod(sqrt(2n*U),L+idiv(G,8n))));
const meanExp=D+prod(sqrt(2n*U),L+idiv(G,8n));
console.log(JSON.stringify({regularClockLength:gate(depth,'23.484'),regularAngularWeight:gate(radialWeight,'2.383'),regularPotential:gate(radialPotential,'111.358'),
       coordinateDerivative:gate(rPrime,'88'),logVariation:gate(V,'5.946'),
       exteriorCosecant:gate(k,'3.138'),collar,oneLeg:gate(D,'12.951'),
       physicalPotential:gate(G,'4.975'),completeMeanRemainder:gate(os,'30.874510'),
       meanThreeComponentGrowthExponent:gate(meanExp,'14.806'),
       geometricVariation:gate(meanConst,'36.887'),geometricThreeComponentGrowth:gate(geometric,'235.830')}));

const weak=prod(up('1.724'),sqrt(up('16.012'))), rmax=div(U,dn('.80624'));
const topA=div(up('7.61'),dn('.627')*sqrtLo(dn('.627'))/U);
const C1=prod(up('11.5'),sqrt(prod(up('1.38518'),topA)));
const gain0=['6.646966','2.180194'].map(up),gain1=['6.088851','1.923981'].map(up);
const rows=[];
for(const [J,K] of [[1,0],[3072,11],[4096,37],[6144,122],[8192,226],[16384,695],[32768,1688],[65536,3715]]){
  const j=BigInt(J),k=BigInt(K), H=div(weak,3n*U);
  let correction=prod(H,C1);
  if(J>1){
    const distance=U/j,a=dn('.93179')*(dn('.005')-idiv(U,j))/U;
    const exponent=a*j-up('.074')*k;
    const den=2n*a*U/(U+2n*a),amp=div(up('4.08'),distance);
    const E=prod(amp,prod(sqrt(div((4n*k+2n)*U,den)),div(U,expLo(exponent))));
    correction=idiv(prod(weak,C1),3n*(k+1n))+prod(H,E);
  }
  const cost=prod(sqrt(rmax),sqrt(up('1.38518'))+correction);
  const four=gain0.flatMap(ls=>gain1.map(rs=>idiv(prod(prod(prod(up('.395062'),ls),rs),cost),3n)));
  rows.push({J,K,constants:four.map(fmt)});
}
console.log(JSON.stringify({opticalGraphImpulse:rows}));
