'use strict';
// Import the SHA-bound R446 interval arithmetic, Taylor jets, and local rotation propagator.
const fs=require('fs'), path=require('path'), vm=require('vm'), crypto=require('crypto');
const parent=fs.readFileSync(path.join(__dirname,'3f95_strong_waist_dyson_frenet_rolled_collar.cjs'),'utf8');
if(crypto.createHash('sha256').update(parent).digest('hex')!=='1167c3f035a09638d1e2bb72ca6f4f197b781636d2858de4f11ed85579029c8b')throw Error('changed R446 proof source');
const pre=parent.slice(0,parent.indexOf('function coeff('));
const ode=parent.slice(parent.indexOf('function integrateStage('),parent.indexOf('function shoot('));
const names='J,pt,hull,rat,add,sub,mul,div,sq,sqrt,neg,abs,dot,dim,scale,geom,gate,L,r,zero,one,cz,sum,meanInt,local,act,mat,arrAdd';
const {J,pt,hull,rat,add,sub,mul,div,sq,sqrt,neg,abs,dot,dim,scale,geom,gate,L,r,zero,one,cz,sum,meanInt,local,act,mat,arrAdd}
 =vm.runInNewContext(pre+ode+';({'+names+'})',{require,__dirname});
function prepareSoft(n){
 const h=rat(1,n),cs=dim(n,i=>{
   const lo=rat(i,n),hi=rat(i+1,n),half=i>=n/2;
   return {half,left:geom(lo,half),mid:geom(rat(2*i+1,2*n),half),box:geom(hull(lo,hi),half)};
 });
 const k=sum(cs.map(c=>meanInt(c.mid.w,c.box.w,h))),lam=sqrt(mul(sub(k,one),add(k,one)));
 function inputs(g,uv,half){
  const rho=g.w.scale(div(L,k)),u=new J([uv,...rho.c.slice(0,4).map((v,i)=>div(v,pt(i+1)))]);
  const gate0=gate(u.shift(neg(rat(1,25))).scale(rat(100,11))),keep=cz(one).minus(gate0);
  const beta0=g.U.scale(neg(k)).over(g.w.times(g.w).times(g.w).scale(lam));
  const s3=half?cz(L).minus(u).scale(pt(3)).trig()[0]:u.scale(pt(3)).trig()[0];
  const [su,cu]=u.trig();
  const C=[keep,gate0,cz(zero)].map(t=>t.scale(lam)),B=[keep.times(beta0),cz(zero),gate0.times(s3)].map(t=>t.scale(lam));
  const ww=C.map((t,i)=>[t.times(cu).plus(B[i].times(su)).times(rho),t.times(su).minus(B[i].times(cu)).times(rho),cz(zero)]);
  return {rho,u,gate0,keep,beta0,s3,ww,p:[su.scale(neg(r)).times(rho),cu.scale(r).times(rho),cz(zero)]};
 }
 let u=zero;const cells=cs.map(cell=>{
  const du=mul(div(L,k),meanInt(cell.mid.w,cell.box.w,h)),end=add(u,du);
  const lo=inputs(cell.left,u,cell.half),box=inputs(cell.box,hull(u,end),cell.half);
  u=end;return {lo,box};
 });if(u[0]>L[1]||u[1]<L[0])throw Error('arclength');
 return {h,cells,k,lam};
}
function meanFromLeft(a,b,h){
 let t=div(b.c[4],pt(5));for(let j=3;j>=0;j--)t=add(div(a.c[j],pt(j+1)),mul(h,t));return mul(h,t);
}
function quadratic(pre){
 const {h,cells}=pre,cl=rat(1,2),sl=div(sqrt(pt(3)),pt(2)),Z=()=>[zero,zero,zero];
 let P=Z(),Q=dim(3,Z),tot=Z();const halfh2=mul(sq(h),rat(1,2));
 for(const c of cells){
  let I=c.lo.ww.map((w,i)=>w.map((v,j)=>meanFromLeft(v,c.box.ww[i][j],h)));
  const B=c.box.ww.map(w=>w.map(z=>z.c[0]));
  for(let i=0;i<3;i++){
    tot[i]=add(tot[i],mul(h,sqrt(add(add(sq(B[i][0]),sq(B[i][1])),rat(1,1e15)))));
    for(let j=0;j<3;j++){
     const proj=z=>add(mul(z[0],cl),mul(z[1],sl));
     const within=mul(halfh2,mul(B[i][0],proj(B[j])));
     Q[i][j]=sub(Q[i][j],add(mul(P[i],proj(I[j])),within));
    }
  }
  P=P.map((q,j)=>add(q,I[j][0]));
 }
 return {Q,tot};
}
function enclosure(H,f,b,der=false){
 const p=[one,f,b],M=dot(H.tot,p.map(x=>pt(abs(x)))),n=der?3:4;
 let exact=zero;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  let z=der?add(i==2?p[j]:zero,j==2?p[i]:zero):mul(p[i],p[j]);
  exact=add(exact,mul(z,H.Q[i][j]));
 }
 let m=one;for(let i=0;i<n;i++)m=mul(m,M);
 const tail=div(m,mul(pt(der?6:24),sub(one,M)));
 const err=der?mul(H.tot[2],tail):tail;
 return add(exact,[-err[1],err[1]]);
}
function global(pre,slices=256){
 const H=quadratic(pre),b0=rat(-8,100),b1=rat(385,100);
 const rows=[];for(let i=0;i<slices;i++){
  const f=hull(rat(slices+i,10*slices),rat(slices+i+1,10*slices)),aff=add(b0,mul(b1,f));
  let l=aff[0]-.035,h=aff[1]+.035;
  const sr=enclosure(H,f,[l,h],true);if(sr[0]<=0)throw Error('slope '+JSON.stringify(sr));
  let a=l,b=h;for(let j=0;j<22;j++){const s=(a+b)/2;if(enclosure(H,f,pt(s))[1]<0)a=s;else b=s;}
  const lo=a;a=l;b=h;for(let j=0;j<22;j++){const s=(a+b)/2;if(enclosure(H,f,pt(s))[0]>0)b=s;else a=s;}
  if(enclosure(H,f,pt(lo))[1]>=0||enclosure(H,f,pt(b))[0]<=0)throw Error('signs '+JSON.stringify({f,l,h,left:enclosure(H,f,pt(l)),right:enclosure(H,f,pt(h))}));
  rows.push({f,b:[lo,b],sr,l,h});
 }
 return {H,rows};
}
function geometry(pre,rows){
 let K=0,Jmin=1,disc=1,maxb=0,omega=0;
 for(const row of rows){
  const span=[];for(const c of pre.cells){
   const q=c.box,t=q.gate0.c[0],c0=q.keep.c[0],w=q.rho.c[0];
   const C1=add(row.f,mul(c0,sub(one,row.f))),C2=add(c0,mul(t,row.f)),C=[Math.max(C1[0],C2[0]),Math.min(C1[1],C2[1])];
   const B=add(mul(c0,q.beta0.c[0]),mul(t,mul(row.b,q.s3.c[0]))),beta=div(B,C);
   const mix=div(add(mul(c0,q.beta0.c[1]),mul(t,mul(row.b,q.s3.c[1]))),C);
   const swap=div(mul(q.gate0.c[1],sub(mul(row.b,q.s3.c[0]),mul(row.f,q.beta0.c[0]))),sq(C));
   const d=div(add(mix,swap),w);
   const lambda=mul(pre.lam,C),den=add(one,sq(beta)),dr=sub(one,sq(r)),D=add(sq(r),mul(den,dr));
   if(D[0]<=0)throw Error('discriminant');
   const v=hull(zero,div(dr,add(r,sqrt(D)))),Z=add(r,mul(v,sub(den,d)));
   if(Z[0]<=0)throw Error('ruling Jacobian');
   K=Math.max(K,div(mul(lambda,den),Z)[1]);Jmin=Math.min(Jmin,Z[0]);disc=Math.min(disc,D[0]);maxb=Math.max(maxb,abs(beta));
   span.push(mul(pre.h,mul(q.rho.c[0],mul(lambda,sqrt(den)))));
  }
  omega=Math.max(omega,sum(span)[1]);
 }
 return {K,Jmin,disc,maxb,omega};
}

