/** Approximate finite positive collars on the real corrected scalar operator. Use at a simple root; the collar is in the part of the fixed-type cutoff which is identically one. */
function metricAt(replay,tau){
 const {K,state,times}=replay,R=replay.collarMesh??(replay.collarMesh=K.mesh(state.gamma,state.cfg).R);
 let i=0,b=R.length;
 while(i+1<b){const j=(i+b)>>1;if(times[j]<=tau)i=j;else b=j;}
 const t=Math.max(0,Math.min(1,(tau-times[i])/R[i].dt));
 return [i,t,R[i].at(t)];
}
function meshPointSource(replay,trial,tau,withStrong=false){
 const [i,t,r]=metricAt(replay,tau),z=trial.coefficients(i,t),a=replay.state.warp,A=(1+a*a)/(1-a*a),B=2*a/(1-a*a);
 return θ=>{
  const x=3*θ,C=Math.cos(x),S=Math.sin(x),den=1+a*a-2*a*C,cy=((1+a*a)*C-2*a)/den,sy=(1-a*a)*S/den,J=3*(A+B*cy),Jy=-3*B*sy,Jyy=-3*B*cy,JJ=J*Jy;
  let cn=1,sn=0,v=z[0][0],p=z[0][1],q=z[0][2],vy=0,py=0,vyy=0,pyy=0,vyyy=0,qy=0;
  for(let j=1;j<z.length;j++){
   const n=cn*cy-sn*sy;sn=sn*cy+cn*sy;cn=n;
   v+=cn*z[j][0];p+=cn*z[j][1];q+=cn*z[j][2];vy-=j*sn*z[j][0];py-=j*sn*z[j][1];vyy-=j*j*cn*z[j][0];pyy-=j*j*cn*z[j][1];vyyy+=j**3*sn*z[j][0];if(withStrong)qy-=j*sn*z[j][2];
  }
  const w=r.w,u=r.u,k=r.k,w2=w*w,va=J*vy,pa=J*py,vaa=J*J*vyy+JJ*vy,
   v3=J**3*vyyy+3*J*JJ*vyy+J*(Jy**2+J*Jyy)*vy,p2=J*J*pyy+JJ*py,W=2*v-(p*p+va*va)/w2,
   C0=vaa+u*p-w2,M=pa-u*va,cc=-M/C0,Ca=v3+u*pa,Ma=p2-u*vaa,ccp=-(Ma*C0-M*Ca)/(C0*C0),D=-C0/(w2*W**1.5),
   F=((q-u*p)/w2-1)*(C0/w2)-(M/w2)**2-k*W/w2,V=2*k/(w2*W**1.5)+3*F/W**2.5;
  const base={speed:cc,der:ccp,D,W,w2,k,V,Q:-C0/(w*Math.sqrt(W))};
  if(!withStrong)return base;
  const X=(q-u*p)/w2-1,Btt=C0/w2,Y=M/w2,Wa=2*va-2*(p*pa+va*vaa)/w2,
    Fa=((J*qy-u*pa)*Btt+X*Ca-2*Y*Ma-k*Wa)/w2,phi=F/(Btt*W**1.5),phiA=Fa/(Btt*W**1.5)-phi*(1.5*Wa/W+Ca/C0);
  return {...base,X,Y,C:Btt,u,w,F,v,p,va,phiA,Fa,Wa,Ctheta:Ca/w2};
 };
}
function genuineEllipticCollar(replay,trial,root,side,label,options={}){
 const angles=options.angles??192,cells=options.cells??480,length=options.length??.24,band=options.band??12,L=2*Math.PI/3,sg=side?1:-1,dx=length/cells,Y=Float64Array.from({length:angles},(_,i)=>i*L/angles);
 const labels=(x,der=false)=>label.reduce((v,c,j)=>v+(der?3*(j+1)*c*Math.cos(3*(j+1)*x):c*Math.sin(3*(j+1)*x)),der?1:x);
 const X=Y.map(phi=>{let a=phi-.5,b=phi+.5;for(let j=0;j<55;j++){const m=(a+b)/2;if(labels(m)<phi)a=m;else b=m;}return (a+b)/2;}),Jac=X.map(x=>1/labels(x,true));
 const at0=meshPointSource(replay,trial,root),ds=1e-7,kp=Math.abs(metricAt(replay,root+ds)[2].k-metricAt(replay,root-ds)[2].k)/(2*ds),Ls=X.map((x,i)=>{const v=at0(x);return .5*Math.log(v.D*Jac[i]*(Math.sqrt(kp)/(v.Q*Jac[i]))**(2/3));}),
  dLs=Y.map(()=>0),rec=Array.from({length:band+1},(_,j)=>[Y.map(t=>Math.cos(3*j*t)/angles),Y.map(t=>Math.sin(3*j*t)/angles)]);
 for(let j=1;j<angles/2;j++){let a=0,b=0;for(let z=0;z<angles;z++){a+=2*Ls[z]*Math.cos(3*j*Y[z])/angles;b+=2*Ls[z]*Math.sin(3*j*Y[z])/angles;}for(let z=0;z<angles;z++)dLs[z]+=3*j*(-a*Math.sin(3*j*Y[z])+b*Math.cos(3*j*Y[z]));}
 const output=[],faces=[0],radialCoefficientRanges=[],stateBounds={minJ:Infinity,minD:Infinity,minW:Infinity,minK:Infinity};
 function bound(m,recordRange=true){
  let minA=Infinity,maxA=0;
  const scal=[0,1,2,3].map(()=>new Float64Array(band+1));
  for(let j=0;j<angles;j++){
   const {x,jac,v}=m[j],A=v.D*jac,C=(v.k/v.w2)/(v.W*v.W*v.D*jac),q=-v.w2*v.V*jac,l=Math.exp(-2*Ls[j]),s=dLs[j];
   minA=Math.min(minA,A*l);maxA=Math.max(maxA,A*l);
   stateBounds.minJ=Math.min(stateBounds.minJ,jac);stateBounds.minD=Math.min(stateBounds.minD,v.D);stateBounds.minW=Math.min(stateBounds.minW,v.W);stateBounds.minK=Math.min(stateBounds.minK,v.k);
   for(let k=0;k<=band;k++){const [co,si]=rec[k];scal[0][k]+=A*l*co[j];scal[1][k]+=C*l*co[j];scal[2][k]+=(q+C*s*s)*l*co[j];scal[3][k]+=C*l*s*si[j];}
  }if(recordRange)radialCoefficientRanges.push([minA,maxA]);return scal;
 }
 const faceSymbols=options.faceSymbols?[bound(Array.from(X,(x,j)=>({x,jac:Jac[j],v:at0(x)})),false)]:null;
 options.onMapFace?.(0,0,Y,X,Jac,at0,Ls,sg);
 let Rprev=at0;
 for(let k=0;k<cells;k++){
  const power=options.radialPower??1,left=length*(k/cells)**power,right=length*((k+1)/cells)**power,dx=right-left,x=(right+left)/2;faces.push(right);
  const Rmid=meshPointSource(replay,trial,root+sg*x),Rnext=meshPointSource(replay,trial,root+sg*(x+dx/2)),md=[];
  for(let j=0;j<angles;j++){
   const a=X[j],b=Jac[j],dt=sg*dx,v1=Rprev(a),a2=a+dt*v1.speed/2,b2=b+dt*v1.der*b/2,v2=Rmid(a2),a3=a+dt*v2.speed/2,b3=b+dt*v2.der*b2/2,v3=Rmid(a3),a4=a+dt*v3.speed,b4=b+dt*v3.der*b3,v4=Rnext(a4);
   X[j]=a+dt*(v1.speed+2*v2.speed+2*v3.speed+v4.speed)/6;Jac[j]=b+dt*(v1.der*b+2*v2.der*b2+2*v3.der*b3+v4.der*b4)/6;md.push({x:a3,jac:b3,v:v3});
  }
  output.push(bound(md));
  if(faceSymbols)faceSymbols.push(bound(Array.from(X,(x,j)=>({x,jac:Jac[j],v:Rnext(x)})),false));
  options.onMapFace?.(k+1,right,Y,X,Jac,Rnext,Ls,sg);
  Rprev=Rnext;
 }
 return {cells:output,step:dx,length,side,stateBounds,faces,faceSymbols,radialCoefficientRanges};
}
function solveMatrix(M,R,d){
 const a=M.slice(),b=R.slice();for(let j=0;j<d;j++){let x=j;for(let k=j+1;k<d;k++)if(Math.abs(a[k*d+j])>Math.abs(a[x*d+j]))x=k;
  if(Math.abs(a[x*d+j])<1e-13)throw Error('singular FE block');
  if(x!==j)for(let k=0;k<d;k++){[a[j*d+k],a[x*d+k]]=[a[x*d+k],a[j*d+k]];[b[j*d+k],b[x*d+k]]=[b[x*d+k],b[j*d+k]];}
  const p=a[j*d+j];for(let k=j+1;k<d;k++){const c=a[k*d+j]/p;for(let z=j;z<d;z++)a[k*d+z]-=c*a[j*d+z];for(let z=0;z<d;z++)b[k*d+z]-=c*b[j*d+z];}
 }
 for(let j=d-1;j>=0;j--)for(let z=0;z<d;z++){let v=b[j*d+z];for(let k=j+1;k<d;k++)v-=a[j*d+k]*b[k*d+z];b[j*d+z]=v/a[j*d+j];}return b;
}
function collarImpedance(collar,j,width,far='dirichlet',stride=1){
 const d=2*width+1,ns=Array.from({length:d},(_,i)=>3*(j-width+i)),h=collar.step*stride;let saved=null;
 if(collar.cells.length%stride)throw Error('collar stride');
 for(let r=collar.cells.length-stride;r>=0;r-=stride){
  const rows=collar.cells.slice(r,r+stride),Y=new Float64Array(d*d),Z=Y.slice();
  for(let i=0;i<d;i++)for(let k=0;k<d;k++){const a=Math.abs(i-k),v=rows.reduce((s,row)=>s+row[0][a],0)/stride,c=rows.reduce((s,row)=>s+ns[i]*ns[k]*row[1][a]+row[2][a]+3*a*row[3][a],0)/stride;
   Y[i*d+k]=v/h+h*c/3;Z[i*d+k]=-v/h+h*c/6;}
  if(!saved&&far==='dirichlet'){saved=Y;continue;}
  const pm=saved?Y.map((v,i)=>v+saved[i]):Y,sol=solveMatrix(pm,Z,d),out=Y.slice();
  for(let i=0;i<d;i++)for(let k=0;k<d;k++)for(let z=0;z<d;z++)out[i*d+k]-=Z[i*d+z]*sol[z*d+k];saved=out;
 }
 return saved;
}

