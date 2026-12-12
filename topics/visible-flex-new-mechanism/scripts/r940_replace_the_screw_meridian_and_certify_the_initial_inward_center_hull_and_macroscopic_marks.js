'use strict';
// Node.js. Original positive-width material family defined here, with rational input data.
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

function certifyChangedMeridian(N=1024, phases=128) {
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

  const J=Q(2684,1000), B=Q(1441,1000), C=Q(-79,1000), C3=Q(7,1000), D=Q(43,1000), D2=Q(4,1000),
    H=Q(1579,1000), radius=Q(92,100), width=Q(9,100);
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
    const L=sum(mul(Q(780,1000),sh),mul(Q(699,1000),sh7),times(Q(241,1000),ch,a),mul(Q(225,1000),a2));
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
  for(const box of intervals)if(box.core&&box.d.jp[0]<=0)throw Error('core derivative sign');
  for(let t=0;t<phases;t++){
    const h2=sq(times(H,[Q(t,phases)[0],Q(t+1,phases)[1]])),
      cmp=Math.max(...hints.map(p=>profile(p,h2)[0]));
    minLeft=Math.min(minLeft,logFirst(left,h2)[0]);maxRight=Math.max(maxRight,logFirst(right,h2)[1]);
    for(let box of intervals){
      let y=box.core?logSecond(box.d,h2)[1]:sub(profile(box.d,h2),I(cmp))[1];
      if(y>=0)unresolved++;if(box.core)maxSecond=Math.max(maxSecond,y);else worstExternal=Math.max(worstExternal,y);
    }
  }
  // Tightens the maximizer enclosure at the terminal pitch for the true finite witnesses.
  const lastH=sq(H);let a=-.5,b=.25;
  if(!(logFirst(evaluate(I(a)),lastH)[0]>0&&logFirst(evaluate(I(b)),lastH)[1]<0))throw Error('terminal root bracket');
  for(let k=0;k<48;k++){let m=(a+b)/2,der=logFirst(evaluate(I(m)),lastH);if(der[0]>0)a=m;else if(der[1]<0)b=m;else break;}
  const terminalPeak=[a,b],omega=root(profile(evaluate(terminalPeak),lastH));
  // Directly enclose all pairs of inward centers, optimizing the independent two s values.
  const nAng=16384,cs=[];for(let k=0;k<=nAng;k++)cs.push(cosine(mul(pi,Q(k,nAng))));
  const upperAngleCosLower=x=>{
    if(x>=pi[0])return -1;const k=Math.min(nAng,Math.ceil(div(scale(I(x),nAng),pi)[1]));
    return cs[k][0];
  };
  const init=[];let diameterSquared=0,oldSquared=0,canonicalPair;
  for(let k=0;k<N;k++){
    const dw=scale(pi,4/N),w=[scale(dw,k)[0],scale(dw,k+1)[1]],d=evaluate(w),rk=root(d.K),
      r=sub(d.j,div(mul(radius,d.z),rk)),height=add(d.Z,div(mul(radius,d.jp),rk));
    init.push({r,height,angle:d.L,j:d.j,z:d.Z});
  }
  for(let i=0;i<N;i++)for(let j=0;j<=i;j++){
    const x=init[i],y=init[j],edge=upperAngleCosLower(add(I(absmax(sub(x.angle,y.angle))),scale(width,2))[1]),
      distance=(r,z,R,Z)=>sum(sq(sub(z,Z)),sq(sub(r,R)),scale(times(r,R,sub(one,I(edge))),2))[1],
      a=distance(x.r,x.height,y.r,y.height),old=distance(x.j,x.z,y.j,y.z);
    if(a>diameterSquared){diameterSquared=a;canonicalPair=[i,j];}oldSquared=Math.max(oldSquared,old);
  }
  return {maxSecond,worstExternal,minLeft,maxRight,unresolved,terminalPeak,omega,
    inwardCenterDiameter:root([0,diameterSquared])[1],initialSurfaceDiameter:root([0,oldSquared])[1],canonicalPair,
    defined:unresolved===0&&minLeft>0&&maxRight<0,analytic: {evaluate,profile,logFirst,logSecond},g:{I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig},H};
}

function certifyNewEndpointMarks(base, N=49152){
 const {analytic:{evaluate,profile},g:{I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig},terminalPeak,omega,H}=base;
 if(N%96)throw Error('endpoint marks missing');
 const dt=div(scale(pi,4),I(N)),h2=sq(H);
 const witness=[{"sign":1,"entries":[[17,395151],[67,135151],[128,113785],[130,215702],[174,137983]]},{"sign":-1,"entries":[[17,252780],[51,20147],[53,60363],[107,157015],[132,321872],[186,183282]]}];const stations=new Set(witness.flatMap(row=>row.entries.map(([idx])=>Math.floor(idx/2))));
 const world0={},world1={};let Z=zero,U=zero;
 for(let i=0;i<N;i++){
  const a=scale(dt,i),b=scale(dt,i+1),w=[a[0],b[1]],d=evaluate(w),gap=sub(sq(d.j),h2);
  if(i%(N/96)===0&&stations.has(i/(N/96))){let j=i/(N/96);const m=evaluate(a),r=div(root(sub(sq(m.j),h2)),omega);
   for(let k=0;k<2;k++){
    const ell=add(m.L,Q(k?9:-9,100)),angle=mul(omega,add(ell,U));
    world0[2*j+k]=[mul(m.j,trig(ell,true)),mul(m.j,trig(ell,false)),m.Z];
    world1[2*j+k]=[mul(r,trig(angle,true)),mul(r,trig(angle,false)),add(Z,mul(H,add(ell,U)))];
   }
  }
  const def=mul(d.K,sub(one,div(profile(d,h2),sq(omega)))),rad=mul(div(sq(d.j),gap),def);
  if(rad[1]<0)throw Error('negative upper signed radicand');let v=root([Math.max(0,rad[0]),rad[1]]);
  const sg=trig(scale(sub(w,terminalPeak),.5),false);
  if(sg[1]<0)v=neg(v);else if(sg[0]<=0)v=[-v[1],v[1]];
  Z=add(Z,mul(dt,v));U=sub(U,mul(dt,div(mul(H,v),sq(d.j))));
 }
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
 return {marked,witness,terminalClosureIntegral:{Z,U},cells:N};}

if(require.main===module){
 const state=certifyChangedMeridian(1024,128),m=certifyNewEndpointMarks(state,49152);
 if(!state.defined||state.inwardCenterDiameter>=7.272||state.initialSurfaceDiameter>=7.455||
     m.marked.some(x=>x.certifiedFloor<=2.86))throw Error('directed witness failed');
 const {analytic,g,...certificate}=state;console.log(JSON.stringify({certificate,endpointMarks:m},null,2));
}
module.exports={certifyChangedMeridian,certifyNewEndpointMarks};
