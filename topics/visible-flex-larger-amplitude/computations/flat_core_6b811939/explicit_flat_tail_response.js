'use strict';
// A numerical projective response on the completely specified logarithmic
// flat-end profile. Linear Jacobi fields only; no nonlinear collar claim.
let BLOCKS=1;
function setBlocks(n){if(n!==1&&n!==3)throw Error('this source specifies one or three blocks');BLOCKS=n;module.exports.BLOCKS=n;}
let QUAD_PANELS=16;
function setQuadraturePanels(n){if(!Number.isSafeInteger(n)||n<1)throw Error('positive integer quadrature panels required');QUAD_PANELS=n;}
const A=.0681,D=.025,EPS=.001,R1=.078,R2=.081,L=Math.log(R2/R1);
const GX=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const GW=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function bump(s){
 if(s<=0)return 0;if(s>=1)return 1;
 const u=-1/s+1/(1-s),v=Math.exp(-Math.abs(u));return u>=0?1/(1+v):v/(1+v);
}
function primitive(s){
 if(s<=0)return 0;if(s>=1)return .5;
 if(s>.5)return s-.5+primitive(1-s);
 let out=0;for(let k=0;k<QUAD_PANELS;k++){const h=s/(2*QUAD_PANELS),m=(2*k+1)*h;for(let j=0;j<8;j++)out+=h*GW[j]*bump(m+h*GX[j]);}return out;
}
// Integral of bump(10t)*bump(10(1-t)), normalized by its exact mass .9.
function step(s){
 if(s<=0)return [0,0];if(s>=1)return [1,0];
 if(s<.1)return [primitive(10*s)/9,bump(10*s)/.9];
 if(s>.9)return [1-primitive(10*(1-s))/9,bump(10*(1-s))/.9];
 return [(s-.05)/.9,1/.9];
}
function neck(r){
 if(r<=R1||r>=R2)return [0,0];
 let z=BLOCKS*Math.log(r/R1)/L;z-=Math.min(BLOCKS-1,Math.floor(z));
 let a=0,b=0;
 for(const [u,v] of [[1/16,1/4],[11/16,14/16]]){
  const p=step(16*(z-u)),q=step(16*(z-v));a+=p[0]-q[0];b+=16*BLOCKS*(p[1]-q[1])/L;
 }
 return [a,b];
}
function geometry(y,t=1){
 const e=Math.exp(-y),u=e/(1-e),r=A+D*u,ry=-D*e/(1-e)**2,
  b=neck(r),mult=(1-b[0])+t*b[0],baseLog=Math.log(EPS)-y*y*(2+Math.sin(y)),
  baseY=-2*y*(2+Math.sin(y))-y*y*Math.cos(y),
  logY=baseY-(1-t)*b[1]*ry/(r*mult);
 return {r,ry,logW:baseLog+Math.log(mult),logY,mult};
}
function yy(r){return Math.log1p(D/(r-A));}
function peak(j,n){
 const center=2*Math.PI*n+3*Math.PI/2;
 function value(y){const g=geometry(y);return (2*j*j-1)*g.ry/g.r+g.logY;}
 let lo=center-.8,hi=center+.8;if(!(value(lo)>0&&value(hi)<0))throw Error('peak bracket');
 for(let k=0;k<60;k++){const m=(lo+hi)/2;if(value(m)>0)lo=m;else hi=m;}return (lo+hi)/2;
}
function matrix(j,y,t){
 const g=geometry(y,t),v=g.ry/g.r,J=j*j;return [J*v,j*(1-J)*v,j*v,(1-J)*v-g.logY];
}
function transfer(j,ya,yb,state,t=1,hmax=.0004){
 const cuts=[ya,yb];
 for(let n=0;n<BLOCKS;n++)for(const z of [0,1/16,1/8,1/4,5/16,11/16,3/4,7/8,15/16,1]){
  const y=yy(R1*Math.exp(L*(n+z)/BLOCKS));if(y>Math.min(ya,yb)&&y<Math.max(ya,yb))cuts.push(y);
 }
 cuts.sort((a,b)=>(yb>ya?1:-1)*(a-b));
 const knots=cuts.filter((x,i)=>!i||Math.abs(x-cuts[i-1])>1e-14);
 let v=state.slice(),logNorm=0,turn=0,steps=0;
 function mv(M,z){return [M[0]*z[0]+M[1]*z[1],M[2]*z[0]+M[3]*z[1]];}
 for(let seg=1;seg<knots.length;seg++){
  const n=Math.ceil(Math.abs(knots[seg]-knots[seg-1])/hmax),h=(knots[seg]-knots[seg-1])/n;
  let M=matrix(j,knots[seg-1],t);
  for(let k=0;k<n;k++){
   const y=knots[seg-1]+k*h,N=matrix(j,y+h/2,t),P=matrix(j,y+h,t),a=mv(M,v),
    b=mv(N,v.map((q,i)=>q+h*a[i]/2)),c=mv(N,v.map((q,i)=>q+h*b[i]/2)),d=mv(P,v.map((q,i)=>q+h*c[i])),
    z=v.map((q,i)=>q+h*(a[i]+2*b[i]+2*c[i]+d[i])/6),norm=Math.hypot(...z);
   if(!(norm>0&&Number.isFinite(norm)))throw Error('response overflow');
   z[0]/=norm;z[1]/=norm;
   turn+=Math.atan2(v[0]*z[1]-v[1]*z[0],v[0]*z[0]+v[1]*z[1]);
   v=z;logNorm+=Math.log(norm);M=P;steps++;
  }
 }
 return {state:v,logNorm,turn,steps};
}
function fromHeight(j,r,f,fr){const c=(j*f-r*fr/j)/(j*j-1),z=Math.hypot(f,c);return [f/z,c/z];}
function heightLine(j,r,v){return {f:v[0],fr:(j*j*v[0]+j*(1-j*j)*v[1])/r,ratio:(j*j+j*(1-j*j)*v[1]/v[0])/r};}
function regular(j,n=3,h=.0004,seed=[1,0]){
 const start=peak(j,n),z=transfer(j,start,yy(R1),seed,1,h);return {j,n,start,...z,atR1:heightLine(j,R1,z.state)};
}
function returnMap(j,target={r:.12,f:-2.98846e-8,fr:-9.98428e-7},n=3,h=.0004){
 const a=regular(j,n,h),b=transfer(j,yy(target.r),yy(R2),fromHeight(j,target.r,target.f,target.fr),1,h);
 function at(t){
  const z=transfer(j,yy(R1),yy(R2),a.state,t,h),v=z.state,w=b.state;
  return {t,det:v[0]*w[1]-v[1]*w[0],angle:Math.atan2(v[0]*w[1]-v[1]*w[0],v[0]*w[0]+v[1]*w[1]),turn:z.turn,steps:z.steps};
 }
 return {left:a,right:b,target,at};
}
function shoot(j=4,n=3,h=.0004,count=60){
 const R=returnMap(j,undefined,n,h),scan=[];
 for(let i=0;i<=count;i++)scan.push(R.at(Math.exp(Math.log(1e-6)*(1-i/count))));
 const roots=[];
 for(let i=1;i<scan.length;i++){
  if(scan[i-1].det*scan[i].det>0)continue;
  let a=scan[i-1],b=scan[i];for(let k=0;k<45;k++){
   const m=R.at(Math.sqrt(a.t*b.t));if(a.det*m.det<=0)b=m;else a=m;
  }
  roots.push(R.at(Math.sqrt(a.t*b.t)));
 }
 return {j,n,h,count,left:R.left,right:R.right,target:R.target,roots,scan};
}
module.exports={setBlocks,setQuadraturePanels,BLOCKS,A,D,EPS,R1,R2,L,bump,primitive,step,neck,geometry,yy,peak,transfer,fromHeight,heightLine,regular,returnMap,shoot};
if(typeof require!=='undefined'&&require.main===module){
 const [kind='line',j='4',n='3',h='.0004',panels='16']=process.argv.slice(2);
 setQuadraturePanels(+panels);
 console.log(JSON.stringify(kind==='shoot'?shoot(+j,+n,+h):regular(+j,+n,+h)));
}
