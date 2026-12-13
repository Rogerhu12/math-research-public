'use strict';

const kernel = require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame} = require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {deflatedCenterJet} = require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');

// A flat continuation tangent to a given curve has its only nonzero
// principal curvature -|N_w|²/(N_w·X_w) on the curve.
function findFlatStrips(base,cfg,F,pitchCount) {
  const {Q,I,zero,pi,add,mul,div,scale,sq} = base.g;
  const dt=div(scale(pi,4),I(F)), worst=Array(F).fill(0), lower=Array(F).fill(Infinity);
  const dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),zero);
  const norm2=a=>a.reduce((s,x)=>add(s,sq(x)),zero);
  function intersection(a,b) {
    return a.map((x,i)=>{
      const y=[Math.max(x[0],b[i][0]),Math.min(x[1],b[i][1])];
      if(y[0]>y[1]) throw Error('two normal-derivative enclosures are disjoint');
      return y;
    });
  }
  for(let j=0;j<pitchCount;j++) {
    const n=1000*pitchCount;
    const h=[Q(-245*pitchCount+1802*j,n)[0],Q(-245*pitchCount+1802*(j+1),n)[1]];
    const lo=Math.max(0,h[0],-h[1]),hi=Math.max(-h[0],h[1]);
    const p=base.analytic.extrema(I(lo)),q=base.analytic.extrema(I(hi));
    const H={h,h2:sq(h),om:[p.omega[0],q.omega[1]],peak:[q.peak[0],p.peak[1]]};
    for(let i=0;i<F;i++) {
      const latitude=[scale(dt,i)[0],scale(dt,i+1)[1]];
      const v=localTongueFrame(base,cfg,H,latitude);
      const special=deflatedCenterJet(base,latitude,H,zero,-1);
      const derivative=special ? intersection(v.Np,special.firstNormal) : v.Np;
      const den=dot(derivative,v.T), absLower=Math.max(0,den[0],-den[1]);
      lower[i]=Math.min(lower[i],absLower/norm2(v.T)[1]);
      worst[i]=Math.max(worst[i],absLower ? div(norm2(derivative),I(absLower))[1] : Infinity);
    }
  }
  const runs=[];
  for(let i=0;i<F;) {
    if(worst[i]>1/.89) {i++;continue;}
    const start=i;
    while(i<F&&worst[i]<=1/.89) i++;
    runs.push([start,i,Math.max(...worst.slice(start,i)),Math.min(...lower.slice(start,i))]);
  }
  return {F,Hdiv:pitchCount,runs};
}