function endpoint(pre,f,hint){
 const cl=rat(1,2),sl=div(sqrt(pt(3)),pt(2)),tL=[neg(sl),cl,zero],r0=rat(1,100);
 function evaluate(b){
  function join(q){const w0=q.ww[0].map((a,i)=>a.plus(q.ww[1][i].scale(f)).plus(q.ww[2][i].scale(b)));return {w0,w1:dim(3,()=>cz(zero)),p:q.p};}
  let D=dim(9,()=>zero),P=dim(3,()=>zero);
  for(const c of pre.cells){
   const [dB,q,extra]=local(join(c.lo),join(c.box),one,zero,pre.h);
   P=arrAdd(P,arrAdd(act(D,q),arrAdd(extra,act(D,extra))));
   D=arrAdd(D,arrAdd(dB,mat(D,dB)));
  }
  const error=act(D,tL),T=arrAdd(tL,error);
  const planar=[add(mul(r,sub(cl,one)),r0),mul(r,sl),zero];
  const delta=add(dot(T,P),dot(error,planar)),nominal=mul(sub(r,r0),sl);
  return {residual:error[1],chord:mul(pt(2),add(nominal,delta)),delta:mul(pt(2),delta)};
 }
 const a=rat(hint-1,1e5),b=rat(hint+1,1e5);
 const l=evaluate(a),r1=evaluate(b),z=evaluate(hull(a,b));
 if(!(l.residual[1]<0&&r1.residual[0]>0))throw Error('endpoint root '+JSON.stringify({a,b,l:l.residual,h:r1.residual}));
 return {b:hull(a,b),l:l.residual,h:r1.residual,chord:z.chord,delta:z.delta};
}

