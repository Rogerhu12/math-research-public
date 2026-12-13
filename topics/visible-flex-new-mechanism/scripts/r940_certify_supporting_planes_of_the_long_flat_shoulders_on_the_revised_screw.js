'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {deflatedCenterJet}=require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');
const {normalAcceleration,boundaryTurning,lengthOfTransverseStrips}=require('./r940_find_flat_continuations_from_the_complete_moving_material_edges_of_both_screw_disks.js');

function priceSupport(base,cfg,first,last,direction,depth,radius,count=96,F=768) {
  const {Q,I,pi,zero,add,sub,mul,div,sq,root,scale,trig}=base.g;
  const dt=div(scale(pi,4),I(F));
  const dot=(a,b)=>a.map((x,j)=>mul(x,b[j])).reduce(add), shifts=(p,e)=>[sub(mul(e.c,p[0]),mul(e.s,p[1])),add(mul(e.s,p[0]),mul(e.c,p[1])),p[2]];
  const minMargin=Array.from({length:last-first},()=>Array(last-first).fill(Infinity));
  let maximumSlope=0;
  for(let hindex=0;hindex<count;hindex++) {
    const den=count*1000;
    const h=[Q(-245*count+1802*hindex,den)[0],Q(-245*count+1802*(hindex+1),den)[1]];
    const lo=Math.max(0,h[0],-h[1]),hi=Math.max(-h[0],h[1]),p=base.analytic.extrema(I(lo)),q=base.analytic.extrema(I(hi));
    const H={h,h2:sq(h),om:[p.omega[0],q.omega[1]],peak:[q.peak[0],p.peak[1]]},rows=[];
    let phase=zero;
    for(let idx=first;idx<last;idx++) {
      const w=[scale(dt,idx)[0],scale(dt,idx+1)[1]],v=localTongueFrame(base,cfg,H,w),d=base.analytic.evaluate(w);
      const df=deflatedCenterJet(base,w,H,zero,-1);
      const Np=df?v.Np.map((x,j)=>[Math.max(x[0],df.firstNormal[j][0]),Math.min(x[1],df.firstNormal[j][1])]):v.Np;
      if(Np.some(a=>a[0]>a[1]))throw Error('disjoint normal jets');
      const dd=normalAcceleration(base,H,w),nX=dot(Np,v.T),speed=root(dot(v.T,v.T));
      if(nX[0]*nX[1]<=0) throw Error('normal-curvature sign');
      const sign=nX[0]>0?1:-1;
      const T=v.T.map(z=>div(z,speed)),tilt=div(mul(dot(Np,v.D),speed),nX),D=v.D.map((x,j)=>sub(x,mul(tilt,T[j]))), lr=div(dot(dd,D),nX);
      maximumSlope=Math.max(maximumSlope,-tilt[0],tilt[1]);
      const sw=trig(w,false),cw=trig(w,true),uh=trig(scale(w,.5),false),vh=trig(scale(w,.5),true),c2=trig(scale(w,2),true),s2=trig(scale(w,2),false);
      const uh2=sq(uh),u5=mul(uh,sq(uh2)),u6=mul(uh2,sq(uh2)),u7=mul(uh,u6),ch2=sq(vh);
      const a1=Q(cfg.L1,2000),a7=Q(7*cfg.L7,2000),ac=Q(cfg.LC,1000),as=Q(2*cfg.LS,1000);
      const lp=add(add(mul(a1,vh),mul(a7,mul(vh,u6))),add(mul(ac,sub(mul(vh,cw),scale(mul(uh,sw),.5))),mul(as,c2)));
      const lpp=add(add(scale(mul(a1,uh),-.5),mul(a7,sub(scale(mul(ch2,u5),3),scale(u7,.5)))),add(mul(ac,sub(scale(mul(vh,sw),-1.25),mul(uh,cw))),scale(mul(as,s2),-2)));
      const a=mul(d.j,lp),b=root(d.K),ap=add(mul(d.jp,lp),mul(d.j,lpp)),bp=div(d.Kp,scale(b,2));
      const kg=add(div(sub(mul(b,ap),mul(a,bp)),mul(sq(speed),speed)),div(mul(a,d.jp),mul(mul(speed,b),d.j)));
      const az=mul(H.om,add(lp,v.up)), ph=add(phase,mul([0,dt[1]],az)), rot={c:trig(ph,true),s:trig(ph,false)};
      phase=add(phase,mul(dt,az));
      const dD=T.map((x,j)=>scale(mul(speed,add(mul(lr,x),mul(mul(tilt,kg),D[j]))),-1));
      const nu=shifts(Np.map(x=>scale(x,sign)),rot);
      const cv=[zero,scale(depth,direction)].map(vv=>shifts(v.T.map((x,j)=>sub(add(x,mul(vv,dD[j])),mul(radius,scale(Np[j],sign)))),rot));
      rows.push({nu,cv});
    }
    for(let i=0;i<rows.length;i++)for(let j=0;j<rows.length;j++)for(const C of rows[i].cv)minMargin[i][j]=Math.min(minMargin[i][j],dot(C,rows[j].nu)[0]);
  }
  return {first,last,direction,F,count,minMargin,maximumSlope};
}

function verify() {
  const {base,cfg}=certifiedBase(),{Q}=base.g;
  const records=[];
  const cases=[[448,474,1,30,89],[496,519,1,30,89],[496,522,-1,30,89],[486,526,-1,16,88],[504,514,-1,16,88],[480,515,1,12,88],[488,526,1,12,88]];
  for (const [first,last,direction,depth,radius] of cases) {
    const result=priceSupport(base,cfg,first,last,direction,Q(depth,100),Q(radius,100));
    const minimum=Math.min(...result.minMargin.flat());
    if (!(minimum>0)) throw Error('a supporting-plane comparison failed');
    records.push({first,last,direction,generatorDepth:depth/100,radius:radius/100,
                  pitchCount:result.count,orderedLatitudePairs:(last-first)**2,
                  maximumSlope:result.maximumSlope,minimum});
  }
  const range=[[504,514]];
  return {records,length:lengthOfTransverseStrips(base,cfg,range)[0].length,
          maximumBoundaryCurvature:boundaryTurning(base,cfg,768*16,range)[0]};
}
if (require.main===module) console.log(JSON.stringify(verify(),null,2));
module.exports={priceSupport,verify};
