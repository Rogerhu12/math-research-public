/* Finite comparison of the W585 projected rim with an exact three-sector
 * developable disk. The bridge uses finite Fourier mouth expansions. Its
 * displayed samples do not certify a smooth whole closed isometry.
 */
"use strict";

const U=Math.PI/3; 
function rotating(row,u){const c=Math.cos(u),s=Math.sin(u);return [row[0]*c+row[1]*s,-row[0]*s+row[1]*c,row[2]]}
function leftPVA(ring){
 return ring.rows.filter(row=>row[0]<=U+1e-12).map(row=>{
  let [u,...v]=row,b=v[12],q=v[13],l=b*b/q-ring.mu2*q;
  return [u,...rotating(v.slice(0,3),u),...rotating(v.slice(3,6),u),...rotating(v.slice(9,12).map(q=>l*q),u)];
 });
}
const gaussX=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const gaussW=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function turn(q,A,d,eps){
 if(q<=0)return [0,0];if(q>=d)return [-A,0];
 const P=t=>t**4*(2.5+t*(-3+t));
 const S=t=>t**3*(10+t*(-15+6*t));
 const k=A/(d-eps);
 if(q<eps)return [-k*eps*P(q/eps),-k*S(q/eps)];
 if(q<=d-eps)return [-k*(q-eps/2),-k];
 return [-A+k*eps*P((d-q)/eps),-k*S((d-q)/eps)]
}
function capTurn(q,opt){
 let [v,der]=turn(q,opt.A,opt.d,.012);
 if(opt.extra && q>0){
  const width=opt.R-opt.b,x=Math.min(q/width,1);
  let u=2*x-1,T=1,V=0,next=u,Vnext=2;
  for(const co of opt.extra){v+=co*x**3*T;der+=co*(3*x*x*T+x**3*V)/width;
    let TT=2*u*next-T,VV=4*next+2*u*Vnext-V; T=next;V=Vnext;next=TT;Vnext=VV}
 }
 return [v,der];
}
function rightPVA(u,opt) {
 const c=Math.cos(u),s=Math.sin(u),R=opt.R,b=opt.b,A=opt.A,d=opt.d,ep=.012;
 const depth=R*c-b;let C=0,Z=0;
 if(depth>0){
  let start=0;
  for(let right of [ep,d-ep,d,Math.max(d,depth)]){
   let stop=Math.min(right,depth),h=(stop-start)/2,mid=start+h;
   if(h>0){for(let j=0;j<8;j++){let [angle]=capTurn(mid+h*gaussX[j],opt),w=gaussW[j]*h;C+=w*Math.cos(angle);Z+=w*Math.sin(angle)}}
   start=stop;if(stop>=depth)break;
  }
 }
 const [al,ap]=capTurn(depth,opt),sa=Math.sin(al),ca=Math.cos(al),loss=C-Math.max(depth,0);
 const pos=[R*c+loss,R*s,opt.z+Z];
 const vs=[-ca*c,-s,-sa*c],acc=[-sa*ap*c*c,0,ca*ap*c*c];
 return [u,...rotating(pos,u),...rotating(vs,u),...rotating(acc,u)];
}
function transform(rows,M) {
 const n=rows.length-1, cols=9, out=Array.from({length:M+1},()=>new Float64Array(cols));
 for(let i=0;i<=n;i++){let u=rows[i][0],w=(i===0||i===n?.5:1)/n;for(let k=0;k<=M;k++){let c=Math.cos(3*k*u)*(k?2:1)*w,s=Math.sin(3*k*u)*2*w;for(let j=0;j<cols;j++)out[k][j]+=rows[i][j+1]*(j%3===1?s:c)}}
 return out;
}
function kernel(t,k,a,b,c){
 let d0=1-10*t**3+15*t**4-6*t**5,d1=-30*t*t+60*t**3-30*t**4,d2=-60*t+180*t*t-120*t**3;
 let q=b+k*a,r=c+2*k*b+k*k*a,v=a+t*q+.5*t*t*r,h=q+t*r,e=Math.exp(-k*t);
 return [e*d0*v,e*(d1*v+d0*(h-k*v)),e*(d2*v+2*d1*(h-k*v)+d0*(r-2*k*h+k*k*v))]
}
function radialJets(g,h,t,k,L,opt,axis,mode){
 if(mode===0){
  const a=g[axis],b=g[3+axis]*L,c=g[6+axis]*L*L,A=h[axis],B=h[3+axis]*L,C=h[6+axis]*L*L;
  const e0=A-a-b-c/2,e1=B-b-c,e2=C-c;
  const p3=10*e0-4*e1+e2/2,p4=-15*e0+7*e1-e2,p5=6*e0-3*e1+e2/2;
  const x=axis===0?(opt.bump||0):0;
  return [a+t*(b+t*(c/2+t*(p3+t*(p4+t*p5))))+x*64*t**3*(1-t)**3,
          (b+t*(c+t*(3*p3+t*(4*p4+5*t*p5)))+x*192*t*t*(1-t)**2*(1-2*t))/L,
          (c+t*(6*p3+t*(12*p4+20*t*p5))+x*384*t*(1-t)*(1-5*t+5*t*t))/(L*L)];
 }
 let X=kernel(t,k,g[axis],L*g[3+axis],L*L*g[6+axis]);
 let Y=kernel(1-t,k,h[axis],-L*h[3+axis],L*L*h[6+axis]);
 return [X[0]+Y[0],(X[1]-Y[1])/L,(X[2]+Y[2])/(L*L)]
}
function bridgeMetric(left,opt,M=18,nu=73,ns=17,full=false){
 const right=transform(Array.from({length:257},(_,i)=>rightPVA(i*U/256,opt)),M),L=opt.L;
 let maxGram=0,K=0,support=1e3,mixed=0,norm=0,amin=1e2,worst=null,worstK=null;
 const frame=[];for(let i=0;i<nu;i++){let u=(i+.151)*U/nu;frame.push(Array.from({length:M+1},(_,j)=>[Math.cos(3*j*u),Math.sin(3*j*u)]))}
 for(let r=0;r<ns;r++){
  let t=r/(ns-1),rows=[];let ebar=0,gbar=0;
  const cc=Array.from({length:M+1},(_,k)=>[0,1,2].map(j=>radialJets(left[k],right[k],t,3*k*L*opt.beta,L,opt,j,k)));
  for(let i=0;i<nu;i++){let w=Array.from({length:6},()=>[0,0,0]);
   for(let j=0;j<=M;j++){let [c,s]=frame[i][j],a=cc[j],f=3*j;for(let ixyz=0;ixyz<3;ixyz++){let sig=ixyz===1?s:c,der=ixyz===1?f*c:-f*s;
     w[0][ixyz]+=sig*a[ixyz][0];w[1][ixyz]+=sig*a[ixyz][1];w[2][ixyz]+=der*a[ixyz][0];w[3][ixyz]+=sig*a[ixyz][2];
     w[4][ixyz]+=der*a[ixyz][1];w[5][ixyz]-=f*f*sig*a[ixyz][0];}}
   const [X,V,T,A,C,D]=w;
   D[0]-=X[0]+2*T[1];D[1]+=2*T[0]-X[1];
   T[0]-=X[1];T[1]+=X[0];C[0]-=V[1];C[1]+=V[0];
   const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
   const E=dot(V,V),F=dot(V,T),G=dot(T,T),det=E*G-F*F;
   const normal=[V[1]*T[2]-V[2]*T[1],V[2]*T[0]-V[0]*T[2],V[0]*T[1]-V[1]*T[0]].map(y=>y/Math.sqrt(det));
   const l=dot(A,normal),m=dot(C,normal),n=dot(D,normal),H=(G*l-2*F*m+E*n)/(2*det),kg=(l*n-m*m)/det;
   let thisK=Math.abs(H)+Math.sqrt(Math.max(0,H*H-kg));
   if(thisK>K){K=thisK;worstK=[t,(i+.151)*U/nu]}
   support=Math.min(support,-(X[0]*normal[0]+X[1]*normal[1]+.25*X[2]*normal[2])-.115*(normal[0]**2+normal[1]**2+.25*normal[2]**2));const rho=Math.hypot(X[0],X[1]);mixed=Math.max(mixed,Math.hypot(2.194+rho,.233+X[2]));norm=Math.max(norm,Math.sqrt(dot(X,X)));
   amin=Math.min(amin,Math.sqrt(det));ebar+=E/nu;gbar+=G/nu;rows.push([E,F,G]);
  }
  for(let i=0;i<nu;i++){let [E,F,G]=rows[i],x=E/ebar-1,y=G/gbar-1,z=F/Math.sqrt(ebar*gbar);
   let peak=.5*(Math.abs(x+y)+Math.hypot(x-y,2*z));if(peak>maxGram){maxGram=peak;worst=[t,(i+.151)*U/nu]}}
 }
 return {maxGram,K,support,mixed,norm,area:amin,worst,worstK}
}
function baseCells(left,opt,M,nu,ns,shift=0,radialShift=shift){ const cells=[];
 const right=transform(Array.from({length:257},(_,i)=>rightPVA(i*U/256,opt)),M),L=opt.L;
 let maxGram=0,K=0,support=1e3,mixed=0,norm=0,amin=1e2,worst=null,worstK=null;
 const frame=[];for(let i=0;i<nu;i++){let u=(i+.151+shift)*U/nu;frame.push(Array.from({length:M+1},(_,j)=>[Math.cos(3*j*u),Math.sin(3*j*u)]))}
 for(let r=0;r<ns;r++){
  let t=r===0?0:r===ns-1?1:(r+radialShift*.37)/(ns-1),rows=[];let ebar=0,gbar=0;
  const cc=Array.from({length:M+1},(_,k)=>[0,1,2].map(j=>radialJets(left[k],right[k],t,3*k*L*opt.beta,L,opt,j,k)));
  for(let i=0;i<nu;i++){let w=Array.from({length:6},()=>[0,0,0]);
   for(let j=0;j<=M;j++){let [c,s]=frame[i][j],a=cc[j],f=3*j;for(let ixyz=0;ixyz<3;ixyz++){let sig=ixyz===1?s:c,der=ixyz===1?f*c:-f*s;
     w[0][ixyz]+=sig*a[ixyz][0];w[1][ixyz]+=sig*a[ixyz][1];w[2][ixyz]+=der*a[ixyz][0];w[3][ixyz]+=sig*a[ixyz][2];
     w[4][ixyz]+=der*a[ixyz][1];w[5][ixyz]-=f*f*sig*a[ixyz][0];}}
   const [X,V,T,A,C,D]=w;
   D[0]-=X[0]+2*T[1];D[1]+=2*T[0]-X[1];
   T[0]-=X[1];T[1]+=X[0];C[0]-=V[1];C[1]+=V[0];
   cells.push({r,u:(i+.151+shift)*U/nu,t,jets:w});
  }
 }
 return cells;
}
function frozenMeans(left,opt,M,ns,radialShift){const nu=181,c=baseCells(left,opt,M,nu,ns,.349,radialShift),gg=Array.from({length:ns},()=>[0,0]);for(let cell of c){let [P,V,T]=cell.jets;gg[cell.r][0]+=V.reduce((s,v)=>s+v*v,0)/nu;gg[cell.r][1]+=T.reduce((s,v)=>s+v*v,0)/nu}return gg;}
function basis(t,L,n){
 const x=2*t-1,w=64*t**3*(1-t)**3,v=192*t*t*(1-t)**2*(1-2*t),a=384*t*(1-t)*(1-5*t+5*t*t);
 let q=[],p=[1,0,0],next=[x,2,0];
 for(let i=0;i<n;i++){q.push([w*p[0],(v*p[0]+w*p[1])/L,(a*p[0]+2*v*p[1]+w*p[2])/(L*L)]);
  let nl=[2*x*next[0]-p[0],4*next[0]+2*x*next[1]-p[1],8*next[1]+2*x*next[2]-p[2]];
  p=next;next=nl;
 }return q
}
function funcs(nr,nm){let par=[];for(let j=0;j<nr;j++)for(let k=0;k<=nm;k++)for(let axis of [0,1,2])if(k>0||axis!==1)par.push([j,k,axis]);return par}
function correction(cell,opt,par){
 const n=par.length,rad=basis(cell.t,opt.L,par.at(-1)[0]+1),aa=new Float64Array(18*n);
 let ang=[];
 for(let k=0;k<=Math.max(...par.map(x=>x[1]));k++){const a=3*k*cell.u;ang.push([Math.cos(a),Math.sin(a)])}
 for(let j=0;j<n;j++){
  let [m,k,axis]=par[j],[c,s]=ang[k],v=3*k,o=axis===1?s:c,od=axis===1?v*c:-v*s,odd=-v*v*o;
  let [r,rp,rpp]=rad[m],off=18*j;
  aa[off+axis]=r*o;aa[off+3+axis]=rp*o;aa[off+6+axis]=r*od;aa[off+9+axis]=rpp*o;aa[off+12+axis]=rp*od;aa[off+15+axis]=r*odd;
  if(axis<2){let cross=1-axis,sign=axis===0?1:-1;
   aa[off+6+cross]+=sign*r*o;aa[off+12+cross]+=sign*rp*o;aa[off+15+cross]+=sign*2*r*od;aa[off+15+axis]-=r*o}
 }return aa;
}
function prepare(left,opt,M,nu,ns,par,shift=0){let cells=baseCells(left,opt,M,nu,ns,shift);for(let cell of cells){cell.base=Float64Array.from(cell.jets.flat());delete cell.jets;cell.phi=correction(cell,opt,par)}return{opt,M,nu,ns,par,cells}}
function geom(J) {
 const dot=(a,b)=>J[a]*J[b]+J[a+1]*J[b+1]+J[a+2]*J[b+2];
 let E=dot(3,3),F=dot(3,6),G=dot(6,6),det=E*G-F*F,sq=Math.sqrt(det);
 const N=[(J[4]*J[8]-J[5]*J[7])/sq,(J[5]*J[6]-J[3]*J[8])/sq,(J[3]*J[7]-J[4]*J[6])/sq];
 const nproj=a=>N[0]*J[a]+N[1]*J[a+1]+N[2]*J[a+2];
 const l=nproj(9),m=nproj(12),n=nproj(15),H=(G*l-2*F*m+E*n)/(2*det),kg=(l*n-m*m)/det;
 const eig=H+(H>=0?1:-1)*Math.sqrt(Math.max(0,H*H-kg)),rr=Math.hypot(J[0],J[1]);
 return {E,F,G,det,N,l,m,n,K:Math.abs(eig),eig,aniso:-N[0]*J[0]-N[1]*J[1]-.25*N[2]*J[2]-.115*(1-.75*N[2]**2),
   mixed:Math.hypot(2.194+rr,.233+J[2]),norm:Math.hypot(rr,J[2]),area:sq};
}
function current(model,x) {
 const n=x.length,nu=model.nu,ans=[],means=Array.from({length:model.ns},()=>[0,0]);
 for(let cell of model.cells){
  let J=cell.base.slice(),phi=cell.phi;
  for(let j=0;j<n;j++){let c=x[j];if(!c)continue;for(let k=0;k<18;k++)J[k]+=c*phi[18*j+k]}
  let g=geom(J);ans.push({J,g});means[cell.r][0]+=g.E/nu;means[cell.r][1]+=g.G/nu;
 }return {ans,means}
}
function metrics(model,x,frozen,threshold=8.30){
 const {ans,means}=current(model,x),goals=frozen||means;
 let peak=0,K=0,support=10,mixed=0,norm=0,area=9,sum=0,where=[],worstK=[];
 for(let j=0;j<ans.length;j++){
  let c=model.cells[j],v=ans[j].g,[E,G]=goals[c.r],A=v.E/E-1,B=v.G/G-1,C=v.F/Math.sqrt(E*G);
  let op=.5*(Math.abs(A+B)+Math.hypot(A-B,2*C));
  sum+=A*A+B*B+2*C*C+.002*Math.max(0,v.K-threshold)**2;
  if(op>peak){peak=op;where=[c.t,c.u]}
  if(v.K>K){K=v.K;worstK=[c.t,c.u]}
  support=Math.min(support,v.aniso);mixed=Math.max(mixed,v.mixed);norm=Math.max(norm,v.norm);area=Math.min(area,v.area)
 }
 return {peak,K,support,mixed,norm,area,rms:Math.sqrt(sum/ans.length),where,worstK}
}
function cholesky(H,g,lam,n){
 let A=H.slice(),b=g.slice();for(let i=0;i<n;i++)A[i*n+i]+=lam*(A[i*n+i]+.01);
 for(let i=0;i<n;i++){for(let j=0;j<=i;j++){let s=A[i*n+j];for(let k=0;k<j;k++)s-=A[i*n+k]*A[j*n+k];
   if(i===j){if(!(s>0))return null;A[i*n+j]=Math.sqrt(s)}else A[i*n+j]=s/A[j*n+j];}}
 for(let i=0;i<n;i++){let x=-b[i];for(let j=0;j<i;j++)x-=A[i*n+j]*b[j];b[i]=x/A[i*n+i]}
 for(let i=n-1;i>=0;i--){let x=b[i];for(let j=i+1;j<n;j++)x-=A[j*n+i]*b[j];b[i]=x/A[i*n+i]}
 return b
}
function equations(model,x,frozen,peakWeight=6,threshold=8.30){
 const {ans,means}=current(model,x),goals=frozen||means,n=x.length,nu=model.nu;
 const H=new Float64Array(n*n),g=new Float64Array(n),row=new Float64Array(n);
 const D=new Float64Array(n*3*nu),avg=new Float64Array(n*2);
 function push(row,res,wgt){for(let i=0;i<n;i++){const h=row[i]*wgt;g[i]+=h*res;for(let j=0;j<=i;j++)H[i*n+j]+=h*row[j]}}
 for(let rr=0;rr<model.ns;rr++){avg.fill(0);let [Et,Gt]=goals[rr],fg=Math.sqrt(Et*Gt);
  for(let u=0;u<nu;u++){let ix=rr*nu+u,{J}=ans[ix],phi=model.cells[ix].phi;
   for(let j=0;j<n;j++){let o=18*j,p1=3,p2=6,ev=0,gu=0,fu=0;for(let h=0;h<3;h++){
     ev+=2*J[3+h]*phi[o+3+h];gu+=2*J[6+h]*phi[o+6+h];fu+=J[3+h]*phi[o+6+h]+J[6+h]*phi[o+3+h]}
    D[(u*3)*n+j]=ev/Et;D[(u*3+1)*n+j]=Math.SQRT2*fu/fg;D[(u*3+2)*n+j]=gu/Gt;
    if(!frozen){avg[j]+=ev/(Et*nu);avg[n+j]+=gu/(Gt*nu)}
   }
  }
  for(let u=0;u<nu;u++){let ix=rr*nu+u,{J,g:v}=ans[ix],phi=model.cells[ix].phi;
   let res=[v.E/Et-1,Math.SQRT2*v.F/fg,v.G/Gt-1];
   let norm=Math.hypot(...res),wgt=1+peakWeight*norm*norm/(.02**2+norm*norm);
   for(let l=0;l<3;l++){for(let j=0;j<n;j++)row[j]=D[(3*u+l)*n+j]-(l===0?(res[0]+1)*avg[j]:l===2?(res[2]+1)*avg[n+j]:.5*res[1]*(avg[j]+avg[n+j]));
      push(row,res[l],wgt)}
   if(v.K>threshold){let {E,F,G,N,eig:k}=v;
     // Normalize the material principal direction for k in the actual first form.
     let s=v.m-k*F,t=k*E-v.l;
     if(Math.abs(s)+Math.abs(t)<1e-8){s=k*G-v.n;t=v.m-k*F}
     let len=Math.sqrt(s*s*E+2*s*t*F+t*t*G);s/=len;t/=len;
     let curve=[0,1,2].map(h=>s*s*J[9+h]+2*s*t*J[12+h]+t*t*J[15+h]);
     let a=curve.reduce((z,y,h)=>z+y*J[3+h],0),b=curve.reduce((z,y,h)=>z+y*J[6+h],0);
     let p=(G*a-F*b)/v.det,q=(E*b-F*a)/v.det;
     for(let j=0;j<n;j++){let o=18*j,sum=0;
      for(let h=0;h<3;h++)sum+=N[h]*(s*s*phi[o+9+h]+2*s*t*phi[o+12+h]+t*t*phi[o+15+h]-p*phi[o+3+h]-q*phi[o+6+h])
        -2*k*(s*J[3+h]+t*J[6+h])*(s*phi[o+3+h]+t*phi[o+6+h]);
      row[j]=Math.sign(k)*sum}
     push(row,v.K-threshold,.002*wgt);
   }
  }
 }
 return {H,g}
}
function runLM(model,x,frozen,steps=16,threshold=8.3,peakWeight=6){
 let currentX=Float64Array.from(x),history=[],lambda=2e-4,best=null,bestCost=1e9;
 const merit=z=>z.rms+.09*z.peak+.02*Math.max(0,z.K-8.5)+Math.max(0,z.norm-1.915)+Math.max(0,z.mixed-3.83);
 let prior=metrics(model,currentX,frozen,threshold);history.push(prior);
 for(let i=0;i<steps;i++){
  const {H,g}=equations(model,currentX,frozen,peakWeight,threshold);
  let success=false;
  for(let rep=0;rep<8&&!success;rep++){
   let dp=cholesky(H,g,lambda,x.length);if(!dp){lambda*=8;continue}
   for(let m of [1,.5,.25,.125,.0625,.03125,.0078125]){
    let cand=currentX.map((q,j)=>q+m*dp[j]),y=metrics(model,cand,frozen,threshold);
    if(merit(y)<merit(prior)-1e-9){currentX=cand;prior=y;history.push(y);lambda=Math.max(2e-7,lambda*.35);success=true;break}
   }
   if(!success)lambda*=10;
  }
  if(!success)break
 }
 return {x:[...currentX],history};
}
function hybridPrepare(left,opt,M,nu,ns,par,extraN,shift){
 let model=prepare(left,opt,M,nu,ns,par,shift),oldN=par.length,step=3e-6;
 for(let cell of model.cells){let full=new Float64Array((oldN+extraN)*18);full.set(cell.phi);cell.phi=full}
 for(let j=0;j<extraN;j++){let o={...opt,extra:opt.extra.slice()};o.extra[j]+=step;
   let cells=baseCells(left,o,M,nu,ns,shift);
   for(let i=0;i<model.cells.length;i++){let phi=model.cells[i].phi,bas=model.cells[i].base,J=cells[i].jets.flat();for(let k=0;k<18;k++)phi[(oldN+j)*18+k]=(J[k]-bas[k])/step}
 }return model;
}
function capLM(left,opt0,M,nu,ns,par,initial,frozen,steps,threshold,weight,geometry=true){
 let x=initial.x.slice(),extra=initial.extra.slice(),opt={...opt0,extra},history=[],lambda=.003;
 const merit=geometry? y=>y.rms+.05*y.peak+.02*Math.max(0,y.K-8.55)+.5*Math.max(0,y.norm-1.915)+.5*Math.max(0,y.mixed-3.83):y=>y.rms+.01*y.peak;
 let model=hybridPrepare(left,opt,M,nu,ns,par,extra.length,0);
 let y=metrics(model,[...x,...extra.map(()=>0)],frozen,threshold);history.push(y);
 for(let it=0;it<steps;it++){
   const n=x.length+extra.length,zero=extra.map(()=>0),{H,g}=equations(model,[...x,...zero],frozen,weight,threshold);let accepted=false;
   for(let tr=0;tr<7&&!accepted;tr++){
     const dx=cholesky(H,g,lambda,n);if(!dx){lambda*=6;continue}
     for(let t of [1,.5,.25,.125,.0625,.03125,.0078125]){
       let nx=x.map((v,j)=>v+t*dx[j]),ex=extra.map((v,j)=>v+t*dx[x.length+j]);
       if(ex.some(v=>Math.abs(v)>1.7))continue;
       let cand={...opt0,extra:ex},clip=phiLimits(cand);
       if(clip.maxAngle>1.1||clip.maxSlope>8.57)continue;
       // Predict cheaply first, then recompute the nonlinear disk and all six boundary jets before accepting.
       const yp=metrics(model,[...nx,...ex.map((v,i)=>v-extra[i])],frozen,threshold);
       if(merit(yp)>merit(y)+1e-7)continue;
       const exact=prepare(left,cand,M,nu,ns,par),z=metrics(exact,nx,frozen,threshold);
       if(merit(z)<merit(y)-1e-9){x=nx;extra=ex;opt=cand;y=z;history.push(z);lambda=Math.max(1e-6,.5*lambda);accepted=true;break}
     }
     if(!accepted)lambda*=6;
   }
   if(!accepted)break;
   model=hybridPrepare(left,opt,M,nu,ns,par,extra.length,0);
 }
 return {opt:opt0,x,extra,history,cap:phiLimits(opt)};
}
function phiLimits(opt){let maxAngle=0,maxSlope=0;for(let i=0;i<=300;i++){let [a,s]=capTurn((opt.R-opt.b)*i/300,opt);maxAngle=Math.max(maxAngle,Math.abs(a));maxSlope=Math.max(maxSlope,Math.abs(s))}return{maxAngle,maxSlope}}

