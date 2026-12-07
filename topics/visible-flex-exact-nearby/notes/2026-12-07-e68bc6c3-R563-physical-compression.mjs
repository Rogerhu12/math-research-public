import {readFileSync} from 'node:fs';
import {S,ceil,div,rt,sq,dec,mul,lnPrice} from './2026-12-07-e68bc6c3-R558-matched-compression.mjs';
import {projectedFieldRows,projectedBilinear} from './2026-12-07-e68bc6c3-R563-complete-physical-block.mjs';
import {data} from './2026-12-07-e68bc6c3-R558-finite-material-reference-margin.mjs';

function preconditionedRows(data,orders,gram,central,DS,DN,CS,CN,T){
 const n=orders.length, scale=BigInt(data.scale),which=orders.map(k=>data.orders.indexOf(k));
 const P=orders.map(k=>k===10||k===13), indices=[10,13].map(k=>orders.indexOf(k));
 if(indices.includes(-1)||which.includes(-1)||new Set(orders).size!==n)throw Error('incident indices');
 const abs=x=>x<0n?-x:x,max=(x,y)=>x>y?x:y,blocks=[],zero=()=>Array.from({length:n},()=>Array(n).fill(0n));
 const cov=gram.map(g=>{
  if(g.scale!==1e10||!(g.radiusPico>0&&g.radiusPico<=52))throw Error('Gram scale');
  const C=Array.from({length:17},()=>Array(17).fill(0n));let k=0;
  for(let i=0;i<17;i++)for(let j=i;j<17;j++)C[j][i]=C[i][j]=BigInt(g.upperTriangle[k++]);
  return which.map(i=>which.map(j=>C[i][j]));
 });
 const diags=orders.map((_,j)=>rt(ceil((100n*abs(cov[0][j][j])+BigInt(gram[0].radiusPico))*S,1000000000000n)));
 let sign=0n;const Gmax=zero();
 for(let v=0;v<16;v++){
   const m=which.map(i=>which.map(j=>BigInt(data.matrix[i][j])));
   data.capCorners.forEach((p,k)=>m[indices[k>>1]][indices[k&1]]=BigInt(p[(v>>k)&1]));
   const a=m.map((r,i)=>r.concat(m.map((_,j)=>i===j?1n:0n)));let d=1n;
   for(let k=0;k<n;k++){
     const beta=a[k][k];if(!beta)throw Error('Bareiss zero pivot');
     for(let i=0;i<n;i++)if(i!==k){
       const f=a[i][k];for(let j=0;j<2*n;j++)if(j!==k){const x=beta*a[i][j]-f*a[k][j];if(x%d)throw Error('Bareiss division');a[i][j]=x/d}
       a[i][k]=0n;
     }d=beta;
   }
   if(!d||(v&&sign*d<=0n))throw Error('determinant orientation');
   sign=d>0n?1n:-1n;
   for(let i=0;i<n;i++)for(let j=0;j<n;j++){
     let z=0n;for(let k=0;k<n;k++)z+=m[i][k]*a[k][n+j];
     if(z!==(i===j?d:0n))throw Error('inverse product');
   }
   const D=abs(d),U=a.map(r=>r.slice(n).map(x=>x*scale*sign)),G=U.map((r,i)=>r.map((x,j)=>{
     const a=ceil(abs(x)*S,D);Gmax[i][j]=max(Gmax[i][j],a);return a;
   }));
   const E=zero();
   for(let i=0;i<n;i++)for(const core of [false,true]){
     const active=orders.map((_,k)=>!(core&&P[k]));
     let denS=0n,errS=0n,rowsum=0n,quad=0n;
     for(let k=0;k<n;k++)if(active[k]){
       denS+=mul(G[i][k],DS[k]);errS+=mul(G[i][k],CS[k]);rowsum+=abs(U[i][k]);
       for(let l=0;l<n;l++)if(active[l])quad+=U[i][k]*U[i][l]*cov[1][k][l];
     }
     const signedHeight=rt(ceil((100n*abs(quad)+BigInt(gram[1].radiusPico)*rowsum*rowsum)*S,1000000000000n*D*D));
     for(let j=0;j<n;j++)if(P[j]===core){
       let body=0n;for(let k=0;k<n;k++)if(active[k])body+=mul(G[i][k],central[k][j]);
       E[i][j]=body+mul(denS,diags[j]+CN[j]+mul(T,DN[j]))+mul(signedHeight+errS,DN[j]);
     }
   }
   blocks.push(E);
 }
 const F=blocks.map(B=>B.map(r=>r.map(lnPrice)));let w=orders.map(()=>1);
 for(let k=0;k<96;k++){const t=w.map((_,i)=>Math.max(...F.map(B=>B[i].reduce((a,b,j)=>a+b*w[j],0))));const m=Math.max(...t);w=t.map(x=>x/m);}
 const weights=w.map(x=>BigInt(Math.max(1,Math.ceil(1e9*x)))*S/1000000000n);
 const product=v=>orders.map((_,i)=>blocks.reduce((a,B)=>max(a,B[i].reduce((u,b,j)=>u+mul(b,v[j]),0n)),0n));
 const radius=product(weights).reduce((m,v,i)=>max(m,div(v,weights[i])),0n);
 let inverseNorm=null;
 if(radius<S){
   let tail=S;for(let k=0;k<64;k++)tail=mul(tail,radius);
   tail=div(tail,S-radius);let frob=0n,one=0n;
   const rows=orders.map(()=>0n);
   for(let j=0;j<n;j++){
     let t=Gmax.map(r=>r[j]),s=orders.map(()=>0n);
     const unit=t.reduce((y,g,i)=>max(y,div(g,weights[i])),0n);
     for(let k=0;k<64;k++){s=s.map((v,i)=>v+t[i]);t=product(t);}
     let c=0n;for(let i=0;i<n;i++){const r=s[i]+mul(weights[i],mul(unit,tail));rows[i]+=r;c+=r;frob+=sq(r);}
     one=max(one,c);
   }
   const inf=rows.reduce(max,0n),schur=mul(one,inf);
   inverseNorm=lnPrice(rt(frob<schur?frob:schur));
 }
 return {orders,radius:lnPrice(radius),inverseNorm,weights:weights.map(lnPrice)};
}
function compare(input,ext,fees,fixed,olderCap,supplement) {
 const orders=supplement.orders;
 const indexed=new Map([...input.waves,...ext.waves,...ext.fifteen.rows,...supplement.replacements].map(row=>[row[0]+':'+row[1],row]));
 const half=new Map();
 for(const [side,j,cubic,quartic,milli] of supplement.half){
  const key=side+':'+j,row=indexed.get(key);
  if(!row||row[2]!==cubic||((row[8]??null)!==quartic)||milli.length!==10)throw Error('physical half-wave identity');
  half.set(key,{cubic,quartic,half:[milli.slice(0,5),milli.slice(5)].map(r=>r.map(k=>k/1000))});
 }
 const cap=olderCap.map((c,s)=>({rows:[...c.rows,...supplement.cap[s].map(([order,k])=>({order,complete:k/1e9}))]}));
 const nums=fixed.incident.halves.map((o,s)=>({rows:[...o.rows,...supplement.cap[s].map(([j])=>{
  const row=indexed.get(s+':'+j);
  if(row&&row[3][3]+.00001>33)throw Error('frozen momentum upper bound');
  return {j,movement:0,momentum:33};
 })]}));
 const waves=projectedFieldRows({waves:[...indexed.values()]},fees,fixed.alignment,cap,nums,orders,half);
 const corner=fixed.result.rows.map(a=>a.entryNano),v={...data,capCorners:corner.map(([lo,hi])=>[Math.floor(lo/10),Math.ceil(hi/10)])};
 const g=(s,k)=>orders.map(j=>waves.get(s+':'+j)[k]);
 const core=j=>j===10||j===13;
 const B=orders.map(i=>orders.map(j=>{
  if(core(i)&&core(j))return 0n;
  const q=projectedBilinear(waves.get('0:'+i),waves.get('1:'+j));
  return q.nominal+q.action+q.quadratic+dec('.0000001');
 }));
 return preconditionedRows(v,orders,ext.gram,B,g(0,'delta'),g(1,'delta'),g(0,'tested'),g(1,'tested'),dec('111.477129'));
}
function extendLedger(base,next){
 const key=r=>r[0]+':'+r[1];
 const merged=(a,b)=>[...new Map([...a,...b].map(r=>[key(r),r])).values()];
 return {...base,orders:[...base.orders,next.order].sort((a,b)=>a-b),cap:base.cap.map((r,s)=>[...r,...next.cap[s]]),
    replacements:merged(base.replacements,next.replacements),half:merged(base.half.filter(r=>!next.dropHalf.includes(key(r))),next.half),upper:next.upper};
}
export {preconditionedRows,compare,extendLedger};
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href){
 const read=s=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-'+s+'.json',import.meta.url),'utf8'));
 const base=read('R563-physical-compression-receipt');
 let ledger=base;
 for(const next of base.extensions??[])if(!process.argv.includes('--first-fifteen')) ledger=extendLedger(ledger,next);
 const result=compare(read('R558-matched-compression-input'),read('R558-fourteen-mode-physical-compression'),
    read('R556-weighted-hamiltonian-receipt').tables,read('R563-complete-physical-block-receipt'),read('R556-localized-raw-conormals-receipt').ends,ledger);
 if(!(result.radius<ledger.upper[0]&&result.inverseNorm>0&&result.inverseNorm<ledger.upper[1]))throw Error('comparison bound');
 console.log(JSON.stringify(result));
}