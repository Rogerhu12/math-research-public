/* A central acceleration correction uses b0=x^3(1-x)^3 and b1=(2x-1)b0.
 * Their moments are (1/140,1/280) and (0,-1/2520); hence both end v,p
 * exactly agree with the stored state in real arithmetic. The correction
 * and its first two derivatives vanish at both support endpoints.
 * One explicit C4 scalar from a finite scalar state: interpolate the
 * acceleration and its first two time derivatives by common-node quintics,
 * then integrate twice globally. In the mathematical definition all nodal
 * jets/times are frozen dyadics and the two integrals are exact. This floating
 * evaluator uses compensated accumulation; it reports its mismatch from the
 * collocation state and does not assert the cap boundary rows vanish. */
export function makeBalancedAccelerationTrial(metric,bvp,state,options={}){
 const R=metric.mesh(state.gamma,state.cfg).R,e=state.degree+1,N=R.length,a=state.warp,mode=3,
 A=(1+a*a)/(1-a*a),B=2*a/(1-a*a),Z=state.Z.map(r=>Float64Array.from(r)),
 jets=Z.map((z,i)=>bvp.timeJets(i<N?R[i].at(0):R.at(-1).at(1),z,state.lambda)),
 polys=[],qpolys=[],v=Z[0].slice(0,e),p=Z[0].slice(e),cv=new Float64Array(e),cp=new Float64Array(e),
 nodeValues=[],drift={maxV:0,maxP:0,endpoint:null};
 function compensated(values,comp,j,increment){const y=increment-comp[j],sum=values[j]+y;comp[j]=(sum-values[j])-y;values[j]=sum;}
 for(let i=0;i<N;i++){
  nodeValues.push([Array.from(v),Array.from(p)]);const h=R[i].dt,block=[],qb=[];
  for(let j=0;j<e;j++){
   drift.maxV=Math.max(drift.maxV,Math.abs(v[j]-Z[i][j]));drift.maxP=Math.max(drift.maxP,Math.abs(p[j]-Z[i][e+j]));
   const l=jets[i],r=jets[i+1],q=l.q[j],d=h*l.q1[j],dd=h*h*l.q2[j],
    D=r.q[j]-q-d-dd/2,E=h*r.q1[j]-d-dd,G=h*h*r.q2[j]-dd,
    cf=[q,d,dd/2,10*D-4*E+G/2,-15*D+7*E-G,6*D-3*E+G/2],
    vv=[v[j],h*p[j],...cf.map((x,k)=>h*h*x/((k+1)*(k+2)))];
   block.push(vv);qb.push(cf);let dp=0,dv=h*p[j];
   for(let k=0;k<cf.length;k++){dp+=h*cf[k]/(k+1);dv+=h*h*cf[k]/((k+1)*(k+2));}
   compensated(v,cv,j,dv);compensated(p,cp,j,dp);
  }
  polys.push(block);qpolys.push(qb);
 }
 nodeValues.push([Array.from(v),Array.from(p)]);drift.endpoint={v:Array.from(v,(x,j)=>x-Z[N][j]),p:Array.from(p,(x,j)=>x-Z[N][e+j])};
 for(let j=0;j<e;j++){drift.maxV=Math.max(drift.maxV,Math.abs(drift.endpoint.v[j]));drift.maxP=Math.max(drift.maxP,Math.abs(drift.endpoint.p[j]));}
 const times=metric.times??(()=>{const t=[0];for(const r of R)t.push(t.at(-1)+r.dt);return t;})(),
  endTime=times.at(-1),left=options.balanceInterval?.[0]??5.05,right=options.balanceInterval?.[1]??6.0,ell=right-left,
  ca=Float64Array.from(drift.endpoint.p,x=>-140*x/ell),
  cb=Float64Array.from(drift.endpoint.p,(x,j)=>2520*(drift.endpoint.v[j]-(endTime-(left+right)/2)*x)/(ell*ell));
 if(!(ell>0&&left>times[0]&&right<endTime))throw Error("invalid acceleration balance interval");
 function bubble(t){
  if(t<=left)return [0,0,0,0,0,0];
  if(t>=right)return [ell*ell/280+(t-right)*ell/140,-ell*ell/2520,ell/140,0,0,0];
  const x=(t-left)/ell,B0=[0,0,0,1,-3,3,-1],B1=[0,0,0,-1,5,-9,7,-2];
  const parts=a=>{let q=0,p=0,v=0;for(let j=0;j<a.length;j++){q+=a[j]*x**j;p+=a[j]*x**(j+1)/(j+1);v+=a[j]*x**(j+2)/((j+1)*(j+2));}return[ell*ell*v,ell*p,q];};
  const a=parts(B0),b=parts(B1);return[a[0],b[0],a[1],b[1],a[2],b[2]];
 }
 function coefficients(i,t){
  const h=R[i].dt,b=options.balance===false?[0,0,0,0,0,0]:bubble(times[i]+h*t);
  return polys[i].map((cf,k)=>{let v=0,p=0,q=0;for(let j=cf.length-1;j>=0;j--)v=v*t+cf[j];for(let j=cf.length-1;j>=1;j--)p=p*t+j*cf[j];for(let j=cf.length-1;j>=2;j--)q=q*t+j*(j-1)*cf[j];return[v+ca[k]*b[0]+cb[k]*b[1],p/h+ca[k]*b[2]+cb[k]*b[3],q/(h*h)+ca[k]*b[4]+cb[k]*b[5]];});
 }
 const balance={interval:[left,right],accelerationA:Array.from(ca),accelerationB:Array.from(cb),
  accelerationCosineNormBound:(Array.from(ca).reduce((s,x)=>s+Math.abs(x),0)+Array.from(cb).reduce((s,x)=>s+Math.abs(x),0))/64,
  endpointValueError:0,endpointDerivativeError:0};
 const last=coefficients(N-1,1);for(let j=0;j<e;j++){balance.endpointValueError=Math.max(balance.endpointValueError,Math.abs(last[j][0]-Z[N][j]));balance.endpointDerivativeError=Math.max(balance.endpointDerivativeError,Math.abs(last[j][1]-Z[N][e+j]));}
 function evaluate(r,cf,y){
  const J=mode*(A+B*Math.cos(y)),JJ=-mode*B*Math.sin(y)*J,w2=r.w*r.w;
  let v=0,p=0,q=0,vy=0,vyy=0,py=0,vyyy=0,pyy=0,qy=0;
  for(let j=0;j<e;j++){const c=Math.cos(j*y),s=Math.sin(j*y);v+=cf[j][0]*c;p+=cf[j][1]*c;q+=cf[j][2]*c;vy-=j*cf[j][0]*s;vyy-=j*j*cf[j][0]*c;py-=j*cf[j][1]*s;vyyy+=j*j*j*cf[j][0]*s;pyy-=j*j*cf[j][1]*c;qy-=j*cf[j][2]*s;}
  const va=J*vy,vaa=J*J*vyy+JJ*vy,pa=J*py,W=2*v-(p*p+va*va)/w2,
   Bss=(q-r.u*p)/w2-1,Btt=(vaa+r.u*p)/w2-1,Bst=(pa-r.u*va)/w2,
   F=Bss*Btt-Bst*Bst-r.k/w2*W,shape=(Math.abs(Bss+Btt)+Math.hypot(Bss-Btt,2*Bst))/(2*Math.sqrt(W));
  const Jy=-mode*B*Math.sin(y),Jyy=-mode*B*Math.cos(y),vaaa=J**3*vyyy+3*J*JJ*vyy+J*(Jy*Jy+J*Jyy)*vy,paa=J*J*pyy+JJ*py,qa=J*qy;
  return {v,p,q,va,vaa,pa,vaaa,paa,qa,W,Bss,Btt,Bst,F,shape};
 }
 function observe(options={}){
  const radial=options.radial??4,angles=options.angles??137,degreeF=2*(e-1)+2,
   cos=Array.from({length:degreeF+1},(_,j)=>Float64Array.from({length:angles},(_,l)=>Math.cos(j*(l+.5)*Math.PI/angles)*(j?2:1)/angles));
  let maxF=0,minW=Infinity,maxBtt=-Infinity,maxShape=0,integral=0,peak=null,previous=null,count=0;
  const times=[0];for(const r of R)times.push(times.at(-1)+r.dt);
  const points=Array.from({length:N},()=>Array.from({length:radial+1},(_,k)=>k/radial));
  for(const tau of options.extraTimes||[]){if(tau<0||tau>times[N])continue;let a=0,b=N;while(b-a>1){const m=(a+b)>>1;if(tau>=times[m])a=m;else b=m;}points[a].push((tau-times[a])/R[a].dt);}
  for(let i=0;i<N;i++){points[i]=Array.from(new Set(points[i])).sort((a,b)=>a-b);for(let k=0;k<points[i].length;k++){
   const t=points[i][k],cf=coefficients(i,t),r=R[i].at(t),f=Array.from({length:angles},(_,l)=>evaluate(r,cf,(l+.5)*Math.PI/angles)),
    fields=['F','W','Btt'],second=[0,0,0],values=[Math.max(...f.map(x=>Math.abs(x.F))),Math.min(...f.map(x=>x.W)),Math.max(...f.map(x=>x.Btt))];
   for(let q=0;q<3;q++)for(let j=1;j<=degreeF;j++){let c=0;for(let l=0;l<angles;l++)c+=cos[j][l]*f[l][fields[q]];second[q]+=j*j*Math.abs(c);}
   const fee=Math.PI*Math.PI/(8*angles*angles),upperF=values[0]+fee*second[0],lowerW=values[1]-fee*second[1],upperB=values[2]+fee*second[2];
   if(upperF>maxF){maxF=upperF;peak={i,t,w:r.w,k:r.k,sampledF:values[0],angularInterpolationFee:fee*second[0]};}
   minW=Math.min(minW,lowerW);maxBtt=Math.max(maxBtt,upperB);maxShape=Math.max(maxShape,...f.map(x=>x.shape));
   if(k)integral+=(upperF+previous)*R[i].dt*(t-points[i][k-1])/2;previous=upperF;count++;
  }}
  return {status:'floating complete angular-polynomial formula at sampled radial positions',count,angles,radial,maxF,minW,maxBtt,maxShape,integral,peak};
 }
 return {coefficients,atY:(i,t,y)=>evaluate(R[i].at(t),coefficients(i,t),y),observe,nodalJets:jets,nodeValues,qpolys,polys,drift,balance,panels:N};
}
