/** Certified all-denominator homogeneous Diophantine constant of alpha1693. */
const unit=10n**50n,den=1693n*unit;
function sqrtFloor(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const s=sqrtFloor(3n*unit*unit);
if(s*s>3n*unit*unit||(s+1n)**2n<=3n*unit*unit)throw Error('sqrt containment');
const rows=[];for(let n=1n;n<1693n;n++){
 const l=n*(1114n*unit-3n*(s+1n)),r=n*(1114n*unit-3n*s),m=(l+den/2n)/den;
 if((r+den/2n)/den!==m)throw Error('ambiguous nearest integer');
 const lo=l>m*den?l-m*den:r<m*den?m*den-r:0n,hi=r-m*den>m*den-l?r-m*den:m*den-l;
 rows.push({n,m,lo:n*lo,hi:n*hi});
}
rows.sort((a,b)=>a.lo<b.lo?-1:1);
if(rows[0].n!==142n||rows[0].m!==93n||rows[0].lo*10n**14n<=9615035354015n*den||rows[0].hi*10n**14n>=9615035354016n*den||rows[1].lo*1000n<=105n*den)throw Error('finite head');
const M=962n,Q=10000n,s108=6n*(s+1n);
// d<=962/10000 and n>=1693 imply d*(sqrt(108)+1693*d/n^2)<1.
if(M*(s108*(1693n*Q)+M*unit)>=Q*Q*1693n*unit)throw Error('large denominators');
console.log(JSON.stringify({target:'(-1114+3 sqrt(3))/1693',headEnd:1692,minimumDenominator:142,nearestInteger:-93,
  minInterval:['0.09615035354015','0.09615035354016'],otherHeadLower:'0.105',tailLower:'0.0962',arithmetic:'outward integers at decimal denominator 10^50'}));
