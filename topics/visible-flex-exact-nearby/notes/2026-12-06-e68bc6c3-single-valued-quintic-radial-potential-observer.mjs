#!/usr/bin/env node
/* New floating observation only: complete physical scalar residual on the
 * saved conformal annulus. No nonlinear solve or interval proof is rerun.
 * The radial trial uses common first/second conformal jets and quintic pieces.
 * Ring means use the same fourth-order angular frame period; derivatives of
 * those means are solved implicitly to order two. Polar fills and rigorous
 * quadrature/Fourier remainder bounds are not claimed by this executable. */
import {readFileSync,writeFileSync} from 'node:fs';

export function unpackScalarSeed(seed) {
 const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/',map=new Int16Array(128).fill(-1);
 for(let i=0;i<64;i++)map[alphabet.charCodeAt(i)]=i;
 const text=seed.payload,buf=[];let acc=0,bits=0;
 for(let i=0;i<text.length;i++){const a=text.charCodeAt(i),v=a<128?map[a]:-1;if(v<0)continue;acc=acc*64+v;bits+=6;if(bits>=8){bits-=8;buf.push(Math.floor(acc/2**bits)&255);acc%=2**bits;}}
 const Z=Array.from({length:seed.rows},()=>new Float64Array(seed.cols));let offset=0;
 for(let j=0;j<seed.cols;j++){let last=0,delta=0;for(let i=0;i<seed.rows;i++){let word=0,power=1,b;do{if(offset>=buf.length)throw Error('short seed');b=buf[offset++];word+=(b%128)*power;power*=128;}while(b>=128);delta+=word%2?-(word+1)/2:word/2;last+=delta;Z[i][j]=last/seed.scale;}}
 if(offset!==buf.length)throw Error('long seed');
 return {Z,eps:seed.eps,gamma:seed.gamma};
}