function lengthOfTransverseStrips(b,cfg,ranges) {
 const {I,Q,pi,zero,add,sub,mul,div,sq,scale,root,trig}=b.g;
 const F=768*32, dt=div(scale(pi,4),I(F));
 return ranges.map(([lo,hi])=>{
   let len=zero;
   for(let i=lo*32;i<hi*32;i++) {
     const u=[scale(dt,i)[0],scale(dt,i+1)[1]],v=b.analytic.evaluate(u);
     const sh=trig(scale(u,.5),false),ch=trig(scale(u,.5),true),su=trig(u,false),cu=trig(u,true),c2=trig(scale(u,2),true);
     const Lp=add(add(mul(Q(cfg.L1,2000),ch),mul(Q(7*cfg.L7,2000),mul(ch,mul(sq(sh),sq(sq(sh)))))),add(mul(Q(cfg.LC,1000),sub(mul(ch,cu),scale(mul(sh,su),.5))),mul(Q(2*cfg.LS,1000),c2)));
     len=add(len,mul(dt,root(add(v.K,sq(mul(v.j,Lp))))));
   }
   return {lo,hi,length:len};
 });
}
function normalAcceleration(base,H,w) {
 const {I,Q,one,zero,pi,add,sub,mul,div,scale,sq,root,trig,neg}=base.g;
 const plus=deflatedCenterJet(base,w,H,zero,1),minus=deflatedCenterJet(base,w,H,zero,-1);
 if(plus && minus) return plus.second.map((x,i)=>div(sub(x,minus.second[i]),Q(174,100)));
 const c=x=>[x,zero,zero],sum=(a,b)=>a.map((x,k)=>add(x,b[k])),dif=(a,b)=>a.map((x,k)=>sub(x,b[k])),scl=(a,s)=>a.map(x=>mul(x,s));
 const times=(a,b)=>[mul(a[0],b[0]),add(mul(a[0],b[1]),mul(a[1],b[0])),add(add(mul(a[0],b[2]),mul(a[1],b[1])),mul(a[2],b[0]))];
 function quot(a,b){const v=div(a[0],b[0]),p=div(sub(a[1],mul(v,b[1])),b[0]),pp=div(sub(sub(a[2],mul(v,b[2])),mul(p,b[1])),b[0]);return [v,p,pp];}
 function sr(a){if(a[0][0]<=0)throw Error('regular square root crossed zero in normal acceleration');const v=root(a[0]),p=div(a[1],scale(v,2));return [v,p,div(sub(a[2],sq(p)),scale(v,2))];}
 function trigJet(f,cosine){const S=trig(scale(w,f),false),C=trig(scale(w,f),true);return cosine?[C,scale(S,-f),scale(C,-f*f/2)]:[S,scale(C,f),scale(S,-f*f/2)];}
 const sw=trigJet(1,false),cw=trigJet(1,true),s2=trigJet(2,false),c2=trigJet(2,true),sh=trigJet(.5,false),ch=trigJet(.5,true);
 const j=sum(sum(sum(c(Q(2674,1000)),sw),scl(s2,Q(-50,1000))),scl(trigJet(3,false),Q(3,1000)));
 const jp=sum(sum(cw,scl(c2,Q(-100,1000))),scl(trigJet(3,true),Q(9,1000)));
 const v=scl(times(sh,sum(sum(c(one),scl(cw,Q(117,1000))),scl(c2,Q(30,1000)))),Q(1483,1000));
 const K=sum(times(jp,jp),times(v,v)),j2=times(j,j),G=dif(j2,c(H.h2)),g=sr(G),rk=sr(K);
 const F=dif(scl(times(K,G),sq(H.om)),times(j2,times(jp,jp))),rt=sr(F);
 const sig=trig(scale(sub(w,H.peak),.5),false);
 if(sig[0]<=0&&sig[1]>=0)throw Error('undetermined vertical-speed sign');
 const zp=scl(quot(times(j,rt),scl(G,H.om)),I(sig[0]>0?1:-1));
 const up=quot(scl(zp,neg(H.h)),j2),rp=quot(times(j,jp),scl(g,H.om)),den=times(j,rk);
 const nr=quot(times(g,zp),den),nf=quot(scl(rp,H.h),den),nz=scl(quot(times(g,rp),den),I(-1));
 const sh2=times(sh,sh),sh7=times(sh,times(sh2,times(sh2,sh2)));
 const L=sum(sum(scl(sh,Q(655,1000)),scl(sh7,Q(874,1000))),sum(scl(times(ch,sw),Q(123,1000)),scl(s2,Q(353,1000))));
 const ph1=mul(H.om,add(L[1],up[0])),ph2=mul(H.om,add(scale(L[2],2),up[1])),phsq=sq(ph1);
 return [sub(sub(scale(nr[2],2),mul(phsq,nr[0])),add(scale(mul(ph1,nf[1]),2),mul(ph2,nf[0]))),
         add(sub(scale(nf[2],2),mul(phsq,nf[0])),add(scale(mul(ph1,nr[1]),2),mul(ph2,nr[0]))),scale(nz[2],2)];
}

