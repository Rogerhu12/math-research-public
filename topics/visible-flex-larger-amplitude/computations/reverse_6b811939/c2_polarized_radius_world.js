'use strict';
const F=require('./c2_polarized_radius'),V=require('./c2_polarized_continuation');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],sum=(a,x,b)=>a.map((v,i)=>v+x*b[i]),mv=(A,b)=>A.map(r=>dot(r,b)),identity=()=>[[1,0,0],[0,1,0],[0,0,1]];
function rotation(A,v,h) {
 const length=Math.hypot(...v),t=h*length,f=length>1e-12?Math.sin(t)/length:h,d=length>1e-7?2*Math.sin(t/2)**2/(length*length):h*h/2;
 return A.map(a=>{const b=cross(a,v),c=cross(b,v);return a.map((x,i)=>x+f*b[i]+d*c[i]);});
}
function run(w,n,J,nr,nq,u,x,D0,anchor=u<0?-1:1) {
 const g=V.frozen(w,w.b,nr),N=g.s.length,grid=Array.from({length:N},()=>Array(nq));
 F.at(w,n,J,nr,nq,u,p=>{
   const z=g.s[p.i],model={...z,zbias:z.dir>0?0:g.w.H},ref=F.geom(model,w.b,p.q,anchor),{U,W,A,X}=ref,m=F.metric(ref),v=F.field(p,x),h=Math.sqrt(v.h2);
   if(!(h>.005))throw Error('lost radial graph');
   const T=U.map(t=>t/m.a),V2=sum(W,-dot(W,T),T),vv=Math.hypot(...V2);for(let i=0;i<3;i++)V2[i]/=vv;
   const ds11=v.II[0]/h-m.B[0]/m.sigma,ds12=v.II[1]/h-m.B[1]/m.sigma,
    om=T.map((a,i)=>m.a*(-ds12*a+ds11*V2[i]));
   grid[p.i][p.j]={om,X,U,A,W,E:dot(U,U),G:dot(W,W),F:dot(U,W),sig:m.sigma};
 });
 let ringMax=0,normalSpread=0,spread2=0,residual=0,rms=0,area=0,peakC=0,peakCDInterior=0,maxPosR=0,maxPoleR=0,peakGInterior=0,minDet=Infinity,shapePoleZ=[],worst,points=[];
 for(let j=0;j<nq;j++){
  let R=identity(),pos=[0,0,-1.75],X0=pos.slice();
  grid[0][j]={out:pos.slice(),U:[1,0,0]};
  for(let i=1;i<N;i++) {
   const stop=i===N-1,b=stop?grid[i-1][j]:grid[i][j],a=i===1?b:grid[i-1][j],ds=g.s[i].s-g.s[i-1].s,
    om=a.om.map((t,k)=>(t+b.om[k])/2),Rmid=rotation(R,om,ds/2),X=stop?[0,0,g.w.H-1.75]:b.X,
    dx=sum(X,-1,X0);pos=sum(pos,1,mv(Rmid,dx));R=rotation(R,om,ds);X0=X;
   if(stop){shapePoleZ.push(pos[2]);maxPoleR=Math.max(maxPoleR,Math.hypot(pos[0],pos[1]));const no=mv(R,[0,0,-1]);normalSpread=Math.max(normalSpread,Math.hypot(no[0],no[1]));grid[i][j]={out:pos};}
   else {b.out=pos.slice();b.Us=mv(R,b.U);b.Ass=mv(R,sum(b.A,1,cross(b.om,b.U)));maxPosR=Math.max(maxPosR,Math.hypot(...sum(pos,-1,b.X)));}
  }
 }
 let span=Math.max(...shapePoleZ)-Math.min(...shapePoleZ);
 const dq=Math.PI/nq,Dq=new Float64Array(nq),D2=new Float64Array(nq);
 for(let l=0;l<nq;l++)for(let k=-Math.floor((nq-1)/2);k<=Math.floor(nq/2);k++){
    const t=2*Math.PI*k*l/nq;if(2*k!==nq)Dq[l]+=2*k*Math.sin(t)/nq;D2[l]-=4*k*k*Math.cos(t)/nq;
 }
 for(let i=1;i<N-1;i++){
  const a=grid[i];
  for(let j=0;j<nq;j++){
   const z=a[j],v=z.out,U=z.Us,d=[0,0,0],d2=[0,0,0],dt=[0,0,0];for(let l=1;l<nq;l++){const e=a[(j+l)%nq];for(let k=0;k<3;k++){
     const dx=e.out[k]-v[k];d[k]+=Dq[l]*dx;d2[k]+=D2[l]*dx;dt[k]+=Dq[l]*(e.Us[k]-U[k]);}}
   const V=[d[0]-v[1],d[1]+v[0],d[2]],Q=[d2[0]-2*d[1]-v[0],d2[1]+2*d[0]-v[1],d2[2]],M=[dt[0]-U[1],dt[1]+U[0],dt[2]],
    E=dot(U,U),G=dot(V,V),ff=dot(U,V),ss=E-z.E,tt=G-z.G,st=ff-z.F,D=z.E*z.G-z.F*z.F,
    tr=(z.G*ss+z.E*tt-2*z.F*st)/(2*D),Gram=Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-(ss*tt-st*st)/D)),c=cross(U,V),det=dot(c,c),len=Math.sqrt(det);
   if(!(det>0))throw Error('degenerate ray development');
   const L=dot(c,z.Ass)/len,B=dot(c,M)/len,P=dot(c,Q)/len,H=(L*G+E*P-2*ff*B)/(2*det),K=(L*P-B*B)/det,C=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));
   if(Gram>residual){residual=Gram;worst=[i,g.s[i].s,j*dq];}peakC=Math.max(peakC,C);minDet=Math.min(minDet,det/D);if(g.s[i].r>.10){peakCDInterior=Math.max(peakCDInterior,D0*C);peakGInterior=Math.max(peakGInterior,Gram);}
   let wt=Math.sqrt(D)*(g.s[i+1].s-g.s[i-1].s);rms+=Gram*Gram*wt;area+=wt;
  }
 }
 return {u,anchor,nr,nq,Gram:residual,RMSGram:Math.sqrt(rms/area),worst,minDet,C:peakC,CD:D0*peakC,peakGAboveR01:peakGInterior,peakCDAboveR01:peakCDInterior,southAxisMiss:maxPoleR,southZSpread:span,southNormalHorizontal:normalSpread,maxFromAnchor:maxPosR};
}
module.exports={run};