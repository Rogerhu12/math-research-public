// Exact BigInt certificate for the entire original doubling descent in supplement 134.
function checkOriginalDoublingLangSets(){
 const p=157n,d=1n,mod=a=>{a%=p;return a<0n?a+p:a;};
 const pow=(a,n)=>{let r=1n;a=mod(a);for(;n;n>>=1n,a=mod(a*a))if(n&1n)r=mod(r*a);return r;};
 const inv=a=>{if(!mod(a))throw Error("zero field denominator");return pow(a,p-2n);};
 const sqrt=a=>{a=mod(a);if(a===0n)return 0n;if(pow(a,(p-1n)/2n)!==1n)return null;let x=pow(a,(p+3n)/8n);if(mod(x*x)!==a)x=mod(x*pow(2n,(p-1n)/4n));if(mod(x*x)!==a)throw Error("sqrt failure");return x;};
 const F=(a,b=0n)=>[mod(BigInt(a)),mod(BigInt(b))],add=(x,y)=>F(x[0]+y[0],x[1]+y[1]),neg=x=>F(-x[0],-x[1]),sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>F(x[0]*y[0]+2n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],zero=x=>x[0]===0n&&x[1]===0n;
 const fi=x=>{const c=inv(x[0]*x[0]-2n*x[1]*x[1]);return F(x[0]*c,-x[1]*c);},div=(x,y)=>mul(x,fi(y)),sq=x=>mul(x,x);
 const fsqrt=x=>{if(zero(x))return F(0n);if(x[1]===0n){const c=sqrt(x[0]);if(c!==null)return F(c);const b=sqrt(mod(x[0]*inv(2n)));if(b!==null)return F(0n,b);return null;}const norm=sqrt(mod(x[0]*x[0]-2n*x[1]*x[1]));if(norm===null)return null;for(const n of[norm,mod(-norm)]){const c=sqrt(mod((x[0]+n)*inv(2n)));if(c!==null&&c!==0n){const y=F(c,mod(x[1]*inv(2n*c)));if(eq(sq(y),x))return y;}}return null;};
 const ecoef=F(-d*d), on=P=>P===null||eq(sq(P[1]),add(mul(sq(P[0]),P[0]),mul(ecoef,P[0])));
 const pn=P=>P===null?null:[P[0],neg(P[1])];
 const pa=(P,Q)=>{if(P===null)return Q;if(Q===null)return P;let m;if(eq(P[0],Q[0])){if(zero(add(P[1],Q[1])))return null;m=div(add(mul(F(3),sq(P[0])),ecoef),mul(F(2),P[1]));}else m=div(sub(Q[1],P[1]),sub(Q[0],P[0]));const x=sub(sub(sq(m),P[0]),Q[0]),y=sub(mul(m,sub(P[0],x)),P[1]);const R=[x,y];if(!on(R))throw Error("curve arithmetic");return R;};
 const pm=(n,P)=>{if(n<0n)return pm(-n,pn(P));let R=null;for(;n;n>>=1n,P=pa(P,P))if(n&1n)R=pa(R,P);return R;};


 const check=(v,m)=>{if(!v)throw Error(m);},ia=28n,key=P=>P===null?"O":P.flat().join(","),pe=P=>P===null?"O":P[0].join(","),peq=(P,Q)=>key(P)===key(Q);
 const T=[0,13,15,16,37,41,43,47,56,70,74,98,122,129,145,146,154].map(BigInt);
 const A=mod(-13n+23n*ia),B=mod(39n-23n*ia),C=mod(-1n-ia),D=mod(3n+ia);
 const tOf=u=>{const up=mod(u+2n*inv(u+1n));return mod((A*up+B)*inv(C*up+D));};
 const selected=new Map(),raw=new Set(),bySign={plus:[],minus:[]};
 for(const t of T){
  const up=mod((B-t*D)*inv(t*C-A)),disc=mod(up*up+2n*up-7n),rt=sqrt(disc);
  check(rt!==null&&rt!==0n,"two distinct actual raw lines");
  for(const u of[mod((up-1n+rt)*inv(2n)),mod((up-1n-rt)*inv(2n))]){
   check(u!==0n&&u!==1n&&u!==p-1n,"no old branch line");
   check(tOf(u)===t,"actual physical coordinate");
   raw.add(u.toString());const rhs=mod(u*u*u-u),yr=sqrt(rhs),yi=sqrt(mod(rhs*inv(2n)));
   check((yr===null)!==(yi===null),"one genuine Lang group");
   const y=yr===null?F(0,yi):F(yr),sign=yr===null?"minus":"plus";
   for(const yy of[y,neg(y)]){const P=[F(u),yy];check(on(P),"original elliptic lift");selected.set(key(P),P);bySign[sign].push(P);}
  }
 }
 check(raw.size===34&&selected.size===68,"all old selected lines and lifts");
 const twoTors=[[F(0),F(0)],[F(1),F(0)],[F(-1),F(0)]];
 for(const P of selected.values()){
  for(const S of twoTors){const R=pa(P,S);check(R!==null&&selected.has(key(R)),"entire actual two-torsion fibre");}
  const iP=[neg(P[0]),mul(F(ia),P[1])];check(selected.has(key(iP)),"actual fourth-root invariance");
  const u=P[0][0],up=mod(u+2n*inv(u+1n)),yprime=mul(P[1],F(mod(1n-2n*inv((u+1n)*(u+1n)))));
  check(eq(sq(yprime),F(up*up*up-11n*up+14n)),"actual first quotient curve");
  const V=pm(2n,P),Z=mod((up-1n)*(up-1n)*inv(4n*(up-2n))),c=mod(-ia*(up-1n)*inv(up-3n));
  check(V!==null&&eq(V[0],F(Z)),"second quotient is actual doubling");
  check(mod(c*c)===mod(-Z*inv(Z-1n)),"old squared trace coordinate");
  const transformed=mod((299n-5n*tOf(u))*inv(tOf(u)+5n));
  check(tOf(pa(P,twoTors[0])[0][0])===transformed,"original T0 transport");
 }
 const K={};for(const sign of["plus","minus"])K[sign]=[...new Map(bySign[sign].map(P=>{const V=pm(2n,P);return[key(V),V];})).values()];
 check(K.plus.length===9&&K.minus.length===8,"two actual image sets");
 check(K.plus.every(V=>!K.minus.some(W=>peq(V,W))),"disjoint Lang images");
 const T0=[F(0),F(0)];check(K.plus.some(V=>peq(V,T0))&&!K.minus.some(V=>peq(V,T0)),"one original short orbit");
 const abs=sign=>[...new Set(K[sign].map(V=>V[0][0].toString()))].map(BigInt).sort((x,y)=>x<y?-1:1);
 check(abs("plus").map(String).join(",")==="0,12,36,121,145"&&abs("minus").map(String).join(",")==="54,62,95,103","actual finite image lists");
 const G=w=>mod((49n-121n*w)*inv(25n-169n*w)*((25n+187n*w)**2n-104n**2n*w)*inv((97n+187n*w)**2n-40n**2n*w));
 const R=t=>mod((t+1n)*inv(3n*(3n-t))*((t-22n)**2n+219n)*inv(t*t+219n));
 const short=mod(-35n*inv(97n)),paired=[...abs("plus"),...abs("minus")].filter(Z=>Z!==0n).reduce((r,Z)=>mod(r*G(mod(-Z*inv(Z-1n)))),short);
 const direct=T.reduce((r,t)=>mod(r*R(t)),1n);
 check(paired===direct&&direct===88n&&short===66n,"entire original root including short sign");
 for(const t of T){if(t===13n)continue;const tt=mod((299n-5n*t)*inv(t+5n)),c=mod((t-13n)*inv(t+23n));check(T.includes(tt)&&mod(R(t)*R(tt))===G(mod(c*c)),"every real paired factor");}
 return {q:"157",rawLines:raw.size,lifts:selected.size,sourceLifts:{plus:bySign.plus.length,minus:bySign.minus.length},imagePoints:{plus:K.plus.length,minus:K.minus.length},abscissas:{plus:abs("plus").map(String),minus:abs("minus").map(String)},shortFactor:short.toString(),oldRoot:direct.toString(),checks:["all actual old raw lines recovered from the registered colour set","both genuine Lang groups and all four doubling fibres","real two-isogenies and their equations","fourth-root invariance and unique short orbit","every paired physical factor and full original 96th root"]};
}
console.log(JSON.stringify(checkOriginalDoublingLangSets(),null,2));
