// Directed source arms are evaluated by the original interval program.
import {readFileSync, writeFileSync, mkdtempSync, rmSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';

const [measured, original] = process.argv.slice(2,4).map(f=>JSON.parse(readFileSync(f)));
const armProgram=fileURLToPath(new URL(process.argv[4]?'r634_physical_switch_arms.mjs':'r634_additional_complete_exterior_arms.mjs',import.meta.url));
const orders=[[2,4,5,6,7,8,9,11,3,10],[2,3,6,9,8,5,11,12,4,15]];
const index=orders.map((side,e)=>side.map(k=>{
  const i=original.physicalOrders[e].indexOf(k);
  if(i<0||measured.physicalOrders[e][i]!==k)throw Error('physical input order');
  return i;
}));
const S=[],N=[],scales=[S,N];
const temp=mkdtempSync(join(tmpdir(),'r634-actual-arms-'));
try{
 for(let left=0;left<orders[0].length;left+=7){
  const count=Math.min(7,orders[0].length-left),ids=index.map(side=>Array.from({length:7},(_,k)=>side[left+k%count]));
  const input={physicalMiddleLower:original.physicalMiddleLower,physicalOrders:ids.map((side,e)=>side.map(i=>original.physicalOrders[e][i]))};
  for(const key of ['literalMiddle','sourceCosts','nearForcing'])input[key]=original[key].map((rows,e)=>rows.map(row=>ids[e].map(i=>row[i])));
  const f=join(temp,'input.json');writeFileSync(f,JSON.stringify(input));
  const arms=JSON.parse(execFileSync(process.execPath,[armProgram,f,...process.argv.slice(4,5)],{encoding:'utf8'}));
  for(const [e,rows] of arms.entries())for(const [k,row] of rows.slice(0,count).entries()){
   if(row.mode!==orders[e][left+k]||!(row.lowArm>0))throw Error('incomplete physical load');
   scales[e].push(Math.ceil(1e8*(row.lowArm*1.00000000001+1e-15)));
  }
 }
}finally{rmSync(temp,{recursive:true,force:true});}

function lp(A,b,c){
 const m=b.length,n=c.length,k=m+n,w=k+1,tab=Array.from({length:m+1},()=>new Float64Array(w));
 for(let i=0;i<m;i++){tab[i].set(A[i]);tab[i][n+i]=1;tab[i][k]=b[i];}
 for(let j=0;j<n;j++)tab[m][j]=-c[j];
 let z=tab[m];
 for(let iter=0;iter<500;iter++){
  let col=-1,min=-2e-9;for(let j=0;j<k;j++)if(z[j]<min){min=z[j];col=j}
  if(col<0)return {fee:z[k],lambda:Array.from(z.slice(n,k))};
  let row=-1,best=Infinity;for(let i=0;i<m;i++){let a=tab[i][col];if(a>1e-9){let v=tab[i][k]/a;if(v<best-1e-10){best=v;row=i}}}
  if(row<0)return null;
  let pivot=tab[row],v=pivot[col];for(let j=0;j<w;j++)pivot[j]/=v;pivot[col]=1;
  for(let i=0;i<=m;i++){if(i===row)continue;let R=tab[i],t=R[col];if(Math.abs(t)<1e-18)continue;for(let j=0;j<w;j++)R[j]-=t*pivot[j];R[col]=0;}
 }
 return null;
}

const scale=100000000, objectivePad=1e-6, q=200000, precision=10000000000000;
const den=BigInt(scale)*BigInt(precision), maxi=a=>a.reduce((x,y)=>x>y?x:y);
function price(L,U,input,output){
 const n=input.length, b=[...input,...input].map(x=>x/scale),c=output.map(x=>x/scale+objectivePad);
 let greatest=0n;
 for(let m=0;m<(1<<(n-1));m++){
  const K=Array.from({length:2*n},(_,i)=>L[i%n].map((l,j)=>{
   const h=U[i%n][j];return (i<n?1:-1)*((m&(1<<j))?-1:1)*(h+l)-(h-l);
  }));
  const candidate=lp(K.map(row=>row.map(a=>a/q)),b,c);
  if(!candidate)throw Error('dual selection failed');
  const y=candidate.lambda.map(x=>BigInt(Math.ceil(Math.max(0,x)*(1+1e-8)*precision)));
  for(let j=0;j<n;j++){
   let v=0n;for(let i=0;i<2*n;i++)v+=BigInt(K[i][j])*y[i];
   if(v*BigInt(scale)<BigInt(output[j])*BigInt(q)*BigInt(precision))throw Error('rational dual');
  }
  const mass=y.reduce((v,t,i)=>v+t*BigInt(input[i%n]),0n);
  if(mass>greatest)greatest=mass;
 }
 return greatest;
}
function certificate(n,limit){
 const [J,I]=index.map(a=>a.slice(0,n)),a=S.slice(0,n),b=N.slice(0,n);
 const L=I.map(i=>J.map(j=>{const x=measured.lo[i][j];return Math.floor(1e5*(x-2e-10*(1+Math.abs(x))))}));
 const U=I.map(i=>J.map(j=>{const x=measured.hi[i][j];return Math.ceil(1e5*(x+2e-10*(1+Math.abs(x))))}));
 if(L.some((row,i)=>row.some((x,j)=>!Number.isSafeInteger(x)||!Number.isSafeInteger(U[i][j])||x>U[i][j])))throw Error('interval');
 const tr=M=>M[0].map((_,i)=>M.map(row=>row[i])),Lt=tr(L),Ut=tr(U);
 const ones=a.map(()=>scale),squares=v=>v.reduce((x,y)=>x+y*y,0n);
 const coordinate=(lower,upper,input)=>ones.map((_,i)=>price(lower,upper,input,ones.map((x,k)=>k===i?x:0)));
 const chi=price(L,U,b,a),x=coordinate(L,U,b),y=coordinate(Lt,Ut,a);
 const maxRow=maxi(coordinate(L,U,ones)),maxCol=maxi(coordinate(Lt,Ut,ones));
 const [bare,X,Y,fee]=limit.map(BigInt);
 for(const [v,u] of [[maxRow*maxCol,bare],[squares(x),X],[squares(y),Y]]){
  if(v*10n**12n>=u*u*den*den)throw Error('quadratic gate');
 }
 if(chi*10n**6n>=fee*den)throw Error('full return');
 return {dimension:n,denominator:String(den),rawInfinity:String(maxRow),rawOne:String(maxCol),north:x.map(String),south:y.map(String),chi:String(chi)};
}
const limits=process.argv[4]?[[434066,71056940,1030773,142633208],[790411,106896388,1652733,227206090]]:
 [[434066,80194401,1619987,253649307],[790411,120803034,2630457,404783010]];
const solved=[certificate(8,limits[0]),certificate(9,limits[1])];
if(process.argv[4])solved.push(certificate(10,[1254228,164341468,2735201,456748443]));
console.log(JSON.stringify(solved));
