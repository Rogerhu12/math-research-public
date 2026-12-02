'use strict';
// Pivot all rows involving the current node. Propagate its remaining left constraints to the next node.
function structuredSolve(cells,K,bcs,rhss) {
 const d=2*K+1, left=K+1, cols=rhss[0].length, width=2*d+cols;
 if(rhss.length!==(cells.length+1)*d || (bcs && bcs.length<left)) throw Error('Inconsistent shoulder system dimensions.');
 let carry=Array.from({length:left},()=>new Float64Array(width));
 for(let j=0;j<left;j++){const row=carry[j];if(!bcs)row[K+j]=1;else if(j<K)row[j]=1;else for(let k=0;k<left;k++)row[K+k]=bcs[k];row.set(rhss[j],2*d)}
 const factors=[];
 for(let j=0;j<=cells.length;j++){
   const last=j===cells.length,n=last?K:d,rows=carry;
   for(let i=0;i<n;i++){const row=new Float64Array(width);
     if(last)row[K+1+i]=1;
     else{row.set(cells[j][0].subarray(i*d,(i+1)*d),0);row.set(cells[j][1].subarray(i*d,(i+1)*d),d)}
     row.set(rhss[left+j*d+i],2*d);rows.push(row)}
   for(let k=0;k<d;k++){let best=k;for(let i=k+1;i<rows.length;i++)if(Math.abs(rows[i][k])>Math.abs(rows[best][k]))best=i;
     if(Math.abs(rows[best][k])<1e-15)throw Error('Singular structured shoulder row '+j+'/'+k);
     [rows[k],rows[best]]=[rows[best],rows[k]];const p=rows[k];
     for(let i=k+1;i<rows.length;i++){const v=rows[i],q=v[k]/p[k];if(q===0)continue;for(let l=k+1;l<width;l++)v[l]-=q*p[l];v[k]=0}}
   factors.push(rows.slice(0,d));
   if(!last)carry=rows.slice(d).map(row=>{const next=new Float64Array(width);next.set(row.subarray(d,2*d));next.set(row.subarray(2*d),2*d);return next})
 }
 const out=Array(rhss.length);
 for(let j=cells.length;j>=0;j--)for(let i=d-1;i>=0;i--){const row=factors[j][i],rhs=row.slice(2*d);
   for(let k=i+1;k<d;k++){const q=row[k];if(q)for(let t=0;t<cols;t++)rhs[t]-=q*out[j*d+k][t]}
   if(j<cells.length)for(let k=0;k<d;k++){const q=row[d+k];if(q)for(let t=0;t<cols;t++)rhs[t]-=q*out[(j+1)*d+k][t]}
   for(let t=0;t<cols;t++)rhs[t]/=row[i];out[j*d+i]=rhs}
 return out;
}
module.exports={structuredSolve};
