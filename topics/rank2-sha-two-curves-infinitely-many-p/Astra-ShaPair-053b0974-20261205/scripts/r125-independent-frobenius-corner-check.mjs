function checkFrobCornerWitness(){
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
 const P=[F(-144),F(1980)],Q=[F(507),F(10296)],Xs=[pa(P,Q),pa(P,pn(Q)),pa(P,iP(Q)),pa(P,pn(iP(Q)))];
 const rvec=[F(164393348),F(213943210),F(0,168190323),F(176089488)],kvec=[F(53566903),F(0,69525976),F(1650339,28888324),F(0,171972072)];
 const oldSigns=[[17,44537],[97,54409],[17,97,35753],[5,17,521,929],[5,17,97],[97,109,4441],[5,113],[5,17,180097],[17,109,881],[622129],[233,3929],[113,5009]].map(a=>Number(pow(a.reduce((r,x)=>mod(r*BigInt(x)),2n),(p-1n)/2n)===p-1n?-1:1));if(oldSigns.some(v=>v!==-1))throw Error('old sign');const tXs=[59306385n,195491312n,47674701n,53157257n];const rows=[];
 for(let j=0;j<4;j++){const X=Xs[j],r=rvec[j],k=kvec[j];if(!eq(sq(r),div(sub(F(d),mul(F(2),X[0])),add(F(d),X[0]))))throw Error("r eq");if(!eq(sq(k),mul(F(2n*d*d),div(sub(r,F(mod(13n*inv(5n)))) ,add(r,F(mod(13n*inv(5n))))))))throw Error("k eq");
  const V=[sub(F(d),mul(F(2),X[0])),mul(mul(F(2),r),X[1])];if(!on(V))throw Error("V off curve");const mask=[];
  for(const kk of[k,neg(k)]){const x=add(F(d),kk),y=fsqrt(add(mul(sq(x),x),mul(ecoef,x)));if(y===null)throw Error("U not Fq2");const U=[x,y];mask.push((theta(U)!==null?1:0)+(theta(V)!==null?2:0));}
  const tx=add(add(sq(k),div(F(4n*d*d*d*d),sq(k))),F(1));if(!eq(tx,F(tXs[j]))||[F(0),F(d),F(-d)].some(v=>eq(tx,v)))throw Error('Tprime');if([F(0),F(1),F(-1),F(mod(13n*inv(5n))),F(mod(-13n*inv(5n)))].some(v=>eq(r,v)))throw Error('R branch');rows.push({x:X[0].map(String),r:r.map(String),k:k.map(String),masks:mask});
 }
 return {prime,oldSigns,tPrimeXs:tXs.map(String),field:"Fq[w]/(w^2-2)",q:p.toString(),rows};
}

console.log(JSON.stringify(checkFrobCornerWitness(), null, 2));
