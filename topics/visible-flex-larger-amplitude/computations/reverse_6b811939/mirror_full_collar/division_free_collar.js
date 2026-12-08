'use strict';
const {create}=require('./alpha_metric'),{makeSpin,positiveMetric}=require('../r389_cap_tangent'),{parameters,base}=require('./two_mode_meridian_word'),{linearBand}=require('./radial_band_lu');
const capSeeds=new Map();
function run(x,amp,opt={},prior=null){const w=parameters(x,opt.base||base),g=create(w,opt.radial||2048),J=opt.J||5,M=J+1,F=2*J+1,V=F+M,W=V+M,Nr=opt.per||7,ends=[0];let tm=0;for(let i=0;i<w.length.length;i++){tm+=w.length[i];ends.push(tm-w.w[i]/2,tm+w.w[i]/2);}
 const times=ends.slice(0,-1).flatMap((a,i)=>Array.from({length:Nr},(_,j)=>a+j*(ends[i+1]-a)/Nr)).concat(g.T),N=times.length-1,steps=times.slice(0,-1).map((a,i)=>times[i+1]-a),grid=Array.from({length:2*N+1},(_,i)=>g.at(i%2?(times[i>>1]+times[(i>>1)+1])/2:times[i>>1])),rot=grid.map(v=>Math.sqrt(1-v.p*v.p)/v.r),root=grid.at(-1),disk=makeSpin(positiveMetric(root.r,-root.p,null),J,opt.Nr||13,'m'),cache=new Map(),Q=6*J+4;
 function gauss(y,t,jac){
 const p=new Float64Array(M),a=jac?new Float64Array(M*V):null,n0=rot[t],l0=grid[t].K/n0;
 for(let k=0;k<M;k++){p[k]=l0*y[k]+n0*y[F+k];if(!Number.isFinite(p[k])||Math.max(Math.abs(y[k]),Math.abs(y[F+k]))>60)throw Error('divergent form');if(a){a[k*V+k]=l0;a[k*V+F+k]=n0;}}
 for(let i=0;i<M;i++)for(let j=0;j<M;j++){const ni=y[i],lj=y[F+j],mi=i?y[J+i]:0,mj=j?y[J+j]:0,h=i+j,v=Math.abs(i-j);
 p[v]+=(ni*lj-mi*mj)/2;if(h<M)p[h]+=(ni*lj+mi*mj)/2;
 if(a){for(const [k,sign] of [[v,-1],[h,1]])if(k<M){let off=k*V;a[off+i]+=lj/2;a[off+F+j]+=ni/2;if(i&&j){a[off+J+i]+=sign*mj/2;a[off+J+j]+=sign*mi/2;}}}}
 return {p,a};}
 const U=grid.map(v=>{const a=new Float64Array(F*V);for(let j=0;j<M;j++){a[j*V+j]=-v.p;a[j*V+F+j]=v.p;if(j){a[j*V+J+j]=2*j;a[(J+j)*V+J+j]=-2*v.p;a[(J+j)*V+F+j]=-2*j;}}if(v.lapse!==undefined)for(let i=0;i<a.length;i++)a[i]*=v.lapse;return a;});
 const nonzero=Array.from({length:V},(_,j)=>Array.from({length:F},(_,i)=>i).filter(i=>U.some(a=>a[i*V+j])));
 const mul=(A,y)=>{const f=new Float64Array(F);for(let j=0;j<F;j++)for(let k=0;k<V;k++)f[j]+=A[j*V+k]*y[k];return f;};
 const n=N*W+V,sy=prior&&prior.length===n?Float64Array.from(prior):new Float64Array(n),history=[];
 function calc(y,jac){const z=new Float64Array(n),mat=jac?linearBand(n,2*W):null,mc=[];for(let j=1;j<=J;j++){const fix=opt.chart?opt.chart.includes(j):j<=2,k=fix?j:J+j;z[j-1]=y[k]-(fix?amp[j-1]||0:0);if(jac)mat.put(j-1,k,1);}
 function alg(j,t){const f=gauss(y.subarray(j*W,j*W+V),t,jac),r=J+j*W;for(let k=0;k<M;k++){z[r+k]=f.p[k];if(jac)for(let u=0;u<V;u++)mat.put(r+k,j*W+u,f.a[k*V+u]);}}
 for(let i=0;i<N;i++){alg(i,2*i);const h=steps[i],row=J+i*W+M,a=y.subarray(i*W,i*W+V),b=y.subarray((i+1)*W,(i+1)*W+V),l=U[2*i],r=U[2*i+2],mid=U[2*i+1],la=mul(l,a),rb=mul(r,b),v=new Float64Array(V);
 for(let k=0;k<F;k++)v[k]=(a[k]+b[k])/2+h*(la[k]-rb[k])/8;
 for(let k=0;k<M;k++)v[F+k]=y[i*W+V+k];mc.push(v);const mix=mul(mid,v),gs=gauss(v,2*i+1,jac);
 for(let k=0;k<F;k++)z[row+k]=b[k]-a[k]-h*(la[k]+4*mix[k]+rb[k])/6;for(let k=0;k<M;k++)z[row+F+k]=gs.p[k];
 if(jac){for(let k=0;k<V;k++){const A=k<F?mid:gs.a,kk=k<F?k:k-F;for(let j=0;j<V;j++){let L=j<F?A[kk*V+j]/2:0,R=L;for(const u of nonzero[j]){const t=h*A[kk*V+u]/8;L+=t*l[u*V+j];R-=t*r[u*V+j];}if(k<F){L=-(j===k?1:0)-h*(l[k*V+j]+4*L)/6;R=(j===k?1:0)-h*(r[k*V+j]+4*R)/6;}
 mat.put(row+k,i*W+j,L);mat.put(row+k,(i+1)*W+j,R);}
 for(let j=0;j<M;j++)mat.put(row+k,i*W+V+j,A[kk*V+F+j]*(k<F?-4*h/6:1));}}}
 alg(N,2*N);const b=y.subarray(N*W,N*W+V),m=Array.from(b.slice(M,F)).map(a=>-a),key=m.join(',');let cap=cache.get(key);if(!cap){try{cap=disk.fit(m,capSeeds.get(J+':'+opt.Nr));}catch{let p=disk.seed;for(let i=1;i<=8;i++){cap=disk.fit(m.map(z=>z*i/8),p);p=cap.y;}}cache.clear();cache.set(key,cap);capSeeds.set(J+':'+opt.Nr,cap.y);}
 const bc=cap.boundary(),col=jac?cap.response():null;for(let j=0;j<M;j++){const row=n-M+j;z[row]=b[j]+(j?0:rot.at(-1))-bc.n[j];if(jac){mat.put(row,N*W+j,1);for(let k=1;k<M;k++)mat.put(row,N*W+J+k,col[k-1].n[j]);}}
 return {z,mat,mc,cap,max:z.reduce((s,v)=>Math.max(s,Math.abs(v)),0)};}
 if(opt.evalOnly){const v=calc(sy,opt.evalOnly===2);return {g,grid,N,F,M,W,J,V,cap:v.cap,mc:v.mc,res:v.z,max:v.max,mat:v.mat,y:sy,m:[sy[M],sy[M+1]]};}
 let final;for(let k=0;k<(opt.newton||20);k++){const v=calc(sy,true);history.push(v.max);if(v.max<(opt.tol||3e-10)){final=v;break;}const dy=v.mat.solve(v.z.map(v=>-v));let ok=false;
 for(let s=1;s>1e-5;s/=2){const yy=sy.map((v,i)=>v+s*dy[i]);try{const t=calc(yy,false);if(t.max<v.max){sy.set(yy);ok=true;break;}}catch{}}if(!ok)throw Error('full tensor Newton stopped at '+v.max);}
 if(!final){final=calc(sy,false);if(final.max>2e-8)throw Error('full tensor Newton not converged '+final.max);}
 function unpack(y,t){const n=Array.from(y.slice(0,F)),l=Array.from(y.slice(F));n[0]+=rot[t];l[0]+=grid[t].K/rot[t];return[n,l];}
 const nd=Array.from({length:N+1},(_,i)=>unpack(sy.subarray(i*W,i*W+V),2*i)),md=final.mc.map((c,i)=>unpack(c,2*i+1));return{J,F,N,h:g.T/N,steps,grid,g,cap:final.cap,y:Array.from(sy),m:[sy[M],sy[M+1]],error:final.max,history,field:nd.map(v=>v[0]),ell:nd.map(v=>v[1]),mid:md.map(v=>v[0]),ellMid:md.map(v=>v[1])};}
module.exports={run};