/* Actual positive-curvature Poisson first moments; all arithmetic Q128.
 * The physical k mesh is independently certified. No angular field is regenerated.
 */
const U=1n<<128n;
const ceil=(p,q)=>p/q+(p%q!==0n?1n:0n),lo=(a,b)=>a*b/U,up=(a,b)=>ceil(a*b,U),du=(a,b)=>ceil(a*U,b);
function coshSinhc(c,h){
 const h2=[lo(h,h),up(h,h)],x=[lo(c,h2[0]),up(c,h2[1])];
 if(x[1]>U)throw Error('moment transfer requires a finer mesh at this frequency');
 let C=[U,U],S=[U,U],a=[U,U],b=[U,U];
 for(let n=1;n<=10;n++){
  const dc=BigInt(2*n*(2*n-1)),ds=BigInt(2*n*(2*n+1));
  a=[lo(a[0],x[0])/dc,ceil(up(a[1],x[1]),dc)];
  b=[lo(b[0],x[0])/ds,ceil(up(b[1],x[1]),ds)];
  C=[C[0]+a[0],C[1]+a[1]];S=[S[0]+b[0],S[1]+b[1]];
 }
 // With x<=1, each positive tail after the next term has ratio below 1/2.
 C[1]+=2n*ceil(up(a[1],x[1]),22n*21n);
 S[1]+=2n*ceil(up(b[1],x[1]),22n*23n);
 return {C,S};
}
function back(R,c,h,z,upper){
 const {C,S}=z,H=[lo(h,S[0]),up(h,S[1])];
 if(R===null)return upper?du(C[1],H[0]):C[0]*U/H[1];
 const num=upper?up(R,C[1])+up(c,H[1]):lo(R,C[0])+lo(c,H[0]),
  den=upper?C[0]+lo(R,H[0]):C[1]+up(R,H[1]);
 return upper?du(num,den):num*U/den;
}
export function pricePoissonMomentDefect(mesh,nu){
 if(nu[0]<=0n||nu[1]<nu[0]||!mesh.row.length)throw Error('positive nonempty Poisson input required');
 const rows=mesh.row,N=rows.length,s=[lo(nu[0],nu[0]),up(nu[1],nu[1])],
  R=new Array(N+1),transfers=new Array(N);R[N]=[null,null];
 for(let i=N-1;i>=0;i--){
  const [h,klo,khi]=rows[i];if(h<=0n||klo<0n||khi<klo)throw Error('invalid complete curvature cell');
  const c=[lo(s[0],klo),up(s[1],khi)],L=coshSinhc(c[0],h),H=coshSinhc(c[1],h);
  transfers[i]={L,H};R[i]=[back(R[i+1][0],c[0],h,L,false),back(R[i+1][1],c[1],h,H,true)];
  if(R[i][0]<0n||R[i][1]<R[i][0])throw Error('invalid Riccati bounds');
 }
 let Y=[U,U],pos=0n,Ig=[0n,0n],maxLocalWidth=0n;
 for(let i=0;i<N;i++){
  const [h,klo,khi]=rows[i],right=pos+h,{L,H}=transfers[i];let next;
  if(i+1===N)next=[0n,0n];
  else{
   const denLo=L.C[0]+lo(lo(R[i+1][0],h),L.S[0]),
    denHi=H.C[1]+up(up(R[i+1][1],h),H.S[1]);
   next=[Y[0]*U/denHi,du(Y[1],denLo)];
   if(next[1]>Y[1])next[1]=Y[1];
  }
  const lower=lo(lo(lo(lo(h,pos),s[0]),klo),lo(next[0],next[0])),
   upper=up(up(up(up(h,right),s[1]),khi),up(Y[1],Y[1]));
  Ig=[Ig[0]+lower,Ig[1]+upper];
  if(upper-lower>maxLocalWidth)maxLocalWidth=upper-lower;
  Y=next;pos=right;
 }
 if(pos!==U/16n)throw Error('Poisson moment interval must be exactly [0,1/16]');
 // The exact identity J_A+I_g=1/2 is valid for the genuine nonconstant k.
 const fifth=[U/5n,ceil(U,5n)],delta=[fifth[0]-Ig[1],fifth[1]-Ig[0]],
  display=q=>{const l=Number(q[0])/2**128,h=Number(q[1])/2**128;return[l-4e-15*(1+Math.abs(l)),h+4e-15*(1+Math.abs(h))];};
 return {cells:N,frequencyQ128:nu.map(String),frequency:display(nu),IgQ128:Ig.map(String),Ig:display(Ig),
  deltaQ128:delta.map(String),delta:display(delta),rawDNQ128:R[0].map(String),rawDN:display(R[0]),
  largestCellIntegralWidth:Number(maxLocalWidth)/2**128*(1+4e-15)+1e-34,
  formula:'delta=1/5-integral_0^(1/16) t nu^2 k(t)Y(t)^2 dt = integral t Yprime^2-3/10',
  boundary:'Y(0)=1,Y(1/16)=0; genuine continuously varying positive k on all cells'};
}
