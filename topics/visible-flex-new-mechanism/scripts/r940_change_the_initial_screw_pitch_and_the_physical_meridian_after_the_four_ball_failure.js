'use strict';
// Inputs below are exact rationals, including both signed endpoint pitches.
function outwardGeometry(){
  const err=32*Number.EPSILON,down=x=>x-err*(1+Math.abs(x)),up=x=>x+err*(1+Math.abs(x)),out=(l,h)=>[down(l),up(h)],I=(l,h=l)=>[l,h],Q=(a,b)=>out(a/b,a/b),add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>out(a[0]-b[1],a[1]-b[0]),neg=a=>[-a[1],-a[0]],mul=(a,b)=>{
    const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];
    return out(Math.min(p,q,r,s),Math.max(p,q,r,s));
  },div=(a,b)=>{
    if(b[0]*b[1]<=0)throw Error('division by zero');
    return mul(a,out(1/b[1],1/b[0]));
  },sq=a=>[a[0]*a[1]<=0?0:down(Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))],scale=(a,k)=>k>=0?out(a[0]*k,a[1]*k):out(a[1]*k,a[0]*k),root=a=>{
    if(a[1]<0)throw Error('negative radicand');
    const l=Math.max(0,a[0]),h=Math.max(l,a[1]),v=Math.max(0,down(Math.sqrt(l))),w=up(Math.sqrt(h));
    if(v>0&&v*v*(1+4*Number.EPSILON)>l||w*w*(1-4*Number.EPSILON)<h)throw Error('square root under-expansion');
    return[v,w];
  };
  return{I,Q,one:I(1),zero:I(0),pi:[3.1415926535897927,3.1415926535897936],add,sub,neg,mul,div,sq,scale,root
};
}

