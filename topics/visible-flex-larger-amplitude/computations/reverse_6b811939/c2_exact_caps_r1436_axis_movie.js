'use strict';
const B=require('./c2_exact_caps_r1436_meridians'),L=require('./c2_polarized_full_kernel');
const dot=(x,y)=>x.reduce((s,v,j)=>s+v*y[j],0),cheb=(x,J)=>{const a=[1],d=[0];if(J>1){a.push(x);d.push(1);}for(let i=2;i<J;i++){a.push(2*x*a[i-1]-a[i-2]);d.push(2*a[i-1]+2*x*d[i-1]-d[i-2]);}return [a,d];};
function interp(nodes,x,j){let z=1;for(let i=0;i<nodes.length;i++)if(i!==j)z*=(x-nodes[i])/(nodes[j]-nodes[i]);return z;}
function prep(rows,o){const {N,J,H}=o,nodes=Array.from({length:H},(_,i)=>-1+2*i/(H-1)),Q=Array.from({length:2*N+1},(_,i)=>{const t=i/(2*N),h=t*(1-t),[a,d]=cheb(2*t-1,J);return [t,a.map(u=>64*h**3*u),a.map((u,j)=>192*h*h*(1-2*t)*u+128*h**3*d[j])];});
 return {Q,nodes,data:rows.map(row=>({...row,basis:nodes.map((_,j)=>interp(nodes,row.side*(1-2*row.phase),j))}))};}
function compute(y,g,o,audit=false){const {N,J,H,maxR,maxC,tau,lambda,stride,wp}=o,[A,u,r,W,o0,o2,o4]=y,rows=g.data,res=[],metrics={C:0,R:0,sup:Infinity,offset:Infinity,gap:0,where:{},curveGap:[],caps:0};
 if(!(A>.28&&A<3.45&&W>.55&&W<5.5&&o0>1.8&&o0<5.1))throw Error('design domain');
 for(const r0 of rows){const xi=1-2*r0.phase,a=A**xi,c=B.cap(r,u,a,r0.side),pole=o0+xi**2*(o2+o4*xi**2),coeff=Array.from({length:J},(_,j)=>r0.basis.reduce((s,v,i)=>s+v*y[7+j*H+i],0)),
    a0=-Math.atan2(r0.U[1],r0.U[0]),ell0=r0.K/r0.n,da=c.theta-a0,ea=ell0*W,eb=c.ell*W;
   let x=r0.X[0],p=r0.X[1],qx=0,qr=0;
   for(let i=0;i<=2*N;i++){const [t,b,db]=g.Q[i],h2=t*t,a=a0+h2*(3-2*t)*da+t*(1-t)**2*ea+h2*(t-1)*eb+dot(b,coeff),
      k=(6*t*(1-t)*da+(1-4*t+3*h2)*ea+(3*h2-2*t)*eb+dot(db,coeff))/W,sc=Math.sin(a),cs=Math.cos(a);
     if(i%2===0){if(i){x+=W*(qx+cs)/(6*N);p-=W*(qr+sc)/(6*N);}qx=cs;qr=sc;
       const rr=Math.hypot(x,p),sup=x*sc+p*cs,q= lambda*x*sc+p*cs-tau*(lambda*sc*sc+cs*cs);
       if(Math.abs(k)>metrics.C){metrics.C=Math.abs(k);metrics.where.C=[r0.phase,r0.side,t];}if(rr>metrics.R){metrics.R=rr;metrics.where.R=[r0.phase,r0.side,t];}
       if(sup<metrics.sup)metrics.sup=sup;if(q<metrics.offset){metrics.offset=q;metrics.where.offset=[r0.phase,r0.side,t];}
       if(i%(2*stride)===0||i===2*N)res.push(wp*Math.max(0,Math.abs(k)-maxC),wp*Math.max(0,rr-maxR),wp*Math.max(0,.014-q));}
     else{qx+=4*cs;qr+=4*sc;}}
   const ex=x-pole+c.depth,ey=p-c.R;res.push(8*ex,8*ey,2*Math.max(0,pole-maxR),2*Math.max(0,c.ell-maxC),2*Math.max(0,c.n-maxC));metrics.gap=Math.max(metrics.gap,Math.hypot(ex,ey));metrics.caps=Math.max(metrics.caps,c.ell,c.n);metrics.R=Math.max(metrics.R,pole);if(audit)metrics.curveGap.push([r0.phase,r0.side,ex,ey]);}
 metrics.C=Math.max(metrics.C,metrics.caps);return {res,loss:dot(res,res),metrics};}
function fit(rows,y0,o={},emit=()=>{}){const opt={N:64,J:6,H:5,iters:60,maxR:4.49,maxC:1.098,tau:.90,lambda:.55,stride:2,wp:1.2,...o},g=prep(rows,opt),{J,H}=opt,
 scale=[.16,.055,.25,.26,.25,.10,.10,...Array(J*H).fill(.24)],ev=y=>compute(y,g,opt);let y=y0.slice(),x=ev(y),calls=1,count=0,mu=.001;
 for(let it=0;it<opt.iters;it++){let cols=y.map((v,j)=>{const h=.00015,q=y.slice(),p=y.slice();q[j]+=h*scale[j];p[j]-=h*scale[j];let b,a;try{calls+=2;a=ev(q);b=ev(p);}catch{return x.res.map(()=>0);}return a.res.map((v,i)=>(v-b.res[i])/(2*h));}),G=cols.map(c=>cols.map(d=>dot(c,d))),rhs=cols.map(c=>-dot(c,x.res)),ok=false;
   for(let k=0;k<4&&!ok;k++){const d=L.chol(G.map((r,i)=>r.map((v,j)=>v+(i===j?mu*(v+.05):0))))(rhs),step=1/Math.max(1,...d.map(v=>Math.abs(v)/1.2));
     for(let a of [1,.55,.3,.14,.07,.03,.012]){let q=y.map((v,i)=>v+a*step*scale[i]*d[i]);try{calls++;let b=ev(q);if(b.loss<x.loss*(1-1e-10)){ok=true;y=q;x=b;count++;mu=Math.max(1e-8,mu*.6);emit({it,loss:x.loss,...x.metrics,curveGap:undefined});break;}}catch{}}
     if(!ok)mu*=6;}if(!ok)break;}
 const fine={...opt,N:4*opt.N},a=compute(y,prep(rows,fine),fine,true);return {y,count,calls,opt,train:{loss:x.loss,...x.metrics},audit:{loss:a.loss,...a.metrics}};}
function start(pilot,rows,J=6,H=5){const y=pilot.y,nodes=Array.from({length:H},(_,i)=>-1+2*i/(H-1)),v=[...y.slice(0,6),0];for(let j=0;j<J;j++)for(let node of nodes){let k=rows.reduce((a,b)=>Math.abs(b.side*(1-2*b.phase)-node)<Math.abs(a.side*(1-2*a.phase)-node)?b:a);v.push(j>2?0:y[6+3*k.index+j]);}return v;}
module.exports={prep,compute,fit,start};