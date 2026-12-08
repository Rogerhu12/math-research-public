function checkTrueSmallKernelLabels(){
 const poly=1033;
 // Use the explicit polynomial reduction after each left shift.
 const fm=(a,b)=>{let r=0;for(;b;b>>=1){if(b&1)r^=a;a<<=1;if(a&1024)a^=poly;}return r;};
 const pow=(a,n)=>{let r=1;for(;n;n>>=1,a=fm(a,a))if(n&1)r=fm(r,a);return r;},inv=a=>{if(!a)throw Error("zero");return pow(a,1022);},sq=a=>fm(a,a),omega=236;
 const on=P=>P===null||(sq(P[1])^P[1])===fm(sq(P[0]),P[0]),neg=P=>P===null?null:[P[0],P[1]^1],eq=(P,Q)=>P===null?Q===null:Q!==null&&P[0]===Q[0]&&P[1]===Q[1];
 const plus=(P,Q)=>{if(P===null)return Q;if(Q===null)return P;let slope;if(P[0]===Q[0]){if(P[1]!==Q[1])return null;slope=sq(P[0]);}else slope=fm(P[1]^Q[1],inv(P[0]^Q[0]));const x=sq(slope)^P[0]^Q[0],y=fm(slope,P[0]^x)^P[1]^1,R=[x,y];if(!on(R))throw Error("group law");return R;};
 const times=(n,P)=>{if(n<0)return times(-n,neg(P));let R=null;for(;n;n>>=1,P=plus(P,P))if(n&1)R=plus(R,P);return R;};
 const tau=(r,P)=>P===null?null:[P[0]^r,P[1]^fm(sq(r),P[0])^omega],ii=P=>tau(1,P),jj=P=>tau(omega,P),kk=P=>ii(jj(P)),A=(abc,P)=>plus(plus(times(abc[0],ii(P)),times(abc[1],jj(P))),times(abc[2],kk(P)));
 if((sq(omega)^omega)!==1)throw Error("F4 embedding");
 for(let x=1;x<1024;x++)if(fm(x,inv(x))!==1)throw Error("field polynomial");
 const labels=new Map([[0,0],[1,1],[omega,2],[omega^1,3]]);
 function table(ell,P,Q){
  if(!on(P)||!on(Q)||times(ell,P)!==null||times(ell,Q)!==null)throw Error("torsion basis");
  const points=Array.from({length:ell},(_,z)=>plus(times(z,P),Q)).concat([P]),seen=new Set(),out=[];
  for(const R of points){let xsum=0;for(let j=1;j<=((ell-1)/2);j++)xsum^=times(j,R)[0];if(!labels.has(xsum))throw Error("sum not F4");out.push(labels.get(xsum));for(let j=1;j<ell;j++){const T=times(j,R);const key=T.join(",");if(seen.has(key))throw Error("non-independent torsion basis");seen.add(key);}}
  if(seen.size!==ell*ell-1)throw Error("torsion cardinality");return{points,labels:out};
 }
 const t11=table(11,[861,95],[860,1006]),As=[[-3,1,-1],[-1,3,-1],[-1,-1,3],[1,1,3]],kernels=As.map(a=>t11.points.map((P,j)=>A(a,P)===null?j:-1).filter(j=>j>=0));
 const t3=table(3,[0,1],[1,237]),kernelU=t3.points.map((P,j)=>A([1,-1,-1],P)===null?j:-1).filter(j=>j>=0);
 if(t11.labels.join(",")!=="0,3,0,1,2,1,3,0,3,2,2,1"||kernels.map(a=>a.join(",")).join(";")!=="6;2;0;8"||t3.labels.join(",")!=="1,2,3,0"||kernelU.join(",")!=="0")throw Error("certificate mismatch");
 return{fieldPolynomial:"t^10+t^3+1",omega,labels11:t11.labels,kernels11:kernels.map(x=>x[0]),labels3:t3.labels,kernelU:kernelU[0],allNonzeroTorsionChecked:[120,8]};
}

function checkQuarticChordProduct(){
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

 const v=A=>add(A[0],div(F(d*d),A[0])),vQ=v(Q),vD=v(D),vS=v(S),kk=div(mul(Q[0],D[0]),S[0]),g0=div(mul(kk,mul(vQ,vD)),vS);
 const cf=prod([[F(0),F(0)],[F(d),F(0)],[F(-d),F(0)]].map(c));
 const Wq=[];for(let ww=0n;ww<p;ww++){if((ww===0n||pow(ww,(p-1n)/2n)===1n)&&pow(mod(ww-4n*d*d),(p-1n)/4n)===p-1n)Wq.push(ww);}
 const PW=x=>prod(Wq.map(w=>sub(x,F(w))));
 const target=div(mul(PW(sq(vQ)),PW(sq(vD))),PW(sq(vS)));
 const answer=mul(div(cf,g0),mul(fp(kk,2n*BigInt(Wq.length)),target));
 check(eq(answer,Am),"quartic grid chord identity");
 const quarticValues=[vQ,vD,vS,kk,g0,cf,target,answer];check(quarticValues.every(x=>x[1]===0n),"base-field values");
 check(Wq.length===17&&quarticValues.map(x=>x[0].toString()).join(",")==="73,114,68,153,120,123,66,113","quartic witness");
 return {q:p.toString(),W:Wq.map(String),degree:Wq.length,vQ:vQ[0].toString(),vD:vD[0].toString(),vS:vS[0].toString(),k:kk[0].toString(),g0:g0[0].toString(),cFinite:cf[0].toString(),threeEvaluationsRatio:target[0].toString(),Aminus:answer[0].toString(),completeGridProduct:Am[0].toString()};
}

console.log(JSON.stringify({smallLevels: checkTrueSmallKernelLabels(), quarticGrid: checkQuarticChordProduct()}, null, 2));