function blockTransfer(data,j0,width,substeps=1,impedance=null,principalStep=null){
 const count=2*width+1,ns=Array.from({length:count},(_,i)=>3*(j0-width+i));
 const eye=()=>Float64Array.from({length:count*count},(_,s)=>+(s%count===Math.floor(s/count)));
 const prod=(a,b)=>{const c=new Float64Array(count*count);for(let i=0;i<count;i++)for(let k=0;k<count;k++){const z=a[i*count+k];for(let j=0;j<count;j++)c[i*count+j]+=z*b[k*count+j];}return c;};
 const cmp=(a,b,f=1)=>a.map((x,i)=>x+f*b[i]),L=(row,k)=>Float64Array.from({length:count*count},(_,s)=>row[2*Math.abs(Math.floor(s/count)-s%count)+k]);
 const sample=(a,b,f)=>a.map((v,i)=>v+f*(b[i]-v));
 const {x,rows,edge}=data,first=rows[0],dA=Math.sqrt(Math.PI)*.35502805388781724,dB=Math.sqrt(Math.PI)*.2588194037928068;
 let U=eye(),P=eye();for(let i=0;i<count;i++){U[i*count+i]=dA*ns[i]**(-1/3);P[i*count+i]=dB*ns[i]**(1/3);}P=impedance?prod(impedance,U):cmp(P,prod(L(first,0),U),-1);
 for(let ii=1;ii<x.length;ii++){const dt=(x[ii]-x[ii-1])/substeps;
  for(let g=0;g<substeps;g++){const tt=(g+.5)/substeps,xx=x[ii-1]+tt*(x[ii]-x[ii-1]),d=sample(rows[ii-1],rows[ii],tt),l=L(d,0),b=L(d,1);
   // Midpoint L uses canonical momentum. The small symmetric potential uses two kicks around the exact diagonal oscillator.
   const cur=cmp(cmp(P,prod(l,U)),prod(b,U),-dt/2),Z=new Float64Array(count*count),V=new Float64Array(count*count);
   for(let i=0;i<count;i++){const om=ns[i]*Math.sqrt(xx),cs=Math.cos(dt*om),sn=Math.sin(dt*om),i0=i*count;
    if(principalStep){const xL=x[ii-1]+g*dt,xR=x[ii-1]+(g+1)*dt,M=principalStep(ns[i],xL,xR);
     for(let j=0;j<count;j++){const k=i0+j;Z[k]=M[0]*U[k]+M[1]*cur[k];V[k]=M[2]*U[k]+M[3]*cur[k];}
    }else for(let j=0;j<count;j++){const k=i0+j;Z[k]=cs*U[k]+sn*cur[k]/om;V[k]=cs*cur[k]-om*sn*U[k];}}
   P=cmp(cmp(V,prod(b,Z),-dt/2),prod(l,Z),-1);U=Z;
  }
 }
 const xe=x.at(-1),dU=cmp(P,prod(L(rows.at(-1),0),U)),E=eye(),D=eye();
 for(let i=0;i<count;i++){const n=ns[i],miss=2*n*(edge**1.5-xe**1.5)/3,co=Math.cos(miss),si=Math.sin(miss);
  for(let j=0;j<count;j++){const k=i*count+j,a=Math.sqrt(n)*xe**.25*U[k],b=(dU[k]/xe**.25+U[k]/(4*xe**1.25))/Math.sqrt(n);
   E[k]=co*a+si*b;D[k]=co*b-si*a;
  }
 }
 return {A:E,B:D};
}
function localWeylBlock(left,right,j,width,substeps,impL=null,impR=null,principalStep=null){
 const d=2*width+1,l=blockTransfer(left,j,width,substeps,impL,principalStep),r=blockTransfer(right,j,width,substeps,impR,principalStep),S=Array.from({length:d},()=>new Float64Array(d)),rest=Array.from({length:d},(_,i)=>i).filter(i=>i!==width);
 for(let i=0;i<d;i++)for(let k=0;k<d;k++)for(let a=0;a<d;a++)S[i][k]+=l.A[a*d+i]*r.B[a*d+k]+l.B[a*d+i]*r.A[a*d+k];
 let response=S[width][width],minPivot=null;
 if(rest.length){
  const A=rest.map(i=>Float64Array.from([...rest.map(k=>S[i][k]),S[i][width]])),m=A.length;minPivot=Infinity;
  for(let a=0;a<m;a++){let h=a;for(let k=a+1;k<m;k++)if(Math.abs(A[k][a])>Math.abs(A[h][a]))h=k;[A[h],A[a]]=[A[a],A[h]];
   const p=A[a][a];minPivot=Math.min(minPivot,Math.abs(p));if(!p)throw Error('zero complement pivot');
   for(let p2=a+1;p2<m;p2++){const b=A[p2][a]/p;for(let c=a;c<=m;c++)A[p2][c]-=b*A[a][c];}}
  const v=new Float64Array(m);for(let i=m-1;i>=0;i--){let s=A[i][m];for(let k=i+1;k<m;k++)s-=A[i][k]*v[k];v[i]=s/A[i][i];}
  for(let i=0;i<m;i++)response-=S[width][rest[i]]*v[i];
 }
 let ml=0,mr=0;for(let t=0;t<d;t++){const i=t*d+width;ml+=l.A[i]**2+l.B[i]**2;mr+=r.A[i]**2+r.B[i]**2;} return {j,width,substeps,diagonal:S[width][width],effective:response,normalized:response/Math.sqrt(ml*mr),minPivot};
}

