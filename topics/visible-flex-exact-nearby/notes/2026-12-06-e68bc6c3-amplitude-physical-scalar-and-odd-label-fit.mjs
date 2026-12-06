/** Numerical optics on an arbitrary supplied threefold scalar. Coordinates and roots are physical. */
export function physicalScalarRays(nodes,times,metric,{angles=256,substeps=6,frequency=3,column=()=>[0,0,0],parameter=0,brackets}={}){
 const N=angles,L=2*Math.PI/frequency,m=nodes[0].length;
 if(!brackets||brackets.length!==2||N<8||N%2||substeps<1||!Number.isInteger(substeps)||nodes.length!==times.length||nodes.some(r=>r.length!==m))throw Error('inconsistent physical scalar or missing turning brackets');
 function curvature(t){return metric(t).k-parameter*column(t)[2];}
 function root(a,b){const first=curvature(a);if(first*curvature(b)>=0)throw Error('no proved sign bracket supplied at these times');for(let i=0;i<53;i++){const mid=(a+b)/2;if(curvature(mid)*first>0)a=mid;else b=mid;}return(a+b)/2;}
 const roots=brackets.map(([a,b])=>root(a,b)),[ta,tb]=roots,mid=(ta+tb)/2,span=tb-ta;
 if(ta<times[0]||tb>times.at(-1)||ta>=tb)throw Error('turning order or time domain');
 const clock=t=>Math.acos(Math.max(-1,Math.min(1,(mid-t)*2/span))),grid=[0,...times.filter(t=>ta<t&&t<tb).map(clock),Math.PI];
 function stage(y){const t=mid-span*Math.cos(y)/2,dtau=span*Math.sin(y)/2;let lo=0,hi=times.length-1;while(hi-lo>1){const k=(lo+hi)>>1;if(times[k]<=t)lo=k;else hi=k;}
 const h=times[lo+1]-times[lo],s=Math.min(1,Math.max(0,(t-times[lo])/h)),c=1-s,a=new Float64Array(m),p=new Float64Array(m),P=[c**5,5*s*c**4,10*s*s*c**3,10*s**3*c*c,5*s**4*c,s**5],Q=[c**4,4*s*c**3,6*s*s*c*c,4*s**3*c,s**4];
 for(let i=0;i<m;i++){const U=nodes[lo][i],V=nodes[lo+1][i];a[i]=P[0]*U[0]+P[1]*(U[0]+h*U[1]/5)+P[2]*(U[0]+2*h*U[1]/5+h*h*U[2]/20)+P[3]*(V[0]-2*h*V[1]/5+h*h*V[2]/20)+P[4]*(V[0]-h*V[1]/5)+P[5]*V[0];
 p[i]=Q[0]*U[1]+Q[1]*(U[1]+h*U[2]/4)+Q[2]*(5*(V[0]-U[0])/h-2*(U[1]+V[1])+h*(V[2]-U[2])/4)+Q[3]*(V[1]-h*V[2]/4)+Q[4]*V[1];}
 const r=metric(t),[b,bp,bpp]=column(t);return {a,p,dtau,w2:r.w*r.w*Math.exp(2*parameter*b),u:r.u+parameter*bp,k:r.k-parameter*bpp,b,bp,bpp};}
 function jet(s,th,jac,dot){const co=Math.cos(frequency*th),si=Math.sin(frequency*th);let cs=1,sn=0,v=s.a[0],p=s.p[0],q=0,qq=0,qqq=0,pq=0,pqq=0;
 for(let j=1;j<m;j++){const nn=frequency*j,n2=nn*nn,c=cs*co-sn*si;sn=sn*co+cs*si;cs=c;v+=s.a[j]*c;p+=s.p[j]*c;q-=nn*s.a[j]*sn;qq-=n2*s.a[j]*c;qqq+=nn*n2*s.a[j]*sn;pq-=nn*s.p[j]*sn;pqq-=n2*s.p[j]*c;}
 const C=qq+s.u*p-s.w2,M=pq-s.u*q,D=2*s.w2*v-p*p-q*q;if(!(C<0&&D>0&&s.k<=1e-8))throw Error('optical chart loss on observed ray');
 const G=Math.sqrt(Math.max(0,-s.k)),Rt=Math.sqrt(D),c=(-M+G*Rt)/C,Ca=qqq+s.u*pq,Ma=pqq-s.u*qq,Da=2*(s.w2*q-p*pq-q*qq),ct=(-Ma+G*Da/(2*Rt)-c*Ca)/C;
 if(!G&&s.bpp)throw Error('control touches observed turning points');
 const cl=(s.bp*q+(s.bpp?s.bpp*Rt/(2*G):0)+G*2*s.b*s.w2*v/Rt-c*(s.bp*p-2*s.b*s.w2))/C;
 return [s.dtau*c,s.dtau*ct*jac,s.dtau*(ct*dot+cl)];}
 const feet=Array.from({length:N},(_,i)=>L*i/N),jac=Array(N).fill(1),dot=Array(N).fill(0);let prev=stage(0);
 for(let j=0;j<grid.length-1;j++)for(let n=0;n<substeps;n++){const h=(grid[j+1]-grid[j])/substeps,y=grid[j]+n*h,mt=stage(y+h/2),end=stage(y+h);
 for(let i=0;i<N;i++){const x=feet[i],d=dot[i],v=jac[i],a=jet(prev,x,v,d),b=jet(mt,x+h*a[0]/2,v+h*a[1]/2,d+h*a[2]/2),c=jet(mt,x+h*b[0]/2,v+h*b[1]/2,d+h*b[2]/2),e=jet(end,x+h*c[0],v+h*c[1],d+h*c[2]);feet[i]+=h*(a[0]+2*b[0]+2*c[0]+e[0])/6;jac[i]+=h*(a[1]+2*b[1]+2*c[1]+e[1])/6;dot[i]+=h*(a[2]+2*b[2]+2*c[2]+e[2])/6;}prev=end;}
 return {roots,frequency,footRadians:feet,materialDerivative:jac,extraMetricDerivativeAtFixedScalar:dot};
}
function weightedLeastSquares(A,b,w){const n=A.length,m=A[0].length,C=Array.from({length:m},(_,j)=>Float64Array.from(A,(r,i)=>Math.sqrt(w[i])*r[j])),rhs=Float64Array.from(b,(x,i)=>Math.sqrt(w[i])*x),R=Array.from({length:m},()=>new Float64Array(m)),B=[];
 for(let i=0;i<m;i++){let v=C[i];for(let j=0;j<i;j++){let dot=0;for(let k=0;k<n;k++)dot+=v[k]*C[j][k];R[j][i]+=dot;for(let k=0;k<n;k++)v[k]-=dot*C[j][k];}const d=Math.hypot(...v);if(d<1e-12)throw Error('singular truncated odd-label matrix');R[i][i]=d;for(let k=0;k<n;k++)v[k]/=d;let z=0;for(let k=0;k<n;k++)z+=v[k]*rhs[k];B.push(z);for(let j=i+1;j<m;j++){let t=0;for(let k=0;k<n;k++)t+=v[k]*C[j][k];R[i][j]=t;for(let k=0;k<n;k++)C[j][k]-=t*v[k];}}
 const sol=new Float64Array(m);for(let i=m-1;i>=0;i--){let z=B[i];for(let j=i+1;j<m;j++)z-=R[i][j]*sol[j];sol[i]=z/R[i][i];}return Array.from(sol);}
