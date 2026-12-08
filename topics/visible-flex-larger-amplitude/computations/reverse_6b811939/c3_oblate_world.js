'use strict';
const A=require('./c3_transfer'),P=require('./threefold_receiver_north'),{FFT}=require('./r389_receiver_core');
const sum=(x,y,t=1)=>x.map((v,i)=>v+t*y[i]),dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),times=(a,t)=>a.map(x=>x*t),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function word(opt={}){
 const C=opt.Cs??3.5,shape=opt.shape||[2.22,.81,.7],N=opt.N||300;
 function solve(t,full=false){return A.solve(A.polar(C,t,N),shape,N,full);}
 let lo=opt.lo??.85,hi=opt.hi??1.9,b=solve(lo);if(!b||!solve(hi)||b.cross*solve(hi).cross>0)throw Error('unbracketed southern Jacobi line');
 for(let i=0;i<44;i++){let mid=(lo+hi)/2,z=solve(mid);if(b.cross*z.cross>0)lo=mid;else hi=mid;}
 let t=(lo+hi)/2,w=solve(t,true),s=0;for(let i=0;i<=2*N;i++){const g=Math.sqrt(1+C*Math.sin(i*t/(2*N))**2);s+=(i===0||i===2*N?1:(i%2?4:2))/g**3;}
 return {...w,s:s*t/(6*N),north:A.north};}
function build(w,N){const {Cs,th,lambda,shape}=w,[thMid,L1,L2]=shape,ths=[th,thMid,A.thR],L=[L1,L2],Po=A.polar(Cs,th,600),ks=[Po.k/lambda,0,A.north.g**3];let y=[lambda*Po.r,lambda*Po.z,lambda*w.mu*Po.B,lambda*w.mu*Po.f],rows=[],s=0;
 function geom(j,u,x,full=false){const [t,k]=A.data(ths[j],ths[j+1],ks[j],ks[j+1],L[j],u),p=Math.cos(t),v=Math.sin(t),[r,z,B,f]=x,bs=(-8*p*B+3*v*f)/r,fs=3*p*bs/v,bss=(-8*(-k*v*B+p*bs)+3*(k*p*f+v*fs)-p*bs)/r,fss=3*(p*bss/v-k*bs/(v*v));return full?{r,z,B,f,p,v,k,bs,fs,bss,fss,s}:[p,v,bs,fs];}
 for(let j=0;j<2;j++){const h=L[j]/N;for(let i=0;i<N;i++){const u=i/N;rows.push(geom(j,u,y,true));const a=geom(j,u,y),b=geom(j,u+.5/N,sum(y,a,h/2)),c=geom(j,u+.5/N,sum(y,b,h/2)),d=geom(j,u+1/N,sum(y,c,h));y=y.map((x,k)=>x+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);s+=h;}}
 rows.push(geom(1,1,y,true));return rows;}
