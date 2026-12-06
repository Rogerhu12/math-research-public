// Exact integer and rational arithmetic for the R477 five-frequency pressure test.
function gcd(a,b){if(a<0n)a=-a;while(b){const k=a%b;a=b;b=k;}return a;}
function frac(n,d=1n){if(d<=0n)throw Error("nonpositive denominator");const g=gcd(n,d);return {n:n/g,d:d/g};}
function q(x){
 if(typeof x==="object")return x;
 const s=String(x),neg=s.startsWith("-"),parts=(neg?s.slice(1):s).split("."),tail=parts[1]||"";
 return frac((neg?-1n:1n)*BigInt((parts[0]||"0")+tail),10n**BigInt(tail.length));
}
const add=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.d+y.n*x.d,x.d*y.d);},
 sub=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.d-y.n*x.d,x.d*y.d);},
 mul=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.n,x.d*y.d);},
 div=(x,y)=>{x=q(x);y=q(y);return frac(x.n*y.d,x.d*y.n);},
 sq=x=>mul(x,x),pow=(x,k)=>{let v=q(1);while(k--)v=mul(v,x);return v;},
 lt=(x,y)=>sub(x,y).n<0n;
const sum=(...z)=>z.reduce(add,q(0)),prod=(...z)=>z.reduce(mul,q(1));
function check(b,s){if(!b)throw Error(s);}
function up(x){x=q(x);if(x.n<0n)throw Error("positive reporting bound");return String((x.n*10n**12n+x.d-1n)/x.d);}
function down(x){x=q(x);if(x.n<0n)throw Error("positive reporting bound");return String(x.n*10n**12n/x.d);}
function calculate(){
const N=32768,D=10n**24n,pi0=q("3.141592653589793238462643383279"),pi1=q("3.141592653589793238462643383280"),h=div(pi0,N);
const fl=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d);
const floor=x=>fl(x.n,x.d),ceil=x=>-fl(-x.n,x.d),scale=10n**12n;
const up12=x=>Number(ceil(mul(x,frac(scale)))),down12=x=>Number(floor(mul(x,frac(scale))));
const C0=floor(mul(frac(D),add(sub(1,div(pow(h,2),2)),div(pow(h,4),24))));
const S0=floor(mul(frac(D),add(sub(h,div(pow(h,3),6)),div(pow(h,5),120))));
for(const [p,k] of [[6,720],[7,5040]])check(lt(add(div(pow(h,p),k),div(sub(pi1,pi0),N)),frac(1n,100n*D)),"trigonometric step");
check(2n*101n**2n<9n*100n**2n && 18n*BigInt(2*N)<D,"rounded power induction");
const table=[];let x=D,y=0n;
for(let j=0;j<2*N;j++){table.push(x);[x,y]=[fl(x*C0-y*S0,D),fl(x*S0+y*C0,D)];}
const co=[[8,100],[14,220],[20,321],[26,220],[32,100]];
let acc=0n;
for(let j=0;j<N;j++){
 let value=0n;for(const [n,a] of co)value+=BigInt(a*n*n)*table[(n/2*(2*j+1))%(2*N)];
 acc+=value<0n?-value:value;
}
const m2=frac(BigInt(co.reduce((u,[n,a])=>u+a*n*n,0)),100n);
const lip=frac(BigInt(co.reduce((u,[n,a])=>u+a*n**3,0)),100n);
const mean=add(add(frac(acc,BigInt(N*100)*D),mul(frac(BigInt(6*2*N),D),m2)),div(mul(pi1,lip),4*N));
const drift=div(mul(add(".5",div(1,".752")),div("6.42",pi0)),"1.14");
const gain=add(add(mul("9.61","42.744"),drift),div(mul(".918255",mean),"2.28"));
check(lt(mean,1087)&&lt(gain,852),"five-frequency true gain");
const old=q(".003833046024"),delta=q(".00000010920409");
const premium=mul(sub("1503.52356",852),delta),magnitude=add(old,premium);
return {midpointCells:N,meanAbsSecondUpper:up12(mean),meanAbsSecondLipschitz:String(floor(lip)),trueInputGainUpper:up12(gain),frozenSignedMagnitudeLower:down12(magnitude),fullSupremumLower:down12(div(mul(magnitude,pi0),"6.42")),primitiveChangeLower:down12(div(magnitude,852)),scale:Number(scale)};
}
console.log(JSON.stringify(calculate()));
