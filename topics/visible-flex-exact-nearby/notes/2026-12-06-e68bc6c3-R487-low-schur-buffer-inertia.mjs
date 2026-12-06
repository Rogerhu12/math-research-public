export function bufferedInertia(lower,halfwidth,gap,operatorError=0,bits=160){
 if(!Number.isSafeInteger(bits)||bits<64||bits>2048||!Number.isSafeInteger(halfwidth)||halfwidth<0||!(gap>operatorError&&operatorError>=0))throw Error('invalid buffer bounds');
 const n=lower.length,S=1n<<BigInt(bits),view=new DataView(new ArrayBuffer(8)),lo=(a,b)=>{if(b<0n)return lo(-a,-b);return a/b-(a<0n&&a%b?1n:0n);},hi=(a,b)=>-lo(-a,b);
 const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,zero=[0n,0n],one=[S,S];
 function dy(x){view.setFloat64(0,x);const z=view.getBigUint64(0),e=Number((z>>52n)&2047n);if(e===2047)throw Error('finite dyadic expected');const v=(z>>63n?-1n:1n)*((z&((1n<<52n)-1n))+(e?1n<<52n:0n)),k=(e||1)-1075+bits;if(k>=0){const m=v<<BigInt(k);return[m,m];}const q=1n<<BigInt(-k);return[lo(v,q),hi(v,q)];}
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]],mul=(a,b)=>{const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];return[lo(min(min(p,q),min(r,s)),S),hi(max(max(p,q),max(r,s)),S)];},sq=a=>a[0]*a[1]>=0n?mul(a,a):[0n,hi(max(a[0]*a[0],a[1]*a[1]),S)],divide=(a,b)=>{if(b[0]<=0n&&b[1]>=0n)throw Error('pivot contains zero');const u=lo(S*S,b[1]),v=hi(S*S,b[0]);return mul(a,[u,v]);};
 const A=lower.map((r,i)=>{if(r.length!==Math.min(i,halfwidth)+1)throw Error('ragged diagonal rows');return r.map(x=>typeof x==='number'?dy(x):[dy(x[0])[0],dy(x[1])[1]]);});
 function inertia(shift){
  const diag=[],L=[],ss=dy(shift);let negatives=0,minAbs=null;
  for(let i=0;i<n;i++){const start=Math.max(0,i-halfwidth),row=Array(i-start+1).fill(zero);row[0]=one;
   for(let j=start;j<i;j++){let v=A[i][i-j];for(let k=start;k<j;k++)v=sub(v,mul(mul(row[i-k],diag[k]),L[j][j-k]));row[i-j]=divide(v,diag[j]);}
   let pivot=sub(A[i][0],ss);for(let k=start;k<i;k++)pivot=sub(pivot,mul(sq(row[i-k]),diag[k]));
   if(pivot[0]<=0n&&pivot[1]>=0n)return{proved:false,failingRow:i};negatives+=+(pivot[1]<0n);let ab=pivot[0]>0n?pivot[0]:-pivot[1];minAbs=minAbs===null?ab:min(minAbs,ab);diag.push(pivot);L.push(row);
  }return{proved:true,negatives,minAbsolutePivotLower:Number(lo(minAbs*1000000000000n,S))/1e12};
 }
 const minus=inertia(-gap),plus=inertia(gap),proved=minus.proved&&plus.proved&&minus.negatives===plus.negatives;
 const diff=sub(dy(gap),dy(operatorError));if(diff[0]<=0n)throw Error('no perturbation budget');
 const price=proved?Number(hi(S*1000000000n,diff[0]))/1e9:null;
 return {dimension:n,halfwidth,bits,gap,operatorError,minus,plus,proved,inverseUpper:price};
}