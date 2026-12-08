function checkSymmetricSourceWitness(){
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

 const conjugate=x=>F(x[0],-x[1]), frob=P=>P===null?null:P.map(conjugate), peq=(P,Q)=>P===null?Q===null:Q!==null&&eq(P[0],Q[0])&&eq(P[1],Q[1]);
 const Tplus=[F(d),F(0)], rstar=F(mod(13n*inv(5n))), K0=F(2n*d*d);
 const confirm=(ok,msg)=>{if(!ok)throw Error(msg);};
 const checkk=(r,k)=>confirm(eq(sq(k),mul(K0,div(sub(r,rstar),add(r,rstar)))),"k equation");
 const tx=k=>add(add(sq(k),div(sq(K0),sq(k))),F(1));
 const rO=F(0,34917289),kO=F(203428801,12435004),tO=F(219914090);
 confirm(eq(sq(rO),F(-2)),"O r");checkk(rO,kO);confirm(eq(tx(kO),tO),"O T x");
 const oU=[];
 for(const k of[kO,neg(kO)]){
  const x=add(F(d),k),y=fsqrt(add(mul(sq(x),x),mul(ecoef,x)));
  confirm(y!==null,"O U over k2");const U=[x,y];confirm(on(U),"O U curve");confirm(theta(U)!==null,"O U three-division quotient");oU.push(U.map(a=>a.map(String)));
 }
 const tOy=fsqrt(add(mul(sq(tO),tO),mul(ecoef,tO)));confirm(tOy!==null,"O T over k2");
 const r=F(0,192653722),k=F(184991113,41516058),Tp=[F(136331932),F(0,105694715)],V=[F(1233),F(0,87164718)];
 const Us=[[F(184991332,41516058),F(138400264,199562829)],[F(35027439,178502275),F(185926749,79939141)]];
 const Q=[F(507),F(10296)],X=pn(iP(Q));
 confirm(on(X),"X curve");confirm(eq(sq(r),div(sub(F(d),mul(F(2),X[0])),add(F(d),X[0]))),"minus iQ r");checkk(r,k);
 confirm(eq(mul(k,conjugate(k)),K0),"k norm");
 const predictedV=[sub(F(d),mul(F(2),X[0])),mul(mul(F(2),r),X[1])];
 confirm(peq(V,predictedV)||peq(V,pn(predictedV)),"V lift");
 confirm(eq(tx(k),Tp[0]),"T x");confirm(on(V)&&on(Tp),"V and T curve");confirm(pa(V,frob(V))===null,"V anti-trace");confirm(pa(Tp,frob(Tp))===null,"T anti-trace");
 for(let j=0;j<2;j++){
  const U=Us[j];confirm(eq(U[0],add(F(d),j?neg(k):k)),"U abscissa");confirm(on(U),"U curve");confirm(peq(pa(U,frob(U)),Tplus),"U trace");
  for(const U1 of[U,pn(U),pa(Tplus,U),pa(Tplus,pn(U))])confirm(peq(pa(U1,frob(U1)),Tplus),"U shifted trace");
 }
 return {q:p.toString(),field:"Fq[w]/(w^2-2)",prime,atO:{rSquared:"-2",uThreeQuotientNonzero:[true,true],tPrimeOverFq2:true,U:oU},atMinusIQ:{allCurveEquations:true,originalFibreEquations:true,uTrace:["Tplus","Tplus"],tPrimeTrace:"O",vTrace:"O",kNorm:"95922",dyadicTranslationsChecked:true}};
}

console.log(JSON.stringify(checkSymmetricSourceWitness(), null, 2));
