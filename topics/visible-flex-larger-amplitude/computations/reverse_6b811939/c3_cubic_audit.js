'use strict';
const {FFT}=require('./r389_receiver_core'),C=require('./c3_cubic_return'),B=require('./quadcheck');
function harmonic(v,k,q,n){const [a,b,d]=v,c=Math.cos(k*q),s=Math.sin(k*q);
 if(n===0)return [a*c,b*s,d*c];if(n===1)return [-(k*a+b)*s,(k*b+a)*c,-k*d*s];return [-((k*k+1)*a+2*k*b)*c,-((k*k+1)*b+2*k*a)*s,-k*k*d*c];}
const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const ij=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
function compile(r){return r.M.w.ps.map((p,k)=>p.map((z,i)=>{const mean=r.x.allMean?r.x.allMean[k][i]:(k===1?r.x.m0[i]:[0,0,0]);
const a=[r.x,r.y].map((m,h)=>{const f=h?r.fit9:r.fit3,side=k===0?m.n:k===2?m.s:m,pa=side.part[i],ha=side.hom[i],c=k===0?f.cN:f.cS,y=pa.map((v,l)=>v+c*ha[l]);return z.r?C.alljets(z,m.j,side.F?side.F[i]:side.f[i],y):Array.from({length:3},()=>[0,0,0]);});return {z,mean,a};}));}
function world(row,k,q,e){const d=k?-1:1,p=B.jets(row.z,q,e,d);return ij.map(([i,j],l)=>{const m=harmonic(Array.isArray(row.mean[i])?[row.mean[i][0],0,row.mean[i][1]]:[row.mean[i],0,0],0,q,j),a=harmonic(row.a[0][i],3,q,j),b=harmonic(row.a[1][i],9,q,j);
const f=row.four?harmonic(row.four[0][i],6,q,j):[0,0,0],g=row.four?harmonic(row.four[1][i],12,q,j):[0,0,0];return p[l].map((z,h)=>z+(h===2?d:1)*(e*e*m[h]+e**3*(a[h]+b[h])+e**4*(f[h]+g[h])));});}
function audit(r,rows,e,Q){const ft=new FFT(Q),H=r.M.w.H,peak=[0,0,0],perSeg=[],seams=[],cloud=[],support=Infinity,marks=[];let Cmax=0,G=0,Garc=0,hmin=Infinity,maxR=0,mMark=0,Cwhere=[];
 for(let sec=0;sec<3;sec++){let gc=0,graw=0;for(let i=0;i<rows[sec].length;i+=2){const z=rows[sec][i];if(!z.z.r)continue;
  let sum=[0,0,0,0,0],a=[];for(let j=0;j<Q;j++){const q=2*Math.PI*j/(3*Q),[F,U,V,X,Y,Z]=world(z,sec,q,e),E=dot(U,U),f=dot(U,V),g=dot(V,V),v=Math.sqrt(g),det=E*g-f*f;
  if(!(det>0))throw Error('degenerate');const n=cross(U,V).map(h=>(sec?1:-1)*h/Math.sqrt(det)),l=dot(n,X),m=dot(n,Y),n2=dot(n,Z),h=(g*l-2*f*m+E*n2)/(2*det),cc=Math.abs(h)+Math.sqrt(Math.max(0,h*h-(l*n2-m*m)/det));if(cc>Cmax){Cmax=cc;Cwhere=[sec,i,q];}
  if(sec)F[2]+=H;maxR=Math.max(maxR,Math.hypot(F[0],F[1],F[2]-H/2));hmin=Math.min(hmin,dot(F,n)-H/2*n[2]);if(i%Math.max(2,2*Math.floor(r.M.N/24))===0)for(let b=0;b<3;b++){const w=q+2*Math.PI*b/3;cloud.push([F[0]*Math.cos(w)-F[1]*Math.sin(w),F[0]*Math.sin(w)+F[1]*Math.cos(w),F[2]]);}
  const vs=dot(Y,V)/v;oPush([E,g,v,vs,det/g*v]);a.push({E,f,g,det,v,vs,F});}
  function oPush(w){for(let h=0;h<5;h++)sum[h]+=w[h]/Q;}
  const [Eh,Gh,R,Rs,Ahm]=sum,Ah=Ahm/R,ps=ft.op(a.map(v=>(v.vs/R-v.v*Rs/R**2)/3),-1);
  for(let j=0;j<Q;j++){let {E,g,f,v,det}=a[j],V=f/Math.sqrt(Eh*Gh),ee=E/Eh-1,gg=g/Gh-1;graw=Math.max(graw,Math.abs((ee+gg)/2)+Math.hypot((ee-gg)/2,V));let m=(f/v-R*(ps[j]-ps[0]))/Math.sqrt(Ah),u=det/(g*Ah)-1+m*m;
   gc=Math.max(gc,Math.abs(u/2)+Math.hypot(u/2,m));}
  const u=a[0].F,v=a[Q/2].F,dz=u[2]-v[2],dm=Math.hypot(u[0]-v[0],dz),mh=Math.max(Math.abs((u[2]+v[2])/2),Math.abs(H-(u[2]+v[2])/2)),d=u[0]*v[0]>=dz**2/2&&Math.SQRT2*mh>2*dm?dm:Math.abs(Math.abs(u[0])-Math.abs(v[0]));mMark=Math.max(mMark,d);
 }perSeg.push([graw,gc]);G=Math.max(G,graw);Garc=Math.max(Garc,gc);}
 for(const [s,t] of [[0,-1],[2,0]]){let gap=Array(6).fill(0);for(let m=0;m<Q;m++){const q=2*Math.PI*m/(3*Q),u=world(rows[s].at(-1),s,q,e),v=world(rows[1].at(t),1,q,e);if(s===0)v[0][2]+=H;for(let j=0;j<6;j++){const f=s===0&&(j===1||j===4)?-1:1;gap[j]=Math.max(gap[j],Math.hypot(...u[j].map((p,k)=>p-f*v[j][k])));}}seams.push(gap);}
 return {e,G,Garc,C:Cmax,Cwhere,perSeg,seams,hmin,centered2R:2*maxR,mark:mMark,cloud};}
module.exports={compile,world,audit};
