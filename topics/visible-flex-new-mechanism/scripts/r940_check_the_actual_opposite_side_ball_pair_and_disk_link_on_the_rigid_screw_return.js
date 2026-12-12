'use strict';

// The material metric in coordinates (s + L(w), w) is r0(w)^2 d(s+L)^2 + K(w) dw^2.
// A short path may use the full complete screw immersion. For longer paths we check both
// oriented balls on the actual tapered strip, allowing all independent endpoint coordinates.
// The normal-curvature bound at radius 3/4 was established by the companion focal checker.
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
function actualOppositeSides(g,N=4096){const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2));
const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(-a[0],a[1]);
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
  const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
  const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
  const norm=a=>root(a.reduce((z,x)=>add(z,sq(x)),zero)),unit=a=>{const l=norm(a);return a.map(x=>div(x,l));};
  const A=unit([I(45),I(-968),I(248)]), O=[Q(-175,1000),Q(-288,1000),Q(-90,1000)],ar=Q(7,4);
  const plus=(a,b)=>a.map((q,i)=>add(q,b[i])),minus=(a,b)=>a.map((q,i)=>sub(q,b[i])),times=(a,f)=>a.map(x=>mul(x,f)),norm2=a=>a.reduce((v,q)=>add(v,sq(q)),zero);
  const unitm=unit([A[0],A[1],zero]),uu=[neg(unitm[1]),unitm[0],zero],dline=div(dot(A,O),norm([A[0],A[1]])),qp=plus(times(unitm,dline),times(uu,add(dot(O,uu),root(sub(sub(sq(ar),sq(O[2])),sq(sub(dline,dot(unitm,O)))))))),el=norm(qp),D=unit(qp),ee=times(minus(qp,O),div(one,ar)),tc=cross(A,ee),nRaw=unit(cross(D,tc)),nf=nRaw[2][0]>0?nRaw:nRaw.map(neg),nzero=[zero,zero,one],target=Q(7,10);
  if(nf[2][0]<=0)throw Error('normal sign');
  function smooth01(t){
    if(t[1]<=0)return zero;
    if(t[0]>=1)return one;
    if(t[0]<.1&&t[1]>.1||t[0]<.9&&t[1]>.9||t[0]<0||t[1]>1){const v=a=>{if(a<=0)return zero;if(a>=1)return one;if(a<.1){const x=scale(I(a),10);return div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));}if(a>.9)return sub(one,smooth01(sub(one,I(a))));return div(sub(I(a),Q(1,20)),Q(9,10));};return hull(v(t[0]),v(t[1]));}
    if(t[1]<=.1){const v=x=>div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));return hull(v(scale(I(t[0]),10)),v(scale(I(t[1]),10)));}
    if(t[0]>=.9)return sub(one,smooth01(sub(one,t)));
    return div(sub(t,Q(1,20)),Q(9,10));
  }
  // The plateau and C^2 ramp are evaluated monotonically at box endpoints.
  function monoS(x){if(x<=.02)return zero;if(x>=.98)return one;let t=div(sub(I(x),Q(1,50)),Q(24,25));return smooth01(t);}
  const cache=new Map();
  function spoke(l,r){
    const key=l+','+r;if(cache.has(key))return cache.get(key);
    const W=hull(monoS(l),monoS(r)),vv=unit(plus(times(nzero,sub(one,W)),times(nf,W))),Y=times(qp,[l,r]),a={Y,N:vv,l,r};cache.set(key,a);return a;
  }
  function signed(n,delta,nn){const c=dot(n,delta);return nn[0]>scale(mul(target,I(abs(c))),2)[1];}



  const K=root(I(89)),T=[zero,I(-1),zero],B0=[div(I(5),K),zero,div(I(8),K)],N0=cross(T,B0),Fr=[T,B0,N0];
  function evaluate(w,sMat=zero){
    const sy=trig(w,false),cw=trig(w,true),sh=trig(scale(w,.5),false),ch=trig(scale(w,.5),true);
    const j=add(Q(12,5),sy),sh2=sq(sh),sh4=sq(sh2),sh6=mul(sh2,sh4),phi=add(sMat,add(Q(117,100),mul(sh,add(Q(7,10),mul(Q(2,5),sh6))))),phiw=mul(add(Q(7,20),mul(Q(7,5),sh6)),ch);
    const cc=trig(phi,true),ss=trig(phi,false),x=[sub(mul(j,cc),Q(12,5)),mul(j,ss),mul(Q(-16,5),ch)];
    const xp=[sub(mul(cw,cc),mul(mul(j,phiw),ss)),add(mul(cw,ss),mul(mul(j,phiw),cc)),mul(Q(8,5),sh)];
    const y=minus(Fr.map(f=>dot(f,x)),O);
    const sk=root(add(sq(cw),mul(sq(Q(8,5)),sq(sh)))),ns=[div(mul(cc,mul(Q(8,5),sh)),sk),div(mul(ss,mul(Q(8,5),sh)),sk),neg(div(cw,sk))];
    return {height:dot(y,A),slope:dot(Fr.map(f=>dot(f,xp)),A),r2:norm2(y),X:Fr.map(f=>dot(f,x)),N:Fr.map(f=>dot(f,ns))};
  }
  const u=evaluate(mul(scale(pi,4),Q(11,16)),Q(7,100)),gamma=mul(scale(pi,2),Q(29,64)),c=trig(gamma,true),sn=trig(gamma,false),e=plus(times(ee,c),times(tc,sn)),Y=plus(O,times(e,ar)),cb=sub(mul(c,dot(ee,nf)),mul(sn,dot(A,nf))),sb=add(mul(sn,dot(ee,nf)),mul(c,dot(A,nf))),M=plus(times(e,cb),times(A,sb)),Dlt=minus(u.X,Y),sum=plus(u.N,M),chord2=norm2(Dlt),signedProj=dot(Dlt,sum),gap=sub(I(4),norm2(sum)),threshold=div(chord2,add(signedProj,root(add(sq(signedProj),mul(chord2,gap))))),radius=Q(7,10),actual=norm(minus(Dlt,times(sum,radius)));
  if(signedProj[0]<=0||gap[0]<0||threshold[1]>=.627||actual[1]>=1.211)throw Error('directed opposite-side calculation failed');
  return {old_material:[11,16,7,100],circle_angle:[29,64],threshold,center_distance_at_r_7_10:actual,chord:root(chord2),initial_exact_diameter_lower:'32/5'};
}