export function translatedOddLabel(rays,alpha,{harmonics=64,iterations=5,useDerivatives=true}={}){const x=rays.footRadians,N=x.length,m=rays.frequency,L=2*Math.PI/m,n=harmonics,J=rays.materialDerivative,withJets=useDerivatives&&J?.length===N,slopeWeight=L/N;
 if(n+1>N/2+1)throw Error('too many label modes for the value grid');
 let beta=0,h=Array(n).fill(0);const history=[];
 for(let it=0;it<iterations;it++){let A=[],b=[],w=[];
  for(let i=0;i<=N/2;i++){const k=(N-i)%N,X=x[i]+beta,Y=(i?x[k]-L:x[0])+beta,row=[],derRow=[];let tr=1,trd=0;
   for(let j=1;j<=n;j++){const v=m*j,sx=Math.sin(v*X),sy=Math.sin(v*Y),cx=Math.cos(v*X),cy=Math.cos(v*Y);row.push((sx+sy)/2);tr+=v*h[j-1]*(cx+cy)/2;
    if(withJets){derRow.push(slopeWeight*v*(J[i]*cx-J[k]*cy)/2);trd-=slopeWeight*v*v*h[j-1]*(J[i]*sx-J[k]*sy)/2;}}
   A.push(row.concat(tr));b.push(alpha*L/2-(X+Y)/2);w.push(i===0||i===N/2?.5:1);
   if(withJets&&i!==0&&i!==N/2){A.push(derRow.concat(trd));b.push(-slopeWeight*(J[i]-J[k])/2);w.push(1);}}
  const s=weightedLeastSquares(A,b,w),d=s.pop();h=s;beta+=d;const prices=sampleLabelDefect(rays,alpha,h,beta);
  history.push({beta,delta:d,...prices});if(Math.abs(d)<2e-15&&it>0)break;}
 return {alpha,beta,coefficients:h,sampledDefect:history.at(-1).sampledDefect,sampledAngularDerivative:history.at(-1).sampledAngularDerivative,oneMinusAbsoluteDerivativeSum:1-h.reduce((z,h,j)=>z+m*(j+1)*Math.abs(h),0),history};}
export function sampleLabelDefect(rays,alpha,h,beta=0){const x=rays.footRadians,N=x.length,m=rays.frequency,L=2*Math.PI/m,J=rays.materialDerivative;let vmax=0,dmax=0;for(let i=0;i<=N/2;i++){const k=(N-i)%N,X=x[i]+beta,Y=(i?x[k]-L:x[0])+beta;let e=(X+Y)/2-alpha*L/2,d=J?(J[i]-J[k])/2:0;for(let j=0;j<h.length;j++){const n=m*(j+1);e+=h[j]*(Math.sin(n*X)+Math.sin(n*Y))/2;if(J)d+=n*h[j]*(J[i]*Math.cos(n*X)-J[k]*Math.cos(n*Y))/2;}vmax=Math.max(vmax,Math.abs(e));dmax=Math.max(dmax,Math.abs(d));}return {sampledDefect:vmax,sampledAngularDerivative:J?dmax:null};}