function certificate(n=512,slabs=128){
 if(n<256||n>8192||n%2||slabs<64||slabs>1024)throw Error('unsupported finite partition');
 const data=prepareSoft(n),branch=global(data,slabs),rows=branch.rows;
 // Consecutive unique roots are taken in overlapping rectangles at the common f.
 for(let j=1;j<rows.length;j++){
   const prev=rows[j-1],next=rows[j];
   if(prev.b[0]<=next.l||prev.b[1]>=next.h||next.b[0]<=prev.l||next.b[1]>=prev.h)throw Error('root continuity');
 }
 const geo=geometry(data,rows),a=endpoint(data,rat(1,10),30985),b=endpoint(data,rat(1,5),69025);
 const chordDiff=sub(a.chord,b.chord);
 if(geo.K>=.118||geo.Jmin<=.67||geo.disc<=.508||geo.omega>=.01938||chordDiff[0]<=.00000517)
   throw Error('certified shape/endpoint margins '+JSON.stringify({geo,chordDiff}));
 // Horizontal-first angular velocity: the horizontal part of every first ordered term vanishes on a planar vector.
 const d=mul(pt(3),pt(geo.omega)),eps=add(div(sq(d),mul(pt(2),sub(one,d))),
                           add(rat(116,1e6),mul(rat(567,1e11),pt(geo.K))));
 const pi=hull(rat(3141592653589793,1e15),rat(3141592653589794,1e15));
 const rad=rat(74,100),lengthRatio=rat(114,100),d0=div(mul(pt(2),rad),sub(one,mul(eps,div(pi,pt(2)))));
 const sineLower=sub(lengthRatio,div(mul(mul(sq(lengthRatio),lengthRatio),sq(div(d0,pt(2)))),pt(6)));
 const vel=div(lengthRatio,sub(one,mul(eps,lengthRatio)));
 const accel=sqrt(add(one,sq(pt(geo.K)))),criterion=mul(rad,mul(accel,sq(vel)));
 if(eps[1]>=.002||sineLower[0]<=1||criterion[1]>=1||geo.K+.136>=accel[0])throw Error('boundary normal cone');
 return {n,slabs,k:data.k,lambda0:data.lam,closure_b_slope:[Math.min(...rows.map(x=>x.sr[0])),Math.max(...rows.map(x=>x.sr[1]))],
         geometry:geo,first:a,last:b,marked_chord_decrease:chordDiff,projection_epsilon:eps[1],
         boundary_path_chord_limit:d0[1],boundary_sine_test:sineLower[0],nearest_criterion:criterion[1],reach_lower:'37/50'};
}
module.exports={certificate};
if(require.main===module)console.log(JSON.stringify(certificate(Number(process.argv[2]||512),Number(process.argv[3]||128))));