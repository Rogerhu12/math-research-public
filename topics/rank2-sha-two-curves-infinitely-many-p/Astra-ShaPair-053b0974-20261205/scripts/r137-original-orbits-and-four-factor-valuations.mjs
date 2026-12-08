// Exact checks for R57.137. Run: node r137-original-orbits-and-four-factor-valuations.mjs
const verifyEightRays = function(){
 const rows=[
 ["000",-5,51736474,[[0,-43,179,0],[0,48,-73,0],[7566,2457,6221,12518]],[2,1,0]],
 ["001",-165,3043322,[[0,-43,179,0],[54,-60,-21,-26],[12986,-5715,6505,-3882]],[2,2,3]],
 ["010",-205,3043322,[[0,-43,179,0],[-40,-46,-61,-14],[4356,-7337,-9361,-9912]],[2,3,1]],
 ["011",131,15216610,[[0,169,-73,0],[-40,-46,-61,-14],[7330,11949,-5287,-5850]],[2,3,3]],
 ["100",-58685,15266,[[74,107,129,18],[0,48,-73,0],[-8280,-6057,3439,-11900]],[3,1,1]],
 ["101",610555,898,[[74,107,129,18],[0,-8,87,0],[-4254,-14275,-5655,2198]],[3,1,3]],
 ["110",-745045,898,[[74,107,129,18],[-40,-46,-61,-14],[-380,10611,-1557,-11980]],[3,3,2]],
 ["111",-338365,898,[[74,107,129,18],[40,-46,-61,14],[-4978,-7107,-7031,-11574]],[3,3,3]]
 ];
 const base=[[0,169,-73,0],[0,48,-73,0],[12480,4991,-8833,0]].map(v=>v.map(BigInt));
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],neg=x=>[-x[0],-x[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
 const mat=([a,b,c,e])=>[[[a,b],[c,-e]],[[-c,-e],[a,-b]]];
 const mm=(A,B)=>[[add(mul(A[0][0],B[0][0]),mul(A[0][1],B[1][0])),add(mul(A[0][0],B[0][1]),mul(A[0][1],B[1][1]))],[add(mul(A[1][0],B[0][0]),mul(A[1][1],B[1][0])),add(mul(A[1][0],B[0][1]),mul(A[1][1],B[1][1]))]];
 const adj=A=>[[A[1][1],neg(A[0][1])],[neg(A[1][0]),A[0][0]]],norm=v=>v.reduce((a,b)=>a+b*b,0n),mod=(a,b)=>(a%b+b)%b;
 const pow=(x,n,m)=>{let a=1n;x=mod(x,m);while(n){if(n&1n)a=a*x%m;x=x*x%m;n>>=1n;}return a;};
 let checks=0,residueChecks=0;
 for(const[mask,aa,bb,gs,labels]of rows){const a=BigInt(aa),b=BigInt(bb);if(mod(a,8n)!==3n||mod(b,8n)!==2n)throw Error(mask+" dyadic");
  for(const pp of[5n,17n,449n,3389n]){if(pow(a*a+b*b,(pp-1n)/2n,pp)!==1n)throw Error(mask+" norm square "+pp);residueChecks++;}
  for(let t=0;t<3;t++){const g=base[t],gp=gs[t].map(BigInt),M=norm(g);if(norm(gp)!==M)throw Error(mask+" norm");const raw=mm(mm(mat(gp),mat([-a,-b,0n,0n])),adj(mat(g)));
    const h=[raw[0][0][0],raw[0][0][1],raw[0][1][0],-raw[0][1][1]];
    if(h.some(x=>x%M))throw Error(mask+" nonintegral");
    const v=h.map(x=>x/M),expected=mat(h);
    if(JSON.stringify(raw.map(r=>r.map(x=>x.map(String))))!==JSON.stringify(expected.map(r=>r.map(x=>x.map(String)))))throw Error(mask+" matrix convention");
    if(mod(v[0],4n)!==1n||v.slice(1).some(x=>x%2n))throw Error(mask+" normal form");
    const label=Number(mod(v[1]/2n,2n))^(2*Number(mod(v[2]/2n,2n)))^(3*Number(mod(v[3]/2n,2n)));
    if(label!==labels[t])throw Error(mask+" label "+t+" "+label);
    if(Number(label===3)!==Number(mask[t]))throw Error(mask+" membership");checks++;
  }
 }
 return {integerMatrixCertificates:checks,normSquareChecks:residueChecks,masks:rows.map(r=>r[0]),method:"Direct 2 by 2 Gaussian-integer matrix multiplication"};
};
const verifyFourFactorValuations = function(){
 const abs=x=>x<0n?-x:x;const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b];}return a;};
 const C=(a,b=0n,d=1n)=>{a=BigInt(a);b=BigInt(b);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){a=-a;b=-b;d=-d;}const h=gcd(gcd(a,b),d);return[a/h,b/h,d/h];};
 const add=(x,y)=>C(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]);
 const neg=x=>[-x[0],-x[1],x[2]],sub=(x,y)=>add(x,neg(y));
 const mul=(x,y)=>C(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]);
 const div=(x,y)=>C(y[2]*(x[0]*y[0]+x[1]*y[1]),y[2]*(x[1]*y[0]-x[0]*y[1]),x[2]*(y[0]*y[0]+y[1]*y[1]));
 const sq=x=>mul(x,x),c=n=>C(n);
 const g=z=>{const w=div(neg(z),sub(z,c(1)));
 return mul(div(sub(c(49),mul(c(121),w)),sub(c(25),mul(c(169),w))),div(sub(sq(add(c(25),mul(c(187),w))),mul(c(104*104),w)),sub(sq(add(c(97),mul(c(187),w))),mul(c(40*40),w))));};
 const orbit=r=>{const r2=sq(r),z=div(sq(add(r2,c(1))),mul(mul(c(4),r),sub(r2,c(1))));return mul(g(z),g(neg(z)));};
 const vs=[orbit(C(169,0,73)),orbit(C(48,0,73)),orbit(C(4991,-12480,8833)),C(-35,0,97)];
 const valuation=(n,p)=>{if(n===0n)throw Error("zero value");let v=0;while(n%p===0n){v++;n/=p;}return v;};
 const primes=[101n,197n,17n,7n],table=primes.map(p=>vs.map(([a,b,d])=>valuation(a*a+b*b,p)-2*valuation(d,p)));
 const expected=[[-2,0,0,0],[0,-2,0,0],[0,0,1,0],[0,0,8,2]];
 if(JSON.stringify(table)!==JSON.stringify(expected))throw Error("Unexpected valuation table "+JSON.stringify(table));
 return{rowPrimes:primes.map(Number),valuationTable:table,determinant:8,method:"Exact normalized Gaussian rational arithmetic"};
};
console.log(JSON.stringify({rays:verifyEightRays(),valuations:verifyFourFactorValuations()},null,2));
