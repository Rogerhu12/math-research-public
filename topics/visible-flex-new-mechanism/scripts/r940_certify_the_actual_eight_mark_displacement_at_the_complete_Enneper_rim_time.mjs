// Exact fixed-point bounds throughout two rational charts of midpoint/half-difference angle.
const S=1n<<50n, I=x=>[BigInt(x)*S,BigInt(x)*S], one=I(1),zero=I(0);
const fl=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y),ce=(x,y)=>-fl(-x,y);
const rat=(a,b)=>[fl(BigInt(a)*S,BigInt(b)),ce(BigInt(a)*S,BigInt(b))];
const small=(xs)=>xs.reduce((x,y)=>x<y?x:y),large=(xs)=>xs.reduce((x,y)=>x>y?x:y);
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],minus=(a,b)=>plus(a,neg(b));
const mul=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(small(v),S),ce(large(v),S)]};
const sq=(a)=>[a[0]<=0n&&a[1]>=0n?0n:fl(small([a[0]**2n,a[1]**2n]),S),ce(large([a[0]**2n,a[1]**2n]),S)];
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator sign');return mul(a,[fl(S*S,b[1]),ce(S*S,b[0])])};
const pos=a=>[a[0]>0n?a[0]:0n,a[1]>0n?a[1]:0n];
function isq(x){if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){const b=(a+x/a)>>1n;if(b>=a)return a;a=b}}
const rt=a=>[isq(a[0]*S),isq(a[1]*S)+1n];
const q=rat(43,40),q2=sq(q),q3=mul(q2,q),rr=rat(4299,10000),T=rat(3,250),w=plus(one,q2);
const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(plus,zero);
const sincos=(a)=>{let v=plus(one,sq(a));return [div(minus(one,sq(a)),v),div(plus(a,a),v)]};
const rot=([x,y],k)=>k===0?[x,y]:k===1?[neg(y),x]:k===2?[neg(x),neg(y)]:[y,neg(x)];
const product=([x,y],[a,b])=>[minus(mul(x,a),mul(y,b)),plus(mul(x,b),mul(y,a))];
function trig(x){let si=x,co=one,s=x,c=one;for(let i=1;i<=15;i++){s=neg(div(mul(s,sq(x)),I(2*i*(2*i+1))));c=neg(div(mul(c,sq(x)),I((2*i-1)*2*i)));si=plus(si,s);co=plus(co,c)}const s2=div(mul(s,sq(x)),I(32*33)),c2=div(mul(c,sq(x)),I(31*32));return [[si[0]-large([s2[1],-s2[0]]),si[1]+large([s2[1],-s2[0]])],[co[0]-large([c2[1],-c2[0]]),co[1]+large([c2[1],-c2[0]])]]}
function marked(n){const [st,ct]=trig(rat(2*n,1000000)),a=div(q3,I(3)),a2=sq(a),q4=sq(q2),qa=mul(q,a);const each=[];
for(const sign of [-1,1]){let best=-3n*S,tag;for(let j=-64;j<=64;j++){const k=rat(j,64),h=rt(plus(sq(minus(mul(plus(q2,a2),ct),mul(mul(I(2),qa),k))),sq(mul(minus(q2,a2),st))));const base=plus(plus(mul(I(2),plus(q2,a2)),q4),mul(mul(minus(q4,mul(I(4),qa)),ct),k));const v=mul(I(sign),mul(q4,plus(ct,k)));const lower=small([plus(base,v)[0],minus(minus(base,mul(I(2),h)),v)[0]]);if(lower>best){best=lower;tag=j}}each.push([best,tag])}
const nrm=isq(small(each.map(t=>t[0]))*S);return {t:n,lower_integer:nrm.toString(),denominator:S.toString(),lower_billionths:(nrm*1000000000n/S).toString(),signed_weights:each.map(a=>a[1])}}
const results=[590000,593719,595000,600000].map(marked);console.log(JSON.stringify(results));