'use strict';
const C=require('./circle_front/explicit_flexible_cap'),Lin=require('./c2_polarized_full_kernel');
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
// The coordinate x increases from the central strip to the pole. At an
// axis the inward convention is N=(-sin alpha,-cos alpha) and the true
// unit meridian tangent is (cos alpha,-sin alpha).
function cap(r,u,A,sign){const k=1-u*u,t=u*u/k,a=sign===1?1/A:A,x=t*a*a,W=k*(1-x),sqrtK=2*u*k/r;
 if(!(W>.002&&u>.04&&u<.69&&r>1.0&&r<5&&A>=.26&&A<=3.82))throw Error('cap domain');
 return {R:r*(1+2*(t-x)/3),depth:4*(1-W**1.5)/(3*sqrtK*(A+1/A)),theta:Math.asin(1-2*x),ell:sqrtK*a/(k*k*Math.sqrt(W)),n:sqrtK*Math.sqrt(W)/(a*k*k),K:sqrtK**2/k**4,p:(1-3*u*u)/k,K0:sqrtK**2};}
function axis(v,row,o,N,keep=false){const [A,u,r,W,z0,zd]=v,g=Math.exp((1-2*row.phase)*Math.log(A)),c=cap(r,u,g,row.side),pole=z0+zd*(1-2*row.phase)**2,x0=row.X[0],y0=row.X[1],alpha=-Math.atan2(row.U[1],row.U[0]),al1=c.theta,ell0=row.K/row.n,ell1=c.ell,cf=v.slice(6+3*row.index,9+3*row.index);
 let x=x0,y=y0,cur=Math.max(ell0,ell1),rad=Math.hypot(x,y),support=1e3,pts=[],ineq=[];
 function at(t){const t2=t*t,h=t*(1-t),s=2*t-1,z=cf[0]+cf[1]*s+cf[2]*(2*s*s-1),zd=2*cf[1]+8*s*cf[2];
   const a=(1-3*t2+2*t2*t)*alpha+(t-2*t2+t2*t)*W*ell0+(3*t2-2*t2*t)*al1+(t2*t-t2)*W*ell1+64*h**3*z,
   l=((-6*t+6*t2)*alpha+(1-4*t+3*t2)*W*ell0+(6*t-6*t2)*al1+(3*t2-2*t)*W*ell1+192*h*h*(1-2*t)*z+64*h**3*zd)/W;return {a,l,c:Math.cos(a),s:Math.sin(a)};}
 for(let i=0;i<=N;i++){const f=at(i/N),rr=Math.hypot(x,y),sup=x*f.s+y*f.c;rad=Math.max(rad,rr);cur=Math.max(cur,Math.abs(f.l));support=Math.min(support,sup);if(keep)pts.push([x,y,f.a,f.l]);
   if(i%o.stride===0)ineq.push(.7*Math.max(0,Math.abs(f.l)-o.maxC),.7*Math.max(0,rr-o.maxR),.7*Math.max(0,o.minSupport-sup));
   if(i<N){const m=at((i+.5)/N),n=at((i+1)/N);x+=W*(f.c+4*m.c+n.c)/(6*N);y-=W*(f.s+4*m.s+n.s)/(6*N);}}
 const ex=x-(pole-c.depth),ey=y-c.R;return {ex,ey,cur,rad,support,c,pole,ineq,pts};}
function physical(v,rows,N=40,o={}){const opts={maxC:1.1,maxR:4.47,minSupport:.91,stride:4,...o},[A,u,r,W,z0,zd]=v;if(A<.27||A>3.6||W<.45||W>5.5||z0<1.1||z0>5||Math.abs(zd)>2.1)throw Error('design domain');
 const all=rows.map(row=>axis(v,row,opts,N)),res=[],caps=[],cc=cap(r,u,A,-1);
 for(const f of all){res.push(4*f.ex,4*f.ey,...f.ineq);caps.push(Math.max(f.c.ell,f.c.n));}
 res.push(5*Math.max(0,cc.ell-opts.maxC),4*Math.max(0,z0-opts.maxR),4*Math.max(0,z0+zd-opts.maxR));
 return {res,loss:dot(res,res),C:Math.max(cc.ell,...caps,...all.map(x=>x.cur)),R:Math.max(z0,z0+zd,...all.map(x=>x.rad)),support:Math.min(...all.map(x=>x.support)),axisGap:Math.max(...all.map(x=>Math.hypot(x.ex,x.ey))),ends:all.map(a=>[a.ex,a.ey,a.c.R,a.pole-a.c.depth,a.c.ell,a.c.n])};}
function fit(rows,initial,opts={},emit=()=>{}){const {N=40,iters=48,maxC=1.1,maxR=4.47,minSupport=.91}=opts,base=initial||[1.42,.35,3.78,2.55,3.40,.28,...Array(3*rows.length).fill(0)],sc=[.24,.08,.37,.42,.35,.34,...base.slice(6).map(()=>.38)],ev=v=>physical(v,rows,N,{maxC,maxR,minSupport});
 let y=base.slice(),x=ev(y),calls=1,mu=.003,count=0;
 for(let i=0;i<iters;i++){let cols=y.map((v,j)=>{const k=.00012,a=y.slice(),b=y.slice();a[j]+=sc[j]*k;b[j]-=sc[j]*k;let x1,x2;calls+=2;try{x1=ev(a);x2=ev(b);}catch{return x.res.map(()=>0);}return x1.res.map((v,h)=>(v-x2.res[h])/(2*k));}),G=cols.map(a=>cols.map(b=>dot(a,b))),b=cols.map(v=>-dot(v,x.res));let best=null;
 for(let t=0;t<4&&!best;t++){const zz=Lin.chol(G.map((a,j)=>a.map((v,h)=>v+(j===h?mu*(v+.08):0))))(b),step=1/Math.max(1,...zz.map(v=>Math.abs(v)/.9));
   for(let h of [1,.5,.25,.125,.0625,.03125,.015625]){let yy=y.map((v,j)=>v+h*step*sc[j]*zz[j]);try{calls++;let a=ev(yy);if(a.loss<x.loss*(1-1e-10)){best={a,yy};break;}}catch{}}
   if(!best)mu*=5;}
 if(!best)break;y=best.yy;x=best.a;count++;mu=Math.max(.0000005,mu*.6);emit({it:i,loss:x.loss,gap:x.axisGap,C:x.C,R:x.R});}
 let aud=physical(y,rows,4*N,{maxC,maxR,minSupport}),report=x=>({loss:x.loss,C:x.C,R:x.R,support:x.support,axisGap:x.axisGap,ends:x.ends});
 return {y,count,calls,train:report(x),audit:report(aud),opts:{N,iters,maxC,maxR,minSupport}};}
module.exports={cap,axis,physical,fit};