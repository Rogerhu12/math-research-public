function checkSixMarkedSurfaceValues(){
 const p=220018333n,d=219n,mod=a=>{a%=p;return a<0n?a+p:a;};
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
 const ia=185101044n,iP=P=>P===null?null:[neg(P[0]),mul(F(ia),P[1])];
 const theta=P=>pa(pm(56525788n,P),pm(46728036n,iP(P)));
 let prime=true;for(let t=3n;t*t<=p;t+=2n)if(p%t===0n){prime=false;break;}if(!prime||pow(2n,(p-1n)/2n)!==p-1n||mod(ia*ia)!==p-1n||mod(-13957n-5022n*ia)!==0n)throw Error("base parameters");

 const P=[F(-144),F(1980)],Q=[F(507),F(10296)],D=iP(P),S=pa(Q,D);
 const centers=[null,D,S,pn(Q),pn(D),pn(S)],labels=["O","D","S","-Q","-D","-S"];
 const expectedX=[52354398n,18241777n,210321235n,62562948n,220017826n,202430076n],expectedMasks=[[1,1],[3,2],[3,2],[2,3],[2,2],[3,3]];
 const star=F(mod(13n*inv(5n))),rows=[];
 for(let j=0;j<centers.length;j++){
  const t=centers[j],X=pa(P,pn(iP(pa(t,pn(Q)))));
  if(!on(X)||!eq(X[0],F(expectedX[j])))throw Error(labels[j]+" X");
  const rr=fsqrt(div(sub(F(d),mul(F(2),X[0])),add(F(d),X[0])));
  if(rr===null)throw Error(labels[j]+" r missing");
  const both=[];
  for(const r of[rr,neg(rr)]){
   if([F(0),F(1),F(-1),star,neg(star)].some(v=>eq(r,v)))throw Error(labels[j]+" branch");
   const ss=div(mul(X[1],sq(add(sq(r),F(2)))),F(d*d));
   if(!eq(mul(F(d),sq(ss)),mul(F(3),mul(sub(sq(r),F(1)),mul(add(mul(F(2),sq(r)),F(1)),add(sq(r),F(2)))))))throw Error(labels[j]+" C");
   const V=[sub(F(d),mul(F(2),X[0])),mul(mul(F(2),r),X[1])];if(!on(V))throw Error("V");
   const kk=fsqrt(mul(F(2n*d*d),div(sub(r,star),add(r,star))));
   if(kk===null||zero(kk))throw Error(labels[j]+" k missing");
   const masks=[];
   for(const k of[kk,neg(kk)]){
    const ux=add(F(d),k),uy=fsqrt(add(mul(sq(ux),ux),mul(ecoef,ux)));
    if(uy===null||zero(uy))throw Error(labels[j]+" U missing");
    const tx=add(add(sq(k),div(F(4n*d*d*d*d),sq(k))),F(1)),ty=fsqrt(add(mul(sq(tx),tx),mul(ecoef,tx)));
    if(ty===null||zero(ty))throw Error(labels[j]+" T missing");
    const U=[ux,uy],T=[tx,ty];if(!on(U)||!on(T))throw Error("U/T off curve");
    const mask=(theta(U)!==null?1:0)+(theta(pa(t,pn(V)))!==null?2:0);if(!mask)throw Error(labels[j]+" zero mask");masks.push(mask);
   }
   if(JSON.stringify([...masks].sort())!==JSON.stringify([...expectedMasks[j]].sort()))throw Error(labels[j]+" mask mismatch "+masks);
   both.push(masks);
  }
  rows.push({center:labels[j],surfaceX:X[0][0].toString(),allBranches:both});
 }
 const u=add(F(d),mul(F(2),S[0])),barS=pa(Q,pn(D)),ub=add(F(d),mul(F(2),barS[0]));
 if(u[1]||ub[1]||u[0]!==88344510n||ub[0]!==115309756n)throw Error("extra abscissas");
 const squareSign=x=>{const v=mul(x,sub(sq(x),F(d*d)));if(v[1]||zero(v))throw Error("extra square");return pow(v[0],(p-1n)/2n)===1n?1:-1;};
 if(squareSign(u)!==1||squareSign(ub)!==-1)throw Error("extra Lang signs");
 return {q:p.toString(),method:"Exact Fq2 group law and all four fibre branches",rows,extraAbscissas:[u[0].toString(),ub[0].toString()],extraLangSigns:[1,-1]};
}

console.log(JSON.stringify(checkSixMarkedSurfaceValues(), null, 2));