export function makeScalarPotentialObserver(K,seed,options={}) {
 const mode=seed.mode||2,c=seed.c,z=unpackScalarSeed(seed),n=c.n,ng=options.angles||48,sub=options.angularSubsteps||4;
 const count=ng*sub,L=Math.PI/mode,dh=L/count,{R}=K.mesh(z.gamma,c),N=R.length,mat=K.basis(n,c.ma);
 if(N+1!==z.Z.length)throw Error('wrong metric/seed panel identity');
 const GLX=[.3399810435848563,.8611363115940526],GLW=[.6521451548625461,.3478548451374538];
 function quad(f,a=0,b=1){const h=(b-a)/2,m=(a+b)/2;let out=0;for(let j=0;j<2;j++)out+=GLW[j]*(f(m-h*GLX[j])+f(m+h*GLX[j]));return h*out;}
 const lengths=R.map(r=>quad(t=>r.at(t).dt)),nodeR=R.map(r=>r.at(0)).concat([R.at(-1).at(1)]);
 const cos=[],sin=[];
 for(let i=0;i<=2*count;i++){const t=i*dh/2;cos.push(Float64Array.from({length:n},(_,j)=>Math.cos(mode*(j+1)*t)));sin.push(Float64Array.from({length:n},(_,j)=>Math.sin(mode*(j+1)*t)));}
 function kdot(i,t){const hh=.00025,sg=t<.5?1:-1,row=R[i];let v=0;const ww=[-25,48,-36,16,-3];for(let j=0;j<5;j++)v+=ww[j]*row.at(t+sg*hh*j).k;return sg*v/(12*hh*row.at(t).dt);}
 const nodeD=[],nodeDD=[];
 for(let i=0;i<=N;i++){
  const row=nodeR[i],y=z.Z[i],F=K.fields(mat,row,y,z.eps,false).out;
  const kp=i<N?kdot(i,0):kdot(N-1,1),e=1e-5/Math.max(1,...F.map(Math.abs));
  const a=K.fields(mat,{...row,u:row.u-e*row.k,k:row.k+e*kp},y.map((v,j)=>v+e*F[j]),z.eps,false).out;
  const b=K.fields(mat,{...row,u:row.u+e*row.k,k:row.k-e*kp},y.map((v,j)=>v-e*F[j]),z.eps,false).out;
  nodeD.push(F);nodeDD.push(Float64Array.from(F,(_,j)=>(a[j]-b[j])/(2*e)));
 }
 const polys=R.map((_,i)=>{const ell=lengths[i];return Array.from({length:2*n},(_,j)=>{
  const y=z.Z[i][j],v=ell*nodeD[i][j],a=ell*ell*nodeDD[i][j],D=z.Z[i+1][j]-y-v-a/2,E=ell*nodeD[i+1][j]-v-a,G=ell*ell*nodeDD[i+1][j]-a;
  return [y,v,a/2,10*D-4*E+G/2,-15*D+7*E-G,6*D-3*E+G/2];
 });});
 function trace(i,t){const ell=lengths[i],s=t===0?0:t===1?1:quad(q=>R[i].at(q).dt,0,t)/ell;
  return polys[i].map(a=>[a[0]+s*(a[1]+s*(a[2]+s*(a[3]+s*(a[4]+s*a[5])))),
    (a[1]+s*(2*a[2]+s*(3*a[3]+s*(4*a[4]+s*5*a[5]))))/ell,
    (2*a[2]+s*(6*a[3]+s*(12*a[4]+s*20*a[5])))/(ell*ell)]);
 }
 const J=(x,d=0,dd=0)=>[x,d,dd],add=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),scale=(a,k)=>a.map(x=>k*x);
 const mul=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];
 const root=a=>{const s=Math.sqrt(a[0]);if(!(s>0))throw Error('jet sqrt');return [s,a[1]/(2*s),a[2]/(2*s)-a[1]**2/(4*s**3)];};
 const inv=a=>[1/a[0],-a[1]/a[0]**2,2*a[1]**2/a[0]**3-a[2]/a[0]**2],div=(a,b)=>mul(a,inv(b));
 let maxPeriod=0,maxMeanDerivative=0,minMeanDerivative=Infinity,center=null;
 function angularData(i,t){
  const row=R[i].at(t),y=trace(i,t),u=J(row.u,-row.k,-kdot(i,t)),w=J(row.w,row.u*row.w,(row.u**2-row.k)*row.w),rho=root(add(J(1),neg(mul(u,u)))),A=[],B=[];
  for(let l=0;l<=2*count;l++){let a=J(0),b=J(0);for(let j=0;j<n;j++){for(let d=0;d<3;d++){a[d]+=y[j][d]*cos[l][j];b[d]+=y[n+j][d]*sin[l][j];}}A.push(a);B.push(b);}
  return {row,y,u,w,rho,A,B};
 }
 function yaw(data,mean){
  const {row,rho,A,B}=data,ru=rho[0],eps=z.eps,dl=-ru*eps;
  const rhs=(l,Y)=>{
   const a=-ru*(1+eps*(A[l][0]+mean)),b=ru*eps*B[l][0],d=-row.u;
   return [b*Y[2]-d*Y[1],d*Y[0]-a*Y[2],a*Y[1]-b*Y[0],
    b*Y[5]-d*Y[4],d*Y[3]-a*Y[5]-dl*Y[2],a*Y[4]-b*Y[3]+dl*Y[1]];
  };
  let Y=[0,1,0,0,0,0];
  for(let l=0;l<count;l++){const a=rhs(2*l,Y),b=rhs(2*l+1,Y.map((v,j)=>v+dh*a[j]/2)),d=rhs(2*l+1,Y.map((v,j)=>v+dh*b[j]/2)),e=rhs(2*l+2,Y.map((v,j)=>v+dh*d[j]));Y=Y.map((v,j)=>v+dh*(a[j]+2*b[j]+2*d[j]+e[j])/6);}
  return {f:Y[1]-Math.cos(L),df:Y[4]};
 }
 function meanAt(data){
  let mean=K.meanOnly(mat,data.row,data.y.map(a=>a[0]),z.eps),v;
  for(let j=0;j<7;j++){v=yaw(data,mean);if(Math.abs(v.f)<4e-15)break;mean-=v.f/v.df;}
  v=yaw(data,mean);maxPeriod=Math.max(maxPeriod,Math.abs(v.f));minMeanDerivative=Math.min(minMeanDerivative,Math.abs(v.df));maxMeanDerivative=Math.max(maxMeanDerivative,Math.abs(v.df));
  if(!Number.isFinite(mean)||Math.abs(v.f)>2e-11)throw Error('accurate ring period failed');
  return {mean,df:v.df};
 }
 function frame(data,mj,order,keep){
  const {u,w,rho,A,B}=data,dim=12*order,qp=A.map((a,l)=>[mul(rho,add(J(1),scale(add(a,mj),z.eps))),scale(mul(rho,B[l]),z.eps)]);
  function put(out,to,C,Y,from,sign){out[to]+=sign*C[0]*Y[from];if(order===3){out[to+1]+=sign*(C[1]*Y[from]+C[0]*Y[from+1]);out[to+2]+=sign*(C[2]*Y[from]+2*C[1]*Y[from+1]+C[0]*Y[from+2]);}}
  function rhs(l,Y){const out=new Float64Array(dim),[q,p]=qp[l];for(let k=0;k<3;k++){const x=k*order,uu=(k+3)*order,vv=(k+6)*order,nn=(k+9)*order;put(out,x,w,Y,vv,1);put(out,uu,u,Y,vv,1);put(out,uu,p,Y,nn,1);put(out,vv,u,Y,uu,-1);put(out,vv,q,Y,nn,1);put(out,nn,p,Y,uu,-1);put(out,nn,q,Y,vv,-1);}return out;}
  let Y=new Float64Array(dim);Y[3*order]=1;Y[7*order]=1;Y[11*order]=1;const rows=keep?[Y]:[];
  for(let l=0;l<count;l++){const a=rhs(2*l,Y),b=rhs(2*l+1,Y.map((v,j)=>v+dh*a[j]/2)),d=rhs(2*l+1,Y.map((v,j)=>v+dh*b[j]/2)),e=rhs(2*l+2,Y.map((v,j)=>v+dh*d[j]));Y=Y.map((v,j)=>v+dh*(a[j]+2*b[j]+2*d[j]+e[j])/6);if(keep&&(l+1)%sub===0)rows.push(Y);}
  const get=(row,k)=>order===3?Array.from(row.slice(3*k,3*k+3)):J(row[k]);
  const ex=get(Y,6),ez=get(Y,8),den=root(add(mul(ex,ex),mul(ez,ez))),cb=neg(div(ex,den)),sb=div(ez,den),dx=add(mul(cb,get(Y,0)),neg(mul(sb,get(Y,2)))),rad=add(scale(get(Y,1),Math.cos(L)/Math.sin(L)),neg(dx));
  const calibrated=keep?rows.map(row=>{const o=[];for(let j=0;j<12;j+=3){const x=get(row,j),zz=get(row,j+2);o.push(add(mul(cb,x),neg(mul(sb,zz))),get(row,j+1),add(mul(sb,x),mul(cb,zz)));}o[0]=add(o[0],rad);return o;}):[];
  return {rows:calibrated,sb,period:get(Y,7),rad};
 }
 function value(i,t){const a=angularData(i,t),{mean}=meanAt(a),f=frame(a,J(mean),1,false);return {speed:a.row.w*a.row.dt*f.sb[0],sb:f.sb[0]};}
 const axis=[0];
 function advanceAxis(){if(axis.length>N)return false;const i=axis.length-1;axis.push(axis[i]+quad(t=>value(i,t).speed));return true;}
 function setCenter(x){if(axis.length!==N+1)throw Error('finish axis first');center=x===undefined?axis[N]/2:x;return center;}
 function dct(a){const cf=new Float64Array(ng+1);for(let m=0;m<=ng;m++){let s=(a[0]+a[ng]*(m%2?-1:1))/2;for(let j=1;j<ng;j++)s+=a[j]*Math.cos(Math.PI*m*j/ng);cf[m]=2*s/ng;}cf[0]/=2;cf[ng]/=2;return cf;}
 function angularDerivatives(a){const cf=dct(a),d=new Float64Array(ng+1),dd=new Float64Array(ng+1);for(let j=0;j<=ng;j++)for(let m=1;m<=ng;m++){const ang=Math.PI*m*j/ng,om=mode*m;d[j]-=om*cf[m]*Math.sin(ang);dd[j]-=om*om*cf[m]*Math.cos(ang);}return {d,dd,cf};}
 function observeCell(i,t=.5){
  if(center===null)throw Error('set center');const data=angularData(i,t),{mean,df}=meanAt(data);
  const f0=frame(data,J(mean),3,false),dmean=-f0.period[1]/df;
  const f1=frame(data,J(mean,dmean),3,false),ddmean=-f1.period[2]/df;
  const f=frame(data,J(mean,dmean,ddmean),3,true),height=axis[i]+quad(q=>value(i,q).speed,0,t);
  const sh=data.row.w*f.sb[0],shh=data.row.w*(data.row.u*f.sb[0]+f.sb[1]);
  const ref=i<N/2?0:axis[N],base=(ref-center)**2/2;
  const vs=[],vt=[],vtt=[],positions=[];
  for(const row of f.rows){const x=row[0],y=row[1],zz=add(row[2],J(height-ref,sh,shh));const v=add(scale(add(add(mul(x,x),mul(y,y)),mul(zz,zz)),.5),scale(zz,ref-center));vs.push(v[0]);vt.push(v[1]);vtt.push(v[2]);positions.push([x[0],y[0],row[2][0]+height]);}
  const da=angularDerivatives(vs),dm=angularDerivatives(vt),out=[];let maxF=0,maxN=0,minW=Infinity,minC=Infinity,maxMetric=0;
  const {w,u,k}=data.row,Kgauss=k/(w*w);
  for(let j=0;j<=ng;j++){
   const grad=(vt[j]**2+da.d[j]**2)/(w*w),W=2*(vs[j]+base)-grad;
   const bs=(vtt[j]-u*vt[j])/(w*w)-1,bc=(da.dd[j]+u*vt[j])/(w*w)-1,bm=(dm.d[j]-u*da.d[j])/(w*w);
   const F=bs*bc-bm*bm-Kgauss*W,Nres=W>0?F/W**1.5:NaN;
   maxF=Math.max(maxF,Math.abs(F));maxN=Math.max(maxN,Math.abs(Nres));minW=Math.min(minW,W);minC=Math.min(minC,Math.abs(bc));
   const row=f.rows[j],Xtau=[row[0][1],row[1][1],row[2][1]+sh],VV=[row[6][0],row[7][0],row[8][0]],E=Xtau.reduce((s,x)=>s+x*x,0)/(w*w)-1,G=Xtau.reduce((s,x,l)=>s+x*VV[l],0)/w;
   maxMetric=Math.max(maxMetric,Math.abs(E),Math.abs(G));out.push({theta:j*L/ng,W,Bss:bs,Bst:bm,Btt:bc,F,N:Nres,E,G});
  }
  return {i,t,w,u,k,mean,dmean,ddmean,height,center,maxF,maxN,minW,minC,maxMetric,periodJets:f.period.map((x,j)=>j?x:x-Math.cos(L)),fields:out,positions,constant:base,spectralJets:{v:Array.from(da.cf),vt:Array.from(dm.cf),vtt:Array.from(dct(vtt))}};
 }
 return {panels:N,mode,angles:ng,advanceAxis,setCenter,observeCell,radialGrid:()=>({lengths:Array.from(lengths),nodes:nodeR.map(({w,u,k,dt})=>({w,u,k,dt}))}),
  metadata:()=>({axisEnd:axis.at(-1),axisCount:axis.length,center,minMeanDerivative,maxMeanDerivative,maxPeriod,quintic:true,polarCapsCertified:false})};
}

