const p=220018333n,d=219n,mod=a=>{a%=p;return a<0n?a+p:a;};
const pow=(a,n)=>{let r=1n;a=mod(a);for(;n;n>>=1n,a=mod(a*a))if(n&1n)r=mod(r*a);return r;};
const inv=a=>{if(!mod(a))throw Error('zero');return pow(a,p-2n);};
const sqrt=a=>{a=mod(a);if(a===0n)return 0n;if(pow(a,(p-1n)/2n)!==1n)return null;let x=pow(a,(p+3n)/8n);if(mod(x*x)!==a)x=mod(x*pow(2n,(p-1n)/4n));if(mod(x*x)!==a)throw Error('sqrt');return x;};
const F=(a,b=0n)=>[mod(BigInt(a)),mod(BigInt(b))],add=(x,y)=>F(x[0]+y[0],x[1]+y[1]),neg=x=>F(-x[0],-x[1]),sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>F(x[0]*y[0]+2n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],zero=x=>x[0]===0n&&x[1]===0n;
const fi=x=>{const c=inv(x[0]*x[0]-2n*x[1]*x[1]);return F(x[0]*c,-x[1]*c);},div=(x,y)=>mul(x,fi(y)),sq=x=>mul(x,x);
const fsqrt=x=>{if(zero(x))return F(0n);if(x[1]===0n){const c=sqrt(x[0]);if(c!==null)return F(c);const b=sqrt(mod(x[0]*inv(2n)));if(b!==null)return F(0n,b);return null;}const norm=sqrt(mod(x[0]*x[0]-2n*x[1]*x[1]));if(norm===null)return null;for(const n of[norm,mod(-norm)]){const c=sqrt(mod((x[0]+n)*inv(2n)));if(c!==null&&c!==0n){const y=F(c,mod(x[1]*inv(2n*c)));if(eq(sq(y),x))return y;}}return null;};
const ecoef=F(-d*d),on=P=>P===null||eq(sq(P[1]),add(mul(sq(P[0]),P[0]),mul(ecoef,P[0]))),pn=P=>P===null?null:[P[0],neg(P[1])];
const pa=(P,Q)=>{if(P===null)return Q;if(Q===null)return P;let m;if(eq(P[0],Q[0])){if(zero(add(P[1],Q[1])))return null;m=div(add(mul(F(3),sq(P[0])),ecoef),mul(F(2),P[1]));}else m=div(sub(Q[1],P[1]),sub(Q[0],P[0]));const x=sub(sub(sq(m),P[0]),Q[0]),y=sub(mul(m,sub(P[0],x)),P[1]);const R=[x,y];if(!on(R))throw Error('curve');return R;};
const pm=(n,P)=>{if(n<0n)return pm(-n,pn(P));let R=null;for(;n;n>>=1n,P=pa(P,P))if(n&1n)R=pa(R,P);return R;};
const iP=P=>P===null?null:[neg(P[0]),mul(F(185101044n),P[1])],theta=P=>pa(pm(56525788n,P),pm(46728036n,iP(P)));
const P=[F(-144),F(1980)],Q=[F(507),F(10296)],D=iP(P),S=pa(Q,D);const ordin=x=>fsqrt(mul(x,add(sq(x),ecoef)));
function test(t,X){
if(!X)return ["infty"];let [x,y]=X,rr=fsqrt(div(sub(F(d),mul(F(2),x)),add(F(d),x)));if(!rr)return ["bad r"];let z=[];
for(let r of [rr,neg(rr)]){let V=[sub(F(d),mul(F(2),x)),mul(F(2),mul(r,y))];if(!on(V))throw Error('V');let rt=div(F(13),F(5)),k=fsqrt(mul(F(2n*d*d),div(sub(r,rt),add(r,rt))));if(!k){z.push('no k');continue}
let row=[];for(let k0 of[k,neg(k)]){let ux=add(F(d),k0),uy=ordin(ux);if(uy===null){row.push('no U');continue}
let tx=add(F(1),add(sq(k0),div(F(4n*d**4n),sq(k0)))),ty=ordin(tx);
row.push([Number(!!theta([ux,uy]))+2*Number(!!theta(pa(t,pn(V)))),ty!==null]);}z.push(row)}return z}

const X=pa(P,[F(-d),F(0)]); if(!on(X)) throw Error("point"); const out={x:X[0].map(String),plus:test(Q,X),minus:test(pn(Q),X)};
if(out.x[0]!=="193617193"||out.x[1]!=="0")throw Error("Unexpected translated centre");
for(const side of [out.plus,out.minus])for(const pair of side)for(const v of pair)if(v[0]!==3||v[1]!==true)throw Error("Fixed fibre certificate failed");
console.log(JSON.stringify(out));
