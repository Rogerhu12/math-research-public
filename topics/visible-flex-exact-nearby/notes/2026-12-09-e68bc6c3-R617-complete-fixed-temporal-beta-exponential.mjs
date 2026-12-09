// Exact positive-rational gates for the complete fixed-temporal beta exponential comparison.
// This consumes proved R629 and true-beta inputs; it does not reconstruct a wave or physical field.
const gcd=(a,b)=>{a=a<0n?-a:a;while(b){const r=a%b;a=b;b=r;}return a;};
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n));
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const gates=[];
function gate(name,p){if(!p)throw Error(name);gates.push(name);}
function exLower(x,n){let term=F(1),sum=term;for(let k=1;k<=n;k++){term=div(mul(term,x),F(k));sum=add(sum,term);}return sum;}
const one=F(1),a=F(28,100000),L0=2n**25n,B=F(2500000),Gamma=F(1733,1000);
gate('sqrt(.44) reciprocal',lt(one,mul(F(44,100),pow(F(1508,1000),2))));
gate('sqrt(2) lower',lt(pow(F(1414,1000),2),F(2)));
gate('e lower',lt(F(2718,1000),exLower(one,8)));
gate('log(180.3) upper',lt(F(1803,10),exLower(F(26,5),20)));
const poisson=mul(F(1508,1000),add(one,div(F(26,5),mul(F(1414,1000),F(2718,1000)))));
gate('different-foot Poisson constant',lt(poisson,F(355,100)));
gate('complete cross mass',lt(mul(mul(F(355,100),pow(F(3326,1000),2)),F(79600)),F(3200000)));
gate('cross exponential',lt(F(13000),mul(mul(F(143,100),a),F(L0))));
const Phi=F(23400),Psi=F(1920000000);
const Q=div(add(div(Psi,F(6)),mul(F(142,1000),Phi)),F(L0*L0));
gate('diagonal weighted logarithmic norm',lt(div(Q,F(2)),one));
gate('e squared rigorous upper',lt(div(exLower(F(2),30),sub(one,F(2,31))),F(8)));
let fact=1n;for(let k=1n;k<=40n;k++)fact*=k;
const exp13000=F(fact,13000n**40n),exp18000=F(fact,18000n**40n);
gate('cross mass below one',lt(mul(F(3200000),exp13000),one));
gate('return exponent',lt(F(18000),sub(mul(mul(F(2),a),F(L0+1n)),div(B,F(6n*L0)))));
const returnPref=div(mul(mul(Gamma,F(12024,1000)),pow(B,2)),F(756,100));
gate('return prefactor',lt(returnPref,F(20000000000000)));
gate('cross prefactor',lt(mul(Gamma,F(16n*3200000n)),F(90000000)));
const small=add(mul(F(20000000005200n),exp18000),mul(F(90000000),exp13000));
gate('all three complete exponential remainders',lt(small,F(1,10n**100n)));
const C=add(mul(mul(F(235,100),Phi),Psi),mul(F(142,1000),pow(Phi,2)));
gate('old exact commutator numerator',C[0]===105580877753520n*C[1]);
const table=[];
for(const jexp of [26,29,30,32,36]){
 const L=2n**BigInt(jexp-1);
 const main=mul(Gamma,F(5n*105580877753520n,2n*(5n*L*L-800008307n)));
 const scale=10n**15n,n=(main[0]*scale+main[1]-1n)/main[1];
 const upper=F(n,scale),slack=sub(upper,main);
 gate('strict table slack J=2^'+jexp,lt(F(1,10n**100n),slack));
 table.push({J:'2^'+jexp,L:'2^'+(jexp-1),bound:String(n/scale)+'.'+String(n%scale).padStart(15,'0')});
}
console.log(JSON.stringify({allGatesPassed:true,gates:gates.length,poissonUpper:'3.55',crossMass:'3200000',crossDecay:'0.0004004*L',table},null,2));
