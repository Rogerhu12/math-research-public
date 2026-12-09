// Exact rational verifier for the actual endpoint derivatives and secant kernels.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero divisor");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
const q=x=>{if(Array.isArray(x))return x;const s=String(x);if(!s.includes("."))return Q(s);const t=s.split(".");return Q(t[0]+t[1],10n**BigInt(t[1].length))};
const add=(...v)=>v.map(q).reduce((a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),Q(0));
const neg=x=>{const a=q(x);return Q(-a[0],a[1])};
const sub=(a,b)=>add(a,neg(b));
const mul=(...v)=>v.map(q).reduce((a,b)=>Q(a[0]*b[0],a[1]*b[1]),Q(1));
const div=(a,b)=>{a=q(a);b=q(b);return Q(a[0]*b[1],a[1]*b[0])};
const pow=(x,n)=>{x=q(x);return Q(x[0]**BigInt(n),x[1]**BigInt(n))};
const lt=(a,b)=>{a=q(a);b=q(b);if(a[0]*b[1]>=b[0]*a[1])throw Error("strict gate")};
const up=(x,n=12)=>{x=q(x);const p=10n**BigInt(n),v=(x[0]*p+x[1]-1n)/x[1];return String(v/p)+"."+String(v%p).padStart(n,"0")};
const expLo=(x,n=40)=>{x=q(x);let t=Q(1),s=t;for(let k=1;k<=n;k++){t=div(mul(t,x),k);s=add(s,t)}return[s,t]};
const expHi=x=>{const [s,t]=expLo(x);return add(s,div(div(mul(t,x),41),sub(1,div(x,42))))};
const R=q(".000865"),oldR=q(".00384893"),outer=q(".00070"),ez=q("1.031");
const dg=q(".030308"),dz=q(".0305"),db=q(".029767246"),ell=div(".000025",sub(1,".000025"));
lt(expHi(dz),ez);lt(div(1,sub(1,db)),expLo(sub(dz,ell))[0]);
const r=sub(R,outer),gap=sub(oldR,mul(ez,outer));
lt(0,r);lt(0,gap);
const f0=q("1.671"),f1=div(f0,gap),f2=div(mul(2,f0),pow(gap,2));
const z2=mul(ez,div(mul(2,dz),r)),g1=div(mul(2,dg),r),g2=div(mul(4,dg),pow(r,2));
const Cwide=mul(ez,add(mul(f2,pow(ez,2)),mul(f1,z2),mul(2,f1,ez,g1),mul(f0,add(g2,pow(g1,2)))));
lt(Cwide,9000000);
const c0=q(9110),b0=q("11.364"),m0=q(".8103879867"),M0=q("1.529222600");
const ratio=q("1.412"),step=q(".000035");
lt(9000000,mul(c0,pow(ratio,20)));
const rows=[];
for(const [N,m,M,B,C,K] of [[8,".809","1.531",28,144000,56500],[16,".7831","1.557",284,2275000,996000]]){
 let V=Q(0),E=Q(0);
 for(let k=0;k<N;k++){const ck=mul(c0,pow(ratio,k+1));
  V=add(V,mul(step,ck));E=add(E,mul(pow(step,2),sub(N-k,".5"),ck));}
 const y=mul(N,step),actualB=add(b0,V),actualC=mul(c0,pow(ratio,N));
 lt(m,sub(m0,E));lt(actualB,B);lt(actualC,C);
 lt(add(pow(add(M0,E),2),pow(add(mul(y,b0),E),2)),pow(M,2));
 const cart=div(add(div(mul(M,C),6),div(pow(B,2),4)),pow(m,2));
 const circle=add(cart,pow(M,2),1);lt(circle,K);
 rows.push({width:up(y),verticalTaylorRemainder:up(E),second:up(actualB),third:up(actualC),kernelUpper:up(circle),statedKernel:K});
}
// For |z|<=1, |sin(z/2)/(z/2)-1| <= c |z|^2.
const c=div(10,237);lt(div(mul(c,add(2,c)),pow(sub(1,c),2)),1);
const receipt={outerThird:up(Cwide),rows};
if(typeof console!=="undefined")console.log(JSON.stringify(receipt));
export {receipt};
