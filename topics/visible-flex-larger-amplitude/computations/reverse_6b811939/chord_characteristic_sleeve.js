'use strict';
const combine=(a,b,k=1)=>a.map((u,i)=>u+k*b[i]),scale=(a,k)=>a.map(u=>u*k);
const product=(p,q)=>p[0]*q[0]-p[1]*q[1],det=(p,q)=>p[0]*q[1]-p[1]*q[0];
const euc=(p,q)=>p.reduce((s,a,i)=>s+a*q[i],0);
function step(z){if(z<=0)return 0;if(z>=1)return 1;return 1/(1+Math.exp(1/z-1/(1-z)));}
function sim(fun,a,b,n=10){const h=(b-a)/n;let y=fun(a)+fun(b);for(let i=1;i<n;i++)y+=(i%2?4:2)*fun(a+i*h);return h*y/3;}
function solveCorner(n=40,nq=24,mode='signed',width=.012,qmax=.035){
 const mu=3,tm=-.23,x0=.345,h=width/n,k=qmax/nq;
 const rational=mode==='new';
 const al=z=>rational?z:(mode==='base'?1:1-2*step(z/width));
 const di=z=>rational?1+z:-2*mu;
 const S=y=>rational?-.5+y:.5+mu*(-1-tm),ds=rational?1:0;
 const T=[rational?2:.5+mu*(1-2*x0-tm)],xs=Array.from({length:n+1},(_,i)=>i*h),ys=Array.from({length:nq+1},(_,j)=>j*k);
 for(let i=1;i<=n;i++)T[i]=T[i-1]+sim(z=>al(z)*di(z),xs[i-1],xs[i]);
 const G=Array.from({length:n+1},()=>Array(nq+1)),positive=i=>T[i];
 function slot(i,j,p,A,B){
  const z=xs[i],y=ys[j],P=-1-product(p,p),gap=positive(i)-S(y),lambda=gap/(2*P),d=di(z);
  if(!(P>0&&gap>0))throw Error('characteristic branch ended');
  const a=-(d/(2*gap)+product(p,A)/P),b=ds/(2*gap)-product(p,B)/P;
  return {p,A,B,F:combine(scale(B,a),A,b),P,lambda,S:S(y),T:positive(i)};
 }
 function fix(i,j,u,l){
   const z=xs[i],a=al(z),d=di(z),pp=u.p;
   const L=.5*d+u.lambda*product(pp,u.A), R=.5*ds-u.lambda*product(pp,u.B),D=det(u.A,u.B);
   if(Math.abs(D)<1e-8)throw Error('singular normalized coframe');
   const b=[(L*u.B[1]-R*u.A[1])/D,(L*u.B[0]-R*u.A[0])/D],x=combine(b,l,-1);
   const v=product(b,pp)-(u.T+u.S)/2,f=(u.lambda*u.lambda*u.P+2*product(x,l)+product(l,l))/2;
   Object.assign(u,{l,b,x,z:v,f,bs:f+product(x,x)/2,alpha:a,AB:D});
 }
 for(let j=0;j<=nq;j++){
  const y=ys[j],f=Math.sqrt(x0);
  let p,A,B;
  if(!rational){p=[-Math.sinh(y)/f,-Math.cosh(y)/f];B=[-Math.cosh(y)/f,-Math.sinh(y)/f];A=scale(p,-1/(2*x0));}
  else{p=[0,1.5+y];B=[0,1];A=j===0?[1,0]:G[0][j-1].A;
    if(j)for(let it=0;it<7;it++)A=combine(G[0][j-1].A,combine(G[0][j-1].F,slot(0,j,p,A,B).F),k/2);}
  G[0][j]=slot(0,j,p,A,B);
  const l=!rational?scale(p,mu*x0):j===0?[0,0]:combine(G[0][j-1].l,combine(scale(G[0][j-1].B,G[0][j-1].lambda),scale(B,G[0][j].lambda)),k/2);
  fix(0,j,G[0][j],l);
 }
 for(let i=1;i<=n;i++){
  const z=xs[i],zm=xs[i-1],a=al(z),am=al(zm),old=G[i-1][0];
  const axis=t=>rational?[1,0]:[0,.5/(x0+t)**1.5],A=axis(z),
   p=old.p.map((v,d)=>v+sim(t=>al(t)*axis(t)[d],zm,z));let B=old.B;
  for(let it=0;it<7;it++)B=combine(old.B,combine(scale(old.F,am),scale(slot(i,0,p,A,B).F,a)),h/2);
  G[i][0]=slot(i,0,p,A,B);
  fix(i,0,G[i][0],combine(old.l,combine(scale(old.A,am*old.lambda),scale(A,a*G[i][0].lambda)),-h/2));
  for(let j=1;j<=nq;j++){
   const lo=G[i][j-1],le=G[i-1][j],diag=G[i-1][j-1];let g=slot(i,j,combine(lo.p,le.B,k),lo.A,le.B);
   for(let it=0;it<7;it++){
    const AA=combine(lo.A,combine(lo.F,g.F),k/2),
      BB=combine(le.B,combine(scale(le.F,am),scale(g.F,a)),h/2),
      p1=combine(lo.p,combine(lo.B,BB),k/2),p2=combine(le.p,combine(scale(le.A,am),scale(AA,a)),h/2);
    g=slot(i,j,scale(combine(p1,p2),.5),AA,BB);
   }
   G[i][j]=g;fix(i,j,g,combine(lo.l,combine(scale(lo.B,lo.lambda),scale(g.B,g.lambda)),k/2));
  }
 }
 return {G,n,nq,h,k,mode,mu,tm,x0,width,qmax};
}
function stencil(i,N,delta){
 if(N<4)throw Error('need at least four subintervals');
 const s=Math.min(N-4,Math.max(0,i-2)),off=i-s;
 const d=[],dd=[];
 for(let k=0;k<5;k++){
   let poly=[1];for(let j=0;j<5;j++)if(j!==k){
     const a=Array(poly.length+1).fill(0);for(let h=0;h<poly.length;h++){a[h]+=poly[h]*(off-j)/(k-j);a[h+1]+=poly[h]/(k-j);}poly=a;
   }d.push(poly[1]/delta);dd.push(2*poly[2]/(delta*delta));
 }return {s,d,dd};
}
function audit(sol,times=[0,.5,1]){
 const {G,n,nq,h,k,mode,mu,tm,x0}=sol,ix=Array.from({length:n+1},(_,i)=>stencil(i,n,h)),iy=Array.from({length:nq+1},(_,j)=>stencil(j,nq,k));
 const field=G.map(row=>row.map(v=>[...v.x,v.z,v.bs]));
 function jets(i,j,points){
   const a=ix[i],b=iy[j],d=points[i][j].length,A=Array.from({length:6},()=>Array(d).fill(0));A[0]=points[i][j].slice();
   for(let l=0;l<5;l++)for(let q=0;q<d;q++){
     A[1][q]+=a.d[l]*points[a.s+l][j][q];A[3][q]+=a.dd[l]*points[a.s+l][j][q];
     A[2][q]+=b.d[l]*points[i][b.s+l][q];A[5][q]+=b.dd[l]*points[i][b.s+l][q];
   }
   for(let l=0;l<5;l++)for(let m=0;m<5;m++)for(let q=0;q<d;q++)A[4][q]+=a.d[l]*b.d[m]*points[a.s+l][b.s+m][q];
   return A;
 }
 const met=(a,b)=>a[0]*b[0]-a[1]*b[1]+a[2]*b[2],tab=Array.from({length:n+1},()=>Array(nq+1));
 const out={mode,n,nq,width:sol.width,qmax:sol.qmax,detXMin:Infinity,detXMax:-Infinity,minP:Infinity,minH2:Infinity,minK:Infinity,maxK:-Infinity,formulaGrad:0,gauss:0,capSeam:0};
 for(let i=0;i<=n;i++)for(let j=0;j<=nq;j++){
  const v=G[i][j],z=jets(i,j,field),a=z[1],b=z[2],g11=met(a,a),g12=met(a,b),g22=met(b,b),D=g11*g22-g12*g12,xdet=det(a,b),
   K=v.alpha*v.AB/(v.P**2*xdet),pr=[3,4,5].map(k=>{
    const A=met(z[k],a),B=met(z[k],b);return [(g22*A-g12*B)/D,(g11*B-g12*A)/D];
   });
  out.detXMin=Math.min(out.detXMin,xdet);out.detXMax=Math.max(out.detXMax,xdet);out.minP=Math.min(out.minP,v.P);out.minK=Math.min(out.minK,K);out.maxK=Math.max(out.maxK,K);
  out.formulaGrad=Math.max(out.formulaGrad,Math.abs(a[2]-product(v.p,a)),Math.abs(b[2]-product(v.p,b)));
  const trows=times.map(t=>{
    const Z=v.z+t,W=v.bs+Z*Z/2,wi=a[3]+Z*a[2],wj=b[3]+Z*b[2],
    H=2*W-(g22*wi*wi-2*g12*wi*wj+g11*wj*wj)/D,Hformula=(v.T-t)*(t-v.S)/v.P;
    const hv=[3,4,5].map((k,l)=>z[k][3]+Z*z[k][2]+(l===2?b[2]:a[2])*(l===0?a[2]:b[2])-pr[l][0]*wi-pr[l][1]*wj);
    const B=[g11-hv[0],g12-hv[1],g22-hv[2]],gc=(B[0]*B[2]-B[1]*B[1])/D;
    out.minH2=Math.min(out.minH2,H);out.gauss=Math.max(out.gauss,Math.abs(gc-K*H));out.capSeam=Math.max(out.capSeam,Math.abs(H-Hformula));
    return B.map(v=>v/Math.sqrt(H));
  });tab[i][j]={g11,g12,g22,D,pr,trows,K};
 }
 if(sol.receive)sol.receive(tab);
 if(mode==='new')return out;
 const waves=[];
 for(let phase=0;phase<times.length;phase++){
  const tau=times[phase],t=tm+(tau-.5)/mu,angle=Math.sqrt((1-t)/(1+t)),rt=1/angle,z0=(1-t-2*x0)**1.5/Math.sqrt(1-t),zx=-3*Math.sqrt((1-t-2*x0)/(1-t)),r=2*x0**1.5,rx=3*Math.sqrt(x0);
  const world=Array.from({length:n+1},()=>Array(nq+1));
  for(let j=0;j<=nq;j++){
   const q=j*k,co=Math.cos(q*angle),si=Math.sin(q*angle),Nscale=3*Math.sqrt(1-x0);
   let state=[mu*rt*r*co,mu*rt*r*si,mu*z0,mu*rt*rx*co,mu*rt*rx*si,mu*zx,-mu*r*si,mu*r*co,0,-zx*co/Nscale,-zx*si/Nscale,rt*rx/Nscale];
   if(sol.seed)state=sol.seed(j,tau);
   world[0][j]=state.slice(0,3);
   function rates(w,row){
     const [a,b,c]=row.trows[phase],[g,h]=row.pr[0],[v,k]=row.pr[1],n1=(row.g22*a-row.g12*b)/row.D,n2=(row.g11*b-row.g12*a)/row.D,y=w.slice(3,6);
     for(const [u,v,t] of [[g,h,-a],[row.pr[1][0],k,-b],[n1,n2,0]])for(let l=0;l<3;l++)y.push(u*w[3+l]+v*w[6+l]+t*w[9+l]);
     return y;
   }
   for(let i=0;i<n;i++){
     const r0=tab[i][j],r1=tab[i+1][j],d0=rates(state,r0),mid=(w)=>scale(combine(rates(w,r0),rates(w,r1)),.5),d1=mid(combine(state,d0,h/2)),d2=mid(combine(state,d1,h/2)),d3=rates(combine(state,d2,h),r1);
     state=state.map((v,d)=>v+h*(d0[d]+2*d1[d]+2*d2[d]+d3[d])/6);world[i+1][j]=state.slice(0,3);
   }
  }
  let gram=0,dist=0,curv=0,wat=0;
  for(let i=0;i<=n;i++)for(let j=0;j<=nq;j++){
    const w=jets(i,j,world),d=tab[i][j],a=w[1],b=w[2],g=euc(a,a),f=euc(a,b),e=euc(b,b),D=g*e-f*f,
    N=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]].map(v=>v/Math.sqrt(D)),
    l=euc(w[3],N),m=euc(w[4],N),cc=euc(w[5],N),H=(e*l-2*f*m+g*cc)/(2*D),K=(l*cc-m*m)/D;
    curv=Math.max(curv,Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)));
    gram=Math.max(gram,Math.abs(g/d.g11-1),Math.abs(e/d.g22-1),Math.abs((f-d.g12)/Math.sqrt(d.g11*d.g22)));
    const p=G[i][j],W=p.bs+(p.z+tau)**2/2;dist=Math.max(dist,Math.abs(euc(w[0],w[0])/2-W));
    if(i===n)wat=Math.max(wat,Math.abs(K-d.K));
  }waves.push({tau,gram,dist,curv,exitGauss:wat});
 }
 return {...out,waves};
}
module.exports={solveCorner,audit};if(require.main===module){
 const a=process.argv.slice(2);console.log(JSON.stringify(audit(solveCorner(+(a[0]||40),+(a[1]||24),a[2]||'signed',+(a[3]||.012),+(a[4]||.035)))));
}