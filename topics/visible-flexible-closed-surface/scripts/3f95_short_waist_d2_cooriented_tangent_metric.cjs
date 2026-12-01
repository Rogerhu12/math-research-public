'use strict';
const P=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
// Discrete Sobolev metric on actual XYZ variations after applying the graph.
// All six jet components enter. Its positive diagonal is a proposal damping.
function inverse(grid,c){
 const n=grid.cols.length,H=new Float64Array(n*n);
 for(let i=0;i<grid.data.length;i+=2){
   const s=grid.data[i],raw=P.cart(s,c),W=Array.from({length:n},()=>new Float64Array(18));
   const l=1/Math.sqrt(s.eg),m=1/Math.sqrt(s.gg-s.fg*s.fg/s.eg),w=-m*s.fg/s.eg;
   for(let j=0;j<n;j++){
     const [x,v,u,a,b,d]=P.act(s,raw,P.column(s,j)),col=W[j];
     for(let k=0;k<3;k++){
       col[k]=1.5*x[k];col[3+k]=l*v[k];col[6+k]=m*u[k]+w*v[k];
       col[9+k]=.15*l*l*a[k];col[12+k]=.20*l*(m*b[k]+w*a[k]);
       col[15+k]=.15*(m*m*d[k]+2*w*m*b[k]+w*w*a[k]);
     }
   }
   for(let p=0;p<n;p++)for(let q=0;q<=p;q++){
     let x=0;for(let b=0;b<18;b++)x+=W[p][b]*W[q][b];
     H[p*n+q]+=x;
   }
 }
 for(let i=0;i<n;i++){
   H[i*n+i]+=0.000002*grid.data.length;
   for(let j=0;j<=i;j++){
     let z=H[i*n+j];for(let k=0;k<j;k++)z-=H[i*n+k]*H[j*n+k];
     if(i===j&&!(z>0))throw Error('nonpositive actual tangent preconditioner');
     H[i*n+j]=i===j?Math.sqrt(z):z/H[j*n+j];
   }
 }
 return row=>{
   const v=Float64Array.from(row);
   for(let i=0;i<n;i++){
     let x=v[i];for(let j=0;j<i;j++)x-=H[i*n+j]*v[j];v[i]=x/H[i*n+i];
   }
   for(let i=n-1;i>=0;i--){
     let x=v[i];for(let j=i+1;j<n;j++)x-=H[j*n+i]*v[j];v[i]=x/H[i*n+i];
   }
   return v;
 };
}
module.exports={inverse};
