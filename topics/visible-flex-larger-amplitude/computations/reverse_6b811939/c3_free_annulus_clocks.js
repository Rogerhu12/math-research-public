'use strict';
const E=require('./c3_boundary_energy'),D=require('./c3_true_material_distances');
const dot=(a,b)=>{let v=0;for(let i=0;i<a.length;i++)v+=a[i]*b[i];return v;};
function solve(m,t,limit=700){
 const S=E.assemble(m,t),{ng,N,Q}=S,rr=D.metricRows(m,t),L=m.b.L,rad=new Float64Array(ng),unit=new Float64Array(ng);unit[N]=1;
 for(let i=0;i<N;i++)rad[i]=rr[Math.floor(i/Q)].s/L;const b=S.apply(rad),z=E.cg(S,b.map(x=>-x),i=>i>=Q&&i<N-Q,limit);
 const u=z.x;for(let i=0;i<N;i++)u[i]+=rad[i];const f=S.apply(unit),g=E.cg(S,f.map(x=>-x),i=>i>0&&i<N,limit),Y=g.x;Y[N]=1;
 const cap=dot(u,S.apply(u)),angularEnergy=dot(Y,S.apply(Y)),T=1/cap,mark=rr.findIndex(a=>Math.abs(a.s-m.b.mark)<1e-9),at=(a,i,j)=>a[i*Q+j],off=(i,j)=>Y[i*Q+j],boundary=[0,rr.length-1].map(i=>Array.from({length:Q},(_,j)=>off(i,j))),pins=[0,Q/2].map(j=>[at(u,mark,j),off(mark,j)]),P=2*Math.PI/3;
 let minJac=Infinity,maxMu=0;
 for(let i=0;i<rr.length-1;i++){const ds=rr[i+1].s-rr[i].s;
 for(let j=0;j<Q;j++){const jp=(j+1)%Q;for(let k=0;k<2;k++){const a=k?jp:j,d=k?i:i+1,us=(at(u,i+1,a)-at(u,i,a))/ds,uy=(at(u,d,jp)-at(u,d,j))*Q,Ys=(off(i+1,a)-off(i,a))/ds,Yy=1+(off(d,jp)-off(d,j))*Q,J=us*Yy-uy*Ys;
 const ids=k?[[i,j],[i+1,jp],[i,jp]]:[[i,j],[i+1,j],[i+1,jp]],G=[0,0,0];for(const [l,h] of ids)for(let c=0;c<3;c++)G[c]+=rr[l].g[h][c]*P**c/3;
 minJac=Math.min(minJac,J);if(!(J>0)){maxMu=1;continue;}
 const [a0,b0,c0]=G,tt=(a0*Yy*Yy-2*b0*Ys*Yy+c0*Ys*Ys)/T**2,te=(-a0*Yy*uy+b0*(us*Yy+uy*Ys)-c0*Ys*us)/T,ee=a0*uy*uy-2*b0*uy*us+c0*us*us;
 maxMu=Math.max(maxMu,Math.hypot(tt-ee,2*te)/(tt+ee+2*Math.sqrt(Math.max(0,tt*ee-te*te))));}}}
 return {T,cap,angularEnergy,relativeModulusBracket:cap*angularEnergy-1,iterations:[z.steps,g.steps],residuals:[z.residual,g.residual],minJac,maxMu,pins,boundary};
}
function compare(m,ts,limit=700){
 const a=solve(m,0,limit);return ts.map(t=>{const b=t?solve(m,t,limit):a,span=a.boundary.flatMap((q,i)=>q.map((u,j)=>b.boundary[i][j]-u)),pin=b.pins.map((v,i)=>[v[0]-a.pins[i][0],v[1]-a.pins[i][1]]),lo=Math.min(...span),hi=Math.max(...span),c=(lo+hi)/2,R=Math.max(1,1/(b.angularEnergy*a.cap),1/(a.angularEnergy*b.cap));return {t,T:b.T,changeT:b.T/a.T-1,unitTraceDirichletFloor:(R*R-1)/(R*R+1),modulusTrialGap:b.relativeModulusBracket,uniformBoundaryAngleCost:(hi-lo)/2,optimalRotation:c,registeredPinClockDifferences:pin.map(v=>[v[0],v[1]-c]),minJac:b.minJac,piecewiseBeltramiPeak:b.maxMu,residual:b.residuals};});
}
module.exports={solve,compare};