function priceRegression(base,cfg,F,pitchCount) {
 const {Q,I,pi,zero,one,add,sub,div,mul,sq,root,scale}=base.g;
 const dt=div(scale(pi,4),I(F)),ranges=[[126,170],[446,474],[496,540],[555,579]];
 const records=ranges.map(range=>({range,maximumSlope:0,maximumRegression:0,maximumFocal:0,visits:0}));
 const dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),mag=x=>Math.max(-x[0],x[1]);
 for(let k=0;k<pitchCount;k++){const n=1000*pitchCount,h=[Q(-245*pitchCount+1802*k,n)[0],Q(-245*pitchCount+1802*(k+1),n)[1]],lo=Math.max(0,h[0],-h[1]),hi=Math.max(-h[0],h[1]),p=base.analytic.extrema(I(lo)),q=base.analytic.extrema(I(hi)),H={h,h2:sq(h),om:[p.omega[0],q.omega[1]],peak:[q.peak[0],p.peak[1]]};
 for(const row of records){for(let i=row.range[0]*F/768;i<row.range[1]*F/768;i++){const w=[scale(dt,i)[0],scale(dt,i+1)[1]],v=localTongueFrame(base,cfg,H,w),df=deflatedCenterJet(base,w,H,zero,-1),Np=df?v.Np.map((x,j)=>[Math.max(x[0],df.firstNormal[j][0]),Math.min(x[1],df.firstNormal[j][1])]):v.Np;if(Np.some(a=>a[0]>a[1]))throw Error('disjoint normal jets');const dd=normalAcceleration(base,H,w),nX=dot(Np,v.T),speed=root(n2(v.T));if(nX[0]<=0&&nX[1]>=0)throw Error('vanishing normal-curvature bound');
 const T=v.T.map(z=>div(z,speed)),tilt=div(mul(dot(Np,v.D),speed),nX),D=v.D.map((a,j)=>sub(a,mul(tilt,T[j])));
 row.maximumSlope=Math.max(row.maximumSlope,mag(tilt));row.maximumRegression=Math.max(row.maximumRegression,mag(div(dot(dd,D),nX)));row.maximumFocal=Math.max(row.maximumFocal,mag(div(n2(Np),nX)));row.visits++;}}}
 return records;
}

function boundaryTurning(base,cfg,F,ranges) {
 const {I,Q,pi,zero,add,sub,mul,div,scale,sq,root,trig}=base.g;
 const dt=div(scale(pi,4),I(F));
 return ranges.map(([start,end])=>{let turning=0;
   for(let i=start*F/768;i<end*F/768;i++){const w=[scale(dt,i)[0],scale(dt,i+1)[1]],v=base.analytic.evaluate(w),s=trig(w,false),c=trig(w,true),u=trig(scale(w,.5),false),v1=trig(scale(w,.5),true),c2=trig(scale(w,2),true),s2=trig(scale(w,2),false),u2=sq(u),u5=mul(u,sq(u2)),u6=mul(u2,sq(u2)),u7=mul(u,u6),ch2=sq(v1);
   const a1=Q(cfg.L1,2000),a7=Q(7*cfg.L7,2000),ac=Q(cfg.LC,1000),as=Q(2*cfg.LS,1000);
   const lp=add(add(mul(a1,v1),mul(a7,mul(v1,u6))),add(mul(ac,sub(mul(v1,c),scale(mul(u,s),.5))),mul(as,c2)));
   const lpp=add(add(scale(mul(a1,u),-.5),mul(a7,sub(scale(mul(ch2,u5),3),scale(u7,.5)))),add(mul(ac,sub(scale(mul(v1,s),-1.25),mul(u,c))),scale(mul(as,s2),-2)));
   const a=mul(v.j,lp),b=root(v.K),ap=add(mul(v.jp,lp),mul(v.j,lpp)),bp=div(v.Kp,scale(b,2)),speed=root(add(sq(a),v.K));
   const kg=add(div(sub(mul(b,ap),mul(a,bp)),mul(sq(speed),speed)),div(mul(a,v.jp),mul(mul(speed,b),v.j)));
   turning=Math.max(turning,-kg[0],kg[1]);}
   return turning;});
}

function verify() {
  const {base,cfg}=kernel.certifiedBase();
  const curvature=findFlatStrips(base,cfg,768,96);
  const selected=[[126,170],[446,474],[496,540],[555,579]];
  for(const [lo,hi] of selected) {
    if(!curvature.runs.some(([start,end])=>start<=lo && hi<=end)) throw Error('uncertified selected arc');
  }
  return {curvature,arcs:lengthOfTransverseStrips(base,cfg,selected),regression:priceRegression(base,cfg,768,96),turning:boundaryTurning(base,cfg,768*16,selected)};
}
if(require.main===module) console.log(JSON.stringify(verify()));
module.exports={verify,normalAcceleration,boundaryTurning,lengthOfTransverseStrips};
