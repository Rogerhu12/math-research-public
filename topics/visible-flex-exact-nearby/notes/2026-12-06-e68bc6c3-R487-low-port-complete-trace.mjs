export function completePhysicalTraceBudget(c) {
 if(c.length>129||!c.length||c.some(x=>!Number.isFinite(x)))throw Error("expected a finite Mobius cosine trace of degree at most 128");
 const Mdegree=c.length-1;
 const S=1n<<1074n,N=560,a=0.43,view=new DataView(new ArrayBuffer(8));
 function dy(x){view.setFloat64(0,x);const t=view.getBigUint64(0),e=Number((t>>52n)&2047n),n=(t&((1n<<52n)-1n))+(e?1n<<52n:0n),shift=(e||1)-1075+1074,sg=t>>63n?-1n:1n;if(shift<0 && (n% (1n<<BigInt(-shift))))throw Error('insufficient dyadic precision');return sg*(shift>=0?n<<BigInt(shift):n>>BigInt(-shift));}
 const A=dy(a),abs=n=>n<0n?-n:n;
 const co=Array.from(c,dy);let L=Array(N+1).fill(0n),P=Array(N+1).fill(0n);P[0]=S;
 for(let j=0;j<=Mdegree;j++){
  for(let k=0;k<=N;k++)L[k]+=(P[k]*co[j])/S;
  const G=Array(N+1).fill(0n);for(let k=0;k<=N;k++)G[k]=(k?P[k-1]:0n)+A*((k?G[k-1]:0n)-P[k])/S;P=G;
 }
 // Multiplication errors obey e_new <= ((1+a)e_old+1/S)/(1-a) in sup norm.
 let err=0n,obs=0n;for(let j=0;j<=Mdegree;j++){obs+=1n+(abs(co[j])*err+S-1n)/S;err=(143n*err+100n+56n)/57n;}
 const pow=(n,d,k)=>((n**BigInt(k))*S+d**BigInt(k)-1n)/d**BigInt(k);
 // Cauchy R=7/5, max |(z-a)/(1-az)|<2.44. Remove j=0 from the bound.
 let M=0n;for(let j=1;j<=Mdegree;j++)M+=(abs(co[j])*pow(244n,100n,j)+S-1n)/S;
 // tail sum n²(1.01/R)^j bounded by first term / (1−.74) at j>=561.
 const tail=(M*pow(101n,140n,N+1)*BigInt(9*(N+1)**2)*100n+26n*S-1n)/(26n*S);
 let U=tail;for(let j=1;j<=N;j++){const n=3*j;U+=((abs(L[j])+obs)*BigInt(n*(10000*n-9997))*pow(101n,100n,j)+10000n*S-1n)/(10000n*S);}
 const small=x=>Number(x>>674n)/2**400,up=x=>small(x)+Math.abs(small(x))*4e-15+1e-110,down=x=>small(x)-Math.abs(small(x))*4e-15-1e-110;
 return {degree:Mdegree,physicalMeanEnclosure:[down(L[0]-obs),up(L[0]+obs)],weightedUpper:up(U),rawCos3:small(L[1]),weightedTail:up(tail),commonFixedPointError:up(obs)};
}

export function priceFinalPolarTraces(state){if(state.warp!==.43)throw Error('wrong Mobius warp');const e=state.degree+1;return {degree:state.degree,eta:state.gamma,lambdaMetric:state.lambda_metric??0,ends:[state.Z[0],state.Z.at(-1)].map(row=>completePhysicalTraceBudget(row.slice(0,e)))};}
