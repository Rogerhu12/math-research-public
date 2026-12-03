"use strict";
// Exploratory whole-input screen; a compatible closed extension is not supplied.

const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const det=a=>a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
const zeros=()=>Array.from({length:3},()=>[0,0,0]);
function eig(a0){
 let a=a0.map(r=>r.slice()),v=[[1,0,0],[0,1,0],[0,0,1]];
 for(let it=0;it<40;it++){
  let p=0,q=1;
  for(const [i,j] of [[0,2],[1,2]])if(Math.abs(a[i][j])>Math.abs(a[p][q])){p=i;q=j;}
  if(Math.abs(a[p][q])<1e-17*Math.max(1,...a.map((r,i)=>Math.abs(r[i]))))break;
  let tau=(a[q][q]-a[p][p])/(2*a[p][q]),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c,apq=a[p][q];
  a[p][p]-=t*apq;a[q][q]+=t*apq;a[p][q]=a[q][p]=0;
  for(let i=0;i<3;i++)if(i!==p&&i!==q){let ip=a[i][p],iq=a[i][q];a[i][p]=a[p][i]=c*ip-s*iq;a[i][q]=a[q][i]=s*ip+c*iq;}
  for(let i=0;i<3;i++){let ip=v[i][p],iq=v[i][q];v[i][p]=c*ip-s*iq;v[i][q]=s*ip+c*iq;}
 }
 let ids=[0,1,2].sort((i,j)=>a[j][j]-a[i][i]);
 return {values:ids.map(i=>Math.max(0,a[i][i])),vectors:v.map(r=>ids.map(i=>r[i]))};
}
function proc(w,x,y,parity,gradient=false){
 let mx=[0,0,0],my=[0,0,0];for(let n=0;n<w.length;n++)for(let i=0;i<3;i++){mx[i]+=w[n]*x[n][i];my[i]+=w[n]*y[n][i];}
 let H=zeros(),vx=0,vy=0;
 for(let n=0;n<w.length;n++){let a=x[n].map((z,i)=>z-mx[i]),b=y[n].map((z,i)=>z-my[i]);vx+=w[n]*dot(a,a);vy+=w[n]*dot(b,b);for(let i=0;i<3;i++)for(let j=0;j<3;j++)H[i][j]+=w[n]*b[i]*a[j];}
 let hh=zeros();for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)hh[i][j]+=H[k][i]*H[k][j];
 let ev=eig(hh),sv=ev.values.map(Math.sqrt),sign=[1,1,parity*(det(H)>=0?1:-1)],value=Math.max(0,vx+vy-2*dot(sv,sign));
 if(!gradient)return value;
 let O=zeros();for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let l=0;l<3;l++)O[i][j]+=H[i][l]*ev.vectors[l][k]*ev.vectors[j][k]*sign[k]/Math.max(sv[k],1e-16);
 let g=x.map((a,n)=>{let ac=a.map((z,i)=>z-mx[i]);return y[n].reduce((sum,z,i)=>sum+(z-my[i]-dot(O[i],ac))**2,0);});
 return {value,gradient:g,rotation:O,weightedResidual:dot(w,g),det:det(O),singular:sv};
}
function bound(x,y,iterations=200,pole=false){
 let comps=[],ws=[];
 for(const parity of [1,-1]){
  let w=Array(x.length).fill(1/x.length);if(pole){w.fill(.8/(x.length-1));w[w.length-1]=.2;}
  for(let it=0;it<iterations;it++){
   let f=proc(w,x,y,parity,true),j=f.gradient.indexOf(Math.max(...f.gradient)),gap=f.gradient[j]-dot(w,f.gradient);
   if(gap<1e-9)break;
   let lo=0,hi=.98,gr=(Math.sqrt(5)-1)/2;
   const at=g=>proc(w.map((a,i)=>(1-g)*a+(i===j?g:0)),x,y,parity,false);
   let a=hi-gr*(hi-lo),b=lo+gr*(hi-lo),fa=at(a),fb=at(b);
   for(let k=0;k<24;k++)if(fa<fb){lo=a;a=b;fa=fb;b=lo+gr*(hi-lo);fb=at(b);}else{hi=b;b=a;fb=fa;a=hi-gr*(hi-lo);fa=at(a);}
   let gamma=(lo+hi)/2;w=w.map((a,i)=>(1-gamma)*a+(i===j?gamma:0));
  }
  comps.push(Math.sqrt(proc(w,x,y,parity)));ws.push(w);
 }
 return {lower:Math.min(...comps),components:comps,weights:ws};
}
function point(rho,q,y0){
 let den=Math.cosh(rho)-Math.sinh(rho)*Math.cos(q),y=y0/den,v=y0*Math.sinh(rho)*Math.sin(q)/den,r=1/y,c=Math.sqrt(1-r*r);
 return {x:[r*Math.cos(v),r*Math.sin(v),Math.acosh(y)-c],n:[c*Math.cos(v),c*Math.sin(v),r]};
}
function cap(R,y0,alpha=Math.PI/2,na=16,nr=4){
 let x=[],y=[],n=[];
 for(let j=0;j<=nr;j++)for(let k=0;k<(j?na:1);k++){let p=point(R*j/nr,2*Math.PI*k/na,y0),q=point(R*j/nr,2*Math.PI*k/na+alpha,y0);x.push(p.x);n.push(p.n);y.push(q.x);}
 return {x,y,n};
}
function geometry(x,n){
 let diam=0,req=0,reach=Infinity,innerOuter=Infinity;
 for(let i=0;i<x.length;i++)for(let j=0;j<x.length;j++)if(i!==j){
  let d=x[i].map((a,k)=>a-x[j][k]),dn=n[i].map((a,k)=>a-n[j][k]),sn=n[i].map((a,k)=>a+n[j][k]),dd=dot(d,d),dv=dot(d,dn),vv=dot(dn,dn),A=.64-.01*vv;
  diam=Math.max(diam,Math.sqrt(dd));req=Math.max(req,(-.2*dv+Math.sqrt(.04*dv*dv+4*A*dd))/(2*A));
  let q=2*Math.abs(dot(d,n[i]));if(q>1e-14)reach=Math.min(reach,dd/q);
  let b=2*Math.abs(dot(d,sn)),de=b+Math.sqrt(b*b+4*vv*dd);if(de>1e-14)innerOuter=Math.min(innerOuter,2*dd/de);
 }
 return {Dsample:diam,Drequired:req,pairReachUpper:reach,oppositeBallUpper:innerOuter};
}
module.exports = {dot,det,eig,proc,bound,point,cap,geometry};

