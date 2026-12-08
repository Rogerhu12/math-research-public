'use strict';
const C=[];for(let n=0;n<=16;n++){const a=[1];for(let k=1;k<=n;k++)a.push(a[k-1]*(n+1-k)/k);C.push(a);}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function mul(a,b){const n=a.length-1,m=b.length-1,y=Array(n+m+1).fill(0);for(let i=0;i<=n;i++)for(let j=0;j<=m;j++)y[i+j]+=C[n][i]*C[m][j]/C[n+m][i+j]*a[i]*b[j];return y;}
function elevate(a,n){let x=a;while(x.length<n+1){const m=x.length,y=[x[0]];for(let i=1;i<m;i++)y.push((i*x[i-1]+(m-i)*x[i])/m);y.push(x.at(-1));x=y;}return x;}
function sum(a,b,ca=1,cb=1){const n=Math.max(a.length,b.length)-1,A=elevate(a,n),B=elevate(b,n);return A.map((t,i)=>ca*t+cb*B[i]);}
function split(a){const L=[],R=[];let x=a;while(x.length){L.push(x[0]);R.push(x.at(-1));x=x.slice(1).map((v,i)=>(v+x[i])/2);}return [L,R.reverse()];}
function polys(A,B,mu,uA=null,uB=null,q=0){const u=[A[1],B[1]],v=[A[2],B[2]],normal=[cross(u[0],v[0]),cross(u[0],v[1]).map((z,k)=>(z+cross(u[1],v[0])[k])/2),cross(u[1],v[1])];
 function prodvec(a,b){let res=[];for(let k=0;k<3;k++){const t=mul(a.map(x=>x[k]),b.map(x=>x[k]));res=k?sum(res,t):t;}return res;}
 const E=prodvec(u,u),F=prodvec(u,v),G=prodvec(v,v),D=prodvec(normal,normal),d2=mul(D,D),h=[3,4,5].map(k=>prodvec(normal,[A[k],B[k]])),
 K=sum(mul(h[0],h[2]),mul(h[1],h[1]),1,-1),T=sum(sum(mul(G,h[0]),mul(E,h[2])),mul(F,h[1]),1,-2),c=mu*mu,
 plus=sum(d2,K,c,1),minus=sum(d2,K,c,-1),p2=sum(mul(plus,plus),mul(mul(T,T),D),1,-c);
 const tests=[D,plus,minus,p2];if(uA!==null){const co=Math.cos(q),si=Math.sin(q),rot=v=>[co*v[0]-si*v[1],si*v[0]+co*v[1],v[2]],ww=[[1.15+.8*uA,1.15+.8*uB],[1.15-.8*uA,1.15-.8*uB],[1,1]],N=normal.map(rot),X=[A[0],B[0]].map(v=>rot([v[0],v[1],v[2]-1.75]));
 let A0=[0],B0=[0];for(let i=0;i<3;i++){let ns=N.map(v=>v[i]),ws=mul(ns,ww[i]);A0=sum(A0,mul(ws,X.map(v=>v[i])),1,-1);B0=sum(B0,mul(ws,ns));}
 tests.push(A0,sum(mul(mul(A0,A0),D),mul(B0,B0),1,-1/(mu*mu)));}return tests;
}
function envelope(mu,maxdepth=12,nodes=null){let seg=0,positive=0,negative=0,unclear=0,boxes=0,maxDepth=0,margin=Infinity,first=null;
 function check(pol,depth,where,t0,t1){boxes++;maxDepth=Math.max(depth,maxDepth);
 const ranges=pol.map(a=>[Math.min(...a),Math.max(...a),Math.max(1e-300,...a.map(Math.abs))]),good=ranges.every(a=>a[0]>2e-11*a[2]);
 if(good){margin=Math.min(margin,...ranges.map(a=>a[0]/a[2]));return 1;}
 if(ranges.some(a=>a[1]<-2e-11*a[2])||pol.some((a,j)=>Math.min(a[0],a.at(-1)) < -2e-11*ranges[j][2])){if(!first)first=[...where,t0,t1];return -1;}
 if(depth===maxdepth)return 0;const h=pol.map(split),m=(t0+t1)/2,l=check(h.map(x=>x[0]),depth+1,where,t0,m);return l===1?check(h.map(x=>x[1]),depth+1,where,m,t1):l;}
 const observe=(zs,x,s,q)=>{for(let i=1;i<zs.length;i++){seg++;let h=check(polys(zs[i-1],zs[i],mu,nodes?nodes[i-1][0]:null,nodes?nodes[i][0]:null,q),0,[s,q,i-1],0,1);if(h===1)positive++;else if(h===-1)negative++;else unclear++;}};
 return {observe,result:()=>({mu,seg,positive,negative,unclear,boxes,maxDepth,margin,first})};
}
module.exports={polys,envelope};