function scalarCollar(collar,j,stride=1) {
 const m=3*j,h=collar.step*stride;let v=Infinity;
 for(let i=collar.cells.length-stride;i>=0;i-=stride){
  let a=0,c=0;
  for(let k=0;k<stride;k++){const row=collar.cells[i+k];a+=row[0][0]/stride;c+=(m*m*row[1][0]+row[2][0])/stride;}
  const y=a/h+h*c/3,z=-a/h+h*c/6;
  v=y-z*z/(y+v);
 }
 return v;
}
function radialAngle(half,collar,j,stride=1) {
 const n=3*j,{x,rows}=half,imp=scalarCollar(collar,j,stride);let u=1,p=imp;
 for(let i=1;i<x.length;i++){
  const dx=x[i]-x[i-1],xx=(x[i]+x[i-1])/2,l=(rows[i][0]+rows[i-1][0])/2,k=xx*n*n+(rows[i][1]+rows[i-1][1])/2,f=Math.sqrt(Math.abs(k)),t=f*dx,
   c=k>=0?Math.cos(t):Math.cosh(t),s=f?(k>=0?Math.sin(t):Math.sinh(t))/f:dx,old=u;
  u=c*u+s*(p+l*u);p=c*p-s*((k+l*l)*old+l*p);
 }
 const xx=x.at(-1),uy=(p+rows.at(-1)[0]*u)/xx**.25+u/(4*xx**1.25);
 return Math.atan2(Math.sqrt(n)*xx**.25*u,uy/Math.sqrt(n));
}
function truePortAngle(v,angles,modes) {
 const n=angles.length;
 return Array.from({length:modes},(_,j)=>angles.reduce((s,t,i)=>s+2*(v[i]-t)*Math.sin(3*(j+1)*t)/n,0));
}
export function scanJoinedCollars(halves,caps,jsOld,limit=1800){
 const rows=[],wrap=t=>t-Math.round(t);
 for(let j=32;j<=limit;j++){
  const phase=stride=>wrap((radialAngle(halves[0],caps[0],j,stride)+radialAngle(halves[1],caps[1],j,stride))/Math.PI);
  const d=phase(1);
  if(Math.abs(d)<.003||jsOld.includes(j))rows.push({j,radial:d,radialCoarse:phase(2)});
 }
 const near=rows.filter(r=>Math.abs(r.radial)<.003).sort((a,b)=>Math.abs(a.radial)-Math.abs(b.radial));
 const target=[...new Set([...jsOld,...near.slice(0,10).map(r=>r.j)])];
 const ports=[];
 for(const j of target)for(const width of [0,2,4,6]) {
  function observe(far,stride,steps){const q=caps.map(t=>collarImpedance(t,j,width,far,stride));return localWeylBlock(halves[0],halves[1],j,width,steps,...q);}
  const fine=observe('dirichlet',1,2),doubled=width===6?null:observe('dirichlet',1,1),coarse=width===4?observe('dirichlet',2,2):null,neumann=width===4?observe('neumann',1,2):null;
  ports.push({j,width,effective:fine.effective,normalized:fine.normalized,minNeighborPivot:fine.minPivot,radialStepChange:doubled?fine.normalized-doubled.normalized:null,capMeshChange:coarse?fine.normalized-coarse.normalized:null,farEndChange:neumann?fine.normalized-neumann.normalized:null});
 }
 return {search:[32,limit],threshold:.003,radial:rows,selected:target,ports};
}
export {meshPointSource,genuineEllipticCollar,collarImpedance,truePortAngle,solveMatrix,localWeylBlock};
