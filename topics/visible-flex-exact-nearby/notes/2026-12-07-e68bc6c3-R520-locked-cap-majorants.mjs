import {I,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const Q=1n<<128n,D=1n<<32n;
const ceil=(a,b)=>(a+b-1n)/b,up=(a,b)=>ceil(a*b,Q),lo=(a,b)=>a*b/Q,div=(a,b)=>ceil(a*Q,b),max=(a,b)=>a>b?a:b,abs=x=>max(-BigInt(x[0]),BigInt(x[1]));
const upper=x=>toFloat([x*D,x*D])[1],bound=s=>I(s)[0]/D;
function cube(n){let l=0n,r=Q;while(r**3n<=n)r*=2n;while(r-l>1n){const m=(r+l)/2n;if(m**3n<=n)l=m;else r=m;}return l;}
export function validateLockedCapPrices(prices,principal){
 const rounded=[[8192,'2.741','4.355'],[16384,'2.717','4.323'],[65536,'2.560','4.282'],[262144,'2.557','1.191'],[1048576,'2.499','1.190']],checks=[],d=['1.94','.939'];
 for(let side=0;side<2;side++){
  const g=Object.fromEntries(Object.entries(prices.globals.find(x=>x.side===side)).filter(([k])=>k!=='side').map(([k,v])=>[k,BigInt(v)])),r=principal.sides[side].rootDerivativesPhiQ128,L=g.L,a=g.alpha,ca=g.ca,cd=g.cd,dmin=g.dmin,q=g.qmax;
  const raw=3n*(up(L,max(div(up(ca,ca),a),div(up(cd,cd),dmin)))+div(up(up(q,q),up(up(L,L),L)),2n*a)+div(Q,lo(a,L)))+ceil(max(ca+abs(r.a[0]),cd+abs(r.d[0])),2n)+up(q,L),
   at4096=BigInt(prices.rows.find(x=>x.side===side&&x.N===4096).retained.exactScalarMomentCoefficient),norm4096=div(div(at4096,bound(d[side])),4096n*cube(4096n*Q**3n));
  if(raw>=bound(side?'177':'112')||ceil(raw,65536n)>=bound('.00271')||norm4096>=bound('.00018'))throw Error('whole intermediate-order majorant failed');
  checks.push({side,rawAllOrderQ128:String(raw),rawAllOrderUpper:upper(raw),finiteNormalizedUpper:upper(ceil(raw,65536n)),highFrom4096Upper:upper(norm4096),zeroTraceReserveQ128:String(g.alpha)});
  for(const row of rounded){const c=BigInt(prices.rows.find(x=>x.side===side&&x.N===row[0]).retained.exactScalarMomentCoefficient);if(c>=bound(row[side+1]))throw Error('retained rounded coefficient failed');}
 }
 return {allIntermediateMajorantsPass:true,retainedRoundedCoefficientsPass:true,wholeNormalizedRadialMajorant:'.00271',checks};
}
