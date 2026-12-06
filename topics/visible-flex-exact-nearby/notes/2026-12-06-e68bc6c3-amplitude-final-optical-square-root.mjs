/** Directed rational comparisons for the final complex scalar square root. */
const gcd=(a,b)=>b?gcd(b,a%b):a;
function rat(n,d=1n){let a=BigInt(n),b=BigInt(d);if(b<0n){a=-a;b=-b;}const g=gcd(a<0n?-a:a,b);return [a/g,b/g];}
const from=s=>{const a=String(s).split('.'),f=a[1]||'';return rat(BigInt((a[0]||'0')+f),10n**BigInt(f.length));};
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]),add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),sq=a=>mul(a,a),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],pow=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n));
const one=from(1),two=from(2),c=from('1.4'),lo=from('.537'),hi=from('1.891'),q=from('.52'),Smax=from('2.647');
const assert=(z,m)=>{if(!z)throw Error(m);};
assert(lt(sq(mul(lo,c)),from('.56833697'))&&lt(from('7.000933'),sq(mul(hi,c)))&&lt(from('7.000933'),sq(Smax)),'complex modulus');
for(const t of [lo,hi])assert(lt(from('.825'),div(mul(two,t),add(one,sq(t)))),'angle factor');
assert(lt(mul(two,sq(from('.707'))),one),'sector cosine');
const eta=mul(from('.825'),from('.707'));assert(lt(div(sub(one,eta),add(one,eta)),sq(q)),'Cayley contraction');
assert(lt(from('.237'),mul(mul(lo,c),div(sub(one,q),add(one,q)))),'nonzero Newton denominators');
const iteration=(m)=>{const z=pow(q,m);return div(mul(mul(two,Smax),z),sub(one,z));};
const e6=from('0.00000000000000000354'),e7=rat(236n,10n**38n);
assert(lt(iteration(64),e6)&&lt(iteration(128),e7),'true square root error');
const width=from('.035'),w=from('.9987'),a=from('.43'),hyp=div(one,sub(one,div(sq(width),two))),J=div(mul(from(3),add(add(one,sq(a)),mul(mul(two,a),hyp))),sub(one,sq(a)));
assert(lt(J,from('7.54')),'Mobius derivative');
assert(lt(mul(from('1.561'),from('2.002')),sq(from('1.769'))),'integral curvature');
const factor=div(mul(J,from('1.769')),mul(w,from('.14232')));
assert(lt(factor,from(94)),'integrated velocity factor');
assert(lt(mul(factor,e6),rat(333n,10n**18n))&&lt(mul(factor,e7),rat(222n,10n**36n)),'velocity replacement');
console.log(JSON.stringify({status:'exact integer comparisons',stripY:'.035',c:'7/5',cayleyUpper:'.52',intermediateLower:'.237',supErrorAfter6:'3.54e-18',supErrorAfter7:'2.36e-36',integratedVelocityError6:'3.33e-16',integratedVelocityError7:'2.22e-34'}));
