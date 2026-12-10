// Whole real interval blocks with the complete complex exterior return.
import {readFileSync} from 'node:fs';

const B=100000n,H=1000000000n,D=1000000000000n;
const mag=x=>x<0n?-x:x;
const max=(a,b)=>a>b?a:b;
const up=(a,b)=>(a+b-1n)/b;
const dot=(a,b)=>a.reduce((x,y,i)=>x+y*b[i],0n);
const sum=a=>a.reduce((v,t)=>v+t,0n);
const make=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
const high=x=>BigInt(Math.ceil((Number(x)*(1+1e-12)+1e-25)*Number(D)));
function adj(A){
 const n=A.length, m=A.map((r,i)=>[...r,...r.map((_,j)=>i===j?1n:0n)]);
 let den=1n,sgn=1n;
 for(let k=0;k<n;k++){
  if(m[k][k]===0n){
   const i=m.findIndex((r,i)=>i>k&&r[k]!==0n);
   if(i<0)return null;
   [m[k],m[i]]=[m[i],m[k]];sgn=-sgn;
  }
  const p=m[k][k];
  for(let i=0;i<n;i++)if(i!==k){
   const w=m[i][k];
   for(let j=0;j<2*n;j++)if(j!==k)m[i][j]=(p*m[i][j]-w*m[k][j])/den;
   m[i][k]=0n;
  }
  den=p;
 }
 return {det:sgn*den,d:mag(den),num:m.map(r=>r.slice(n).map(x=>den<0n?-x:x))};
}
function subsets(n,k){
 const out=[];
 for(let b=0;b<2**n;b++){const a=[];for(let j=0;j<n;j++)if(b>>j&1)a.push(j);if(a.length===k)out.push(a);}
 return out;
}
function group(lo,hi,arms,J,I){
 const n=I.length, low=make(n,(i,j)=>BigInt(Math.floor(1e5*(lo[I[i]][J[j]]-1e-10*(1+Math.abs(lo[I[i]][J[j]]))))));
 const hgh=make(n,(i,j)=>BigInt(Math.ceil(1e5*(hi[I[i]][J[j]]+1e-10*(1+Math.abs(hi[I[i]][J[j]]))))));
 const S=J.map(j=>high(arms[0][j].lowArm)),N=I.map(i=>high(arms[1][i].lowArm));
 const T=J.map(j=>high(arms[0][j].restArm)),U=I.map(i=>high(arms[1][i].restArm));
 // Field and pressure tails are retained on both sides, including tail x tail.
 const ng=10n**18n;
 let gamma=0n;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  const a=N[i]*S[j],b=U[i]*S[j]+N[i]*T[j]+U[i]*T[j];
  gamma=max(gamma,up(ng*(858n*a+29000000n*b),1000000n*a));
 }
 const col=Array(n).fill(0n),row=Array(n).fill(0n),individual=make(n,()=>0n);
 let sign=0n,minDet=null,maxDet=null,realPrice=0n,bareSquared=0n;
 for(let y=0;y<1<<(n-1);y++)for(let z=0;z<1<<n;z++){
  const a=make(n,(i,j)=>((y>>i^z>>j)&1)?hgh[i][j]:low[i][j]);
  const M=adj(a);
  if(M===null||sign*M.det<0n)return {gate:'bare'};
  sign=M.det<0n?-1n:1n;
  minDet=minDet===null||M.det<minDet?M.det:minDet;
  maxDet=maxDet===null||M.det>maxDet?M.det:maxDet;
  const V=M.num.map(r=>r.map(x=>(x<0n?-1n:1n)*up(mag(x)*B*H,M.d)));
  bareSquared=max(bareSquared,V.flat().reduce((v,x)=>v+x*x,0n));
  for(let i=0;i<n;i++){
   let c=0n,r=0n;
   for(let j=0;j<n;j++){
    const v=mag(V[i][j]);
    individual[i][j]=max(individual[i][j],v);c+=v*N[j];r+=S[j]*mag(V[j][i]);
   }
   col[i]=max(col[i],c);row[i]=max(row[i],r);
  }
  // Signed componentwise rounding has error <=1/H. Gray ordering changes
  // just one choice of the real right-hand side in the weighted cube.
  const w=V.map(r=>dot(r,N));let prev=0;
  for(let k=0;k<1<<(n-1);k++){
   const g=k^(k>>1);
   if(k){const ch=g^prev,j=31-Math.clz32(ch),a=(g&ch)?-2n:2n;
    for(let i=0;i<n;i++)w[i]+=a*V[i][j]*N[j];}
   realPrice=max(realPrice,dot(w.map(mag),S));prev=g;
  }
 }
 const cap=[dot(S,col),dot(N,row),up(11n*(realPrice+sum(S)*sum(N)),7n)].reduce((a,b)=>a<b?a:b);
 const unit=ng*H*D**2n,gap=unit-gamma*cap;
 const ratio=Number(gamma*cap)/Number(unit);
 if(gap<=0n)return {gate:'return',ratio};
 const bound=make(n,(i,j)=>individual[i][j]+up(gamma*col[i]*row[j],gap));
 const full2=bound.flat().reduce((v,x)=>v+x*x,0n);
 const hyp=a=>Math.sqrt(a.reduce((v,x)=>v+x*x,0))*(1+1e-10)+1e-30;
 const bare=Math.sqrt(Number(bareSquared))/Number(H)*(1+1e-10);
 const correction=Number(gamma)/Number(gap)*hyp(col.map(Number))*hyp(row.map(Number))/Number(H);
 const full=Math.min(Math.sqrt(Number(full2))/Number(H),bare+correction)*(1+1e-9)+1e-12;
 const gain=Math.sqrt((50/3)*(1/680+.016505**2/20))*(1+1e-10),t=28.868;
 const p=gain*hyp(S.map(x=>Number(x)/Number(D)))+t*hyp(T.map(x=>Number(x)/Number(D)));
 const q=gain*hyp(N.map(x=>Number(x)/Number(D)))+t*hyp(U.map(x=>Number(x)/Number(D)));
 const v=t+p*full*q;
 const shift=(a,b)=>hyp([full,full*a,7.727839*full*b+1e-180,7.727839*v+39.093+1e-180]);
 return {gate:'complete',count:1<<(2*n-1),detNumerators:[String(minDet),String(maxDet)],
  detDenominator:String(B**BigInt(n)),ratio,bareInverse:bare,fullInverse:full,
  weak:hyp([full,full*p,full*q,v]),shifted:[shift(q,p),shift(p,q)]};
}
function analyze(report,arms){
 const results=[];
 for(let n=7;n>=4;n--){
  const sets=subsets(7,n);let tests=0,mixed=0,ok=0,best=null;
  for(const I of sets)for(const J of sets){
   const r=group(report.lo,report.hi,arms,J,I);tests++;
   if(r.gate==='bare')continue;
   mixed++;
   if(r.gate==='complete'){ok++;
    if(!best||r.fullInverse<best.fullInverse)best={...r,
      north:I.map(i=>arms[1][i].mode),south:J.map(j=>arms[0][j].mode)};}
  }
  results.push({dimension:n,tests,barePassed:mixed,completePassed:ok,best});
  if(best)break;
 }
 return results;
}
const report=JSON.parse(readFileSync(process.argv[2])),arms=JSON.parse(readFileSync(process.argv[3]));
console.log(JSON.stringify(analyze(report,arms)));
