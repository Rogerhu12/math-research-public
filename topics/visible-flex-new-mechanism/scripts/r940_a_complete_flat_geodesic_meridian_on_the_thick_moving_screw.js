'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
// Second derivative jet from r940_certify_the_complete_circular_material_return_and_its_compression_disk_on_the_revised_screw.js
const physical={"J":2674,"B":1483,"width":0,"h0":-245,"h1":1557,"C":-50,"C3":3,"D":117,"D2":30,"tilt":0,"L1":655,"L7":874,"LC":123,"LS":353};
function checkMother(){const {cfg}=w.certifiedBase();for(const [key,value] of Object.entries(physical))if(cfg[key]!==value)throw Error('unexpected physical coefficient '+key);}
function signedCenterSecond(b,w,H,phase,sign){
 const {I,Q,one,zero,add,sub,mul,div,neg,scale,sq,root,trig}=b.g;
 const C=x=>[x,zero,zero],plus=(a,b)=>a.map((v,i)=>add(v,b[i])),minus=(a,b)=>a.map((v,i)=>sub(v,b[i])),times=(a,b)=>[mul(a[0],b[0]),add(mul(a[0],b[1]),mul(a[1],b[0])),add(add(mul(a[0],b[2]),mul(a[2],b[0])),mul(a[1],b[1]))],sc=(a,x)=>a.map(v=>mul(x,v)),over=(a,b)=>{const q0=div(a[0],b[0]),q1=div(sub(a[1],mul(b[1],q0)),b[0]),q2=div(sub(sub(a[2],mul(b[1],q1)),mul(b[2],q0)),b[0]);return[q0,q1,q2];},sqrt=a=>{const q0=root(a[0]),den=scale(q0,2),q1=div(a[1],den);return[q0,q1,div(sub(a[2],sq(q1)),den)];},sum=(...v)=>v.reduce(plus),sn=f=>{const x=trig(scale(w,f),false),c=trig(scale(w,f),true);return[x,scale(c,f),scale(x,-f*f/2)];},cs=f=>{const c=trig(scale(w,f),true),x=trig(scale(w,f),false);return[c,scale(x,-f),scale(c,-f*f/2)];},pow=(a,i)=>{let s=C(one);for(let k=0;k<i;k++)s=times(s,a);return s;};
 const a=sn(1),d=cs(1),a2=sn(2),d2=cs(2),half=sn(.5),D=C(Q(2674,1000)),j=sum(D,a,sc(a2,Q(-50,1000)),sc(sn(3),Q(3,1000))),jp=sum(d,sc(d2,Q(-100,1000)),sc(cs(3),Q(9,1000))),v=sc(times(half,sum(C(one),sc(d,Q(117,1000)),sc(d2,Q(30,1000)))),Q(1483,1000)),K=plus(pow(jp,2),pow(v,2)),L=sum(sc(half,Q(655,1000)),sc(pow(half,7),Q(874,1000)),sc(times(cs(.5),a),Q(123,1000)),sc(a2,Q(353,1000)));
 const g=minus(pow(j,2),C(sq(H.h))),gg=sqrt(g),r=over(gg,C(H.om)),rp=over(times(j,jp),times(C(H.om),gg)),rk=sqrt(K),rad=times(over(pow(j,2),g),minus(K,pow(rp,2)));
 const sg=trig(scale(sub(w,H.peak),.5),false);if(sg[0]*sg[1]<=0||rad[0][0]<=0)return null;
 const zp=sc(sqrt(rad),I(sg[1]<0?-1:1)),up=over(sc(zp,neg(H.h)),pow(j,2)),den=times(j,rk),nr=over(times(gg,zp),den),nf=over(sc(rp,H.h),den),nz=sc(over(times(gg,rp),den),I(-1)),lam=Q(sign*87,100),x=plus(r,sc(nr,lam)),y=sc(nf,lam),t1=add(L[1],up[0]),t2=add(scale(L[2],2),up[1]),ph1=mul(H.om,t1),ph2=mul(H.om,t2),phSq=sq(ph1),c=trig(phase,true),s=trig(phase,false);
 const x2=sub(sub(scale(x[2],2),mul(phSq,x[0])),add(scale(mul(ph1,y[1]),2),mul(ph2,y[0]))),y2=add(sub(scale(y[2],2),mul(phSq,y[0])),add(scale(mul(ph1,x[1]),2),mul(ph2,x[0])));
 return [sub(mul(c,x2),mul(s,y2)),add(mul(s,x2),mul(c,y2)),add(add(zp[1],mul(H.h,t2)),scale(mul(lam,nz[2]),2))];
}