if(process.argv[1]&&new URL(import.meta.url).pathname===process.argv[1]){
 const file=process.argv[2]||new URL('./2026-12-06-e68bc6c3-amplitude-weak-germ-threefold-9-seed.json',import.meta.url);
 const seed=JSON.parse(readFileSync(file,'utf8'));
 const text=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-kernel.mjs',import.meta.url),'utf8').replace(/export /g,'').replace('return {vec,basis,mesh','return {fields,vec,basis,mesh');
 const K=new Function(text+';return createSmoothKernel;')()(seed.mode||2);
 const obs=makeScalarPotentialObserver(K,seed,{angles:+(process.argv[3]||48)});
 while(obs.advanceAxis()){}
 obs.setCenter();
 const cells=[];for(let i=0;i<obs.panels;i++){const r=obs.observeCell(i);const {fields,positions,spectralJets,...short}=r;cells.push(short);}
 const out={seed:file.toString(),metadata:obs.metadata(),cells};
 const target=process.argv[4];if(target)writeFileSync(target,JSON.stringify(out)+'\n');
 process.stdout.write(JSON.stringify({metadata:out.metadata,cells:cells.length,maxF:Math.max(...cells.map(x=>x.maxF)),maxN:Math.max(...cells.map(x=>x.maxN)),minW:Math.min(...cells.map(x=>x.minW)),maxMetric:Math.max(...cells.map(x=>x.maxMetric))})+'\n');
}
