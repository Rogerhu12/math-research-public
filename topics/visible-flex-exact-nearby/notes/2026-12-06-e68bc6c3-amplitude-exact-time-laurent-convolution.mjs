/** Exact signed integer convolutions for Laurent-angular, polynomial-time models.
 * Angular frequency j maps to an array offset j+d. Each time level starts on
 * a separate stride; no cyclic wrap or Fourier truncation is used. */
const bits=n=>(n<0n?-n:n).toString(2).length;
function pack(a,h,l=0,r=a.length){
 if(r-l<16){let z=0n;for(let j=r-1;j>=l;j--)z=(z<<BigInt(h))+a[j];return z;}
 const m=(l+r)>>1;return pack(a,h,l,m)+(pack(a,h,m,r)<<BigInt((m-l)*h));
}
function unpack(z,n,h){
 const a=Array(n),cache=new Map();
 function descend(x,l,r){if(r-l<16){const B=1n<<BigInt(h),mask=B-1n,half=B>>1n;
  for(let j=l;j<r;j++){let q=x&mask;if(q>half)q-=B;a[j]=q;x=(x-q)>>BigInt(h);}if(x)throw Error('signed coefficient overflow');return;}
  const m=(l+r)>>1,shift=(m-l)*h;if(!cache.has(shift))cache.set(shift,1n<<BigInt(shift));
  const b=cache.get(shift),cut=b>>1n;let low=x&(b-1n);if(low>cut)low-=b;descend(low,l,m);descend((x-low)>>BigInt(shift),m,r);}
 descend(z,0,n);return a;
}
function magnitude(a){let m=0n;for(const row of a)for(const x of row){const y=x<0n?-x:x;if(y>m)m=y;}return m;}
function rawTimeLaurentConvolution(A,B){
 if(!A.length||!B.length||!A[0].length||!B[0].length)throw Error('empty polynomial');
 const na=A[0].length,nb=B[0].length,p=A.length,q=B.length,n=na+nb-1,degree=p+q-1;
 if(A.some(r=>r.length!==na)||B.some(r=>r.length!==nb))throw Error('nonrectangular input');
 const aa=magnitude(A),bb=magnitude(B);if(!aa||!bb)return Array.from({length:degree},()=>Array(n).fill(0n));
 const h=16*Math.ceil((bits(aa)+bits(bb)+bits(BigInt(Math.min(p,q)*Math.min(na,nb)))+3)/16);
 function encode(P,d){const z=Array((P.length-1)*n+d).fill(0n);for(let i=0;i<P.length;i++)for(let j=0;j<d;j++)z[i*n+j]=P[i][j];return pack(z,h);}
 const product=unpack(encode(A,na)*encode(B,nb),degree*n,h);return Array.from({length:degree},(_,i)=>product.slice(i*n,(i+1)*n));
}
function occupied(A){let l=A[0].length,r=-1,lo=A.length,hi=-1;for(let i=0;i<A.length;i++)for(let j=0;j<A[i].length;j++)if(A[i][j]){
 if(j<l)l=j;if(j>r)r=j;if(i<lo)lo=i;if(i>hi)hi=i;}return {l,r,lo,hi};}
export function signedTimeLaurentConvolution(A,B){
 if(!A.length||!B.length||!A[0].length||!B[0].length)throw Error('empty polynomial');
 if(A.some(row=>row.length!==A[0].length)||B.some(row=>row.length!==B[0].length))throw Error('nonrectangular input');
 const a=occupied(A),b=occupied(B),size=A[0].length+B[0].length-1,deg=A.length+B.length-1;
 if(a.r<0||b.r<0)return Array.from({length:deg},()=>Array(size).fill(0n));
 if((a.r-a.l+b.r-b.l+1)*(a.hi-a.lo+b.hi-b.lo+1)>.80*size*deg)return rawTimeLaurentConvolution(A,B);
 const inner=(P,s)=>P.slice(s.lo,s.hi+1).map(row=>row.slice(s.l,s.r+1)),v=rawTimeLaurentConvolution(inner(A,a),inner(B,b)),
  result=Array.from({length:deg},()=>Array(size).fill(0n));
 for(let i=0;i<v.length;i++)for(let j=0;j<v[i].length;j++)result[i+a.lo+b.lo][j+a.l+b.l]=v[i][j];
 return result;
}
export function complexTimeLaurentConvolution(Ar,Ai,Br,Bi){
 const plus=(a,b)=>a.map((r,j)=>r.map((v,k)=>v+b[j][k])),z=a=>a.every(row=>row.every(x=>x===0n)),
  X=signedTimeLaurentConvolution(Ar,Br),za=z(Ai),zb=z(Bi);
 if(za||zb)return {re:X,im:za&&zb?X.map(row=>row.map(()=>0n)):signedTimeLaurentConvolution(za?Ar:Ai,za?Bi:Br)};
 const Y=signedTimeLaurentConvolution(Ai,Bi),Z=signedTimeLaurentConvolution(plus(Ar,Ai),plus(Br,Bi));
 return {re:X.map((r,j)=>r.map((v,k)=>v-Y[j][k])),im:Z.map((r,j)=>r.map((v,k)=>v-X[j][k]-Y[j][k]))};
}
