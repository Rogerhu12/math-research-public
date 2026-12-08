'use strict';
function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x;}
function dyad(x){if(!Number.isFinite(x))throw Error('nonfinite');if(x===0)return [0n,0];const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,x);const u=b.getBigUint64(0),p=Number((u>>52n)&2047n),a=(u&((1n<<52n)-1n))+(p?1n<<52n:0n);return [(u>>63n)?-a:a,(p||1)-1075];}
const polys=[[1],[-1,2],[1,-6,6],[-1,12,-30,20],[1,-20,90,-140,70]];
function bound(x,K,J,n=64){
 if(K<1||K>5||x.length!==K*J)throw Error('invalid chart');const dx=x.map(dyad),e=Math.min(0,...dx.filter(p=>p[0]).map(p=>p[1])),coef=dx.map(([v,p])=>v?v<<BigInt(p-e):0n),d=K+4;
 const a=Array.from({length:J},()=>Array(d+1).fill(0n)),b=[0,0,0,64,-192,192,-64];
 for(let k=0;k<K;k++)for(let h=0;h<polys[k].length;h++)for(let l=3;l<=6;l++)for(let j=0;j<J;j++)a[j][h+l-1]+=BigInt((h+l)*polys[k][h]*b[l])*coef[k*J+j];
 const bin=Array.from({length:d+1},(_,i)=>choose(d,i)),lift=bin.reduce((a,b)=>a*b,1n),N=BigInt(n),den=lift*N**BigInt(d)*(1n<<BigInt(-e));let peak=0n;
 for(let t=0;t<n;t++){let tot=0n;for(let j=0;j<J;j++){const s=Array(d+1).fill(0n);
 for(let i=0;i<=d;i++)for(let l=i;l<=d;l++)s[i]+=a[j][l]*choose(l,i)*BigInt(t)**BigInt(l-i)*N**BigInt(d-l);
 let v=0n;for(let k=0;k<=d;k++){let y=0n;for(let i=0;i<=k;i++)y+=s[i]*choose(k,i)*(lift/bin[i]);if(y<0n)y=-y;v=v>y?v:y;}tot+=v;}
 peak=peak>tot?peak:tot;}
 const lo=den-peak;return {cells:n,degree:d,exponent:e,lowerNumerator:lo.toString(),denominator:den.toString(),lower:Number(lo)/Number(den),positive:lo>0n};}
module.exports={bound};
