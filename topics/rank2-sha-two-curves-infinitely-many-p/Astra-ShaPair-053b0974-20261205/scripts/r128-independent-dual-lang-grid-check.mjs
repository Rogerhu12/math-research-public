function checkDualLangGrids(){
 const p=157n,d=219n,mod=a=>{a%=p;return a<0n?a+p:a;};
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

 const ia=28n,iP=P=>P===null?null:[neg(P[0]),mul(F(ia),P[1])],gamma=P=>pm(2n,pa(P,iP(P))),G=F(2n*(1n+ia));
 const peq=(P,Q)=>P===null?Q===null:Q!==null&&eq(P[0],Q[0])&&eq(P[1],Q[1]),key=P=>P===null?"O":P.flat().join(",");
 const check=(v,m)=>{if(!v)throw Error(m);};
 const gp=[null],gm=[null],plusRoots=[],minusRoots=[];
 for(let x=0n;x<p;x++){
  const rhs=mod(x*x*x-d*d*x),yr=sqrt(rhs),yi=sqrt(mod(rhs*inv(2n)));
  if(yr!==null){gp.push([F(x),F(yr)]);if(yr!==0n){gp.push([F(x),F(-yr)]);plusRoots.push(x);}}
  if(yi!==null){gm.push([F(x),F(0,yi)]);if(yi!==0n){gm.push([F(x),F(0,-yi)]);minusRoots.push(x);}}
 }
 check(gp.length===180&&gm.length===136,"grid orders");
 for(const T of[...gp,...gm])check(on(T),"grid curve");
 const P=[F(-144),F(1980)],Q=[F(507),F(10296)],D=iP(P),S=pa(Q,D),diff=pa(D,pn(Q));
 check(on(P)&&on(Q),"fixed curve");
 function chord(A,B){
  const C=pa(A,B);check(C!==null&&!eq(A[0],B[0]),"ordinary fixed chord");
  const m=div(sub(B[1],A[1]),sub(B[0],A[0])),b0=sub(A[1],mul(m,A[0]));
  return T=>{
   if(T===null)return F(1);
   if(peq(T,A))return sub(B[0],A[0]);
   if(peq(T,B))return sub(A[0],B[0]);
   if(peq(T,C))return F(-1);
   if(!eq(T[0],C[0]))return neg(div(sub(sub(T[1],mul(m,T[0])),b0),sub(T[0],C[0])));
   return neg(div(mul(sub(T[0],A[0]),sub(T[0],B[0])),add(add(T[1],mul(m,T[0])),b0)));
  };
 }
 const c=chord(Q,D),prod=a=>a.reduce(mul,F(1)),Ap=prod(gp.map(c)),Am=prod(gm.map(c));
 const rho=T=>{
  check(T!==null&&!zero(T[1])&&plusRoots.some(x=>eq(F(x),T[0])),"rho point");
  return mul(neg(mul(F(2),sq(T[1]))),prod(plusRoots.filter(x=>!eq(F(x),T[0])).map(x=>sub(T[0],F(x)))));
 };
 const fm=T=>mul(neg(T[1]),prod(minusRoots.map(x=>sub(T[0],F(x)))));
 const hminus=div(mul(rho(Q),rho(D)),rho(S)),hplus=div(mul(rho(Q),rho(D)),rho(diff));
 const K=neg(div(mul(F(2),mul(Q[1],D[1])),S[1])),kappa=sub(Q[0],D[0]);
 const fp=(x,n)=>{let r=F(1);for(;n;n>>=1n,x=sq(x))if(n&1n)r=mul(r,x);return r;};
 check(eq(Ap,hminus),"A plus exact Miller");
 check(eq(Am,neg(div(mul(fm(Q),fm(D)),fm(S)))),"A minus tame sign");
 check(eq(mul(hplus,hminus),fp(kappa,180n)),"kappa Miller product");
 check(eq(fp(div(mul(Ap,Am),K),180n),F(1)),"full Lang identity");
 const W=gm.filter(T=>gamma(T)===null),H=[...new Map(gm.map(T=>{const U=gamma(T);return[key(U),U];})).values()];
 check(W.length===8&&H.length===17,"eight isogeny");
 const Cgamma=mul(G,prod(W.filter(T=>T!==null).map(c))),cG=chord(gamma(Q),gamma(D)),oddprod=prod(H.map(cG));
 const Cexplicit=mul(G,mul(div(mul(Q[1],D[1]),S[1]),div(mul(add(sq(Q[0]),F(d*d)),add(sq(D[0]),F(d*d))),add(sq(S[0]),F(d*d)))));
 check(eq(Cgamma,Cexplicit),"fixed gamma constant");
 check(eq(Am,div(mul(fp(Cgamma,17n),oddprod),G)),"eight compression with O parameter");
 const vals=[Ap,Am,K,Cgamma,oddprod];check(vals.every(x=>x[1]===0n),"rational complete products");
 check(vals.map(x=>x[0].toString()).join(",")==="130,113,68,116,6","independent numerical values");
 return {q:"157",i:"28",orders:{plus:gp.length,minus:gm.length,gammaKernel:W.length,oddImage:H.length},Aplus:Ap[0].toString(),Aminus:Am[0].toString(),Kstar:K[0].toString(),Cgamma:Cgamma[0].toString(),oddGridProduct:oddprod[0].toString(),checks:["complete positive and negative Lang grids","all curve equations","all four common-parameter chord values","normalized Miller product from the full kernel polynomial","tame minus at O","full-field Nth-power identity","fixed eight-isogeny constant","origin derivative in compressed grid"]};
}

console.log(JSON.stringify(checkDualLangGrids(), null, 2));
