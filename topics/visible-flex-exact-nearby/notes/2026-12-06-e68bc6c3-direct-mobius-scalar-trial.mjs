/* One explicit C2 scalar from a retained scalar BVP state. Common nodal
 * v,v_tau and the computed retained v_tautau give quintics in conformal time.
 * Full F is a finite cosine polynomial in the Mobius angle; no discarded
 * scalar equation modes are omitted from its angular observation.
 * Floating arithmetic and sampled radial positions do not give a certificate. */
export function makeDirectScalarTrial(metric,bvp,state){
 const R=metric.mesh(state.gamma,state.cfg).R,e=state.degree+1,N=R.length,a=state.warp,mode=3,
 A=(1+a*a)/(1-a*a),B=2*a/(1-a*a),Z=state.Z.map(r=>Float64Array.from(r)),jets=[];
 if(Z.length!==N+1)throw Error('direct scalar mesh identity');
 for(let i=0;i<=N;i++){const r=i<N?R[i].at(0):R[N-1].at(1),q=bvp.fields(r,Z[i],false,state.lambda).out.slice(e);jets.push([Z[i].slice(0,e),Z[i].slice(e),q]);}
 const polys=R.map((r,i)=>{const h=r.dt;if(r.at(0).dt!==h||r.at(1).dt!==h)throw Error('nonconstant conformal panel');return Array.from({length:e},(_,j)=>{
  const u=jets[i],v=jets[i+1],y=u[0][j],d=h*u[1][j],dd=h*h*u[2][j],
   D=v[0][j]-y-d-dd/2,E=h*v[1][j]-d-dd,G=h*h*v[2][j]-dd;
  return [y,d,dd/2,10*D-4*E+G/2,-15*D+7*E-G,6*D-3*E+G/2];
 });});
 function coefficients(i,t){const h=R[i].dt;return polys[i].map(p=>[
  p[0]+t*(p[1]+t*(p[2]+t*(p[3]+t*(p[4]+t*p[5])))),
  (p[1]+t*(2*p[2]+t*(3*p[3]+t*(4*p[4]+5*t*p[5]))))/h,
  (2*p[2]+t*(6*p[3]+t*(12*p[4]+20*t*p[5])))/(h*h)]);}
 function evaluate(r,cf,y){
  const J=mode*(A+B*Math.cos(y)),JJ=-mode*B*Math.sin(y)*J,w2=r.w*r.w;
  let v=0,p=0,q=0,vy=0,vyy=0,py=0;
  for(let j=0;j<e;j++){const c=Math.cos(j*y),s=Math.sin(j*y);v+=cf[j][0]*c;p+=cf[j][1]*c;q+=cf[j][2]*c;vy-=j*cf[j][0]*s;vyy-=j*j*cf[j][0]*c;py-=j*cf[j][1]*s;}
  const va=J*vy,vaa=J*J*vyy+JJ*vy,pa=J*py,W=2*v-(p*p+va*va)/w2,
   Bss=(q-r.u*p)/w2-1,Btt=(vaa+r.u*p)/w2-1,Bst=(pa-r.u*va)/w2,
   F=Bss*Btt-Bst*Bst-r.k/w2*W,shape=(Math.abs(Bss+Btt)+Math.hypot(Bss-Btt,2*Bst))/(2*Math.sqrt(W));
  return {v,p,q,va,vaa,pa,W,Bss,Btt,Bst,F,shape};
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
 return {coefficients,atY:(i,t,y)=>evaluate(R[i].at(t),coefficients(i,t),y),observe,nodalJets:jets,panels:N};
}
