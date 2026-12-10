// Check every real vertex and the complete complex return on an added pair of cap heights.
import {readFileSync} from 'node:fs';

const scale=100000n, fieldScale=1000000000000n, inverseScale=1000000000n;
const roundUp=(x,s)=>BigInt(Math.ceil((Number(x)*(1+1e-12)+1e-18)*Number(s)));
const dot=(a,b)=>a.reduce((x,y,i)=>x+y*b[i],0n);
const abs=x=>x<0n?-x:x;
const upperQ=(a,b)=>(a+b-1n)/b;
const outer=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
const rowMask=(lo,hi)=>Array.from({length:16},(_,m)=>lo.map((x,i)=>m>>i&1?hi[i]:x));
function det3(v,w,x){
 return v[0]*(w[1]*x[2]-w[2]*x[1])+v[1]*(w[2]*x[0]-w[0]*x[2])+v[2]*(w[0]*x[1]-w[1]*x[0]);
}
function rowCofactor(v,w,x,row){
 return Array.from({length:4},(_,c)=>{
  const drop=a=>a.filter((_,j)=>j!==c);
  const d=det3(drop(v),drop(w),drop(x));return ((row+c)&1)?-d:d;});
}
function exterior(S,N,ids){
 const F=outer(4,(i,j)=>{
  const n=N[ids[1][i]],s=S[ids[0][j]],nL=roundUp(n.lowArm,fieldScale),sL=roundUp(s.lowArm,fieldScale);
  const nH=roundUp(n.restArm,fieldScale),sH=roundUp(s.restArm,fieldScale);
  return upperQ(858n*nL*sL+29000000n*(nH*sL+sH*nL+nH*sH),1000000n*fieldScale);
 });
 const na=ids[1].map(i=>roundUp(N[i].lowArm,fieldScale)),sa=ids[0].map(j=>roundUp(S[j].lowArm,fieldScale));
 const gs=1000000000000000000n;
 const gamma=F.flatMap((row,i)=>row.map((v,j)=>upperQ(v*fieldScale*gs,na[i]*sa[j]))).reduce((a,b)=>a>b?a:b);
 return {F,na,sa,gs,gamma};
}
// Vertices of the 4x4 real box are products of four rows from 16-row lists.
function certify(lo,hi,ext,extra){
 const {F,na,sa,gs,gamma}=ext;
 const dyadic=(x,dir)=>BigInt(dir<0?Math.floor((Number(x)-1e-10*(1+Math.abs(x)))*Number(scale)):
                                     Math.ceil((Number(x)+1e-10*(1+Math.abs(x)))*Number(scale)));
 const rows=lo.map((row,i)=>rowMask(row.map(x=>dyadic(x,-1)),hi[i].map(x=>dyadic(x,1))));
 const cof=Array.from({length:4},(_,skip)=>{
   const r=rows.filter((_,i)=>i!==skip);
   const out=[];for(const a of r[0])for(const b of r[1])for(const c of r[2])out.push(rowCofactor(a,b,c,skip));
   return out;
 });
 const h=outer(4,()=>0n),far={min:null,max:null};
 const col=Array(4).fill(0n),row=Array(4).fill(0n);let peak=0n;
 for(let bits=0;bits<65536;bits++){
  const r=Array.from({length:4},(_,j)=>(bits>>(12-4*j))&15);
  const c=cof.map((tags,j)=>tags[r.filter((_,i)=>i!==j).reduce((a,b)=>16*a+b,0)]);
  const d=dot(rows[0][r[0]],c[0]);
  if(far.min===null||far.min>d)far.min=d;
  if(far.max===null||far.max<d)far.max=d;
  if(far.min<=0n&&far.max>=0n)return {extra,reason:'bare interval contains singular matrix'};
  const denom=abs(d);
  const v=outer(4,(i,j)=>upperQ(abs(c[j][i])*scale*inverseScale,denom));
  for(let i=0;i<4;i++){
   let cc=0n,rr=0n;
   for(let j=0;j<4;j++){
    const a=v[i][j];
    if(h[i][j]<a)h[i][j]=a;
    cc+=a*na[j];rr+=sa[j]*v[j][i];
   }
   if(col[i]<cc)col[i]=cc;
   if(row[i]<rr)row[i]=rr;
  }
  const trial=v.reduce((a,w,i)=>a+sa[i]*dot(w,na),0n);
  if(trial>peak)peak=trial;
 }
 const U=h.map(r=>r.map(x=>Number(x)/Number(inverseScale)));
 const G=outer(4,(i,j)=>U[i].reduce((a,u,k)=>a+u*Number(F[k][j])/Number(fieldScale),0));
 // Construct an entrywise supersolution; the test below is integral and exact.
 const candidate=(damp)=>{
  let H=U.map(row=>row.slice());
  for(let it=0;it<600;it++){
   const A=outer(4,(i,j)=>U[i][j]*(1+damp)+G[i].reduce((a,g,k)=>a+g*H[k][j],0)+damp*1e-9);
   if(A.some(r=>r.some(x=>!Number.isFinite(x)||x>1e8)))return null;
   const eps=Math.max(...A.flat().map((v,i)=>Math.abs(v-H.flat()[i])));H=A;
   if(eps<1e-10)break;
  }
  const Z=H.map(r=>r.map(x=>roundUp(x,inverseScale)));
  const id=fieldScale*inverseScale;let good=true;
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let p=h[i][j]*id;
   for(let k=0;k<4;k++)for(let l=0;l<4;l++)p+=h[i][k]*F[k][l]*Z[l][j];
   if(Z[i][j]*id<=p)good=false;
  }
  return good?Z:null;
 };
 const gap=gs*inverseScale*fieldScale**2n-gamma*peak;
 const ratio=Number(gamma*peak)/Number(gs*inverseScale*fieldScale**2n);
 const uniformZ=candidate(1e-6)||candidate(1e-4);
 const rankZ=gap>0n?outer(4,(i,j)=>h[i][j]+upperQ(gamma*col[i]*row[j],gap)):null;
 if(!uniformZ&&!rankZ)return {extra,reason:'positive feedback comparison did not close',bareInv:U,vertexReturnUpper:ratio};
 const Z=outer(4,(i,j)=>!rankZ?uniformZ[i][j]:!uniformZ?rankZ[i][j]:(rankZ[i][j]<uniformZ[i][j]?rankZ[i][j]:uniformZ[i][j]));
 const full=Math.sqrt(Z.flat().reduce((v,x)=>v+(Number(x)/Number(inverseScale))**2,0))*(1+1e-10)+1e-12;
 const r={extra,vertices:65536,detLower:String(far.min),detUpper:String(far.max),
   vertexReturnUpper:ratio,bareEntrywiseInverse:U,feedback:F.map(row=>row.map(x=>Number(x)/Number(fieldScale))),
   fullInverseEntrywise:Z.map(row=>row.map(x=>Number(x)/Number(inverseScale))),fullInverseFrobenius:full};
 return r;
}
function addInverseArms(cert,S,N,ids){
 if(!cert.fullInverseEntrywise)return cert;
 const Up=x=>roundUp(x,fieldScale);
 const hypot=a=>Math.sqrt(a.reduce((v,x)=>v+x*x,0))*(1+1e-10)+1e-30;
 const gain=Math.sqrt((50/3)*(1/680+.016505**2/20))*(1+1e-10),t=28.868;
 const side=(arr,which)=>gain*hypot(ids[which].map(i=>arr[i].lowArm))+t*hypot(ids[which].map(i=>arr[i].restArm))+1e-25;
 const a=cert.fullInverseFrobenius,n=side(N,1),s=side(S,0),d=t+s*a*n;
 const weak=hypot([a,a*n,a*s,d]);
 const shifted=(u,v)=>hypot([a,a*u,7.727839*a*v+1e-180,7.727839*d+39.093+1e-180]);
 return {...cert,restrictedArms:[s,n],weakWhole:weak,shiftedFourth:[shifted(n,s),shifted(s,n)]};
}
const report=JSON.parse(readFileSync(process.argv[2])),arms=JSON.parse(readFileSync(process.argv[3]));
const S=arms[0],N=arms[1],all=[];
for(let n=3;n<7;n++)for(let s=3;s<7;s++){
 const inds=[[0,1,2,s],[0,1,2,n]],extra=[N[n].mode,S[s].mode];
 const A=inds[1].map(i=>inds[0].map(j=>report.lo[i][j]));
 const B=inds[1].map(i=>inds[0].map(j=>report.hi[i][j]));
 all.push(addInverseArms(certify(A,B,exterior(S,N,inds),extra),S,N,inds));
}
console.log(JSON.stringify(all));
