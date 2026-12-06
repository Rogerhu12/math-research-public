import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-threefold-volterra-and-radial-scalar-kernel.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
function bumpProfile(t,a,d) {
 const x=(t-a)/d;if(Math.abs(x)>=1)return [0,0,0];const r=1-x*x,h=Math.exp(1-1/r),b=-2*x/(r*r*d),e=-(2+6*x*x)/(r*r*r*d*d);return [h,h*b,h*(b*b+e)];
}
function spectralOps(N){
 function fft(r,i,inverse=false){for(let a=1,j=0;a<N;a++){let k=N>>1;for(;j&k;k>>=1)j^=k;j^=k;if(a<j){[r[a],r[j]]=[r[j],r[a]];[i[a],i[j]]=[i[j],i[a]];}}
 for(let k=2;k<=N;k*=2){let t=(inverse?2:-2)*Math.PI/k,c=Math.cos(t),s=Math.sin(t);for(let a=0;a<N;a+=k){let u=1,v=0;for(let j=0;j<k/2;j++){let p=a+j,q=p+k/2,x=r[q]*u-i[q]*v,y=i[q]*u+r[q]*v;r[q]=r[p]-x;i[q]=i[p]-y;r[p]+=x;i[p]+=y;let b=u*c-v*s;v=u*s+v*c;u=b;}}}
 if(inverse)for(let j=0;j<N;j++){r[j]/=N;i[j]/=N;}}
 function derive(v,P){const re=v.slice(),im=new Float64Array(N);fft(re,im);for(let j=0;j<N;j++){const n=j>N/2?j-N:j,k=Math.abs(n)>P?0:3*n,x=-k*im[j];im[j]=k*re[j];re[j]=x;}fft(re,im,true);return re;}
 function project(v,P){const re=v.slice(),im=new Float64Array(N);fft(re,im);for(let j=P+1;j<N-P;j++)re[j]=im[j]=0;fft(re,im,true);return re;}
 function l1(v){const a=v.slice(),b=new Float64Array(N);fft(a,b);let s=0;for(let j=0;j<N;j++)s+=Math.hypot(a[j],b[j])/N;return s;}
 return {fft,derive,project,l1};
}
function makeSpeeds(K,T,lambda,N,t0,t1,bumpCenter,bumpWidth){
 const R=K.mesh(T.data.gamma,T.data.c).R, times=[0];for(const r of R)times.push(times.at(-1)+r.at(.5).dt);
 const {fft}=spectralOps(N);
 function get(y){
   const time=t0+(t1-t0)*Math.sin(y/2)**2,dy=.5*(t1-t0)*Math.sin(y);
   let lo=0,hi=R.length;while(lo+1<hi){const j=(lo+hi)>>1;if(times[j]<=time)lo=j;else hi=j;}
   const x=(time-times[lo])/(times[lo+1]-times[lo]);
   const f=T.coefficients(lo,x),raw=R[lo].at(x),[hh,b,dd]=bumpProfile(time,bumpCenter,bumpWidth),w=raw.w*Math.exp(lambda*hh),u=raw.u+lambda*b,k=raw.k-lambda*dd,w2=w*w;
   const ar=Array.from({length:5},()=>new Float64Array(N)),ai=Array.from({length:5},()=>new Float64Array(N));
   for(let j=0;j<f.length;j++){const n=3*j,a=f[j][0]*N/2,p=f[j][1]*N/2,m=(N-j)%N;
     ar[0][j]+=a;ar[0][m]+=a;ar[1][j]+=p;ar[1][m]+=p;ai[2][j]+=n*a;ai[2][m]-=n*a;ai[3][j]+=n*p;ai[3][m]-=n*p;ar[4][j]-=n*n*a;ar[4][m]-=n*n*a;
   }
   for(let j=0;j<5;j++)fft(ar[j],ai[j],true);
   const cp=new Float64Array(N),cm=new Float64Array(N);
   for(let j=0;j<N;j++){const v=ar[0][j],p=ar[1][j],va=ar[2][j],M=ar[3][j]-u*va,C=ar[4][j]+u*p-w2,V=2*w2*v-p*p-va*va,rad=Math.sqrt(Math.max(0,-k*V));cp[j]=dy*(-M+rad)/C;cm[j]=dy*(-M-rad)/C;}
   return [cp,cm];
 }
 const cuts=times.filter(t=>t>t0+1e-12&&t<t1-1e-12).map(t=>2*Math.asin(Math.sqrt((t-t0)/(t1-t0))));
 return {get,cuts:[0,...cuts,Math.PI]};
}
function hermBasis(x){
 const ns=[0,.5,1],val=[],der=[];for(let j=0;j<3;j++){
 const p=ns[j],q=ns[(j+1)%3],r=ns[(j+2)%3],u=(x-q)*(x-r)/((p-q)*(p-r)),du=(2*x-q-r)/((p-q)*(p-r)),s=(2*p-q-r)/((p-q)*(p-r)),ii=x-p;
 val.push((1-2*ii*s)*u*u,ii*u*u);der.push(-2*s*u*u+2*(1-2*ii*s)*u*du,u*u+2*ii*u*du);
 }return [val,der];
}
function labelTransport(speed,init,{N=512,P=160,steps=800}={}){
 const {derive,project,l1}=spectralOps(N),arr=()=>new Float64Array(N),L=2*Math.PI/3;
 const g0=Float64Array.from({length:N},(_,j)=>init.reduce((s,v,n)=>s+v*Math.sin((n+1)*2*Math.PI*j/N),0));
 const g=[g0.slice(),g0.slice()],cost=[0,0],prob=[0,0],tail=[0,0],max=[0,0],dydx=[0,0],per=[],n0=speed.cuts.length;let count=0;
 const rhs=(x,c)=>{const d=derive(x,P);for(let i=0;i<N;i++)d[i]=-c[i]*(1+d[i]);return project(d,P);};
 const ax=(a,s,b)=>Float64Array.from(a,(v,i)=>v+s*b[i]);
 const rk=(x,h,c0,m,c1)=>{const a=rhs(x,c0),b=rhs(ax(x,h/2,a),m),c=rhs(ax(x,h/2,b),m),d=rhs(ax(x,h,c),c1);return {x:Float64Array.from(x,(v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6),d:a};};
 let last=speed.get(0);
 for(let panel=0;panel<n0-1;panel++){const A=speed.cuts[panel],B=speed.cuts[panel+1],nStep=Math.max(1,Math.ceil((B-A)*steps/Math.PI)),h=(B-A)/nStep;let pc=0;
  for(let l=0;l<nStep;l++){const y=A+l*h,m=speed.get(y+h/2),q=speed.get(y+h/4),s=speed.get(y+.75*h),e=speed.get(y+h),midWeights=[hermBasis(.25),hermBasis(.75)];
   for(let j=0;j<2;j++){const f0=g[j],f1=rk(f0,h/2,last[j],q[j],m[j]),f2=rk(f1.x,h/2,m[j],s[j],e[j]),de=rhs(f2.x,e[j]),cols=[f0,f1.d,f1.x,f2.d,f2.x,de];let top=0,wt=0;
    for(let k=0;k<2;k++){const [cv,cd]=midWeights[k],M=k?s:q,gv=arr(),gd=arr();for(let v=0;v<6;v++){const aa=cv[v]*(v%2?h:1),bb=cd[v]*(v%2?1:1/h);for(let i=0;i<N;i++){gv[i]+=aa*cols[v][i];gd[i]+=bb*cols[v][i];}}
    const da=derive(gv,P);for(let i=0;i<N;i++)gd[i]+=M[j][i]*(1+da[i]);
    const norm=l1(gd);top=Math.max(top,norm);wt=Math.max(wt,...gd.map(Math.abs));
    }
    cost[j]+=top*h;prob[j]+=wt*h;max[j]=Math.max(max[j],top);pc=Math.max(pc,top);g[j]=f2.x;
   }
   last=e;count++;
  }per.push([panel,pc,A,B]);
 }
 const d=Float64Array.from(g[1],(v,i)=>(v-g[0][i])/L),range=[Math.min(...d),Math.max(...d)];return {P,N,count,range,cost,prob,max,residualSector:(cost[0]+cost[1])/L,most:per.sort((a,b)=>b[1]-a[1]).slice(0,6)};
}
export async function labelObservation(lambda,{N=512,P=160,steps=850}={}){
 const seed=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-amplitude-focused-threefold-34-cos-seed.json',import.meta.url),'utf8'));
 const {labels}=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-threefold-589-eulerian-label-seed.json',import.meta.url),'utf8'));
 const key=String(lambda),init=labels[key]?.init;if(!init)throw Error('No frozen initial label for this parameter');
 const K=createFocusedPolarComputation({radialOrder:4,angularOrder:2,warp:.43}),nodes=await readScalarNodes();
 const lengths=K.mesh(seed.gamma,seed.c).R.map(row=>row.at(.5).dt);
 const T=makeFrozenScalarTrial(K,{c:seed.c,gamma:seed.gamma,mode:3,angularDegree:128,constant:0,lengths,nodes:nodes.map(row=>[0,1,2].map(k=>row.map(v=>v[k])))});
 const speeds=makeSpeeds(K,T,lambda,N,4.671418654057407,6.230928312101514,5.482363676240343,.717374442700289);
 return labelTransport(speeds,init,{N,P,steps});
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await labelObservation(Number(process.argv[2]||-.0000875)),null,2));