const seedOptions=Object.freeze({
 L:.4953047608677298,R:1.0090891816979275,z:1.4293080800864846,
 A:.24210439132759343,d:.2856739770201966,beta:2.8289842276088892,
 bump:.05210504330694675,b:.7399538546088158,extra:[0,0,0,0]
});
function candidate(ring,steps){
 const opt={...seedOptions},M=90,ns=25,nu=35,nr=5,nm=5;
 const left=transform(leftPVA(ring),M),par=funcs(nr,nm);
 const target=frozenMeans(left,opt,M,ns,0);
 const result=capLM(left,opt,M,nu,ns,par,{x:par.map(()=>0),extra:opt.extra},target,steps,8.25,2,true);
 const shift=.237,observer=prepare(left,{...opt,extra:result.extra},M,65,41,par,shift);
 const observed=metrics(observer,result.x,frozenMeans(left,opt,M,41,shift),8.25);
 return {scope:"finite material bridge and physical sector disk; right germ Fourier approximation",
   source:{M,ns,nu,nr,nm,angleMeanSites:181},...result,independent:observed};
}
if(typeof module!=="undefined")module.exports={candidate,seedOptions};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("fs"),[input,output,count]=process.argv.slice(2);
 if(!input||!output)throw Error("Supply projected ring JSON and an unused output path");
 const report=candidate(JSON.parse(fs.readFileSync(input,"utf8")),Number(count||12));
 fs.writeFileSync(output,JSON.stringify(report)+"\n",{flag:"wx"});
 process.stdout.write(JSON.stringify({adjustedCap:report.extra,accepted:report.history.length-1,
    initial:report.history[0],independent:report.independent})+"\n");
}
