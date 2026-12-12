'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const closed=require('./r940_close_the_initial_Hu_annulus_by_rounding_its_true_convex_meridian_beyond_both_bends.js');
const neutral=require('./r940_bend_the_complete_Hu_sphere_about_the_neutral_line_of_its_centrally_symmetric_meridian_and_keep_both_integrals.js');
function certifySlidingBends(g,profile,grid=4000){
 const {I,Q,one,zero,k,pi,add,sub,mul,div,sq,root,neg,scale}=g,p=profile(g,grid,4,10,97,true),w=div(sub(p.J[grid],one),k),halfW=div(w,I(2)),b=neg(halfW),K=Q(139,100),rho=div(one,K),phi=Q(154,100),h=Q(2,1000),pre=Q(15,1000),leg=Q(86,100),R=Q(270259,1e6),rim=Q(2704,10000),ramp=Q(2,10000),cy=Q(749,1000),T=add(leg,add(rim,ramp)),sn=p.trig(phi,false),co=p.trig(phi,true),v=sub(cy,add(b,rho)),a=sq(pre);
 let z=Q(32,1000),D=0;
 for(let i=0;i<grid;i++){
  const x=div(sub(one,[p.J[i][0],p.J[i+1][1]]),k),xi=sub(x,b),rad=sub(rho,xi),zn=add(z,mul(p.du,p.cs[i])),zz=[Math.min(z[0],zn[0]),Math.max(z[1],zn[1])];
  const bowl=add(add(add(sq(rad),sq(v)),add(a,sq(zz))),scale(mul(rad,root(add(a,sq(v)))),2));
  const ax=add(add(pre,mul(rad,sn)),mul(T,co)),ay=add(sub(add(b,rho),cy),sub(mul(T,sn),mul(rad,co))),outer=add(add(sq(ax),sq(ay)),sq(zz));
  D=Math.max(D,root(bowl)[1],root(outer)[1]);z=zn;
 }
 const diameter=scale(add(I(D),h),2),gain=mul(sub(leg,pre),sub(one,co)),final=add(add(leg,mul(add(rho,halfW),sn)),mul(pre,co)),marked=div(gain,diameter),haus=div(sub(final,div(diameter,I(2))),diameter);
 const x=mul(K,halfW),small=sub(one,x),big=add(one,x),lo=div(sub(one,sq(small)),add(one,sq(small))),hi=div(sub(sq(big),one),add(sq(big),one));
 const J=sub(one,mul(K,add(halfW,R))),radius=Q(2,1000);
 if(J[0]<=0||diameter[1]>=scale(R,10)[0]||marked[0]<=.30||haus[0]<=0||phi[1]>=div(pi,I(2))[0]||scale(radius,4)[1]>=pre[0])throw Error('the full shift, material, or four-collar gate is unresolved');
 return {maximumNeutralCurvature:K,turn:phi,initialCentralHalfStraight:pre,initialOuterStraight:leg,rampLength:h,normalStripJacobianLower:J[0],initialDiameterUpper:diameter[1],workingRadiusLower:R[0],markedHalfChordIncreaseLower:gain[0],terminalHalfChordLower:final[0],signedMaterialNormalizedLower:marked[0],unmarkedNormalizedLower:haus[0],pointedIntrinsicBallRadius:radius[0],staticMetricSpectralUpper:Math.max(lo[1],hi[1]),referenceCoordinates:{centerY:cy,sectionWidth:w,neutralOrigin:b}};
}

