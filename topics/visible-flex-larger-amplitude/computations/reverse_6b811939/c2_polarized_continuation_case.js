'use strict';
const F=require('./c2_polarized_continuation'),L=require('./c2_polarized_linear'),A=require('./c2_polarized_signed_axis');
function spline(xs,ys,x) {
 const n=xs.length,ii=xs.findIndex(v=>v>=x),i=Math.max(0,Math.min(n-2,ii<0?n-2:ii-1)),j=i+1,d=xs[j]-xs[i],a=(xs[j]-x)/d,b=(x-xs[i])/d;
 const y2=Array(n).fill(0),u=Array(n).fill(0);
 for(let k=1;k<n-1;k++){const h=xs[k]-xs[k-1],g=xs[k+1]-xs[k],sig=h/(g+h),p=sig*y2[k-1]+2;y2[k]=(sig-1)/p;u[k]=(6*((ys[k+1]-ys[k])/g-(ys[k]-ys[k-1])/h)/(g+h)-sig*u[k-1])/p;}
 for(let k=n-2;k>=0;k--)y2[k]=y2[k]*y2[k+1]+u[k];return a*ys[i]+b*ys[j]+((a*a*a-a)*y2[i]+(b*b*b-b)*y2[j])*d*d/6;
}
function run(emit=()=>{},n=11,j=3,keep=false) {
 const w=F.word,nr=40,nq=20,D0=A.scan(F.frozen(w,w.b,240).w,w.b,72,true,8).D,src=L.basis(n,j),id=z=>[z.k,z.m,z.l].join(','),key=src.map(id),nodes=[],targ=[Math.cos(pi/8),Math.cos(2*pi/8),Math.cos(3*pi/8),0];
 const xs=[],ys=[],pi2=pi/2;let last=Array(src.length).fill(0),old=1;
 for(let u of targ){const even=u===0,tr=src.filter(z=>!even||(z.k?z.m:z.m-1)%4===0),select=tr.map(z=>key.indexOf(id(z)));const warm=select.map(i=>old===1?0:last[i]*(1-u*u)/(1-old*old));
   let ft=F.fit(w,n,j,nr,nq,u,8,warm),x=Array(src.length).fill(0);select.forEach((v,i)=>x[v]=ft.x[i]);let g=F.audit(w,n,j,80,36,u,ft.x,D0);
   emit({phase:u,iterations:ft.history.length,train:[ft.final.max,ft.final.rms],check:g});last=x;old=u;nodes.push([u,x]);}
 nodes.push([1,Array(src.length).fill(0)]);nodes.sort((x,y)=>x[0]-y[0]);
 for(let [u,x] of [...nodes].reverse())if(u>0){xs.push(-u);ys.push(x.map((v,i)=>((src[i].k?src[i].m:src[i].m-1)%4===0)?v:-v));}
 for(let [u,x] of nodes){xs.push(u);ys.push(x);}
 let peakG=0,peakCD=0,minOffset=Infinity,minDet=Infinity,atG,atC;
 for(let i=0;i<=16;i++){let u=i===8?0:Math.cos(pi*i/16),x=key.map((z,k)=>spline(xs,ys.map(t=>t[k]),u));if(u===0)x=x.filter((v,k)=>(src[k].k?src[k].m:src[k].m-1)%4===0);let g=F.audit(w,n,j,80,36,u,x,D0);if(g.G>peakG){peakG=g.G;atG=i;}if(g.CD>peakCD){peakCD=g.CD;atC=i;}minOffset=Math.min(minOffset,g.offsetEllipsoid);minDet=Math.min(minDet,g.minDet);emit({i,g});}
 const result={n,j,nr,nq,D0,phases:17,peakG,atG,peakCD,atC,minOffset,minDet};return keep?{nodes,result}:result;
}
const pi=Math.PI;module.exports={run,spline};
if(require.main===module)console.log(JSON.stringify(run(v=>console.log(JSON.stringify(v)))));
