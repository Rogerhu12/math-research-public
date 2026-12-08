'use strict';
const {FFT}=require('./r389_receiver_core');
const mod=(i,n)=>(i%n+n)%n,period=2*Math.PI/3;
function lag(v,x){let val=0,der=0;for(let j=0;j<4;j++){let a=1,d=0;for(let k=0;k<4;k++)if(j!==k){d=(d*(x-k)+a)/(j-k);a*= (x-k)/(j-k);}val+=a*v[j];der+=d*v[j];}return [val,der];}
function stencil(i,n){
 const a=Math.max(0,Math.min(n-4,i-2)),v=[];
 for(let k=a;k<=a+4;k++){let w=0;for(let l=a;l<=a+4;l++)if(l!==k){let f=1/(k-l);for(let m=a;m<=a+4;m++)if(m!==k&&m!==l)f*=(i-m)/(k-m);w+=f;}v.push([k,w]);}return v;
}
function chart(at,L,N,Q){
 if(N<5||Q<8||(Q&(Q-1)))throw Error('grid for radial stencil and angular FFT');
 const S=N+1,n=S*Q,ds=L/N,dq=period/Q,H=Array.from({length:n},(_,k)=>at(ds*Math.floor(k/Q),dq*(k%Q))),ff=new FFT(Q),rows=(f)=>Array.from({length:S},(_,i)=>Array.from({length:Q},(_,j)=>f(i,j)));
 function rawD(a,dim,step){if(dim===1)return a.map(x=>ff.op(x,1).map(v=>3*v));
  return rows((i,j)=>stencils[i].reduce((v,[k,w])=>v+w*a[k][j],0)/step);}
 if(H.some(v=>v.length<6||v.some(x=>!Number.isFinite(x))||v[0]<=0||v[0]*v[2]-v[1]*v[1]<=1e-14))throw Error("singular input coordinates");
 const stencils=Array.from({length:S},(_,i)=>stencil(i,N)),K=Array.from({length:9},()=>new Float64Array(n)),g2=[.5-.5/Math.sqrt(3),.5+.5/Math.sqrt(3)],node=[[0,0],[0,1],[1,0],[1,1]];
 for(let i=0;i<N;i++)for(let j=0;j<Q;j++){const ids=node.map(([x,y])=>(i+x)*Q+mod(j+y,Q)),hh=ids.map(v=>H[v]);
  for(const u of g2)for(const v of g2){const a=(1-u)*(1-v),b=(1-u)*v,c=u*(1-v),d=u*v,metric=[0,1,2].map(k=>a*hh[0][k]+b*hh[1][k]+c*hh[2][k]+d*hh[3][k]),[E,F,G]=metric,fac=ds*dq/(4*Math.sqrt(E*G-F*F)),dr=[-(1-v)/ds,-v/ds,(1-v)/ds,v/ds],dp=[-(1-u)/dq,(1-u)/dq,-u/dq,u/dq];
   for(let k=0;k<4;k++)for(let l=0;l<4;l++){const h=(1+node[l][0]-node[k][0])*3+1+node[l][1]-node[k][1];K[h][ids[k]]+=fac*(G*dr[k]*dr[l]-F*(dr[k]*dp[l]+dp[k]*dr[l])+E*dp[k]*dp[l]);}
  }
 }
 function apply(x){const r=new Float64Array(n);for(let i=1;i<N;i++)for(let j=0;j<Q;j++){const v=i*Q+j;for(let k=0;k<9;k++){const dy=k%3-1,dx=Math.floor(k/3)-1;r[v]+=K[k][v]*x[(i+dx)*Q+mod(j+dy,Q)];}}return r;}
 const dot=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0),u=new Float64Array(n).map((_,k)=>Math.floor(k/Q)/N),res=apply(u).map(v=>-v),p=res.map((v,k)=>v/(K[4][k]||1));let z=dot(res,p),z0=z,it=0;
 for(;it<12*(N+Q)&&z>Math.max(z0*1e-24,1e-29);it++){const ap=apply(p),len=z/dot(p,ap);if(!Number.isFinite(len))throw Error('Dirichlet solve diverged');
  let next=0;for(let k=Q;k<n-Q;k++){u[k]+=len*p[k];res[k]-=len*ap[k];next+=res[k]*res[k]/K[4][k];}
  for(let k=Q;k<n-Q;k++)p[k]=res[k]/K[4][k]+next/z*p[k];z=next;
 }
 // Solve the conjugate angle as an independent harmonic function on the
 // periodic strip. Its full angular increment is period and both radial
 // boundaries have natural zero conormal flux. The two true mirrors fix gauge.
 function actd(x){const v=new Float64Array(n);for(let i=0;i<=N;i++)for(let j=1;j<Q;j++){if(j===Q/2)continue;const k=i*Q+j;for(let t=0;t<9;t++){const g=i+Math.floor(t/3)-1;if(g>=0&&g<=N)v[k]+=K[t][k]*x[g*Q+mod(j+t%3-1,Q)];}}return v;}
 const off=new Float64Array(n),drhs=new Float64Array(n);for(let i=0;i<=N;i++)for(let j=1;j<Q;j++)if(j!==Q/2){const k=i*Q+j;for(let t=0;t<9;t++)drhs[k]-=K[t][k]*((t%3)-1)*dq;}
 let dres=drhs.slice(),ddir=dres.map((v,k)=>v/K[4][k]),dz=dot(dres,ddir),dz0=dz,dit=0;
 for(;dit<16*(N+Q)&&dz>Math.max(dz0*1e-25,1e-31);dit++){const a=actd(ddir),step=dz/dot(ddir,a);if(!Number.isFinite(step))throw Error('dual angle degeneracy');let next=0;for(let v=0;v<n;v++){off[v]+=step*ddir[v];dres[v]-=step*a[v];next+=dres[v]**2/K[4][v];}for(let v=0;v<n;v++)ddir[v]=dres[v]/K[4][v]+next/dz*ddir[v];dz=next;}
 let ef=0;for(let j=0;j<Q;j++){const k=N*Q+j;for(let t=0;t<6;t++)ef+=K[t][k]*u[(N+Math.floor(t/3)-1)*Q+mod(j+t%3-1,Q)];}const trueT=period/ef;
 const U=rows((i,j)=>u[i*Q+j]),Gs=rawD(U,0,ds),Gp=rawD(U,1,dq),sc=[],mat=[],flux=[],rawMap=[];
 function mix(i,j,f,v){return v[i][j]+f*(v[i+1][j]-v[i][j]);}
 let minRad=Infinity,minTheta=Infinity;
 for(let ii=0;ii<=N;ii++){const level=ii/N,w=[],s=[],der=[],dualp=[];for(let j=0;j<Q;j++){let lo=0,hi=N;while(hi-lo>1){const k=(hi+lo)>>1;if(U[k][j]<level)lo=k;else hi=k;}const d=U[lo+1][j]-U[lo][j];if(d<=0)throw Error('radial fold');
   const q0=Math.max(0,Math.min(lo-1,N-3)),ivals=[0,1,2,3].map(k=>U[q0+k][j]);let x=lo-q0+(level-U[lo][j])/d;
   for(let t=0;t<4;t++){const [val,der]=lag(ivals,x);if(!(der>0))throw Error('radial inverse derivative');x=Math.max(lo-q0,Math.min(lo-q0+1,x-(val-level)/der));}
   const samp=f=>lag([0,1,2,3].map(k=>f(q0+k)),x)[0],ds0=(q0+x)*ds,[e,m,g]=at(ds0,j*dq),us=samp(k=>Gs[k][j]),uq=samp(k=>Gp[k][j]),v=(g*us*us-2*m*us*uq+e*uq*uq)/(Math.sqrt(e*g-m*m)*us);
   minRad=Math.min(minRad,us);minTheta=Math.min(minTheta,v);if(!(v>0&&us>0))throw Error('harmonic coordinate fold');s.push(ds0);der.push(v);dualp.push(j*dq+samp(k=>off[k*Q+j]));}
  let avg=der.reduce((a,x)=>a+x/Q,0),raw=ff.op(der.map(x=>x/avg-1),-1);flux.push(avg);for(let j=0;j<Q;j++)w.push(dualp[j]);w.push(period);s.push(s[0]);rawMap.push(w);
  const ss=[],pp=[];let j=0;for(let k=0;k<Q;k++){const th=k*dq;while(j+1<Q&&w[j+1]<th)j++;const ks=[j-1,j,j+1,j+2],map=ks.map(k=>w[mod(k,Q)]+Math.floor(k/Q)*period),ssv=ks.map(k=>s[mod(k,Q)]);let x=1+(th-w[j])/(w[j+1]-w[j]);for(let u=0;u<4;u++){const [v,d]=lag(map,x);if(!(d>0))throw Error('angular inverse derivative');x=Math.max(1,Math.min(2,x-(v-th)/d));}ss.push(lag(ssv,x)[0]);pp.push((j+x-1)*dq);}sc.push(ss);mat.push(pp);
 }
 const T=trueT,dt=T/N,St=rawD(sc,0,dt),Sq=rawD(sc,1,dq),offset=mat.map(r=>r.map((v,j)=>v-j*dq)),Pt=rawD(offset,0,dt),Pq=rawD(offset,1,dq).map(r=>r.map(v=>v+1)),A=[],HH=[],hopf=[],stats={orth:0,conformal:0,minJac:Infinity};
 for(let i=0;i<S;i++){A.push([]);HH.push([]);hopf.push([]);for(let j=0;j<Q;j++){const r=at(sc[i][j],mat[i][j]),[e,f,g,l,m,h]=r,x=St[i][j],y=Pt[i][j],v=Sq[i][j],w=Pq[i][j],J=x*w-y*v,form=(a,b,c)=>[a*x*x+2*b*x*y+c*y*y,a*x*v+b*(x*w+y*v)+c*y*w,a*v*v+2*b*v*w+c*w*w],[E,F,G]=form(e,f,g),[ell,mix,nn]=form(l,m,h),av=(E+G)/2;
   if(!(av>0&&J>0)||![F,E,G,ell,mix,nn].every(Number.isFinite))throw Error("singular transformed grid");A[i].push(av);HH[i].push((e*h+g*l-2*f*m)/(2*(e*g-f*f)));hopf[i].push([(ell-nn)/4,-mix/2]);if(Math.abs(F)/av>stats.orth){stats.orth=Math.abs(F)/av;stats.orthAt={i,j,s:sc[i][j],p:mat[i][j],tt:E,tq:F,qq:G,St:x,Pt:y,Sq:v,Pq:w,native:[e,f,g]};}if(Math.abs(E-G)/(2*av)>stats.conformal){stats.conformal=Math.abs(E-G)/(2*av);stats.conformalAt={i,j,s:sc[i][j],p:mat[i][j]};}stats.minJac=Math.min(stats.minJac,J);}
 }
 return {N,Q,T,period,t:Array.from({length:S},(_,i)=>i*dt),A,At:rawD(A,0,dt),Aq:rawD(A,1,dq),H:HH,P:hopf,material:{s:sc,p:mat,St,Sq,Pt,Pq},diagnostic:{dualIts:dit,dualResidual:Math.sqrt(dz/(dz0||1)),iterations:it,relativeResidual:Math.sqrt(z/(z0||1)),minRad,minTheta,fluxRange:[Math.min(...flux),Math.max(...flux)],...stats}};
}
module.exports={chart,period};
