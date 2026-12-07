'use strict';
const C=require('./c3_cubic_return'),A=require('./c3_cubic_audit'),R=require('./c3_transfer');
const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
function atom(v,j,q,k){const [a,b,z]=v,co=Math.cos(j*q),si=Math.sin(j*q);return k===0?[a*co,b*si,z*co]:[-(b+j*a)*si,(a+j*b)*co,-j*z*si];}
function source(row,j){
 const z=row.z;if(!z.r)return C.zero;const raw=Array(7).fill(0),mean=row.mean.map(k=>Array.isArray(k)?[k[0],0,k[1]]:[k,0,0]),b=[z.B,z.bs,z.bss],f=[z.f,z.fs,z.fss];
 const Y1=b.map((w,n)=>[-3*w,w,f[n]]),pairs=[[3,Y1,3,row.a[0],1],[3,Y1,9,row.a[1],1],[6,z.Q,6,z.Q,.5],[0,mean,6,z.Q,1]];
 for(const [u,x,v,y,t] of pairs){if(j!==u+v&&j!==Math.abs(u-v))continue;for(let i=0;i<16;i++){const q=2*Math.PI*i/48,w=2*t*Math.cos(j*q)/16,o=2*t*Math.sin(j*q)/16;
 const [a,as,ass]=x.map(z=>atom(z,u,q,1)),[b,bs,bss]=y.map(z=>atom(z,v,q,1)),h=atom(x[1],u,q,0),hs=atom(x[2],u,q,0),k=atom(y[1],v,q,0),ks=atom(y[2],v,q,0);
 raw[0]+=w*dot(a,b);raw[1]+=w*(dot(as,b)+dot(a,bs));raw[2]+=w*(dot(ass,b)+2*dot(as,bs)+dot(a,bss));raw[3]-=o*(dot(h,b)+dot(k,a));raw[4]-=o*(dot(hs,b)+dot(h,bs)+dot(ks,a)+dot(k,as));raw[5]+=w*dot(h,k);raw[6]+=w*(dot(hs,k)+dot(h,ks));}}
 const [g,gs,gss,L,Ls,D,Ds]=raw,A=-g/z.r,As=(-gs-z.p*A)/z.r,Ass=(-gss+z.w*z.k*A-2*z.p*As)/z.r;return {A,As,Ass,L,Ls,D,Ds};}
function build(r){let blocks=A.compile(r);const {M}=r,{w,N}=M;const fits=[];
 for(let j of [6,12]){let fs=blocks.map(rows=>rows.map(z=>source(z,j)));
 const n=C.polar(M.no,R.north.C,Math.acos(R.north.p),1,j,N,null,fs[0]),s=C.polar(M.so,w.C,w.th,w.lambda,j,N,null,fs[2]);
 const p=C.segment(M.wc,M.sSouth,j,fs[1],s.part.at(-1)),h=C.segment(M.wc,M.sSouth,j,fs[1].map(()=>C.zero),s.hom.at(-1)),v=n.hom.at(-1),u=h.at(-1),a=p.at(-1),b=n.part.at(-1),x=b[0]-a[0],y=-b[1]-a[1],det=u[0]*v[1]+u[1]*v[0],cS=(x*v[1]+y*v[0])/det,cN=(u[0]*y-u[1]*x)/det;
 fits.push({j,det,cN,cS,post:[cS*u[0]-cN*v[0]-x,cS*u[1]+cN*v[1]-y]});
 for(let k=0;k<3;k++)blocks[k].forEach((z,i)=>{let po=k===0?n.part[i]:k===1?p[i]:s.part[i],ho=k===0?n.hom[i]:k===1?h[i]:s.hom[i];const y=po.map((x,t)=>x+(k===0?cN:cS)*ho[t]);if(!z.four)z.four=[];
 z.four.push(z.z.r?C.alljets(z.z,j,fs[k][i],y):Array.from({length:3},()=>[0,0,0]));});}
 return {blocks,fits};}
module.exports={build};
