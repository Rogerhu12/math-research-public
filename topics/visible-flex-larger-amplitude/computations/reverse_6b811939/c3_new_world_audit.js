'use strict';
// Reconstructed independent Cartesian audit. Neither fits the shape nor
// differentiates the optimizer's discrete target residual.
const {FFT}=require('./r389_receiver_core'),R=require('./c3_two_release_case'),Pair=require('./c3_two_collar'),S=require('./c3_frozen_arc_design'),Fit=require('./c3_selected_case'),Chart=require('./c3_two_chart_case'),M=require('./c3_two_collar_metric'),Pol=require('./threefold_receiver_north'),P=require('./c3_polar_support'),D=require('./c3_active_cold'),C=require('./c3_cap_height_band');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function mark(a,b){const dx=a[0]+b[0],dz=a[2]-b[2],z=(a[2]+b[2])/2,d=Math.hypot(dx,dz);return -a[0]*b[0]>=dz*dz/2&&Math.SQRT2*Math.max(Math.abs(z),Math.abs(C.input.H-z))>2*d?d:Math.abs(dx);}
function evaluate(get,read,o={...Fit.fine,cloudRings:110}){
 const j=get('joint'),seed=get('peak'),tar=get('target'),w=get('weak').z,old=get('both').z,sel=get('selected').z,chi=get('true-chart'),op=R.opts,N=Pair.make(read,tar,seed,w,op.south,op.cut,op.K,true).prep(j.x,j,read,o),L=N.rows.at(-1).s,Q=o.Q,ft=new FFT(Q),theta=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),base=N.model.apply(old),correct=S.controls(L,Fit.options.k,Fit.options.j).apply(sel),cb=S.controls(L,Chart.options.k,1),metric=M.radialMetric(tar,w,old,op),positions=[],normals=[],po=C.input;
 let peakC=0,capG=0,worstG=0,gSum=0,kSum=0,maxGauss=0,cSite,gSite,kSite,minDet=Infinity,scanned=0,nodes=[];
 for(const [c,cut,lambda,sign,H] of [[po.S,.52,po.lambda,-1,po.H],[po.N,1.65,1,1,0]]){const point=u=>[lambda*u[0],lambda*u[1],H+sign*lambda*u[2]],v=Pol.run({C:c[0],b0:c[1],S:cut,Q,steps:o.steps,cloud:true,meshRings:o.cloudRings});
  peakC=Math.max(peakC,v.actualC/lambda);capG=Math.max(capG,v.actualGram);for(const ring of v.cloud)for(const x of ring)positions.push(point(x));P.cap(c[0],c[1],cut,Q,o.steps,(x,n)=>{const nu=[n[0],n[1],sign*n[2]];normals.push([dot(point(x),nu),nu[2]]);});}
 const rid=new Set(Array.from({length:o.cloudRings+1},(_,i)=>N.rows.reduce((k,r,j)=>Math.abs(r.s-L*i/o.cloudRings)<Math.abs(N.rows[k].s-L*i/o.cloudRings)?j:k,0)));
 for(let i=0;i<N.rows.length;i++){const row=N.rows[i],s=row.s,Y=row.y.map(a=>a.map(b=>b.slice()));base(s,L,theta,Y);correct(s,L,theta,Y);nodes.push([s,Y[0],Y[Q/2]]);scanned=Math.max(scanned,mark(Y[0][0],Y[Q/2][0]));
  const diff=(k,c)=>ft.op(Y.map(y=>y[k][c]),1),dq=[0,1,2].map(c=>diff(0,c)),dqs=[0,1,2].map(c=>diff(1,c)),ddq=dq.map(x=>ft.op(x,1)),pr=ft.op(row.e.map(x=>Q*x.w-1),-1),rad=cb.radial(s);
  for(let l=0;l<Q;l++){const a=row.e[l],p=theta[l]+pr[l]-pr[0],ps=a.ds/a.dq,pq=1/a.dq,xx=Y[l][0],u=Y[l][1],v=dq.map(z=>z[l]),ss=Y[l][2],sq=dqs.map(z=>z[l]),qq=ddq.map(z=>z[l]);let t=s,ts=1,tp=0,hs=0,hp=1;
   for(const [off,f,d] of rad)for(let n=1;n<=Chart.options.j;n++){const k=3*n,h=off/cb.d*(2*Chart.options.j)+2*n-2,c=Math.cos(k*p),sn=Math.sin(k*p);t+=f*c*chi.z[h];ts+=d*c*chi.z[h];tp-=f*k*sn*chi.z[h];hs+=d*sn*chi.z[h+1];hp+=f*k*c*chi.z[h+1];}
   const [A,B,,,K]=metric(t),t1=ts+tp*ps,t2=tp*pq,h1=hs+hp*ps,h2=hp*pq,E=A*t1*t1+B*h1*h1,F=A*t1*t2+B*h1*h2,G=A*t2*t2+B*h2*h2,dt=E*G-F*F,c=cross(u,v),ds=dot(c,c),n=c.map(x=>x/Math.sqrt(ds)),e=dot(u,u),f=dot(u,v),g=dot(v,v),ll=dot(n,ss),mm=dot(n,sq),nn=dot(n,qq),dII=ll*nn-mm*mm,mean=(e*nn+g*ll-2*f*mm)/(2*ds),cv=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-dII/ds)),ke=dII/dt-K;
   const ee=e-E,ff=f-F,gg=g-G,b=(ee*G+gg*E-2*ff*F)/(2*dt),a2=Math.sqrt(Math.max(0,b*b-(ee*gg-ff*ff)/dt)),gm=Math.abs(b)+a2;
   if(cv>peakC){peakC=cv;cSite=[s,l,Q];}if(gm>worstG){worstG=gm;gSite=[s,l,Q];}if(Math.abs(ke)>maxGauss){maxGauss=Math.abs(ke);kSite=[s,l,Q];}gSum+=2*(b*b+a2*a2)/Q;kSum+=ke*ke/Q;minDet=Math.min(ds,minDet);normals.push([dot(xx,n),n[2]]);if(rid.has(i))positions.push(xx);
  }
 }
 const target=chi.mark[0],i=nodes.findIndex(z=>z[0]>=target),left=nodes[Math.max(0,i-1)],end=nodes[i],h=end[0]-left[0],u=h?(target-left[0])/h:0,basis=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]].map(a=>a.reduceRight((s,x)=>s*u+x,0)),pos=k=>[0,1,2].map(j=>basis.reduce((z,f,a)=>z+f*h**(a%3)*(a<3?left:end)[k][a%3][j],0));
 const seven=mark(pos(1),pos(2)),box=D.diameter(positions);return {Q,rings:N.rows.length,cloud:box.n,C:peakC,D:box.D,CD:peakC*box.D,seven,ratio:seven/box.D,scanned,protectedS:target,gram:Math.max(worstG,capG),actualCapGram:capG,gramRms:Math.sqrt(gSum/nodes.length),gauss:maxGauss,gaussRms:Math.sqrt(kSum/nodes.length),minDet,cSite,gSite,kSite,pair:box.witness,support:P.whole(normals,peakC,box.D)};
}
module.exports={evaluate};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(evaluate(get,read)));}
