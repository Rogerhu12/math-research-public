// Whole real interval blocks with the complete complex exterior return.
import {mkdtempSync, readFileSync, rmSync, writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';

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
function group(lo,hi,arms,J,I){
 const n=I.length, low=make(n,(i,j)=>BigInt(Math.floor(1e5*(lo[I[i]][J[j]]-1e-10*(1+Math.abs(lo[I[i]][J[j]]))))));
 const hgh=make(n,(i,j)=>BigInt(Math.ceil(1e5*(hi[I[i]][J[j]]+1e-10*(1+Math.abs(hi[I[i]][J[j]]))))));
 const S=J.map(j=>high(arms[0][j].lowArm)),N=I.map(i=>high(arms[1][i].lowArm));
 let w2=0n,w2t=0n;const col=Array(n).fill(0n),row=Array(n).fill(0n),individual=make(n,()=>0n);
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
  const w=V.map(r=>dot(r,N)),ww=V.map((_,j)=>dot(V.map(r=>r[j]),S));let prev=0;
  for(let k=0;k<1<<(n-1);k++){
   const g=k^(k>>1);
   if(k){const ch=g^prev,j=31-Math.clz32(ch),a=(g&ch)?-2n:2n;
    for(let i=0;i<n;i++){w[i]+=a*V[i][j]*N[j];ww[i]+=a*V[j][i]*S[j];}}
   w2=max(w2,dot(w,w));w2t=max(w2t,dot(ww,ww));realPrice=max(realPrice,dot(w.map(mag),S));prev=g;
  }
 }
 const cap=[dot(S,col),dot(N,row),up(11n*(realPrice+sum(S)*sum(N)),7n)].reduce((a,b)=>a<b?a:b);
 const lim=(x,u)=>up(x,u);
 const ceilMillion=(a,b)=>String(lim(1000000n*a,b));
 const G=H*D;const XX=dot(col,col),YY=dot(row,row);
 const result={realX2:String(w2),realY2:String(w2t),realZ:String(realPrice+sum(S)*sum(N)),bareSquaredNumerator:String(bareSquared),bareSquaredDenominator:String(H*H),
   xSquaredNumerator:String(XX),ySquaredNumerator:String(YY),XYsquaredDenominator:String(G*G),
   complexPolydiskNumerator:String(cap),complexPolydiskDenominator:String(H*D**2n),
   complexPolydiskUpperMillionths:ceilMillion(cap,H*D**2n),count:1<<(2*n-1),
   determinantNumeratorLimits:[String(minDet),String(maxDet)],determinantDenominator:String(B**BigInt(n))};
 return result;
}
const report=JSON.parse(readFileSync(process.argv[2])),arms=JSON.parse(readFileSync(process.argv[3]));
// With "seven", argv[3] is the complete original positive-cap input for all 15 arms.
if(process.argv[4]==='seven'){
 const raw=arms,orders=[[2,4,5,6,7,8,10],[2,3,6,9,8,5,12]];
 const locate=(all)=>orders.map((side,e)=>side.map(j=>{
  const i=all[e].indexOf(j);
  if(i<0||all[e].lastIndexOf(j)!==i)throw Error('missing or repeated input order');
  return i;
 }));
 const sel=locate(raw.physicalOrders),[J,I]=locate(report.physicalOrders);
 const input={physicalOrders:orders,physicalMiddleLower:raw.physicalMiddleLower};
 for(const key of ['sourceCosts','nearForcing','literalMiddle']){
  input[key]=raw[key].map((side,e)=>side.map(row=>sel[e].map(i=>row[i])));
 }
 const dir=mkdtempSync(join(tmpdir(),'seven-cap-arms-'));
 try{
  const filename=join(dir,'inputs.json');
  writeFileSync(filename,JSON.stringify(input));
  const reader=fileURLToPath(new URL('r634_additional_complete_exterior_arms.mjs',import.meta.url));
  const selected=JSON.parse(execFileSync(process.execPath,[reader,filename],{encoding:'utf8'}));
  const take=matrix=>I.map(i=>J.map(j=>matrix[i][j]));
  const ix=orders[0].map((_,i)=>i);
  const v=group(take(report.lo),take(report.hi),selected,ix,ix);
  if(v.gate||v.count!==8192)throw Error('seven-wave vertex gate');
  const bound=(sq,limit,prices)=>BigInt(sq)*1000000n**2n <
   (limit*H*D-1000000n*7n*sum(prices.map(x=>high(x.lowArm))))**2n;
  if(BigInt(v.bareSquaredNumerator)*1000000n**2n>=513321n**2n*H**2n||
     !bound(v.realX2,95557826n,selected[1])||!bound(v.realY2,2076713n,selected[0])||
     BigInt(v.realZ)*1000000n>=429500076n*H*D**2n)throw Error('seven-wave return');
  console.log(JSON.stringify({orders,arms:selected.map(side=>side.map(x=>x.lowArm)),...v}));
 }finally{rmSync(dir,{recursive:true,force:true});}
 process.exit(0);
}
const pairs=[
 [['2','4','5','6','7','9'],['2','3','6','9','8','5'],[1.183043,281.25366,6.05014,1208.023275]]];
for(const [S,N,upper] of pairs){
 const J=S.map(s=>report.physicalOrders[0].indexOf(Number(s))),I=N.map(s=>report.physicalOrders[1].indexOf(Number(s)));
 const v=group(report.lo,report.hi,arms,J,I);if(v.gate)throw Error(v.gate);
 const n=upper.map(x=>BigInt(Math.round(x*1e6)));
 const den=BigInt(v.XYsquaredDenominator),sq=1000000n**2n;
 const ok=BigInt(v.bareSquaredNumerator)*sq<n[0]**2n*BigInt(v.bareSquaredDenominator)
     &&BigInt(v.xSquaredNumerator)*sq<n[1]**2n*den&&BigInt(v.ySquaredNumerator)*sq<n[2]**2n*den
     &&BigInt(v.complexPolydiskNumerator)*1000000n<n[3]*BigInt(v.complexPolydiskDenominator);
 const X=224445999n,Y=4942999n;
 // Each matrix coefficient is moved by less than 1/H, all dimensions <=6.
 const allowanceX=6n*sum(I.map(i=>high(arms[1][i].lowArm)));
 const allowanceY=6n*sum(J.map(j=>high(arms[0][j].lowArm)));
 if (BigInt(v.realX2)>=(X*H*D/1000000n-allowanceX)**2n ||
     BigInt(v.realY2)>=(Y*H*D/1000000n-allowanceY)**2n ||
     BigInt(v.realZ)*100n>=89521n*H*D**2n)throw Error('real cube bound');
 if(!ok)throw Error('insufficient published price');
 console.log(JSON.stringify({south:S.map(Number),north:N.map(Number),upper,...v}));
}
