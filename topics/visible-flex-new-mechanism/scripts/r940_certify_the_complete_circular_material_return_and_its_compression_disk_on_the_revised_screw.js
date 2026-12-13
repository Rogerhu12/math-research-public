'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');

// The Taylor jet below uses the literal second changed physical meridian.
// Restrict the checker to these exact coefficients before computing any leaves.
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

function checkCompleteCircle(b,t){
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root}=b.g,R=Q(87,100),a=Q(90,100),rho=Q(1801,1000),delta=sub(a,R),large=add(a,R),F=t.world.length,j=121*F/192;
 const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),mulv=(c,x)=>x.map(v=>mul(c,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>mulv(div(one,root(n2(x))),x),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],hull=(a,b)=>a.map((x,i)=>[Math.min(x[0],b[i][0]),Math.max(x[1],b[i][1])]),T=t.anchor.T,N=t.anchor.N,E=unit(minus(T,mulv(R,t.anchor.Np))),J=cross(E,N),origin=minus(t.anchor.v[0],mulv(a,N)),inner=t.anchor.v[2],q2=I(sq(scale(R,2))[1]);
 const mag=x=>Math.max(-x[0],x[1]),clampedDot=d=>{const nr=add(sq(dot(d,N)),sq(dot(d,J))),r=root([Math.max(0,nr[0]),nr[1]]),axis=dot(d,E),dd=n2(d),ab=sub(add(sq(axis),sq(sub(r,rho))),sq(rho)),second=add(dd,scale(mul(rho,r),2));return Math.max(sub(sq(dd),scale(mul(sq(rho),nr),4))[0],mul(ab,second)[0]);};
 let both=[],residual=[],pointNorm=[Infinity,Infinity],far=[Infinity,Infinity];
 for(const sign of [-1,1]){
  const idx=sign===-1?2:1,pieces=[],local=new Set(),zv=[zero,zero,zero],factor=sign===-1?0:1;
  for(const side of [-1,1]){
   pieces.length=0;
   for(let k=0;k<Math.ceil(.07*F);k++){
    const i=(j+(side>0?k:-1-k)+F)%F,x=t.world[i],w=[scale(t.dt,i)[0],scale(t.dt,i+1)[1]];
    const D2=signedCenterSecond(b,w,t.H,x.phase,sign);if(!D2)break;
    pieces.push({first:plus(x.T,mulv(scale(R,sign),x.Np)),second:D2});
    const count=10,avPart=[],secondPart=[];
    for(let m=0;m<count;m++){
     let l=Math.floor(k*m/count),u=Math.min(k,Math.floor((k+1)*(m+1)/count));
     let A=pieces[l].first,B=pieces[l].second;for(let n=l+1;n<=u;n++){A=hull(A,pieces[n].first);B=hull(B,pieces[n].second);}
     avPart.push(mulv(Q(1,count),A));secondPart.push(mulv(Q(2*count-2*m-1,2*count*count),B));
    }
    const av=avPart.reduce(plus,zv),secondMean=secondPart.reduce(plus,zv);
    let lower;
    if(sign===-1){const vu=add(sq(dot(secondMean,N)),sq(dot(secondMean,J)));lower=sub(n2(av),scale(mul(rho,root([0,vu[1]])),2))[0];}
    else{const P=dot(N,secondMean),V=dot(J,av),u2=mul(sq(t.dt),[k*k,(k+1)**2]),den=add(large,mul(u2,P));if(den[0]<=0)continue;
     lower=sub(add(n2(av),scale(mul(sub(large,delta),P),2)),div(mul(delta,sq(V)),den))[0];}
    if(lower>0){local.add(i);pointNorm[factor]=Math.min(pointNorm[factor],lower);}
   }
  }
  if(!local.has(j)||!local.has(j-1))residual.push([sign,'missing initial jet']);
  let af=0;
  for(let i=0;i<F;i++){
   if(local.has(i))continue;const x=t.world[i],Y=x.v[idx];
   if(sign===-1){const d=minus(Y,inner),d2=n2(d),ns=add(sq(dot(d,N)),sq(dot(d,J))),v=sub(sq(d2),scale(mul(sq(rho),ns),4))[0];if(v>0||clampedDot(d)>0){far[factor]=Math.min(far[factor],Math.max(v,clampedDot(d)));continue;}
     const Dp=plus(x.T,mulv(scale(R,sign),x.Np)),a=dot(d,Dp),jn=dot(d,N),jj=dot(d,J),B=add(mul(jn,dot(Dp,N)),mul(jj,dot(Dp,J))),slope=sub(scale(mul(d2,a),4),scale(mul(sq(rho),B),8));if(slope[0]*slope[1]>0||clampedDot(minus(t.midpoints[i].v[2],inner))>scale(mul(I(mag(slope)),t.dt),.5)[1]){af++;continue;}residual.push([sign,i,v]);}
   else{const d=minus(Y,origin),z=dot(d,E),nr=add(sq(dot(d,N)),sq(dot(d,J))),amp=root([Math.max(0,nr[0]),nr[1]]),value=add(sq(z),sq(sub(amp,delta))),v=sub(value,q2)[0];if(v>0){far[factor]=Math.min(far[factor],v);continue;}
     const Dp=plus(x.T,mulv(scale(R,sign),x.Np));if(amp[0]>0){const Z=dot(Dp,E),p=add(mul(dot(d,N),dot(Dp,N)),mul(dot(d,J),dot(Dp,J))),slope=add(mul(z,Z),mul(sub(one,div(delta,amp)),p));if(slope[0]*slope[1]>0){af++;continue;}}residual.push([sign,i,v]);}
  }
  both.push([local.size,af]);
 }
 return {pass:residual.length===0,residual:residual.length,first:residual.slice(0,3),pointNorm,far,both};
}