function herm(t,n){const W=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];return W.map(row=>row.reduce((s,v,j)=>j<n?s:s+v*(n===0?1:(n===1?j:j*(j-1)))*t**(j-n),0));}
function linear(row,q,e,Z){let t=3*q,si=Math.sin(t),co=Math.cos(t),p=row.p,v=row.v,k=row.k;let rr=[row.r,p,-v*k],zz=[Z-row.z,-v,-p*k],a=[row.B,row.bs,row.bss],f=[row.f,row.fs,row.fss];return rr.map((r,i)=>{let R=r-3*e*a[i]*co,T=e*a[i]*si,H=zz[i]-e*f[i]*co;return [R*Math.cos(q)-T*Math.sin(q),R*Math.sin(q)+T*Math.cos(q),H];});}
function run(o={}){
 const w=word(o),N=o.radial||120,Q=o.Q||64,eps=o.eps??.1,rows=build(w,N),H=w.north.z+w.z,L=w.shape[1]+w.shape[2],ft=new FFT(Q),num=o.capSteps||280;
 let north=P.run({C:w.north.C,b0:eps,S:w.north.arc,Q,steps:num,cloud:true}),south=P.run({C:w.Cs,b0:w.mu*eps,S:w.s,Q,steps:num,cloud:true});
 const finite=(v)=>v.forEach(z=>{if(!z.every(Number.isFinite))throw Error('nonfinite analytic cap frame');});finite(north.rim);finite(south.rim);
 const reflect=x=>[x[0],x[1],-x[2]],qgrid=Array.from({length:Q},(_,i)=>i*2*Math.PI/Q),corr=qgrid.map((q,i)=>{
 const ns=north.rim[i],so=south.rim[i],ell=(data)=>data.edge.g**2*(data.edge.g+data.edge.a*Math.cos(3*q)),southJet=[sum(times(reflect(so.slice(0,3)),w.lambda),[0,0,H]),reflect(so.slice(3,6)),times(reflect(so.slice(9)),ell(south)/w.lambda)],northJet=[ns.slice(0,3),times(ns.slice(3,6),-1),times(ns.slice(9),ell(north))];
 return [southJet,northJet].flatMap((jet,side)=>jet.map((vec,n)=>times(sum(vec,linear(side?rows.at(-1):rows[0],q,eps,H)[n],-1),L**n)));
 });
 let samples=[];let max={G:0,arc:0,C:0,capC:Math.max(north.actualC,south.actualC/w.lambda),capG:Math.max(north.actualGram,south.actualGram),support:Infinity,R:0},center=o.center??H/2;
 for(const row of rows){const hs=[0,1,2].map(n=>herm(row.s/L,n)),world=qgrid.map((q,i)=>linear(row,q,eps,H).map((v,n)=>v.map((a,k)=>a+hs[n].reduce((t,h,j)=>t+h*corr[i][j][k]/L**n,0))));
 let deriv=(n,t)=>[0,1,2].map(k=>ft.op(world.map(p=>p[n][k]),t)),dq=deriv(0,1),dqq=dq.map(v=>ft.op(v,1)),dm=deriv(1,1),data=qgrid.map((q,i)=>{
 const [F,U,Ls]=world[i],T=dq.map(v=>v[i]),Tq=dqq.map(v=>v[i]),Uq=dm.map(v=>v[i]),e=dot(U,U),f=dot(U,T),g=dot(T,T),det=e*g-f*f,N=times(cross(U,T),1/Math.sqrt(det)),l=dot(Ls,N),m=dot(Uq,N),n=dot(Tq,N),h=(g*l-2*f*m+e*n)/(2*det),cur=Math.abs(h)+Math.sqrt(Math.max(0,h*h-(l*n-m*m)/det)),off=sum(F,[0,0,center],-1);max.C=Math.max(max.C,cur);max.R=Math.max(max.R,Math.hypot(...off));max.support=Math.min(max.support,dot(off,N));return {e,f,g,v:Math.sqrt(g),vs:dot(T,Uq)/Math.sqrt(g),a:e-f*f/g};});
 if(o.exportWorld)samples.push({t:1-row.s/L,jets:qgrid.map((q,i)=>[world[i][0],times(world[i][1],-L),dq.map(z=>z[i]),times(world[i][2],L**2),times(dm.map(z=>z[i]),-L),dqq.map(z=>z[i])])});
 const avg=(fn)=>data.reduce((t,a)=>t+fn(a)/Q,0),E=avg(x=>x.e),G=avg(x=>x.g),R=avg(x=>x.v),Rt=avg(x=>x.vs),aa=avg(x=>x.a*x.v)/R,S=data.map(x=>x.vs/R-x.v*Rt/(R*R)),z=ft.op(S,-1);
 data.forEach((x,i)=>{const e=x.e/E-1,f=x.f/Math.sqrt(E*G),g=x.g/G-1;max.G=Math.max(max.G,Math.abs((e+g)/2)+Math.hypot((e-g)/2,f));const mix=(x.f/(R*x.v)-(z[i]-z[0]))*R/Math.sqrt(aa),a=x.a/aa-1+mix*mix;max.arc=Math.max(max.arc,Math.abs(a/2)+Math.hypot(a/2,mix));});
 }
 const [s0,z0]=[Math.hypot(...north.meridianFrames[0].slice(0,2)),north.meridianFrames[0][2]],[s1,z1]=[Math.hypot(...north.meridianFrames[1].slice(0,2)),north.meridianFrames[1][2]],d=Math.hypot(s1-s0,z1-z0),mark=s0*s1>=(z1-z0)**2/2&&Math.SQRT2*Math.abs((z0+z1)/2)>2*d?d:Math.abs(s0-s1);
 return {eps,Q,N,...(o.exportWorld?{samples:samples.reverse(),cloudNorth:north.cloud,cloudSouth:south.cloud.map(r=>r.map(p=>sum(times(reflect(p),w.lambda),[0,0,H])))}:{}),northRadius:north.edge.r,southRadius:w.lambda*south.edge.r,mark,ref:{Cs:w.Cs,ti:w.th,s:w.s,lambda:w.lambda,mu:w.mu,collar:w.shape,Rerr:w.r-w.north.r,cross:w.cross,peak:w.disp,refC:w.cmax,H},correction:qgrid.map((q,i)=>corr[i].map(z=>Math.hypot(...z))).reduce((x,y)=>x.map((v,i)=>Math.max(v,y[i])),Array(6).fill(0)),max};
}
module.exports={word,build,run};if(require.main===module)console.log(JSON.stringify(run(JSON.parse(process.argv[2]||'{}'))));

