'use strict';
const C=8/9,P=Math.sqrt(8/9),Q=2/3,M=Math.sqrt(4/3),k=M/Math.sqrt(C),s=2/(3*Math.sqrt(C));
const D=(v,d=0)=>[v,d],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0],a[0]*b[1]+a[1]*b[0]];
const times=(a,r)=>[a[0]*r,a[1]*r],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],sq=a=>mul(a,a);
const div=(a,b)=>[a[0]/b[0],(a[1]*b[0]-a[0]*b[1])/b[0]**2];
const sqrt=a=>[Math.sqrt(a[0]),a[1]/(2*Math.sqrt(a[0]))],sin=a=>[Math.sin(a[0]),Math.cos(a[0])*a[1]],cos=a=>[Math.cos(a[0]),-Math.sin(a[0])*a[1]];
const product=(a,b)=>a[0]*b[0]-a[1]*b[1],det=(a,b)=>a[0]*b[1]-a[1]*b[0],sc=(a,b)=>a.map(x=>x*b),ac=(a,b,t=1)=>a.map((x,j)=>x+t*b[j]);
function state(xi,eta,dx,de,t){
 const Xd=times(D(xi,dx),.5),Yd=times(D(eta,de),.5),x=mul(sin(Xd),cos(Yd)),y=mul(cos(Xd),sin(Yd)),d=add(sq(x),sq(y)),diff=sub(sq(x),sq(y)),xy=mul(x,y);
 const a=add(D(2),times(diff,2)),b=times(xy,-4),e=sub(D(2),times(diff,2)),
  aa=times(sub(times(a,P),times(b,Q)),1/M),ab=times(sub(times(b,P),times(e,Q)),1/M),xx=times(add(times(a,Q),times(b,P)),1/M),xyv=times(add(times(b,Q),times(e,P)),1/M),
  yx=sub(times(x,4*k),times(aa,s)),yy=sub(times(y,-4*k),times(ab,s)),zx=sub(times(aa,k),times(x,4*s)),zy=add(times(ab,k),times(y,4*s)),den=sub(mul(xx,yy),mul(xyv,yx));
 const pp=[div(sub(mul(zx,yy),mul(zy,yx)),den),div(sub(mul(zx,xyv),mul(zy,xx)),den)];
 const A=add(times(x,2),times(mul(x,sub(sq(x),times(sq(y),3))),2/3)),B=add(times(y,2),times(mul(y,sub(sq(y),times(sq(x),3))),2/3)),
  ao=times(sub(times(A,P),times(B,Q)),1/M),xh=times(add(times(A,Q),times(B,P)),1/M),yh=sub(times(diff,2*k),times(ao,s));
 const lm=(t-.5)/Math.sqrt(C),ax=Math.sqrt((1+lm)/(1-lm)),ay=1/ax,sg=ax+ay,
  v=add(times(sq(x),ax),times(sq(y),ay)),W=sub(D(1),times(v,sg)),rt=sqrt(W),amp=sub(D(2),times(d,2/3)),
  U=[sub(mul(x,sub(amp,times(v,4*ax/3))),D(P*(1-lm))),sub(mul(y,sub(amp,times(v,4*ay/3))),D(Q*(1+lm))),times(mul(W,rt),4/(3*sg))],
  n=[div(times(mul(x,rt),2*ax),sub(D(1),d)),div(times(mul(y,rt),2*ay),sub(D(1),d)),sub(D(1),div(times(add(times(sq(x),ax*ax),times(sq(y),ay*ay)),2),sub(D(1),d)))];
 return {p:pp.map(z=>z[0]),pd:pp.map(z=>z[1]),x:[xh[0],yh[0]],u:(Q*Q-P*P)/Math.sqrt(C)+k*ao[0]-2*s*diff[0],
  F:U.map(z=>z[0]),Fd:U.map(z=>z[1]),N:n.map(z=>z[0])};
}
function L(t){if(t<=0)return 0;if(t>=1)return 1;return 1/(1+Math.exp(1/t-1/(1-t)));}
function integral(f,a,b){const n=16,h=(b-a)/n;let s=f(a)+f(b);for(let j=1;j<n;j++)s+=(j%2?4:2)*f(a+j*h);return s*h/3;}
function solve(n=48,nq=48,width=.032,mode='signed'){
 const lo=-width,hi=width,h=(hi-lo)/n,dy=2*width/nq,xs=Array.from({length:n+1},(_,i)=>lo+i*h),ys=Array.from({length:nq+1},(_,j)=>lo+j*dy),
  al=x=>mode==='base'?1:1-2*L((x-width/4)/(width/2)),
  S=y=>.5-Math.sqrt(C)*Math.cos(y),ds=y=>Math.sqrt(C)*Math.sin(y),tprime=x=>-Math.sqrt(C)*Math.cos(x)+4*Math.sqrt(C)*(1-al(x));
 const td=[-Math.sqrt(C)*Math.sin(lo)],T=[.5+Math.sqrt(C)*Math.cos(lo)],G=Array.from({length:n+1},()=>Array(nq+1));
 for(let i=1;i<=n;i++){
  const l=xs[i-1],r=xs[i];td[i]=td[i-1]+integral(tprime,l,r);
  T[i]=T[i-1]+integral(x=>al(x)*(td[i-1]+integral(tprime,l,x)),l,r);
 }
 function node(i,j,p,A,B){
  const y=ys[j],w=-1-product(p,p),gap=T[i]-S(y),la=gap/(2*w);
  if(!(w>0&&gap>0))throw Error('lost chart');
  const aa=-td[i]/(2*gap)-product(p,A)/w,bb=ds(y)/(2*gap)-product(p,B)/w;
  return {A,B,p,P:w,F:ac(sc(B,aa),A,bb),lambda:la,S:S(y),T:T[i]};
 }
 function save(i,j,v,l,xf){
  const a=xs[i],b=ys[j],pa=td[i]/2+v.lambda*product(v.p,v.A),pb=ds(b)/2-v.lambda*product(v.p,v.B),g=det(v.A,v.B),bh=[(pa*v.B[1]-pb*v.A[1])/g,(pa*v.B[0]-pb*v.A[0])/g];
  if(xf)l=ac(bh,xf,-1);
  if(Math.abs(g)<1e-7)throw Error('normalized matrix');
  const x=ac(bh,l,-1),z=product(bh,v.p)-(v.T+v.S)/2,f=(v.lambda**2*v.P+2*product(x,l)+product(l,l))/2;
  Object.assign(v,{x,l,z,f,bs:f+product(x,x)/2,AB:g,alpha:al(a)});G[i][j]=v;return v;
 }
 for(let j=0;j<=nq;j++){
  const y=ys[j],b=state(lo,y,0,1,0),a=state(lo,y,1,0,0);
  save(0,j,node(0,j,b.p,a.pd,b.pd),null,b.x);
 }
 const initial=(i,j)=>state(xs[i],ys[j],1,0,0).pd;
 for(let i=1;i<=n;i++){
  const x=xs[i],px=xs[i-1],a=al(x),am=al(px),old=G[i-1][0],A=initial(i,0),
    p=old.p.map((v,d)=>v+integral(xx=>al(xx)*state(xx,lo,1,0,0).pd[d],px,x));let B=old.B;
  for(let it=0;it<7;it++)B=ac(old.B,ac(sc(old.F,am),sc(node(i,0,p,A,B).F,a)),h/2);
  const first=node(i,0,p,A,B);
  save(i,0,first,ac(old.l,ac(sc(old.A,am*old.lambda),sc(A,a*first.lambda)),-h/2));
  for(let j=1;j<=nq;j++){
   const down=G[i][j-1],left=G[i-1][j];let v=node(i,j,ac(down.p,left.B,dy),down.A,left.B);
   for(let it=0;it<7;it++){
    const AA=ac(down.A,ac(down.F,v.F),dy/2),BB=ac(left.B,ac(sc(left.F,am),sc(v.F,a)),h/2);
    const pp=sc(ac(ac(down.p,ac(down.B,BB),dy/2),ac(left.p,ac(sc(left.A,am),sc(AA,a)),h/2)),.5);
    v=node(i,j,pp,AA,BB);
   }
   save(i,j,v,ac(down.l,ac(sc(down.B,down.lambda),sc(v.B,v.lambda)),dy/2));
  }
 }
 return {G,n,nq,h,k:dy,mode:'positive-'+mode,mu:1,tm:0,x0:.34,width,qmax:width,
   seed:(j,t)=>{const b=state(lo,ys[j],0,1,t),a=state(lo,ys[j],1,0,t);return [...a.F,...a.Fd,...b.Fd,...a.N];}};
}
module.exports={state,solve};