function initialLinkedReturn(g,N=4096){const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2));
const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(-a[0],a[1]);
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
  const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
  const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
  const norm=a=>root(a.reduce((z,x)=>add(z,sq(x)),zero)),unit=a=>{const l=norm(a);return a.map(x=>div(x,l));};
  const A=unit([I(45),I(-968),I(248)]), O=[Q(-175,1000),Q(-288,1000),Q(-90,1000)],ar=Q(7,4);
  const plus=(a,b)=>a.map((q,i)=>add(q,b[i])),minus=(a,b)=>a.map((q,i)=>sub(q,b[i])),times=(a,f)=>a.map(x=>mul(x,f)),norm2=a=>a.reduce((v,q)=>add(v,sq(q)),zero);
  const unitm=unit([A[0],A[1],zero]),uu=[neg(unitm[1]),unitm[0],zero],dline=div(dot(A,O),norm([A[0],A[1]])),qp=plus(times(unitm,dline),times(uu,add(dot(O,uu),root(sub(sub(sq(ar),sq(O[2])),sq(sub(dline,dot(unitm,O)))))))),el=norm(qp),D=unit(qp),ee=times(minus(qp,O),div(one,ar)),tc=cross(A,ee),nRaw=unit(cross(D,tc)),nf=nRaw[2][0]>0?nRaw:nRaw.map(neg),nzero=[zero,zero,one],target=Q(7,10);
  if(nf[2][0]<=0)throw Error('normal sign');
  function smooth01(t){
    if(t[1]<=0)return zero;
    if(t[0]>=1)return one;
    if(t[0]<.1&&t[1]>.1||t[0]<.9&&t[1]>.9||t[0]<0||t[1]>1){const v=a=>{if(a<=0)return zero;if(a>=1)return one;if(a<.1){const x=scale(I(a),10);return div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));}if(a>.9)return sub(one,smooth01(sub(one,I(a))));return div(sub(I(a),Q(1,20)),Q(9,10));};return hull(v(t[0]),v(t[1]));}
    if(t[1]<=.1){const v=x=>div(mul(mul(x,sq(x)),sub(one,scale(x,.5))),I(9));return hull(v(scale(I(t[0]),10)),v(scale(I(t[1]),10)));}
    if(t[0]>=.9)return sub(one,smooth01(sub(one,t)));
    return div(sub(t,Q(1,20)),Q(9,10));
  }
  // The plateau and C^2 ramp are evaluated monotonically at box endpoints.
  function monoS(x){if(x<=.02)return zero;if(x>=.98)return one;let t=div(sub(I(x),Q(1,50)),Q(24,25));return smooth01(t);}
  const cache=new Map();
  function spoke(l,r){
    const key=l+','+r;if(cache.has(key))return cache.get(key);
    const W=hull(monoS(l),monoS(r)),vv=unit(plus(times(nzero,sub(one,W)),times(nf,W))),Y=times(qp,[l,r]),a={Y,N:vv,l,r};cache.set(key,a);return a;
  }
  function signed(n,delta,nn){const c=dot(n,delta);return nn[0]>scale(mul(target,I(abs(c))),2)[1];}



  const K=root(I(89)),T=[zero,I(-1),zero],B0=[div(I(5),K),zero,div(I(8),K)],N0=cross(T,B0),Fr=[T,B0,N0];
  function evaluate(w){
    const sy=trig(w,false),cw=trig(w,true),sh=trig(scale(w,.5),false),ch=trig(scale(w,.5),true);
    const j=add(Q(12,5),sy),sh2=sq(sh),sh4=sq(sh2),sh6=mul(sh2,sh4),phi=add(Q(117,100),mul(sh,add(Q(7,10),mul(Q(2,5),sh6)))),phiw=mul(add(Q(7,20),mul(Q(7,5),sh6)),ch);
    const cc=trig(phi,true),ss=trig(phi,false),x=[sub(mul(j,cc),Q(12,5)),mul(j,ss),mul(Q(-16,5),ch)];
    const xp=[sub(mul(cw,cc),mul(mul(j,phiw),ss)),add(mul(cw,ss),mul(mul(j,phiw),cc)),mul(Q(8,5),sh)];
    const y=minus(Fr.map(f=>dot(f,x)),O);
    return {height:dot(y,A),slope:dot(Fr.map(f=>dot(f,xp)),A),r2:norm2(y)};
  }
  const cut=[],out=[],dt=div(scale(pi,4),I(N));
  for(let i=0;i<N;i++){
    const w=hull(scale(dt,i),scale(dt,i+1)),q=evaluate(w);
    if(q.height[0]>0||q.height[1]<0)continue;
    if(q.r2[0]>sq(ar)[1]){out.push(i);continue;}
    if(q.r2[1]>=sq(ar)[0]||q.slope[0]*q.slope[1]<=0)throw Error('unresolved disk crossing '+i);
    cut.push(i);
  }
  let groups=[];for(const i of cut){if(!groups.length||i!==groups.at(-1).at(-1)+1)groups.push([i]);else groups.at(-1).push(i);}
  const crossings=groups.map(a=>{const l=evaluate(scale(dt,a[0])).height,r=evaluate(scale(dt,a.at(-1)+1)).height;
    if(!(Math.max(l[1],r[1])<0||Math.min(l[0],r[0])>0||l[0]>0&&r[1]<0||l[1]<0&&r[0]>0))throw Error('uncertain crossing ends');
    return {i0:a[0],i1:a.at(-1)+1,sign:l[1]<0&&r[0]>0?1:l[0]>0&&r[1]<0?-1:0,left:l,right:r,range:evaluate(hull(scale(dt,a[0]),scale(dt,a.at(-1)+1)))};
  });return {crossings,outside:out,N};
}

if(require.main===module){const g=outwardGeometry();console.log(JSON.stringify({opposite:actualOppositeSides(g),disk:initialLinkedReturn(g)},null,2));}