function testMeridian(b,t){
 const {I,Q,one,zero,add,sub,mul,neg,div,sq,scale,root}=b.g,{anchor,world,H,dt}=t,F=world.length,j=121*F/192,R=Q(87,100),a=Q(9,10),r2=sq(scale(R,2));
 const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),mulv=(c,x)=>x.map(v=>mul(c,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>mulv(div(one,root(n2(x))),x),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],hull=(a,b)=>a.map((x,i)=>[Math.min(x[0],b[i][0]),Math.max(x[1],b[i][1])]);
 const w0=scale(dt,j),d=b.analytic.evaluate(w0),gj=root(sub(sq(d.j),H.h2)),T=[zero,div(gj,d.j),div(H.h,d.j)],N=anchor.N,V=cross(N,T),D=plus(mulv(Q(7,25),T),mulv(Q(24,25),V)),E=cross(N,D),O=minus(anchor.v[0],mulv(a,N));
 const e=unit(anchor.T),S=mulv(neg(div(one,root(n2(anchor.T)))),anchor.Np),beta=dot(e,D);
 const q=neg(div(mul(H.om,mul(gj,N[0])),sq(d.j))),m=div(mul(H.om,H.h),sq(d.j)),lam=add(q,div(sq(m),q)),steer=add(Q(7,25),mul(Q(24,25),div(m,q)));
 let det=Infinity;
 for(const C of [zero,neg(div(one,a))])for(const sig of [-1,1]){
  const kx=dot(S,D),aa=sub(one,mul(sq(R),n2(S))),cc=sub(one,mul(sq(R),sq(C))),bb=add(add(neg(beta),mul(mul(sq(R),C),kx)),mul(scale(R,sig),sub(kx,mul(C,beta))));
  det=Math.min(det,sub(mul(aa,cc),sq(bb))[0]);
 }
 let bad=[],near=[Infinity,Infinity],far=[Infinity,Infinity],count=[0,0],maxDr=0;
 for(const sign of [-1,1]){
  const idx=sign===-1?2:1,it=idx-1,rad=sub(a,scale(R,sign)),origin=add(a,scale(R,sign));
  for(const side of [-1,1]){
   let A=[zero,zero,zero],B=zero,C=zero;
   for(let k=0;k<F/2;k++){
    const i=(j+(side>0?k:-1-k)+F)%F,x=t.world[i],w1=[scale(dt,i)[0],scale(dt,i+1)[1]];
    const vel=plus(x.T,mulv(scale(R,sign),x.Np));
    const Z=minus(x.v[idx],O);
    if(sign===-1&&H.h[0]<-.24499)maxDr=Math.max(maxDr,add(root(n2(Z)),origin)[1]);
    if(k<F*.04){
      const D2=signedCenterSecond(b,w1,H,x.phase,sign);
      if(!D2)throw Error('second derivative');
      const acc=dot(N,D2);
      const newB=add(B,add(scale(C,2),acc)),newA=plus(A,vel);
      const P2=mul(newB,Q(1,2*(k+1)*(k+1))),U2=mulv(Q(1,k+1),newA);
      const P=k===0?P2:hull([P2],[mul(B,Q(1,2*k*k))]).map(v=>{const z=mul(add(B,C),Q(1,2*k*(k+1)));return[Math.min(v[0],z[0]),Math.max(v[1],z[1])];})[0];
      const U=k===0?U2:hull(U2,mulv(Q(1,k),A));
      B=newB;C=add(C,acc);A=newA;
      const u2=mul(sq(dt),[k*k,(k+1)**2]),den=add(origin,mul(u2,P));
      if(den[0]>0){const l=sub(add(n2(U),scale(mul(sub(origin,rad),P),2)),div(mul(rad,sq(dot(D,U))),den))[0];
       if(l>0){near[it]=Math.min(near[it],l);count[it]++;continue;}
      }
    }
    if(k===0){bad.push([sign,side,i,'initial']);continue;}
    const axial=dot(Z,E),n=dot(Z,N),d1=dot(Z,D),pr=add(sq(n),sq(d1)),amp=root([Math.max(0,pr[0]),pr[1]]),L=sub(add(sq(axial),sq(sub(amp,rad))),r2)[0];
    if(L>0){far[it]=Math.min(far[it],L);continue;}
    if(amp[0]>0){
     const slope=add(mul(axial,dot(vel,E)),mul(sub(one,div(rad,amp)),add(mul(n,dot(vel,N)),mul(d1,dot(vel,D)))));
     if(slope[0]*slope[1]>0)continue;
    }
    bad.push([sign,side,i,L]);
   }
  }
 }
 return {bad:bad.length,cells:bad.slice(0,5),near,far,det,beta,lam,steer,count,maxDr};
}

function certify(first=-245,last=1557){
 checkMother();
 const {cfg,base}=w.certifiedBase(),cache=new Map(),rows=[],fails=[];
 function visit(a,b,d=0){
  const h=a/(1000*2**d),k=b/(1000*2**d),lo=base.g.Q(a,1000*2**d)[0],hi=base.g.Q(b,1000*2**d)[1];
  const F=k<-.04?1536:k<=1.43?1152:k<=1.54?1536:1920,n=F===1152?8:F===1536?16:24;
  if(!cache.has(F))cache.set(F,w.makeSharedLatitudeTable(base,F,n));
  const B=cache.get(F),t=relativeTongueTable(B,cfg,lo,hi,F,n,121,192),z=testMeridian(B,t);
  if(!z.bad&&z.det>.001&&z.lam[1]<.41&&z.lam[0]>.25&&z.steer[0]>.2&&z.maxDr<6.90){rows.push([a,b,d,F,n,z]);return}
  if(d>=4){fails.push([a,b,d,z]);return}
  visit(2*a,a+b,d+1);visit(a+b,2*b,d+1);
 }
 for(let a=first;a<last;){
  const b=Math.min(last,a+(a<0?29:a<1100?50:a<1320?37:a<1460?20:a<1530?10:4));
  visit(a,b);a=b;
 }
 return {rows,fails};
}
if(require.main===module){
 const out=[certify(-245,1100),certify(1100,1557)],rows=out.flatMap(x=>x.rows);
 if(out.some(x=>x.fails.length))throw Error('unresolved boxes');
 const min=f=>Math.min(...rows.map(x=>f(x[5]))),max=f=>Math.max(...rows.map(x=>f(x[5])));
 console.log({leaves:rows.length,normalized:[min(x=>x.near[0]),min(x=>x.near[1])],remote:[min(x=>x.far[0]),min(x=>x.far[1])],det:min(x=>x.det),arm:max(x=>x.lam[1]),slope:min(x=>x.steer[0]),initial:max(x=>x.maxDr)});
}
module.exports={testMeridian,certify};
