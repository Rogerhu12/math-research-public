'use strict';
// Certify a linear lower bound for the middle-tangent projection of a
// half geodesic. The two rows at each angle are the endpoints of a
// single affine minorant in the unknown tangent direction cosine.
const H=1.236, slope=.235, n=2048, dx=H/n;
function series(x,k){
 if(!(Math.abs(x)<1.3))throw Error('angle outside Taylor range');
 let t=1;
 for(let i=12;i>0;i--){
   const m=2*i+k;
   t=1-x*x*t/(m*(m-1));
 }
 return k?x*t:t;
}
let min=Infinity,active=0;
for(let i=221;i<=1236;i++){
 const b=i/1000,y=.41*(H-b);
 let c0=H+y*series(b,0)+slope*series(b,1),c1=-y;
 for(let j=0;j<n;j++){
   const x=(j+.5)*dx,q=dx*series(Math.min(H-x,b+x),1);
   const f=Math.sqrt((x-y)*(x-y)+.14*x*y);
   // sqrt(x^2+y^2-2xyC) <= f+xy(.93-C)/f
   const g=x*y/f;
   c0-=q*(f+.93*g);
   c1+=q*g;
 }
 const row=c0+Math.min(.42*c1,c1);
 if(!(row>1.14984))throw Error('affine projection check at '+i);
 if(row<min){min=row;active=i}
}
const lower=min-2.66*H*H/(4*n)-slope*.001-1e-8;
if(!(lower>1.149))throw Error('quadrature and interpolation errors');
console.log(JSON.stringify({intervals:1016,n,active,min,lower}));
