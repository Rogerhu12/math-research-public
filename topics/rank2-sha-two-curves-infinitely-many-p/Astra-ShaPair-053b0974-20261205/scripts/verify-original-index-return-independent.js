function verifyMirror(d,ell,I,P) {
 const f=8*d, red=a=>((a%ell)+ell)%ell, prod=(a,b)=>(a*b)%ell;
 const pm=(a,n)=>{let b=1;while(n>0){if(n%2)b=prod(b,a);a=prod(a,a);n=Math.floor(n/2)}return b};
 const inv=a=>{if(!a)throw Error("division by zero");return pm(red(a),ell-2)};
 const neg=A=>A?[A[0],red(-A[1])]:null, rot=A=>A?[red(-A[0]),prod(I,A[1])]:null;
 const sum=(A,B)=>{
  if(!A)return [B,0];if(!B)return [A,0];
  if(A[0]===B[0]&&red(A[1]+B[1])===0)return [null,0];
  let m=A[0]===B[0]?prod(red(3*prod(A[0],A[0])-d*d),inv(2*A[1])):
    prod(red(B[1]-A[1]),inv(B[0]-A[0]));
  let x=red(prod(m,m)-A[0]-B[0]);
  return [[x,red(prod(m,red(A[0]-x))-A[1])],m];};
 // Binary addition reaching O earlier must not use the naive zeta addition at O.
 // For a lower order axis, replace f by its exact order and stop at -A.
 const axis=[null];for(let j=1;j<f;j++)axis.push(sum(axis[j-1],P)[0]);
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 const E=axis.map((A,j)=>{
  if(!A)return 0;const n=f/gcd(f,j);
  let B=null,C=A,eB=0,eC=0,k=n-1;
  while(k>0){if(k%2){let [D,m]=sum(B,C);if(!D)throw Error("unexpected zero sum");eB=red(eB+eC+m);B=D}
   k=Math.floor(k/2);if(k){let [D,m]=sum(C,C);if(!D)throw Error("unexpected zero double");eC=red(2*eC+m);C=D}}
  if(B[0]!==A[0]||red(B[1]+A[1]))throw Error("multiple");
  return prod(red(-eB),inv(n));});
 const ia=axis.map(rot);
 const R=(x)=>((x%f)+f)%f, qchar=(n,l)=>{n%=l;if(!n)return 0;for(let x=1;x<l;x++)if((x*x)%l===n)return 1;return -1};
 const weights=Array.from({length:d},(_,n)=>d===137?qchar(n,d):qchar(n,3)*qchar(n,73));
 let res=0,count=0;
 for(let a=1;a<f;a+=2)for(let b=R(1-a)%4;b<f;b+=4){
   if(((a+b)%4)!==1||b%2)throw Error("not primary");
   const eps=weights[(a*a+b*b)%d];if(!eps)continue;
   const i1=R(f/2-a),i2=R(f/2-b);
   const [marked,t]=sum(axis[i1],ia[i2]);
   if(!marked)throw Error("old point zero");
   let zEta=red(E[i1]-prod(I,E[i2])+t);
   const C=sum(axis[R(5*a+4*b)],ia[R(4*a-5*b)])[0];
   if(!C)throw Error("mirror point zero");
   res=red(res+eps*prod(C[0],zEta));count++;
 }
 return [4*count,red(4*res),prod(res,inv(f))];
}
for (const [d,ell,I,P,expected] of [[137,1201217,1200121,[3,954561],[591872,1008194,34754]],[219,12278017,12274513,[630270,10802675],[1327104,12100723,3668663]]]) {
  const result=verifyMirror(d,ell,I,P);
  if (result.join()!==expected.join()) throw Error('Certificate mismatch');
  console.log(d,ell,result);
}
