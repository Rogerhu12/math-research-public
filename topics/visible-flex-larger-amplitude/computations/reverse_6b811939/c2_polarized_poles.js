'use strict';
const M=require('./c2_polarized_linear'),F=require('./c2_polarized_continuation'),R=require('./c2_polarized_cubic_radial');
function pole(w,n,j,u,x,D0,spline=false) {
 const mesh=F.frozen(w,w.b,240),body=mesh.w,rate=Math.PI/mesh.L,
 src=spline?R.modes(n,j,u===0):M.basis(n,j).filter(z=>u!==0||(z.k?z.m:z.m-1)%4===0),ans=[];
 for(let h=0;h<2;h++){
  const sign=h?-1:1,scale=h?body.scale:1,mu=h?body.mu:1,th=h?Math.PI:0,
    pos=[1,0],vert=[sign/(2*scale),sign*3*u*w.b*mu/(8*scale)];
  let Z=h?body.H:0,raw=spline?R.radial(n,th,src):null,lookup=spline?new Map(raw.ids.map((s,i)=>[s,i])):null,H=spline?null:M.harmonic(n,th);
  for(let i=0;i<src.length;i++){const {k,m,l}=src[i],a=Math.abs(m),ss=x[i];let y,dy,ddy;
   if(spline){const p=lookup.get(i);if(p===undefined)continue;y=raw.y[p];dy=raw.yp[p];ddy=raw.ypp[p];}
   else{y=H.Y[a][l];dy=H.Yp[a][l];if(a===0)ddy=-l*(l+1)*y/2;
    else if(a===2){const norm=Math.sqrt((2*l+1)*(l+2)*(l+1)*l*(l-1)),sg=h&&l%2?-1:1;ddy=sg*norm/4;}else ddy=0;}
   if(k===0&&a===1){pos[m===1?0:1]+=sign*rate*dy*ss;}
   if(k===1&&a===0){Z+=ss*y;vert[0]+=ss*ddy*rate*rate/2;}
   if(k===1&&a===2)vert[1]+=ss*ddy*rate*rate/2;
  }
  const I=[(pos[0]+pos[1])**2,(pos[0]-pos[1])**2],kap=[2*(vert[0]+vert[1])/I[0],2*(vert[0]-vert[1])/I[1]],G=Math.max(...I.map(s=>Math.abs(s-1))),C=Math.max(...kap.map(Math.abs)),sStar=h?Z-1.75:1.75-Z;
  if(!(Math.min(...I)>0))throw Error('degenerate cap pole');
  ans.push({pole:h,G,C,CD:C*D0,I,kap,Z,support:sStar});
 }return ans;
}
module.exports={pole};