function priceCircularAttachment(b,t,aLine,bLine,from,to,initial=false){
 const {I,Q,zero,one,add,sub,mul,div,sq,root,neg,scale,trig}=b.g,R=Q(87,100),a=Q(90,100),delta=sub(a,R),range=[from,to];
 const plus=(u,v)=>u.map((q,i)=>add(q,v[i])),minus=(u,v)=>u.map((q,i)=>sub(q,v[i])),mulv=(c,v)=>v.map(q=>mul(c,q)),dot=(u,v)=>u.reduce((s,q,i)=>add(s,mul(q,v[i])),zero),n2=u=>u.reduce((s,q)=>add(s,sq(q)),zero),unit=u=>mulv(div(one,root(n2(u))),u),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
 const T=t.anchor.T,len=root(n2(T)),e=mulv(div(one,len),T),S=mulv(neg(div(one,len)),t.anchor.Np),E=unit(minus(T,mulv(R,t.anchor.Np))),N=t.anchor.N,D=cross(E,N),beta=dot(e,D);
 const corners=[];let minDet=Infinity,minimumDiag=Infinity;
 for(const left of [0,1])for(const right of [0,1])for(const sig of [-1,1]){
  const old=mulv(I(left),S),q=div(I(-right),a),kx=dot(old,D),aa=sub(one,mul(sq(R),n2(old))),cc=sub(one,mul(sq(R),sq(q))),bb=add(add(neg(beta),mul(mul(sq(R),q),kx)),mul(scale(R,sig),sub(kx,mul(q,beta))));
  corners.push([left,right,sig,sub(mul(aa,cc),sq(bb))[0]]);minimumDiag=Math.min(minimumDiag,aa[0],cc[0]);minDet=Math.min(minDet,sub(mul(aa,cc),sq(bb))[0]);
 }
 const O=minus(t.anchor.v[0],mulv(a,N)),blend=(a,b)=>add(Q(a,1000),mul(range,Q(b-a,1000))),ax=aLine.e.map((v,i)=>blend(v,bLine.e[i])),p=aLine.p.map((v,i)=>blend(v,bLine.p[i])),cs=trig(t.absPose.angle,true),sn=trig(t.absPose.angle,false),W=[sub(mul(cs,O[0]),mul(sn,O[1])),add(mul(sn,O[0]),mul(cs,O[1])),add(t.absPose.z,O[2])],bore=sub(root(div(n2(cross(minus(W,p),ax)),n2(ax))),delta)[0];
 let maxD=0;if(initial)for(const q of t.world)maxD=Math.max(maxD,add(root(n2(minus(q.v[2],O))),delta)[1]);
 return {corners,det:minDet,diagonal:minimumDiag,edgeProjection:dot(E,e)[0],bore,maxD};
}

function repricePhysicalArm(b,t){
 const {Q,I,zero,add,sub,mul,div,scale,sq,root}=b.g,R=Q(87,100),a=Q(90,100),len=Q(6,5),O=t.anchor.v[0].map((x,i)=>sub(x,mul(a,t.anchor.N[i]))),C=t.world;
 const dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>{const z=root(n2(x));return x.map(v=>div(v,z));},cross=(x,y)=>[sub(mul(x[1],y[2]),mul(x[2],y[1])),sub(mul(x[2],y[0]),mul(x[0],y[2])),sub(mul(x[0],y[1]),mul(x[1],y[0]))],E=unit(t.anchor.T.map((x,i)=>sub(x,mul(R,t.anchor.Np[i])))),N=t.anchor.N,J=cross(E,N);
 const idx=73*C.length/96,l=C[idx-1],r=C[idx],meet=(a,b)=>a.map((x,i)=>[Math.max(x[0],b[i][0]),Math.min(x[1],b[i][1])]),D=meet(l.D,r.D);let least=Infinity,maxDiam=0;
 for(const sign of [-1,1]){
  const k=sign===1?1:2,q=meet(l.v[k],r.v[k]),rad=sub(a,scale(R,sign));
  for(let z=0;z<32;z++){const interval=mul(len,[z/32,(z+1)/32]),v=q.map((x,i)=>add(sub(x,O[i]),mul(interval,D[i]))),ax=dot(v,E),rr=add(sq(dot(v,N)),sq(dot(v,J))),amp=root([Math.max(0,rr[0]),rr[1]]),d2=add(sq(ax),sq(sub(amp,rad)));least=Math.min(least,root([Math.max(0,d2[0]),d2[1]])[0]);if(sign===-1)maxDiam=Math.max(maxDiam,add(root(n2(v)),sub(a,R))[1]);}
 }
 return {least,maxDiam};
}

