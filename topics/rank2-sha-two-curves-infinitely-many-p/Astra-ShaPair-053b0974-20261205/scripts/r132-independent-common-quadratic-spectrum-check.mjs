// Exact BigInt certificate for supplement 132; no external dependencies.
function checkCommonQuadraticSpectrum(){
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

 const chi=x=>{const a=mod(x);return a===0n?0:pow(a,(p-1n)/2n)===1n?1:-1;};
 const rawR=t=>mod((t+1n)*inv(3n*(3n-t))*((t-22n)*(t-22n)+d)*inv(t*t+d));
 const Delta=t=>mod((t-1n)*(t-1n)+288n),X=t=>mod(3n+ia*(t-1n)*inv(6n));
 const Omega=[];for(let t=0n;t<p;t++)if(chi(Delta(t))===1)Omega.push(t);
 check(Omega.length===78,"complete common ambient");
 const target=Omega.filter(t=>chi(d*X(t))===-1),orbitCounts=new Map();
 for(const T of gm){if(T===null||zero(T[1]))continue;
  check(T[0][1]===0n,"rational anti-grid abscissa");
  const x=T[0][0],z=mod((x*inv(d)-1n)*inv(ia)),tt=mod(1n+6n*(z-2n*inv(z)));
  check(target.includes(tt),"every original anti point maps to selector");
  orbitCounts.set(tt,(orbitCounts.get(tt)||0)+1);
 }
 check(target.length===33&&orbitCounts.size===33&&[...orbitCounts.values()].every(v=>v===4),"all four-point orbits");
 const Dickson=(Y,n)=>{let a=2n,b=mod(Y);if(n===0)return a;for(let j=1;j<n;j++){const c=mod(Y*b-2n*a);a=b;b=c;}return b;};
 for(let xx=0n;xx<p;xx++)check((Dickson(xx-3n,78)===0n)===Omega.some(t=>X(t)===xx),"all Dickson roots");
 const marks=[Q,D,S].map(T=>mod(T[0][0]*(T[0][0]+d)*inv(d*(T[0][0]-d))));
 const kplus=mod(d*(d-Q[0][0])*(d-D[0][0])*inv(d-S[0][0]));
 const cfin=prod([F(0),F(d),F(-d)].map(x=>c([x,F(0)])));
 const pv=marks.map(m=>target.reduce((a,t)=>mod(a*(m-X(t))),1n));
 const polyAm=F(mod(-cfin[0]*pow(kplus,33n)*pv[0]*pv[1]*inv(pv[2])));
 check(eq(polyAm,Am),"complete original chord and target polynomial");
 const Ball=Omega.reduce((a,t)=>mod(a*rawR(t)),1n);
 check(mod(Ball*Ball)===9n,"unmasked whole product");
 const oldT=[0,13,15,16,37,41,43,47,56,70,74,98,122,129,145,146,154].map(BigInt);
 check(oldT.every(t=>Omega.includes(t)),"registered actual old colour subset");
 const rhoArray=Array.from({length:Number(p)},(_,t)=>Omega.includes(BigInt(t))?rawR(BigInt(t)):1n);
 const dvec=Array.from({length:Number(p)},(_,lam)=>oldT.reduce((a,t)=>a+chi(t-BigInt(lam)),0));
 const Kspec=Array.from({length:Number(p)},(_,lam)=>Omega.reduce((a,t)=>{const e=chi(t-BigInt(lam));return mod(a*(e===0?1n:e===1?rawR(t):inv(rawR(t))));},1n));
 const signedPow=(a,e)=>e<0?pow(inv(a),BigInt(-e)):pow(a,BigInt(e));
 const Bstar=oldT.reduce((a,t)=>mod(a*rawR(t)),1n);
 const scalar=mod(pow(Ball,17n)*Kspec.reduce((a,v,j)=>mod(a*signedPow(v,dvec[j])),1n));
 check(scalar===Bstar,"original specified weighted Paley product");
 for(let tt=0;tt<Number(p);tt++){
  const integerRight=17+dvec.reduce((a,v,j)=>a+v*chi(BigInt(tt-j)),0);
  check(integerRight===(oldT.includes(BigInt(tt))?157:0),"every exact integer inverse");
  const inverse=Kspec.reduce((a,v,j)=>mod(a*signedPow(v,chi(BigInt(tt-j)))),1n);
  check(inverse===mod(rhoArray[tt]*inv(Ball)),"every complete group inverse");
 }
 const moment=dvec.reduce((a,v)=>a+v*v,0);check(moment===17*(157-17),"exact source second moment");
 let generator=2n;while([2n,3n,13n].some(l=>pow(generator,156n/l)===1n))generator++;
 const logs=new Map();let vv=1n;for(let j=0;j<156;j++){logs.set(vv.toString(),j);vv=mod(vv*generator);}
 const supports={};for(const ell of[2,3,13]){
  const bs=Kspec.map(v=>logs.get(v.toString())%ell),vs=rhoArray.map(v=>logs.get(v.toString())%ell);
  supports[ell]={source:dvec.filter(v=>((v%ell)+ell)%ell!==0).length,target:bs.filter(v=>v!==0).length};
  check(supports[ell].target>0,"complete spectrum full primary projection");
  for(let t=0;t<157;t++){const rhs=vs.reduce((a,v)=>a+v,0)+bs.reduce((a,v,j)=>a+v*chi(BigInt(t-j)),0);check(((rhs-157*vs[t])%ell+ell)%ell===0,"full logarithmic inverse");}
 }
 const sourceOutside=Array.from({length:157},(_,j)=>j).filter(j=>!oldT.includes(BigInt(j))&&dvec[j]%13!==0).length;
 check(sourceOutside*169>=(157-17)*(169-17),"large-prime source support");
 return {q:"157",ambient:Omega.length,targetOrbits:target.length,Aminus:polyAm[0].toString(),PminusAtActualMarks:pv.map(String),unmaskedProduct:Ball.toString(),oldRoot:Bstar.toString(),sourceSecondMoment:moment,primitiveGenerator:generator.toString(),spectralSupports:supports,sourceOutsideUnitsAt13:sourceOutside,checks:["all anti-Lang four-point orbits including the separately retained two-torsion","all Dickson roots and the exact target gcd factor","full chord polynomial with its minus sign","entire unmasked original product","all 157 exact integer Paley inverses","all 157 multiplicative inverses and the original weighted value","all primary logarithms and exact second moment"]};
}
console.log(JSON.stringify(checkCommonQuadraticSpectrum(),null,2));