function certifyCurrentMetric(cfg,N=1024,phases=128) {
  const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root}=outwardGeometry(),pi2=div(pi,I(2));
  function trig(x,cosine){
    const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
    const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
    const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
    let y=co?one:m,a=y;
    for(let i=1;i<=8;i++){
      const l=2*i+(co?0:1);
      a=div(mul(a,z),I((l-1)*l));
      y=(i%2?sub:add)(y,a);
    }
    const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));
    const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];
    return sign>0?v:neg(v);
  }

  const rat=k=>Q(cfg[k],1000),J=rat('J'),B=rat('B'),C=rat('C'),C3=rat('C3'),D=rat('D'),D2=rat('D2'),H=Q(Math.max(Math.abs(cfg.h0),Math.abs(cfg.h1)),1000);
  const times=(a,...more)=>more.reduce(mul,a), sum=(...a)=>a.reduce(add), 
    cosine=x=>trig(x,true),sine=x=>trig(x,false),absmax=a=>Math.max(-a[0],a[1]);
  function evaluate(w) {
    const a=sine(w),b=cosine(w),a2=sine(scale(w,2)),b2=cosine(scale(w,2)),a3=sine(scale(w,3)),b3=cosine(scale(w,3)),
      sh=sine(scale(w,.5)),ch=cosine(scale(w,.5)),sh2=sq(sh),sh7=times(sh,sh2,sq(sh2));
    const j=sum(J,a,mul(C,a2),mul(C3,a3)),jp=sum(b,scale(mul(C,b2),2),scale(mul(C3,b3),3)),
      jpp=neg(sum(a,scale(mul(C,a2),4),scale(mul(C3,a3),9))),
      jppp=neg(sum(b,scale(mul(C,b2),8),scale(mul(C3,b3),27)));
    const u=sum(one,mul(D,b),mul(D2,b2)),up=neg(sum(mul(D,a),scale(mul(D2,a2),2))),
      upp=neg(sum(mul(D,b),scale(mul(D2,b2),4)));
    const z=times(B,sh,u),zp=mul(B,sum(times(I(.5),ch,u),mul(sh,up))),
      zpp=mul(B,sum(times(I(-.25),sh,u),mul(ch,up),mul(sh,upp)));
    const K=add(sq(jp),sq(z)),Kp=scale(add(mul(jp,jpp),mul(z,zp)),2),
      Kpp=scale(sum(sq(jpp),mul(jp,jppp),sq(zp),mul(z,zpp)),2);
    const L=sum(mul(rat("L1"),sh),mul(rat("L7"),sh7),times(rat("LC"),ch,a),mul(rat("LS"),a2));
    const c3=cosine(scale(w,1.5)),c5=cosine(scale(w,2.5));
    const Z=mul(B,sum(scale(ch,-2),mul(D,sub(ch,div(c3,I(3)))),mul(D2,sub(div(c3,I(3)),div(c5,I(5))))));
    return {w,j,jp,jpp,jppp,z,zp,K,Kp,Kpp,L,Z};
  }
  function profile(d,H2){const gap=sub(sq(d.j),H2);return div(mul(sq(d.j),sq(d.jp)),mul(gap,d.K));}
  function logSecond(d,H2) {
    const gap=sub(sq(d.j),H2);
    return sum(scale(sub(div(d.jpp,d.j),sq(div(d.jp,d.j))),2),
      scale(sub(div(d.jppp,d.jp),sq(div(d.jpp,d.jp))),2),
      neg(div(scale(sum(sq(d.jp),mul(d.j,d.jpp)),2),gap)),sq(div(scale(mul(d.j,d.jp),2),gap)),
      neg(div(d.Kpp,d.K)),sq(div(d.Kp,d.K)));
  }
  function logFirst(d,H2) {
    return sum(scale(div(d.jp,d.j),2),scale(div(d.jpp,d.jp),2),
      neg(div(scale(mul(d.j,d.jp),2),sub(sq(d.j),H2))),neg(div(d.Kp,d.K)));
  }
  // Rational enclosure for the unique global maximizer. Outside [-3/4,3/8]
  // a tested core point is strictly better. Inside, the logarithm is strictly concave.
  const coreLo=I(-.75),coreHi=I(.375),left=evaluate(coreLo),right=evaluate(coreHi), hints=[];
  for(let k=0;k<=16;k++)hints.push(evaluate(I(-k/32)));
  let maxSecond=-Infinity,worstExternal=-Infinity,minLeft=Infinity,maxRight=-Infinity,unresolved=0;
  const intervals=[];
  for(const [lo,hi,count,core] of [[neg(pi),coreLo,N,false],[coreLo,coreHi,N/4,true],[coreHi,pi,N,false]]){
    for(let k=0;k<count;k++){let a=add(lo,mul(sub(hi,lo),Q(k,count))),b=add(lo,mul(sub(hi,lo),Q(k+1,count)));intervals.push({d:evaluate([a[0],b[1]]),core});}
  }
  for(const box of intervals)if(box.core&&box.d.jp[0]<=0)throw Error('the maximizer core contains stationary j');
  for(let t=0;t<phases;t++){
    const h2=sq(times(H,[Q(t,phases)[0],Q(t+1,phases)[1]])),
      cmp=Math.max(...hints.map(p=>profile(p,h2)[0]));
    minLeft=Math.min(minLeft,logFirst(left,h2)[0]);maxRight=Math.max(maxRight,logFirst(right,h2)[1]);
    for(let box of intervals){
      let y=box.core?logSecond(box.d,h2)[1]:sub(profile(box.d,h2),I(cmp))[1];
      if(y>=0)unresolved++;if(box.core)maxSecond=Math.max(maxSecond,y);else worstExternal=Math.max(worstExternal,y);
    }
  }

  function extrema(h){const h2=sq(h);let a=-.75,b=.375;
   if(!(logFirst(left,h2)[0]>0&&logFirst(right,h2)[1]<0))throw Error('maximizer bracket');
   for(let k=0;k<45;k++){let m=(a+b)/2,der=logFirst(evaluate(I(m)),h2);if(der[0]>0)a=m;else if(der[1]<0)b=m;else break;}
   const peak=[a,b],omega=root(profile(evaluate(peak),h2));return {peak,omega};
  }
  return {maxSecond,worstExternal,minLeft,maxRight,unresolved,defined:unresolved===0&&minLeft>0&&maxRight<0,
     analytic:{evaluate,logFirst,logSecond,profile,extrema},g:{I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}};
}