function circleCover(start,end){
const {base,cfg}=w.certifiedBase(),cache=new Map(),out=[],get=(F,s)=>{const k=F+'x'+s;if(!cache.has(k))cache.set(k,w.makeSharedLatitudeTable(base,F,s));return cache.get(k);};
for(let ix=start;ix<=end;ix++){
 const ca=controls[ix],cb=controls[ix+1],leaves=[],fail=[];let visits=0;
 function walk(k,d){
  const n=2**d,dH=cb.h-ca.h,lo=base.g.Q(ca.h*n+k*dH,1000*n)[0],hi=base.g.Q(ca.h*n+(k+1)*dH,1000*n)[1],dh=hi-lo;
  if(dh>(hi<1.25?.04:hi<1.45?.018:hi<1.52?.01:.005)){walk(k*2,d+1);walk(k*2+1,d+1);return;}
  const F=hi<1.3?1536:hi<1.51?1920:2304,s=hi<1.3?20:hi<1.51?24:40,B=get(F,s),t=relativeTongueTable(B,cfg,lo,hi,F,s,121,192),r=checkCompleteCircle(B,t),g=priceCircularAttachment(B,t,ca,cb,k/n,(k+1)/n);visits++;
  if(r.pass&&g.det>0&&g.diagonal>0&&g.edgeProjection>0&&g.bore>1.75){leaves.push([k,d,F,s,r.pointNorm,r.far,r.both,g.det,g.diagonal,g.edgeProjection,g.bore]);return;}
  if(d>=9){fail.push([k,d,r,g]);return;}walk(k*2,d+1);walk(k*2+1,d+1);
 }
 walk(0,0);let mass=leaves.reduce((s,x)=>s+2**(-x[1]),0)+fail.reduce((s,x)=>s+2**(-x[1]),0);if(mass!==1)throw Error('pitch mass');
 out.push({ix,visits,leaves,fail});
}
return out;
}

function priceAllAttachedArms(start,end){
const {base,cfg}=w.certifiedBase(),cache=new Map(),out=[],get=(F,s)=>{const id=F+'x'+s;if(!cache.has(id))cache.set(id,w.makeSharedLatitudeTable(base,F,s));return cache.get(id);};
for(let ix=start;ix<=end;ix++){let leaves=[],fail=[];const ca=controls[ix],cb=controls[ix+1];function walk(k,d){const n=2**d,h=cb.h-ca.h,lo=base.g.Q(ca.h*n+k*h,1000*n)[0],hi=base.g.Q(ca.h*n+(k+1)*h,1000*n)[1];if(hi-lo>.03){walk(2*k,d+1);walk(2*k+1,d+1);return;}const F=1536,s=24,B=get(F,s),t=relativeTongueTable(B,cfg,lo,hi,F,s,121,192),v=repricePhysicalArm(B,t).least;if(v>1.77){leaves.push([k,d,v]);return;}if(d>=9){fail.push([k,d,v]);return;}walk(2*k,d+1);walk(2*k+1,d+1);}walk(0,0);out.push({ix,leaves,fail});}return out;}

function initialDiameter(){const {base,cfg}=w.certifiedBase(),F=2304,s=40,B=w.makeSharedLatitudeTable(base,F,s),h=B.g.Q(cfg.h0,1000),t=relativeTongueTable(B,cfg,h[0],h[1],F,s,121,192);return {...priceCircularAttachment(B,t,controls[0],controls[1],0,0,true),arm:repricePhysicalArm(B,t)};}
if(require.main===module){checkMother();const mode=process.argv[2]||'circle',start=Number(process.argv[3]||0),end=Number(process.argv[4]||11);if(mode==='initial')console.log(JSON.stringify(initialDiameter()));else if(mode==='circle'||mode==='arm')console.log(JSON.stringify((mode==='circle'?circleCover:priceAllAttachedArms)(start,end)));else throw Error('expected circle, initial or arm');}
module.exports={priceCircularAttachment,repricePhysicalArm,circleCover,priceAllAttachedArms,initialDiameter};
