'use strict';
// Differentiate the actual period-developed XYZ annulus analytically.
// Uses its two height derivatives, the exact planar connection identity,
// and the true Cartesian reference-chart corrections. No radial differences.
const fs=require('fs'),I=require('./four_roll_receiver'),P=require('./four_roll_positive_port'),
 B=require('./four_roll_bridge'),W=require('./four_roll_world'),F=require('./four_roll_gated');
const X=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],
 WT=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function leg(x){const p=[1,x];for(let k=1;k<8;k++)p.push(((2*k+1)*x*p[k]-k*p[k-1])/(k+1));return p;}
const pol=X.map(leg),S=pol.map((a,i)=>pol.map((b,j)=>{let v=1+X[i];for(let k=1;k<8;k++)v+=b[k]*(a[k+1]-a[k-1]);return v*WT[j]/2;}));
function nodes(r,inp,Q){
 const n=Q/4,span=inp.rho*(1-inp.a),qs=Array.from({length:n+1},(_,i)=>i*Math.PI/(2*n));
 for(const t of [0,.025,.975,1.025]){const x=(inp.rho*inp.a+span*t)/r;if(x>0&&x<1)qs.push(Math.acos(x));}
 qs.sort((a,b)=>a-b);return qs.filter((q,i)=>!i||q-qs[i-1]>1e-14);
}
function development(height,r,inp,Q){
 const knots=nodes(r,inp,Q),panels=[],all=[],quarter=Math.PI/2;
 function data(q){const z=height(q),k=z[1],p=z[2]/r,u=z[5]/r,d=1-p*p,B=d+k*u,b=(z[4]-p)/r;
  if(!(d>0&&B>0))throw Error('lost projected metric rank');return {q,z,k,p,u,d,B,b,C:r*Math.sqrt(d)};}
 for(let i=1;i<knots.length;i++){const h=(knots[i]-knots[i-1])/2,m=knots[i]-h,a=X.map((x,j)=>({...data(m+h*x),weight:h*WT[j]}));panels.push({end:knots[i],h,a});all.push(...a);}
 const residual=E=>all.reduce((v,z)=>v+z.weight*z.B/(z.d*Math.sqrt(E*z.d-z.k*z.k)),-quarter);
 let lo=Math.max(...all.map(z=>z.k*z.k/z.d))+1e-14,hi=Math.max(2,2*lo);
 if(!(residual(lo)>0))throw Error('period lower bracket');while(residual(hi)>0)hi*=2;
 for(let i=0;i<57;i++){const m=(lo+hi)/2;if(residual(m)>0)lo=m;else hi=m;}
 const E=(lo+hi)/2;let den=0,num=0;
 for(const z of all){z.D=E*z.d-z.k*z.k;z.w=z.D**(-1.5);z.f=(z.k+E*z.u)*z.z[3]-E*r*z.b*z.b;den+=z.weight*z.w*z.B;num+=z.weight*z.w*z.f;}
 const T=num/den;
 for(const z of all){z.angleQ=z.B/(z.d*Math.sqrt(z.D));z.defectQ=z.w*(z.f-T*z.B);}
 let angle=0,defect=0,ix=0,iy=0,jx=0,jy=0,next=1;
 const out=[{q:0,angle:0,defect:0,ix:0,iy:0,jx:0,jy:0}];
 for(const {end,h,a} of panels){
  for(let i=0;i<8;i++){let ps=angle,V=defect;for(let j=0;j<8;j++){ps+=h*S[i][j]*a[j].angleQ;V+=h*S[i][j]*a[j].defectQ;}
   const z=a[i],w=h*WT[i]*z.C;ix+=w*Math.sin(ps);iy+=w*Math.cos(ps);jx+=w*V*Math.cos(ps);jy+=w*V*Math.sin(ps);}
  for(let j=0;j<8;j++){angle+=h*WT[j]*a[j].angleQ;defect+=h*WT[j]*a[j].defectQ;}
  if(next<=Q/4&&Math.abs(end-next*2*Math.PI/Q)<8e-14){out.push({q:end,angle,defect,ix,iy,jx,jy});next++;}
 }
 if(out.length!==Q/4+1)throw Error('lost analytic angle');
 const rows=out.map(v=>{const z=data(v.q),D=E*z.d-z.k*z.k,A=Math.sqrt(D/z.d),bb=-z.k*z.p/Math.sqrt(z.d),co=Math.cos(v.angle),si=Math.sin(v.angle),L=[jx-v.jx,-v.jy];
  return {q:v.q,X:[ix-v.ix,v.iy,z.z[0]],Xr:[A*co-bb*si+L[0],A*si+bb*co+L[1],z.k],
   Xq:[-z.C*si,z.C*co,z.z[2]],L};});
 return {E,Er:2*T,rows,angleClosure:angle-quarter,connectionClosure:defect};
}
function actualRing(cap,inp,word,r,Q){
 const p=word.p,span=inp.span,t=(r-inp.rho)/span,gg=p.gate?F.gate(t,...p.gate):[1,0,0],
 H=B.poly(t,[0,0,0,0,35,-84,70,-20]),chi=gg[0]*H[0],chiR=(gg[1]*H[0]+gg[0]*H[1])/span,
 weights=word.x.slice(1+word.m*(word.j+1)),provider=(p.gate?F.heightProvider:W.heightProvider)(cap,inp,word.x,word.m,word.j,p),raw=development(provider(r),r,inp,Q),
 port=P.wrap(cap,r,48,true),memo=new Map();
 function old(q){if(!memo.has(q))memo.set(q,port(q));return memo.get(q);}
 function core(q){const z=new Float64Array(6);for(let j=0;j<weights.length;j++){const a=B.rollBasisJet(r,q,inp,'x',j,p.deg);for(let k=0;k<6;k++)z[k]+=weights[j]*a[k];}return z;}
 const ci=development(core,r,inp,Q),co=development(q=>{const z=old(q);return [z.z,z.zr,z.zq,z.zrr,z.zrq,z.zqq];},r,inp,Q);
 const slope=x=>weights.reduce((s,v,j)=>s+v*B.integralRoll(x,inp.rho,p.cut,j,p.deg)[1],0);
 function cx(x){let z=0,lo=0,a=inp.rho*p.cut,b=inp.rho-a;for(const h of [a,a+b*.025,a+b*.975,a+b*1.025,x]){const hi=Math.min(h,x);if(hi>lo)z+=B.gauss(u=>Math.sqrt(1-slope(u)**2),lo,hi);lo=hi;if(lo===x)break;}return z;}
 let correction=0;
 for(let j=0;j<raw.rows.length;j++){
  const row=raw.rows[j],q=row.q,ct=Math.cos(q),st=Math.sin(q),z=old(q),sq=Math.sqrt(1-slope(r*ct)**2),
  ic={X:[cx(r*ct),r*st],Xr:[sq*ct,st],Xq:[-r*sq*st,r*ct]},
  oc={X:[z.cart[0][0],z.cart[1][0]],Xr:[z.cart[0][1],z.cart[1][1]],Xq:[z.cart[0][2],z.cart[1][2]]};
  for(let k=0;k<2;k++){
   const di=ic.X[k]-ci.rows[j].X[k],doo=oc.X[k]-co.rows[j].X[k],v=(1-chi)*di+chi*doo;
   row.Xr[k]+=(1-chi)*(ic.Xr[k]-ci.rows[j].Xr[k])+chi*(oc.Xr[k]-co.rows[j].Xr[k])+chiR*(doo-di);
   row.Xq[k]+=(1-chi)*(ic.Xq[k]-ci.rows[j].Xq[k])+chi*(oc.Xq[k]-co.rows[j].Xq[k]);
   row.X[k]+=v;correction=Math.max(correction,Math.abs(v));
  }
 }
 return {...raw,correction};
}
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function audit(cap,inp,word,target,Q=96,N=36){
 if(Q%4)throw Error('Q must be divisible by 4');
 let peak=0,where=null,components=[0,0,0],correction=0,angle=0,connection=0,minimum=1,change=0;
 for(let i=0;i<=N;i++){
  const r=inp.rho+inp.span*i/N,R=actualRing(cap,inp,word,r,Q),E=target?target(r):R.E;
  correction=Math.max(correction,R.correction);angle=Math.max(angle,Math.abs(R.angleClosure));connection=Math.max(connection,Math.abs(R.connectionClosure));change=Math.max(change,Math.abs(E-R.E));
  for(const z of R.rows){const a=dot(z.Xr,z.Xr)/E-1,b=dot(z.Xr,z.Xq)/(r*Math.sqrt(E)),c=dot(z.Xq,z.Xq)/(r*r)-1,
    gram=Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);if(gram>peak){peak=gram;where=[r,z.q,a,b,c];}
   components=components.map((v,k)=>Math.max(v,Math.abs([a,b,c][k])));minimum=Math.min(minimum,(1+a)*(1+c)-b*b);}
 }
 return {Q,N,gram:peak,where,components,maxCorrection:correction,angleClosure:angle,connectionClosure:connection,minRelativeDeterminant:minimum,maxTrialMetricChange:change,radialDerivative:'analytic planar connection; actual Cartesian reference corrections'};
}
module.exports={development,actualRing,audit};
if(require.main===module){
 const [warm,reference,qq='96',nn='36']=process.argv.slice(2),w=JSON.parse(fs.readFileSync(warm)),v=JSON.parse(fs.readFileSync(reference)),inp={...I.INPUT,a:v.p.cut,span:v.p.span,kx:0,ky:0},
  cap=P.positiveCap('n',w.capJ,w.capNr,w.chart).cap,ref=P.positiveCap('n',v.capJ,v.capNr,v.chart).cap,
  makeTarget=v.p.gate?F.canonical:require('./four_roll_canonical'),target=makeTarget(ref,inp,v.x,v.m,v.j,v.p,160);
 console.log(JSON.stringify(audit(cap,inp,w,target,+qq,+nn)));
}