function enclosureOfNewPhase(base,h,options){
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g,{evaluate,profile,extrema}=base.analytic,
   {N,F,latitudes,width,R,normalSign,indices,checkHull}=options, {peak,omega}=extrema(h),h2=sq(h),omega2=sq(omega),dt=div(scale(pi,4),I(N));
 if(N%F||N%latitudes)throw Error('incompatible grids');
 const points={},slabs=[],sSet=new Set(indices.map(i=>Math.floor(i/2)));let Z=zero,U=zero,leftZ=zero,leftU=zero,zBox=zero,uBox=zero;
 const union=(x,y)=>[Math.min(x[0],y[0]),Math.max(x[1],y[1])],absmax=a=>Math.max(-a[0],a[1]);
 const atan=x=>{
  if(absmax(x)>.6)throw Error('atan range');
  // Half-angle reduction preserves sign; alternating Taylor has the next-term remainder.
  const u=div(x,add(one,root(add(one,sq(x))))),u2=sq(u);let po=u,s=u;
  for(let k=1;k<=11;k++){po=mul(po,u2);s=(k%2?sub:add)(s,div(po,I(2*k+1)));}
  const e=absmax(div(mul(po,u2),I(25)));return scale(add(s,[-e,e]),2);
 };
 function mer(d,w){
   const g=sub(sq(d.j),h2),sg=trig(scale(sub(w,peak),.5),false),def=mul(d.K,sub(one,div(profile(d,h2),omega2)));
   const V=mul(div(sq(d.j),g),def);if(V[1]<0)throw Error('negative signed square enclosure');
   let zp=root([Math.max(0,V[0]),V[1]]);if(sg[1]<0)zp=neg(zp);else if(sg[0]<=0)zp=[-zp[1],zp[1]];
   const gg=root(g),r=div(gg,omega),rp=div(mul(d.j,d.jp),mul(omega,gg)),den=mul(d.j,root(d.K));
   return {r,zp,up:neg(div(mul(h,zp),sq(d.j))),nr:div(mul(gg,zp),den),nf:div(mul(h,rp),den),nz:neg(div(mul(gg,rp),den))};
 }
 for(let i=0;i<N;i++){
  const a=scale(dt,i),b=scale(dt,i+1),w=[a[0],b[1]],d=evaluate(w),v=mer(d,w);
  if(i%(N/F)===0&&sSet.has(i/(N/F))){let j=i/(N/F),m=evaluate(a),r=div(root(sub(sq(m.j),h2)),omega);
   for(let k=0;k<2;k++){const u=add(add(m.L,U),k?width:neg(width)),phi=mul(omega,u);
   points[2*j+k]=[mul(r,trig(phi,true)),mul(r,trig(phi,false)),add(Z,mul(h,u))];}
  }
  const stepZ=mul(dt,v.zp),stepU=mul(dt,v.up);if(checkHull){zBox=union(zBox,add(Z,mul([0,dt[1]],v.zp)));uBox=union(uBox,add(U,mul([0,dt[1]],v.up)));}
  Z=add(Z,stepZ);U=add(U,stepU);
  if(checkHull&&(i+1)%(N/latitudes)===0){
    const wbig=[scale(dt,i+1-N/latitudes)[0],b[1]],q=evaluate(wbig),v=mer(q,wbig);
    const rad=add(v.r,scale(mul(R,v.nr),normalSign)),az=scale(mul(R,v.nf),normalSign),
       amp=root(add(sq(rad),sq(az))),ang=add(mul(omega,add(q.L,uBox)),atan(div(az,rad))),
       ht=add(add(zBox,mul(h,add(q.L,uBox))),scale(mul(R,v.nz),normalSign));
    if(rad[0]<=0)throw Error('inward center not in the positive radial chart');
    slabs.push({amp,ang,ht});zBox=Z;uBox=U;
  }
 }
 let maxD=null;if(checkHull){
   let cs=[],count=32768;for(let i=0;i<=count;i++)cs.push(trig(mul(pi,Q(i,count)),true)[0]);
   const span=mul(scale(omega,2),width),heightSpan=absmax(mul(scale(h,2),width));let mx=0;
   for(let i=0;i<slabs.length;i++)for(let j=0;j<=i;j++){
    const p=slabs[i],q=slabs[j],angle=add(I(absmax(sub(p.ang,q.ang))),span)[1],k=angle>=pi[0]?count:Math.min(count,Math.ceil(div(scale(I(angle),count),pi)[1]));
    const vert=add(sub(p.ht,q.ht),[-heightSpan,heightSpan]),ds=add(add(sq(vert),sq(sub(p.amp,q.amp))),scale(mul(mul(p.amp,q.amp),sub(one,I(cs[k]))),2));
    mx=Math.max(mx,ds[1]);
   }maxD=root([0,mx])[1];
 }
 return {peak,omega,U,Z,maxD,points};
}

