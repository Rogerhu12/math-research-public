'use strict';
function sampleDiameter(g,m=8){
 const p=g.y[0],xyz=p.map(y=>y.subarray(0,3));let high=0,lower=0,dir,ids;
 for(let face=0;face<3;face++)for(let i=-m;i<=m;i++)for(let j=-m;j<=m;j++){
  const n=[0,0,0];n[face]=m;n[(face+1)%3]=i;n[(face+2)%3]=j;
  const len=Math.hypot(...n);let lo=Infinity,hi=-Infinity,a=0,b=0;
  for(let k=0;k<xyz.length;k++){const q=xyz[k],s=q[0]*n[0]+q[1]*n[1]+q[2]*n[2];
   if(s<lo){lo=s;a=k;}if(s>hi){hi=s;b=k;}}
  const d=(hi-lo)/len;
  if(d>high){high=d;dir=n;}
  const w=Math.hypot(xyz[a][0]-xyz[b][0],xyz[a][1]-xyz[b][1],xyz[a][2]-xyz[b][2]);
  if(w>lower){lower=w;ids=[g.pos[a],g.pos[b]];}
 }
 // On a cube face the normalization map is 1-Lipschitz. The nearest integer
 // grid direction is within sqrt(2)/(2m) in chord, giving this cosine bound.
 return {lower,upper:high/(1-1/(4*m*m)),m,max_width:high,dir,ids};
}
module.exports={sampleDiameter};
