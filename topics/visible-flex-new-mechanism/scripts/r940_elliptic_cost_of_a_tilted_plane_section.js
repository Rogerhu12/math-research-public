"use strict";
// Bounds for the length of the section from projected end normal data.
function cosine(x){
 let y=1,z=1;
 for(let k=1;k<=9;k++){z*=-x*x/(2*k*(2*k-1));y+=z}
 return y
}
function cost(d,b,q,Q,c,top){
 let sup=0;
 const n=256,h=.00002,r=.26;
 for(let i=0;i*h<=top+.00003;i++){
  let A=i*h,C=cosine(A);
  function trapezoid(a){
   if(a>=A)return 0;
   let sum=0;
   for(let j=0;j<n;j++){
     let x=a+(A-a)*j/n,t=Math.max(0,cosine(x)-C-1e-12);
     let u=t*(t+2*c),v=Math.sqrt(u);
     if(!(v>=0&&v<.13&&Math.abs(v*v-u)<1e-15))throw Error();
     sum+=j>0?v:.5*v
   }
   return sum*(A-a)/n
  }
  let I=Math.max(0,2*(trapezoid(0)+trapezoid(b))-1e-7);
  let F=p=>2*c*p+cosine(p)*I;
  let v=(d-r*Math.min(F(q),F(Q)))/(cosine(A+h)-c);
  sup=Math.max(sup,v)
 }
 return sup+1e-9
}
console.log(cost(.14069101,.111722,.121359,.30,.0035,.22))
console.log(cost(.24880980,.159736,.227881,.60,.00842,.45))