function testNewClouds(base,world0,world1,witness){
 const {I,Q,one,zero,add,sub,neg,mul,div,sq,root}=base.g;
 function ldl(A){for(let i=0;i<A.length;i++){const pivot=A[i][i];if(pivot[0]<=0)return false;for(let j=i+1;j<A.length;j++)for(let k=j;k<A.length;k++){A[k][j]=sub(A[k][j],div(mul(A[k][i],A[j][i]),pivot));A[j][k]=A[k][j];}}return true;}
 function witnessTest(row){
  const sum=row.entries.reduce((a,q)=>a+q[1],0),weights=row.entries.map(([i,v])=>[i,Q(v,sum)]),m=[0,1,2].map(()=>[zero,zero]),E=weights.map(([idx,w])=>{const x=world0[idx],v=world1[idx],y=[row.sign<0?neg(v[0]):v[0],v[1],v[2]];for(let j=0;j<3;j++){m[j][0]=add(m[j][0],mul(w,x[j]));m[j][1]=add(m[j][1],mul(w,y[j]));}return {x,y,w};});
  let en=zero,H=Array.from({length:3},()=>[zero,zero,zero]);for(const {x,y,w} of E){let a=x.map((z,j)=>sub(z,m[j][0])),b=y.map((z,j)=>sub(z,m[j][1]));for(let j=0;j<3;j++){en=add(en,mul(w,add(sq(a[j]),sq(b[j]))));for(let k=0;k<3;k++)H[j][k]=add(H[j][k],mul(w,mul(a[j],b[k])));}}
  const [[aa,d,e],[f,bb,i],[j,k,c]]=H,M=[[add(add(aa,bb),c),sub(i,k),sub(j,e),sub(d,f)],[sub(i,k),sub(sub(aa,bb),c),add(d,f),add(e,j)],[sub(j,e),add(d,f),sub(sub(bb,aa),c),add(i,k)],[sub(d,f),add(e,j),add(i,k),sub(sub(c,aa),bb)]];
  let lb=0,ub=4;for(let z=0;z<45;z++){let p=(lb+ub)/2,lim=div(sub(en,sq(I(p))),I(2)),K=M.map((r,j)=>r.map((v,k)=>j===k?sub(lim,v):neg(v)));if(ldl(K))lb=p;else ub=p;}
  return {sign:row.sign,numberOfMarkedFeet:weights.length,certifiedFloor:lb};
 }


 // Recenter each world point first. The exact weighted Procrustes distance is
 // 1-Lipschitz in each endpoint cloud in its weighted product Euclidean norm.
 const err0={},err1={};for(const [cloud,err] of [[world0,err0],[world1,err1]])for(const k of Object.keys(cloud)){
  let e=zero;cloud[k]=cloud[k].map(x=>{let a=I((x[0]+x[1])/2),dx=sub(x,a);e=add(e,sq(dx));return a;});err[k]=e;
 }
 const marked=witness.map(row=>{
  const centered=witnessTest(row),den=row.entries.reduce((s,x)=>s+x[1],0),cost=tab=>root(row.entries.reduce((s,[k,v])=>add(s,mul(Q(v,den),tab[k])),zero)),
    delta=add(cost(err0),cost(err1));return {...centered,centeredFloor:centered.certifiedFloor,coordinateCost:delta[1],certifiedFloor:sub(I(centered.certifiedFloor),delta)[0]};
 });
 return marked;
}

const input={"J":2674,"B":1483,"width":46,"h0":-245,"h1":1557,"C":-50,"C3":3,"D":117,"D2":30,"tilt":0,"L1":655,"L7":874,"LC":123,"LS":353};
const materialWeights=[{"sign":1,"entries":[[15,3789352],[65,1546553],[132,2703902],[134,223461],[176,1715686]]},{"sign":-1,"entries":[[13,516289],[15,100386],[53,2050503],[111,2220283],[134,2766151],[136,31178],[188,2298036]]}];
function certifyRevisedMotion(){
 const b=certifyCurrentMetric(input,1024,128);if(!b.defined)throw Error('global frequency');
 const configurations=[input.h0,input.h1],marks=materialWeights.flatMap(tab=>tab.entries.map(x=>x[0])),phases=configurations.map((h,k)=>
   enclosureOfNewPhase(b,b.g.Q(h,1000),{N:k?98304:196608,F:96,latitudes:2048,width:b.g.Q(input.width,1000),R:b.g.Q(87,100),
       normalSign:-1,indices:marks,checkHull:k===0}));
 const endpoint=testNewClouds(b,phases[0].points,phases[1].points,materialWeights);
 if(phases[0].maxD>=6.915||endpoint.some(x=>x.certifiedFloor<=2.73))throw Error('initial hull or endpoint');
 const {analytic,g,...pitch}=b;
 return {input,pitch,phases:phases.map(({points,...z})=>z),materialWeights,endpoint};
}
if(require.main===module)console.log(JSON.stringify(certifyRevisedMotion(),null,2));
module.exports={certifyCurrentMetric,enclosureOfNewPhase,testNewClouds,certifyRevisedMotion,input,materialWeights};