if (require.main === module) {
 const na=Number(process.argv[2]||16),nr=Number(process.argv[3]||4),geometryOnly=process.argv[4]==="geometry";
 const R=.6,y0=2.5,h=.8,alpha=Math.PI/2,c=cap(R,y0,alpha,na,nr),center=point(0,0,y0);
 const P=center.x.map((a,i)=>a-h*center.n[i]);
 const x=[...c.x,P],y=[...c.y,P],n=[...c.n,center.n.map(a=>-a)];
 const g=geometry(x,n),kmax=Math.max(Math.sqrt(y0*y0*Math.exp(2*R)-1),1/Math.sqrt(y0*y0*Math.exp(-2*R)-1));
 let out={R,y0,h,alpha,angles:na,radial:nr,points:x.length,pole:P,poleNormal:center.n.map(a=>-a),geometry:g,capCurvatureMaximum:kmax,thicknessNecessaryDiameterUpper:10*Math.min(1/kmax,g.pairReachUpper,g.oppositeBallUpper),scope:"Floating numerical necessary geometry and finite material witnesses for a true hyperbolic cap plus a prescribed second fixed pole. No closed bridge is claimed."};
 if(!geometryOnly){
  const b=bound(x,y,240,true),uniform=x.map(()=>1/x.length),check=proc(uniform,x,y,-1,true);
  out.material=b;out.calibration={sse:check.value,weightedResidual:check.weightedResidual,orthogonalDeterminant:check.det};out.materialDiameterLimit=5*b.lower;
 }
 console.log(JSON.stringify(out));
}