function makeSlidingHuWorld(seed,time,closed,nodes=512){
 if(!(time>=0&&time<=1))throw Error('time outside the material movie');
 const K=1.39,phi=1.54,ramp=.002,block=phi/K+ramp,pre=.015+.845*time,total=.875+block,b=seed.neutral;
 const ref=closed.makeClosedHuReference(seed.base,seed.section,nodes,total-.408);
 const smooth=u=>u**3*(10-15*u+6*u*u);
 const smoothD=u=>30*u*u*(1-u)*(1-u);
 const primitive=u=>u**4*(2.5-3*u+u*u);
 function bend(v){
  if(v<=0)return [0,0,0];
  if(v>=block)return [phi,0,0];
  if(v<ramp){const u=v/ramp;return [K*ramp*primitive(u),K*smooth(u),K*smoothD(u)/ramp];}
  if(v>block-ramp){const u=(block-v)/ramp;return [phi-K*ramp*primitive(u),K*smooth(u),-K*smoothD(u)/ramp];}
  return [K*(v-ramp/2),K,0];
 }
 const ab=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],wt=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 const centerMemo=new Map();
 function center(s){
  if(centerMemo.has(s))return centerMemo.get(s);
  const v=Math.max(0,Math.min(block,s-pre)),cuts=[0,Math.min(ramp,v),Math.min(block-ramp,v),v];
  let x=Math.min(s,pre),y=b;
  for(let j=1;j<cuts.length;j++){
   const mid=(cuts[j]+cuts[j-1])/2,half=(cuts[j]-cuts[j-1])/2;
   for(let i=0;i<ab.length;i++)for(const sign of [-1,1]){
    const a=bend(mid+sign*half*ab[i])[0];x+=half*wt[i]*Math.cos(a);y+=half*wt[i]*Math.sin(a);
   }
  }
  const tail=Math.max(0,s-pre-block),[a,k,dk]=bend(v),co=Math.cos(a),sn=Math.sin(a);
  const val={x:x+tail*co,y:y+tail*sn,co,sn,k,dk};centerMemo.set(s,val);return val;
 }
 const sum=(a,c)=>a.map((v,i)=>v+c[i]),mul=(a,c)=>a.map(v=>c*v);
 function tube(side,s,v,ds){
  const h=center(s),p=seed.section(v),xi=p.x-b,J=1-h.k*xi,T=[side*h.co,h.sn,0],n=[-side*h.sn,h.co,0],cross=(x,z)=>[x*n[0],x*n[1],z];
  return [sum([side*h.x,h.y,0],cross(xi,p.z)),mul(T,ds*J),cross(p.x1,p.z1),sum(mul(T,-h.dk*xi),mul(n,h.k*J)),mul(T,-ds*h.k*p.x1),cross(p.x2,p.z2)];
 }
 const open={at(v){return {at(s){const side=s<0?-1:1;return tube(side,Math.abs(s),v,side);}};}};
 const caps=[-1,1].map(side=>{
  const h=center(total),old=ref.frame(side,ref.ext),angle=side*phi-Math.atan2(old.T[1],old.T[0]),co=Math.cos(angle),sn=Math.sin(angle),rot=x=>[co*x[0]-sn*x[1],sn*x[0]+co*x[1],x[2]];
  const source=sum(sum(old.X,mul(old.T,side*ref.leg)),mul(old.n,b)),target=[side*h.x,h.y,0],point=x=>sum(target,rot(x.map((v,i)=>v-source[i])));
  return {side,axis:[side*h.co,h.sn,0],disk(f,v){return point(ref.disk(side,f,v));},at(v){return {at(q){
   if(q<=total-.4)return tube(side,.4+q,v,1);
   return ref.cap(side,q,v).map((x,i)=>i?rot(x):point(x));
  }};}};
 });
 return {open,caps,ref,tube,pre,block,total,phi,time};
}

function compareSlidingHuWorlds(seed,closed,t,settings={}){
 const first=makeSlidingHuWorld(seed,0,closed,settings.nodes||384),last=makeSlidingHuWorld(seed,t,closed,settings.nodes||384);
 const delta=last.pre-first.pre,dp=last.caps[1].at(0).at(last.total-.4)[0].map((x,i)=>x-first.caps[1].at(0).at(first.total-.4)[0][i]);
 let largestJetError=0,pairs=0;
 function compare(a,b,shift){
  for(let j=0;j<6;j++)for(let axis=0;axis<3;axis++)largestJetError=Math.max(largestJetError,Math.abs(a[j][axis]-b[j][axis]-(j?0:shift[axis])));
  pairs++;
 }
 const N=32,P=seed.base.period;
 for(const side of [-1,1]){
  for(let j=0;j<=N;j++)for(let l=0;l<N;l++){
   const f=j/N*(last.block+.012)-.006,v=(l+.37)*P/N;
   compare(last.tube(side,last.pre+f,v,1),first.tube(side,first.pre+f,v,1),[side*delta,0,0]);
  }
  const shift=[side*dp[0],dp[1],0],si=side>0?1:0;
  for(let j=0;j<=N;j++)for(let l=0;l<N;l++){
   const q=last.total-.4-.006+(last.ref.L+.006)*j/N,v=(l+.37)*P/N;
   compare(last.caps[si].at(v).at(q),first.caps[si].at(v).at(q),shift);
  }
 }
 if(largestJetError>1e-6)throw Error('the material correspondence of a rigid block changed');
 const finite=closed.priceHuCompleteClosedSkin(seed.base,first.open,last.open,first.caps,last.caps,
 {end:last.ref.end,radial:23,longitudinal:7,capRings:12,capAngles:19});
 return {time:t,comparisonSites:pairs,maximumAbsoluteWorldJetMismatch:largestJetError,measuredRightCapTranslation:dp,expectedRightCapTranslation:[delta*(1-Math.cos(last.phi)),-delta*Math.sin(last.phi),0],finite};
}

function prove(){return certifySlidingBends(geometry(100,0,true),profile,4000);}
function price(time){const seed=neutral.actualNeutral(0,384);return compareSlidingHuWorlds(seed,closed,time);}
module.exports={prove,price,makeSlidingHuWorld};
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--world'?price(Number(process.argv[3]||0)):prove(),null,2));
