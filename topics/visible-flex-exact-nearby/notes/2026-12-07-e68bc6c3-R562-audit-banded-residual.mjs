// Check a single residual against the exact dyadic inputs of the trial LDL.
// Truncation to 256 fractional bits is only used within each scalar sum.
// Each right shift then costs at most one integer unit in absolute value.
const wire=new DataView(new ArrayBuffer(8));
function dyadic(x){
 if(!Number.isFinite(x))throw Error('nonfinite factor in residual');
 wire.setFloat64(0,x);const hi=wire.getUint32(0),lo=wire.getUint32(4),e=(hi>>>20)&2047;
 let n=(BigInt(hi&1048575)<<32n)+BigInt(lo);if(e)n+=1n<<52n;
 return [(hi>>>31)?-n:n,(e||1)-1075];
}
function term(values){
 let a=1n,k=256;
 for(const x of values){if(!x)return 0n;const [n,e]=dyadic(x);a*=n;k+=e;}
 return k>=0?a<<BigInt(k):a>>BigInt(-k);
}
export function accurateCoreRow(i,band,mass,coupling,L,D,rows,sg,shift,m0){
 const {n,w,a}=band,t=w+1,scale=Math.sqrt(m0);
 let row=0;const upper=(v,count)=>(Number(v<0n?-v:v)+count+1)*2**-256*(1+1e-14);
 for(let j=Math.max(0,i-w);j<=Math.min(n-1,i+w);j++){
  const hi=Math.max(i,j),lo=Math.min(i,j),off=hi*t+hi-lo,start=Math.max(0,hi-w);
  let v=term([sg,a[off]])-term([shift,mass.a[off]]);
  for(let k=start;k<=lo;k++)v-=term([L[hi*t+hi-k],D[k],L[lo*t+lo-k]]);
  row+=upper(v,lo-start+3)/m0;
 }
 const start=Math.max(0,i-w);
 for(let q=0;q<coupling.length;q++){
  let v=term([coupling[q][i]]);
  for(let k=start;k<=i;k++)v-=term([L[i*t+i-k],D[k],rows[q][k]]);
  row+=upper(v,i-start+2)/scale;
 }
 return row*(1+1e-12)+1e-260;
}

