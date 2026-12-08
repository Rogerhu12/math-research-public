/* Positive Q160 bounds for the transported real derivatives in the R609 label. */
const Q=1n<<160n, up=(a,b)=>(a+b-1n)/b, mul=(a,b)=>up(a*b,Q), div=(a,b)=>up(a*Q,b);
function dec(s,upper=true){
 const [a,b='']=s.split('.'),n=BigInt((a||'0')+b)*Q,d=10n**BigInt(b.length);
 return upper?up(n,d):n/d;
}
function exponential(x){
 let v=Q,term=Q;
 for(let j=1n;j<=12n;j++){
   term=up(mul(term,x),j); v+=term;
 }
 // Remaining ratio is below x/13 and x<.01. Twice the next term suffices.
 return v+2n*up(mul(term,x),13n);
}
const r=dec('.0004869',false),pi=dec('3.14159265358979',false);
const x=dec('.005903'),y=dec('.000025'),dZ=div(x,Q-x)+div(y,Q-y),dG=dZ+dec('.0000635');
if(dZ>dec('.006',false)||dG>dec('.0061',false))throw Error('transported logarithm gate');
const Z=exponential(dZ),G=exponential(dG);
const den=pi*r/Q,den2=den*r/Q;
const g1=div(4n*dG,den),g2=div(8n*dG,den2),z2=mul(Z,div(4n*dZ,den));
const fields=[['.80745884','1.53483727','16.012093','8447.420631'],
 ['.89830158','1.14360110','6.790900','5030.869329']];
export const bounds=fields.map(([m,M,B,C])=>{
 const lm=dec(m,false)*Q/G, mx=dec(M),b=dec(B),c=dec(C);
 return [lm,mul(mx,G),mul(G,mul(b,Z)+mul(mx,g1)),
  mul(G,mul(c,mul(Z,Z))+mul(b,z2)+2n*mul(b,mul(Z,g1))+mul(mx,mul(g1,g1)+g2))];
});
export const transport={dZ,dG,g1,g2,z2};
if(typeof process!=='undefined'&&process.argv[1]?.includes('curvature-label-derivatives'))
 console.log(JSON.stringify({transport,bounds},(_,x)=>typeof x==='bigint'?x.toString():x));