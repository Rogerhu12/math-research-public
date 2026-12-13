'use strict';
// Upper Darboux sum on the full allowed class before the parabolic taper.
// The input K here is a lower bound on initial plane curvature.
function profile(K,bounds){
 const N=8192,h=.282/N,τ=125*h,a=1/3.143;
 let r=1,Jp=0,S=0,M=0,V=0,F=0;
 for(let i=1;i<=N;i++){
   r=r*(1-τ)-1e-12;
   const d=.70281*(1-r)+1e-12;
   Jp+=d*d*1.0181*h+1e-12;
   const w=Math.sqrt(K*K-Jp*Jp)-1e-10,p=1.0181/w+1e-10;
   const m=d*(p-a)/(p+a)+1e-10,n=d*d*p+1e-10;
   S+=h*d/w+1e-12;
   M+=h*m+1e-12;
   V+=h*n+1e-12;
   F+=h*m*V+1e-12;
 }
 const out={S,M,V,F,Jp};
 const checks=[S,M,V,F,Jp];
 if(!checks.every((x,i)=>x<bounds[i]))throw Error("profile comparison");
 return out;
}
const globalProfile=profile(.241,[.849,.168,.601,.049,.136]);
const strongProfile=profile(2.45,[.079,.026,.056,.00071,.136]);
console.log(JSON.stringify({globalProfile,strongProfile}));
