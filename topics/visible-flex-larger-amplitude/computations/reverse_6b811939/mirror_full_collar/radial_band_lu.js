function linearBand(n,B){const w=3*B+1,z=new Float64Array(n*w),entry=(i,j)=>i*w+B+j-i;function get(i,j){return j<i-B||j>i+2*B?0:z[entry(i,j)];}function put(i,j,v){z[entry(i,j)]=v;}
 function solve(rhs){const multiple=Array.isArray(rhs)&&ArrayBuffer.isView(rhs[0]),ys=(multiple?rhs:[rhs]).map(v=>Float64Array.from(v));for(let i=0;i<n;i++){const end=Math.min(n-1,i+B),top=Math.min(n-1,i+2*B);let b=i;for(let j=i+1;j<=end;j++)if(Math.abs(get(j,i))>Math.abs(get(b,i)))b=j;
  if(Math.abs(get(b,i))<1e-14)throw Error('singular global collar at '+i);if(b!==i){for(let j=i;j<=top;j++){const v=get(b,j);put(b,j,get(i,j));put(i,j,v);}for(const y of ys){const v=y[i];y[i]=y[b];y[b]=v;}}
  for(let j=i+1;j<=end;j++){const v=get(j,i)/get(i,i);if(v){for(let k=i+1;k<=top;k++)put(j,k,get(j,k)-v*get(i,k));for(const y of ys)y[j]-=v*y[i];}}}
 for(const y of ys)for(let i=n-1;i>=0;i--){for(let j=i+1;j<=Math.min(n-1,i+2*B);j++)y[i]-=get(i,j)*y[j];y[i]/=get(i,i);}return multiple?ys:ys[0];}return{put,solve};}

module.exports={linearBand};
