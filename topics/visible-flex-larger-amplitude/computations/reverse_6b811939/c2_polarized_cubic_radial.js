'use strict';

// Clamped cubic splines in x=(1-cos(theta))/2 keep the velocity smooth at both poles.
function parameters(n) {
  const x=[0,0,0,0];for(let i=1;i<n;i++)x.push((1-Math.cos(Math.PI*i/n))/2);x.push(1,1,1,1);return x;
}
function modes(n,J,even) {
 const out=[];
 for(let l=0;l<n+3;l++)for(let j=0;j<=J;j++){if(even&&j%2)continue;
   for(let m of (j?[1-2*j,1+2*j]:[1]))out.push({k:0,m,l});
   if(j||l)out.push({k:1,m:2*j,l});
 }
 return out;
}
function radial(n,theta,src) {
 const knots=parameters(n),x=(1-Math.cos(theta))/2,si=Math.sin(theta),co=Math.cos(theta),dx=si/2,ddx=co/2;
 let a=knots.slice(0,-1).map((t,i)=>[x>=t&&x<knots[i+1]?1:0,0,0]);
 if(x===1)a[n+2][0]=1;
 for(let p=1;p<=3;p++){
   const next=[];
   for(let i=0;i<a.length-1;i++){
     const l=knots[i+p]-knots[i],r=knots[i+p+1]-knots[i+1],s=l?(x-knots[i])/l:0,t=r?(knots[i+p+1]-x)/r:0,L=a[i],R=a[i+1];
     next.push([s*L[0]+t*R[0],s*L[1]+t*R[1]+(l?L[0]/l:0)-(r?R[0]/r:0),
       s*L[2]+t*R[2]+(l?2*L[1]/l:0)-(r?2*R[1]/r:0)]);
   }a=next;
 }
 const ids=[],y=[],yp=[],ypp=[];
 for(let i=0;i<src.length;i++){let {m,l}=src[i];m=Math.abs(m);const [v,d1,d2]=a[l];
  if(v===0&&d1===0&&d2===0)continue;
  const xc=(knots[l]+knots[l+4])/2, norm=(2*Math.sqrt(xc*(1-xc)))**m;
  const f=si**m/norm,df=m?m*si**(m-1)*co/norm:0,ddf=(m>1?m*(m-1)*si**(m-2)*co*co/norm:0)-m*f;
  ids.push(i);y.push(f*v);yp.push(df*v+f*d1*dx);ypp.push(ddf*v+2*df*d1*dx+f*(d2*dx*dx+d1*ddx));
 }
 return {ids,y,yp,ypp};
}
module.exports={modes,radial};
