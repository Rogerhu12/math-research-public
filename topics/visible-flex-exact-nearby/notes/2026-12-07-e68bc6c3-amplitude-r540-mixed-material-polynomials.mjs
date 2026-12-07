// Rational upper prices for the whole angular quadrature on both R540 media.
const S=1n<<1024n, up=(a,b)=>(a+b-1n)/b;
function decimal(x){const [a,b='']=String(x).split('.');return up(BigInt((a||'0')+b)*S,10n**BigInt(b.length))}
const low=x=>decimal(x)-1n, lowmul=(a,b)=>a*b/S;
const mul=(a,b)=>up(a*b,S), div=(a,b)=>up(a*S,b), pow=(a,k)=>{let b=S;while(k){if(k%2)b=mul(a,b);a=mul(a,a);k=Math.floor(k/2)}return b};
function exp(x){const t=1n<<15n;return pow(div(S,S-up(x,t)),Number(t))}
function decay(x){const t=1n<<15n;return pow(div(S,S+x/t),Number(t))}
function print(x){return Number((x>>512n)+1n)/2**512*(1+4*Number.EPSILON)}
function price(){
 const a=decimal('.43'),h=S/64n,ell=decimal('.21875'),g=mul(decimal('.000008215'),pow(mul(h,ell),2)),gp=mul(decimal('.000008215'),mul(h,ell));
 // exp(.045) and the disk automorphism bound exp(|Im x|).
 const U=exp(decimal('.045')), rad=div(U-low('.43'),S-mul(a,U)), four=pow(rad,7);
 const lo=low('.995'),P=mul(decimal('1.511'),exp(decimal('4.41'))),A=mul(decimal('.512'),exp(decimal('4.41'))),C=mul(decimal('7.525'),exp(decimal('4.41')));
 const vv=mul(four,decimal('.000000000003')+mul(g,decimal('2.32')));
 const vp=mul(four,decimal('.000000000021')+div(mul(gp,decimal('2.32')),lo));
 const va=mul(four,decimal('.0000000000025')+div(mul(g,decimal('.789')),lo));
 const E=exp(2n*g), e=E-S;
 const dw=2n*vv+mul(E,2n*mul(P,vp)+mul(vp,vp)+2n*mul(A,va)+mul(va,va))+mul(e,mul(P,P)+mul(A,A));
 const cq=mul(four,decimal('.000000001006')+div(mul(g,decimal('3.132'))+mul(decimal('1.01'),mul(gp,decimal('2.32'))),lowmul(lo,lo)));
 const dc=mul(E,cq+div(mul(gp,P+vp),lo))+mul(e,C+S);
 // Majorize the relative all-frequency alias of the normalized squared residual.
 const ratio=div(decimal('2.05'),low('.30')), base=div(decimal('20000'),low('.0000000000001'));
 const leak=(N,d,s)=>div(mul(mul(mul(BigInt(2*(4*d+1))*S,base),pow(ratio,2*s)),decay(low('.04499')*BigInt(N-2*d))),S-decay(decimal('.04499')*BigInt(N)));
 const rows=[[373,7],[791,35],[479,14]].map(([d,s])=>({degree:d,denominator:s,relative8192:print(leak(8192,d,s))}));
 if(!(dw<low('.00004')&&dc<low('.000004')&&rad<decimal('1.121')&&rows.every(r=>r.relative8192<1e-44))) throw Error(JSON.stringify([print(dw),print(dc),print(rad),rows]));
 return {fractionBits:1024,amplitudes:[7.76e-7,7.439e-6],jointUpper:8.215e-6,logRadius:print(g),logSlope:print(gp),mobiusToPhysicalExpStrip:print(rad),angularDegrees:[3,7],maxDtW:print(dw),maxDtPhysicalBtt:print(dc),rows};
}
export {price};
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) console.log(JSON.stringify(price(),null,2));
