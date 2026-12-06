/* Directed 160-bit dyadic arithmetic and normalized Taylor jets. */
export const P=160,ONE=1n<<160n;
export function fd(a,b){if(b<0n)return fd(-a,-b);const q=a/b;return a<0n&&a%b?q-1n:q;}
export const cd=(a,b)=>-fd(-a,b),min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
export const rat=(a,b=1n)=>[fd(a*ONE,b),cd(a*ONE,b)];
const view=new DataView(new ArrayBuffer(8));
export function fromFloat(x){if(!Number.isFinite(x))throw Error('nonfinite dyadic');view.setFloat64(0,x,false);return fromHex(view.getBigUint64(0,false).toString(16));}
export function fromHex(s){const v=BigInt('0x'+s),sg=v>>63n?-1n:1n,e=Number(v>>52n&2047n),m=e?(1n<<52n)+(v&((1n<<52n)-1n)):v&((1n<<52n)-1n),p=(e||1)-1075;if(!m)return [0n,0n];return p>=0?rat(sg*m*(1n<<BigInt(p))):rat(sg*m,1n<<BigInt(-p));}
export function I(x){if(Array.isArray(x))return x;if(typeof x==='number')return fromFloat(x);if(typeof x==='bigint')return rat(x);let s=String(x),sg=1n;if(s[0]==='-'){sg=-1n;s=s.slice(1);}const z=s.toLowerCase().split('e'),a=z[0].split('.'),k=Number(z[1]||0)-(a[1]?.length||0),n=sg*BigInt(a.join(''));return k>=0?rat(n*10n**BigInt(k)):rat(n,10n**BigInt(-k));}
export const Z=[0n,0n],U=[ONE,ONE],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),hull=(a,b)=>[min(a[0],b[0]),max(a[1],b[1])],abs=a=>max(-a[0],a[1]);
export function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fd(v.reduce(min),ONE),cd(v.reduce(max),ONE)];}
export function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error('zero interval divisor');return mul(a,[fd(ONE*ONE,b[1]),cd(ONE*ONE,b[0])]);}
export const sq=a=>a[0]>=0n?mul(a,a):a[1]<=0n?mul(neg(a),neg(a)):[0n,cd(max(a[0]*a[0],a[1]*a[1]),ONE)];
export const scale=(a,n,d=1)=>mul(a,rat(BigInt(n),BigInt(d))),mid=a=>{const n=(a[0]+a[1])>>1n;return[n,n];},sym=a=>[-abs(a),abs(a)];
function isqrt(n){if(n<0n)throw Error('negative sqrt');if(!n)return 0n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const b=(a+n/a)>>1n;if(b>=a)return a;a=b;}}
export const sqrt=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n];
function positiveExp(x){if(!x)return U;let a=[fd(x,256n),cd(x,256n)],b=U,s=U;for(let j=1;j<=42;j++){b=div(mul(b,a),I(j));s=add(s,b);}s=[s[0],s[1]+2n*b[1]];for(let j=0;j<8;j++)s=sq(s);return s;}
function endpointExp(x){if(x<=-128n*ONE)return[0n,1n];if(x>128n*ONE)throw Error('exp range');return x<0n?div(U,positiveExp(-x)):positiveExp(x);}
export const exp=a=>[endpointExp(a[0])[0],endpointExp(a[1])[1]];
function logSeries(a){const q=div(sub(a,U),add(a,U)),q2=sq(q);let term=q,sum=q;for(let j=1;j<100;j++){term=mul(term,q2);sum=add(sum,div(term,I(2*j+1)));}const tail=div(mul(term,q2),mul(I(201),sub(U,q2)));return scale(add(sum,hull(Z,tail)),2);}
const LOG2=logSeries(I(2));
function endpointLog(n){if(n<=0n)throw Error('log domain');let a=[n,n],k=0;while(a[0]>=2n*ONE){a=div(a,I(2));k++;}while(a[1]<ONE){a=scale(a,2);k--;}return add(logSeries(a),scale(LOG2,k));}
export const log=a=>[endpointLog(a[0])[0],endpointLog(a[1])[1]];
export function up(x){if(x===Infinity)return x;if(x===0)return Number.MIN_VALUE;view.setFloat64(0,x,false);let b=view.getBigUint64(0,false);view.setBigUint64(0,x>0?b+1n:b-1n,false);return view.getFloat64(0,false);}
export const down=x=>-up(-x),toFloat=a=>[down(Number(a[0])/2**P),up(Number(a[1])/2**P)];
export function jets(n){
 const c=x=>Array.from({length:n+1},(_,j)=>j?Z:I(x)),variable=(x,h=U)=>{const a=c(x);a[1]=I(h);return a;},a=(x,y)=>x.map((z,j)=>add(z,y[j])),s=(x,y)=>x.map((z,j)=>sub(z,y[j])),sc=(x,v)=>x.map(z=>mul(z,I(v))),m=(x,y)=>x.map((_,i)=>{let z=Z;for(let j=0;j<=i;j++)z=add(z,mul(x[j],y[i-j]));return z;}),iv=x=>{const y=c(div(U,x[0]));for(let i=1;i<=n;i++){let z=Z;for(let j=1;j<=i;j++)z=add(z,mul(x[j],y[i-j]));y[i]=neg(div(z,x[0]));}return y;},ex=x=>{const y=c(exp(x[0]));for(let i=1;i<=n;i++){let z=Z;for(let j=1;j<=i;j++)z=add(z,scale(mul(x[j],y[i-j]),j));y[i]=div(z,I(i));}return y;},der=x=>Array.from({length:n+1},(_,j)=>j<n?scale(x[j+1],j+1):Z);
 return {n,c,variable,add:a,sub:s,scale:sc,mul:m,inv:iv,div:(x,y)=>m(x,iv(y)),exp:ex,derivative:der};
}
