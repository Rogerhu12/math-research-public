import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {as,I,add,sub,mul,div,hull,zero,one}=pairedFieldPrimitives();
/* The actual frozen smoothed harmonic is a positive mass-one convolution
 * of the piecewise linear physical harmonic (affine extension of its mean).
 * All values between knots and across the full compact support are included. */
export function frozenHarmonicHull(harmonic){
 const H=harmonic.H.map(row=>Array.from(row,as)),time=harmonic.time.map(as),N=time.length-1,e=H[0].length,
  width=hull(I('.002'),as(.002))[1];
 function locate(t){let a=0,b=N;if(t<time[0][0])return -1;if(t>=time[N][0])return N;
  while(b-a>1){const m=(a+b)>>1;if(time[m][0]<=t)a=m;else b=m;}return a;}
 function evalAt(t,i){const v=[t,t];if(i===-1||i===N){const k=i<0?0:N;return H[k].map((x,j)=>j?x:add(x,sub(v,time[k])));}
  const f=div(sub(v,time[i]),sub(time[i+1],time[i]));return H[i].map((x,j)=>add(x,mul(f,sub(H[i+1][j],x))));}
 return(l,r)=>{const low=as(l)[0]-width,high=as(r)[1]+width,i0=locate(low),i1=locate(high),a=evalAt(low,i0),b=evalAt(high,i1);
  const out=a.map((x,j)=>hull(x,b[j]));for(let i=Math.max(0,i0+1);i<=Math.min(N,i1);i++)for(let j=0;j<e;j++)out[j]=hull(out[j],H[i][j]);return out;};
}
