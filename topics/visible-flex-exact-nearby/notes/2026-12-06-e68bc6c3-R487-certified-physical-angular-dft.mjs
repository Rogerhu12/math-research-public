/* Certified physical-angle samples and a complex DFT with tracked error balls.
 * Fixed dyadic warp; all roots of unity are algebraic Q160 interval values.
 */
import {I,Z,U,add,sub,neg,mul,div,sq,sqrt,scale,toFloat,abs,ONE} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const EPS=2**-50,TINY=1e-300,up=x=>x+EPS*Math.abs(x)+TINY;
const plus=(x,y)=>up(x+y),times=(x,y)=>up(x*y);
const cm=(x,y)=>[sub(mul(x[0],y[0]),mul(x[1],y[1])),add(mul(x[0],y[1]),mul(x[1],y[0]))];
const cd=(x,y)=>{const d=add(sq(y[0]),sq(y[1]));return[div(add(mul(x[0],y[0]),mul(x[1],y[1])),d),div(sub(mul(x[1],y[0]),mul(x[0],y[1])),d)];};
const ball=q=>{const [l,h]=toFloat(q),x=(l+h)/2;return[x,up(Math.max(x-l,h-x))];};
export function certifiedPhysicalBasis({size=4096,degree=96,warp=.43}={}){
 if(size<4||(size&(size-1)))throw Error('power of two required');
 let c=Z,s=U;for(let n=4;n<size;n*=2){const old=c;c=sqrt(scale(add(U,old),1,2));s=sqrt(scale(sub(U,old),1,2));}
 const quarter=size/4,first=[];let z=[U,Z];for(let j=0;j<quarter;j++){first.push(z);z=cm(z,[c,s]);}
 const roots=Array.from({length:size},(_,j)=>{const q=first[j%quarter];switch(Math.floor(j/quarter)){case 0:return q;case 1:return[neg(q[1]),q[0]];case 2:return[neg(q[0]),neg(q[1])];case 3:return[q[1],neg(q[0])];}}),
  wr=new Float64Array(size),wi=new Float64Array(size),we=new Float64Array(size),
  C=Array.from({length:degree+1},()=>new Float64Array(size)),
  S=Array.from({length:degree+1},()=>new Float64Array(size)),
  DT=Array.from({length:degree+1},()=>new Float64Array(size)),
  ce=new Float64Array(degree+1),se=new Float64Array(degree+1),de=new Float64Array(degree+1),
  a=I(warp),den=sub(U,sq(a)),aa=div(add(U,sq(a)),den),bb=div(scale(a,2),den);
 for(let k=0;k<size;k++){
  const r=roots[k],rr=ball(r[0]),ri=ball(r[1]);wr[k]=rr[0];wi[k]=-ri[0];we[k]=plus(rr[1],ri[1]);
  const y=cd([sub(r[0],a),r[1]],[sub(U,mul(a,r[0])),neg(mul(a,r[1]))]),
   J=scale(add(aa,mul(bb,y[0])),3);let p=[U,Z];
  for(let n=0;n<=degree;n++){
   const x=ball(p[0]),v=ball(p[1]),d=ball(neg(scale(mul(J,p[1]),n)));
   C[n][k]=x[0];S[n][k]=v[0];DT[n][k]=d[0];
   ce[n]=Math.max(ce[n],x[1]);se[n]=Math.max(se[n],v[1]);de[n]=Math.max(de[n],d[1]);
   p=cm(p,y);
  }
 }
 return{size,degree,warp,C,S,DT,ce,se,de,wr,wi,we};
}
export function certifiedComplexDFT(basis,real,imag=null,errors=0){
 const N=basis.size;if(real.length!==N||imag&&imag.length!==N)throw Error('DFT length');
 const re=Float64Array.from(real),im=imag?Float64Array.from(imag):new Float64Array(N),
  er=typeof errors==='number'?new Float64Array(N).fill(errors):Float64Array.from(errors);
 for(let i=1,j=0;i<N;i++){let bit=N>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];[er[i],er[j]]=[er[j],er[i]];}}
 for(let len=2;len<=N;len*=2){const stride=N/len;for(let i=0;i<N;i+=len)for(let j=0;j<len/2;j++){
  const k=i+j,h=k+len/2,n=j*stride,ar=re[k],ai=im[k],br=re[h],bi=im[h],wr=basis.wr[n],wi=basis.wi[n],
   tr=wr*br-wi*bi,ti=wr*bi+wi*br,bmag=plus(Math.abs(br),Math.abs(bi)),
   productRound=times(2**-47,bmag),
   addRound=times(2**-49,plus(plus(Math.abs(ar),Math.abs(ai)),plus(Math.abs(tr),Math.abs(ti)))),
   error=plus(plus(er[k],er[h]),plus(times(basis.we[n],bmag),plus(productRound,addRound)));
  re[k]=ar+tr;im[k]=ai+ti;re[h]=ar-tr;im[h]=ai-ti;er[k]=er[h]=error;
 }}
 for(let j=0;j<N;j++){re[j]/=N;im[j]/=N;er[j]=plus(er[j]/N,TINY);if(!Number.isFinite(re[j]+im[j]+er[j]))throw Error('nonfinite DFT');}
 return{re,im,er,normalization:'complex coefficient e^(3ij theta); index>N/2 means j-N',proof:'unit-modulus exact twiddles; every complex butterfly propagates its Euclidean input balls, twiddle enclosure and binary64 roundoff'};
}
