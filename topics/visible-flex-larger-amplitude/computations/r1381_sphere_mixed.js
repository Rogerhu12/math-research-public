'use strict';
/** Round spherical cap. In the true polar material chart t=r^2,
 * S = Hess_g f + K f I and det(S)=K. The scalar potential is auxiliary.
 * T points from the shoulder to the pole, U points outward from the pole,
 * and E is the same positive angular tangent. With one normal, T=-U.
 * Every input m_j specifies S(T,E), so the true cap outward S(U,E) is -m.
 * The Robin conditions impose these complete boundary functions exactly.
 * Actual Cartesian cap positions require a separate frame development. */
function capLinearSolve(matrix,rhs,n){
 let A=Float64Array.from(matrix),b=Float64Array.from(rhs);
 for(let i=0;i<n;i++){let u=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j*n+i])>Math.abs(A[u*n+i]))u=j;if(Math.abs(A[u*n+i])<1e-16)throw Error("singular mixed cap");
 if(u!==i){for(let k=i;k<n;k++){let a=A[i*n+k];A[i*n+k]=A[u*n+k];A[u*n+k]=a}let a=b[i];b[i]=b[u];b[u]=a}
 for(let j=i+1;j<n;j++){let sc=A[j*n+i]/A[i*n+i];if(!sc)continue;for(let k=i+1;k<n;k++)A[j*n+k]-=sc*A[i*n+k];b[j]-=sc*b[i]}}
 for(let i=n-1;i>=0;i--){for(let k=i+1;k<n;k++)b[i]-=A[i*n+k]*b[k];b[i]/=A[i*n+i]}return b;
}
function mixedSphere(R,p,m,nr=5){
 const J=m.length,n=J+1,N=n*nr,a=(1-p)/(1+p),h=R*(1+a),K=(1-p*p)/(R*R),sk=Math.sqrt(K);
 if(!(p>0&&p<1&&R>0))throw Error('cap requires 0<p<1, R>0');
 const cache=new Map();
 function packet(t){
 if(cache.has(t))return cache.get(t);
 const lam=h/(1+a*t),w=-2*a*t/(1+a*t),B=[],Q=[],V=[];
 let tt=2*t-1,cheb=[[1,0,0],[tt,2,0]];
 for(let i=2;i<nr;i++){let [y,yp,ypp]=cheb[i-1],[z,zp,zpp]=cheb[i-2];cheb.push([2*tt*y-z,4*y+2*tt*yp-zp,8*yp+2*tt*ypp-zpp])}
 function col(j,v,d,dd){
   let F=j*v+t*d,H=j*(j-1)*v+2*j*t*d+t*t*dd,sc=t**(j-1)/(lam*lam),kf=K*t**j*v;
   return [sc*((2-2*w)*F+4*H)+kf,sc*2*j*((1+w)*v-2*F),sc*((2+2*w)*F-4*j*j*v)+kf];
 }
 for(let j=0;j<n;j++){
   let b=j?col(j,R*R*m[j-1]/(2*j*(2*j-p)),0,0):[sk,0,sk];B.push(b);
   for(let i=0;i<nr;i++){let c;
    if(j&&i===0)c=col(j,1+.5*(2*j-p)*(1-t),-.5*(2*j-p),0);
    else{let [u,up,upp]=cheb[j?i-1:i],k=j?2:1,f=(1-t)**k,fp=-k*(1-t)**(k-1),fpp=k===2?2:0;c=col(j,f*u,fp*u+f*up,fpp*u+2*fp*up+f*upp)}
    Q.push(c);V.push(j);
   }
 }
 let v={t,B,Q,V,lam};cache.set(t,v);return v;
 }
 const nodes=Array.from({length:nr},(_,i)=>packet((1-Math.cos(Math.PI*(i+.5)/nr))/2));
 function fields(pt,u){let f=pt.B.map(a=>a.slice());for(let i=0;i<N;i++){let c=pt.Q[i],g=f[pt.V[i]],z=u[i];g[0]+=c[0]*z;g[1]+=c[1]*z;g[2]+=c[2]*z}return f}
 function residual(u,der){let F=new Float64Array(N),H=der?new Float64Array(N*N):null;
 for(let k=0;k<nr;k++){let pt=nodes[k],f=fields(pt,u),o=k*n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){let [A,B]=f[i],[,b,d]=f[j],v=A*d/2,w=B*b/2;F[o+Math.abs(i-j)]+=v-w;if(i+j<n)F[o+i+j]+=v+w}F[o]-=K;
 if(der)for(let c=0;c<N;c++){let i=pt.V[c],[x,y,z]=pt.Q[c];for(let j=0;j<n;j++){let [aa,bb,dd]=f[j],v=(x*dd+z*aa)/2,w=y*bb;H[(o+Math.abs(i-j))*N+c]+=v-w;if(i+j<n)H[(o+i+j)*N+c]+=v+w}}
 for(let j=0;j<n;j++){let d=pt.t**Math.max(0,j-1);F[o+j]/=d;if(der)for(let c=0;c<N;c++)H[(o+j)*N+c]/=d}
 }return [F,H];
 }
 let u=new Float64Array(N);for(let it=0;it<18;it++){let [f,H]=residual(u,true),old=Math.max(...f.map(Math.abs));if(old<2e-13)break;let dx=capLinearSolve(H,f.map(v=>-v),N),ok=false;for(let al=1;al>=1/256;al/=2){let v=u.map((x,k)=>x+al*dx[k]),g=residual(v,false)[0];if(Math.max(...g.map(Math.abs))<old){u=v;ok=true;break}}if(!ok)throw Error('mixed cap did not converge: '+old)}
 let defect=Math.max(...residual(u,false)[0].map(Math.abs));if(defect>3e-9)throw Error('mixed cap collocation: '+defect);
 // coeff() reports [S(U,U), S(U,E), S(E,E)] in cosine/sine/cosine.
 // trace() uses the shoulder-to-pole T=-U, the frame used at that weld.
 return {defect,u,metric:x=>h/(1+a*x*x),trace(x,q){
   let f=fields(packet(Math.max(x*x,1e-14)),u),l=0,m=0,n=0;for(let i=0;i<f.length;i++){let c=Math.cos(2*i*q),s=Math.sin(2*i*q);l+=f[i][0]*c;m-=f[i][1]*s;n+=f[i][2]*c}return [l,m,n];
 },coeff:x=>fields(packet(Math.max(x*x,1e-14)),u),K};
}
/** Develop an actual Cartesian polar disk from its solved positive shape and fixed spherical metric. */
function developHalf(cap,Q=96,steps=160,probes=16,onring=null){
 const angles=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),frame=angles.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,1]);
 const J=cap.coeff(1).length,cs=angles.map(q=>Array.from({length:J},(_,k)=>Math.cos(2*k*q))),ss=angles.map(q=>Array.from({length:J},(_,k)=>Math.sin(2*k*q)));
 const diff=angles.map((q,i)=>i===0||2*i===Q?0:-.5*(i%2?-1:1)/Math.tan(q/2)),count={gram:0,frame:0,gauss:0,C:0,radius:0},h=1/steps;
 function dataset(s){
  const coeff=cap.coeff(s),speed=cap.metric(s);
  return cs.map((co,i)=>{let l=0,m=0,n=0;for(let j=0;j<J;j++){l+=co[j]*coeff[j][0];m+=ss[i][j]*coeff[j][1];n+=co[j]*coeff[j][2]}
   count.gauss=Math.max(count.gauss,Math.abs(l*n-m*m-cap.K));count.C=Math.max(count.C,Math.abs((l+n)/2)+Math.hypot((l-n)/2,m));return [speed,l,m];});
 }
 function rate(y,d){
  // This development marches outward from the pole, so m here is S(U,E).
  const [s,l,m]=d,v=new Float64Array(12);
  for(let j=0;j<3;j++){const T=y[j+3],E=y[j+6],N=y[j+9];v[j]=s*T;v[3+j]=s*l*N;v[6+j]=s*m*N;v[9+j]=-s*(l*T+m*E);}
  return v;
 }
 function probe(s){
  const r=s*cap.metric(s);
  for(let i=0;i<Q;i++){let x=frame[i],a=new Float64Array(3);for(let k=0;k<Q;k++)for(let l=0;l<3;l++)a[l]+=diff[k]*(frame[(i+k)%Q][l]-x[l])/r;
   let E=-1,F=0,G=-1;for(let j=0;j<3;j++){E+=x[j+3]**2;F+=x[j+3]*a[j];G+=a[j]**2;count.frame=Math.max(count.frame,Math.abs(a[j]-x[j+6]));}
   count.gram=Math.max(count.gram,Math.abs((E+G)/2)+Math.hypot((E-G)/2,F));count.radius=Math.max(count.radius,Math.hypot(x[0],x[1],x[2]));
  }
 }
 let A=dataset(0);
 for(let k=0;k<steps;k++){const B=dataset((k+.5)*h),D=dataset((k+1)*h);for(let i=0;i<Q;i++){let y=frame[i],a=rate(y,A[i]),b=rate(y.map((v,l)=>v+h*a[l]/2),B[i]),c=rate(y.map((v,l)=>v+h*b[l]/2),B[i]),d=rate(y.map((v,l)=>v+h*c[l]),D[i]);for(let j=0;j<12;j++)y[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6}A=D;if((k+1)%Math.max(1,Math.floor(steps/probes))===0||k+1===steps){probe((k+1)*h);if(onring)onring((k+1)*h,frame);}}
 return count;
}
function materialMesh(cap,path,Q=64,radial=32){
 const fs=require('node:fs'),verts=[[0,0,0]],uv=[[.5,.5]],faces=[];
 developHalf(cap,Q,radial*4,radial,(u,frame)=>{
   for(let j=0;j<Q;j++){
    verts.push(frame[j].slice(0,3));const q=2*Math.PI*j/Q;
    uv.push([(.5+.5*u*Math.cos(q)),(.5+.5*u*Math.sin(q))]);
   }
 });
 const id=(i,j)=>2+(i-1)*Q+(j%Q);
 for(let j=0;j<Q;j++)faces.push([1,id(1,j),id(1,j+1)]);
 for(let i=2;i<=radial;i++)for(let j=0;j<Q;j++){
   const a=id(i-1,j),b=id(i,j),c=id(i,j+1),d=id(i-1,j+1);
   faces.push([a,b,c],[a,c,d]);
 }
 const out=['# R1246 spherical cap. UV encodes the fixed conformal material disk.'];
 verts.forEach(row=>out.push('v '+row.join(' ')));
 uv.forEach(row=>out.push('vt '+row.join(' ')));
 faces.forEach(row=>out.push('f '+row.map(i=>i+'/'+i).join(' ')));
 fs.writeFileSync(path,out.join('\n')+'\n');
 return {vertices:verts.length,faces:faces.length};
}
module.exports={mixedSphere,capLinearSolve,developHalf,materialMesh};
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),raw=process.argv.slice(2);
 const z=raw.indexOf('--mesh'),mesh=z<0?null:raw.splice(z,2)[1];
 const series=raw[0]==='series';if(series)raw.shift();
 const args=raw.map(Number),R=args.shift(),p=args.shift();
 const grid=series?[[4,5,48,80],[6,8,64,100],[7,12,80,160]]:[args.splice(0,4)];
 const b=R/Math.sqrt(1-p*p);
 if(!(R>0&&p>0&&p<1)||args.some(v=>!Number.isFinite(v)))throw Error('Usage: node r1381_sphere_mixed.js [series] rimRadius endSlope [degree radialOrder angles steps] [sine coefficients] [--mesh path]');
 if(series&&mesh)fs.mkdirSync(mesh,{recursive:true});
 for(let [degree,radial,angles,steps] of grid){
  if(!(degree>=1&&radial>=2&&angles>=4&&steps>0)||args.length>degree||angles%2)throw Error('bad grid');
  const m=Array.from({length:degree},(_,j)=>args[j]||0),cap=mixedSphere(R,p,m,radial);
  const obs={R,p,sphereRadius:b,polarArclength:b*Math.acos(p),
    sourceMixedTowardPole:m,physicalOutwardMixed:m.map(value=>-value),K:cap.K,degree,radial,angles,steps,
    coupledCollocation:cap.defect,hoop:cap.coeff(1).map(a=>a[2]),...developHalf(cap,angles,steps)};
  if(mesh){const to=series?path.join(mesh,'cap-j'+degree+'.obj'):mesh;obs.mesh=materialMesh(cap,to);}
  console.log(JSON.stringify(obs));
 }
}
