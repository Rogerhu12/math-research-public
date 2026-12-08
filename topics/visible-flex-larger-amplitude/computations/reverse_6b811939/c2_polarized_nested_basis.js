'use strict';
const B=require('./c2_polarized_cubic_radial');
function knots(n){const a=[0,0,0,0];for(let i=1;i<n;i++)a.push((1-Math.cos(Math.PI*i/n))/2);a.push(1,1,1,1);return a;}
function norm(t,l,m){const y=(t[l]+t[l+4])/2;return (2*Math.sqrt(y*(1-y)))**Math.abs(m);}
function lift(n,j,u,x,nj){
 const old=B.modes(n,j,u===0),next=B.modes(2*n,nj,u===0),T=knots(n),U=knots(2*n),map=new Map();
 for(let i=0;i<old.length;i++){const z=old[i],k=z.k+'/'+z.m;if(!map.has(k))map.set(k,Array(n+3).fill(0));map.get(k)[z.l]=x[i]/norm(T,z.l,z.m);}
 for(const [key,c] of map){let t=T.slice(),p=c;for(let z=1;z<2*n;z+=2){const h=(1-Math.cos(Math.PI*z/(2*n)))/2;let k=t.findIndex(v=>v>h)-1,ps=[];
 for(let i=0;i<=p.length;i++){if(i<=k-3)ps.push(p[i]);else if(i>k)ps.push(p[i-1]);else {let a=(h-t[i])/(t[i+3]-t[i]);ps.push(a*p[i]+(1-a)*p[i-1]);}}t.splice(k+1,0,h);p=ps;
 }map.set(key,p);}
 return next.map(z=>(map.get(z.k+'/'+z.m)?.[z.l]||0)*norm(U,z.l,z.m));
}
function cholBand(a,b){
 const N=a.length;for(let i=0;i<N;i++){for(let j=Math.max(0,i-b);j<=i;j++){let v=a[i][j];for(let k=Math.max(0,i-b);k<j;k++)v-=a[i][k]*a[j][k];if(i===j){if(!(v>1e-18))throw Error('banded Jacobian lost rank');a[i][j]=Math.sqrt(v);}else a[i][j]=v/a[j][j];}}
 return y=>{let x=Array.from(y);for(let i=0;i<N;i++){for(let j=Math.max(0,i-b);j<i;j++)x[i]-=a[i][j]*x[j];x[i]/=a[i][i];}for(let i=N-1;i>=0;i--){for(let j=i+1;j<=Math.min(i+b,N-1);j++)x[i]-=a[j][i]*x[j];x[i]/=a[i][i];}return x;};
}
module.exports={lift,cholBand};