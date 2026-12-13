'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');

function verify(steps=384,cells=192) {
 const {base,cfg}=certifiedBase(), {I,Q,pi,one,zero,sq,trig,add,sub,mul,div,neg,scale,root}=base.g;
 const bank=[[160,179,-1],[324,350,1]];
 const summaries=bank.map(([left,right,sign])=>({left,right,sign,depth:Infinity,minQ:Infinity,derivative:[Infinity,-Infinity],slope:[Infinity,-Infinity],ends:[[Infinity,-Infinity],[Infinity,-Infinity]],bad:0}));
 for(let k=0;k<steps;k++){
   const h=[Q(-245*steps+1802*k,1000*steps)[0],Q(-245*steps+1802*(k+1),1000*steps)[1]];
   const a=base.analytic.extrema(I(Math.max(0,h[0],-h[1]))),b=base.analytic.extrema(I(Math.max(-h[0],h[1]))),om=[a.omega[0],b.omega[1]],peak=[b.peak[0],a.peak[1]];
   for(const rec of summaries){
     const {left,right,sign}=rec,wid=mul(pi,Q(right-left,100*cells)),Vs=[];
     for(let n=-1;n<=cells;n++){
       const w=mul(pi,[Q(left*cells+(right-left)*Math.max(0,n),100*cells)[0],Q(left*cells+(right-left)*Math.min(cells,n+1),100*cells)[1]]),g=base.analytic.evaluate(w);
       const a=div(g.Kp,scale(g.K,2)),ap=sub(div(g.Kpp,scale(g.K,2)),scale(sq(a),2)),j1=div(g.jp,g.j),s=div(sub(g.jpp,mul(g.jp,a)),mul(g.j,g.K));
       const sp=sub(div(sub(sub(g.jppp,mul(g.jpp,a)),mul(g.jp,ap)),mul(g.j,g.K)),mul(s,add(j1,scale(a,2))));
       const m=div(mul(om,h),sq(g.j)),u=div(sq(g.jp),g.K);
       const q2=sub(div(sub(sq(om),u),sq(g.j)),sq(m)); 
       if(s[0]<=0||q2[0]<=0){rec.bad++;break;}
       const sg=trig(scale(sub(w,peak),.5),false);if(scale(sg,-sign)[0]<=0)throw Error('normal branch');
       const q=scale(root(q2),sign),rt=root(s),z=div(sub(rt,m),q),mp=scale(mul(j1,m),-2),up=scale(mul(mul(g.jp,g.j),s),2);
       const qp=div(add(neg(div(up,sq(g.j))),scale(mul(j1,sub(sq(m),q2)),2)),scale(q,2));
       const zp=div(sub(sub(div(sp,scale(rt,2)),mp),mul(z,qp)),q),factor=div(root(g.K),g.j);
       const sh=trig(scale(w,.5),false),ch=trig(scale(w,.5),true),ss=trig(w,false),cs=trig(w,true),s2=trig(scale(w,2),false),c2=trig(scale(w,2),true);
       const sh2=sq(sh),sh5=mul(sh,sq(sh2)),sh6=mul(sh2,sq(sh2)),sh7=mul(sh,sh6),a1=Q(cfg.L1,2000),a7=Q(7*cfg.L7,2000),ac=Q(cfg.LC,1000),as=Q(2*cfg.LS,1000);
       const lp=add(add(mul(a1,ch),mul(a7,mul(ch,sh6))),add(mul(ac,sub(mul(ch,cs),scale(mul(sh,ss),.5))),mul(as,c2)));
       const lpp=add(add(scale(mul(a1,sh),-.5),mul(a7,sub(scale(mul(sq(ch),sh5),3),scale(sh7,.5)))),add(mul(ac,sub(scale(mul(ch,ss),-1.25),mul(sh,cs))),scale(mul(as,s2),-2)));
       const v=sub(mul(factor,z),lp),der=sub(mul(factor,add(zp,mul(sub(a,j1),z))),lpp);
       if(n<0||n===cells){const end=rec.ends[n<0?0:1];end[0]=Math.min(end[0],v[0]);end[1]=Math.max(end[1],v[1]);continue;}
       Vs.push(scale(mul(v,wid),-sign));rec.minQ=Math.min(rec.minQ,Math.min(Math.abs(q[0]),Math.abs(q[1])));
       rec.derivative=[Math.min(rec.derivative[0],der[0]),Math.max(rec.derivative[1],der[1])];rec.slope=[Math.min(rec.slope[0],v[0]),Math.max(rec.slope[1],v[1])];
     }
     if(Vs.length!==cells)continue;
     const head=[zero],tail=[zero];for(let i=0;i<cells;i++){head.push(add(head[i],Vs[i]));tail.push(sub(tail[i],Vs[cells-1-i]));}
     let best=0;for(let i=0;i<=cells;i++)best=Math.max(best,Math.min(head[i][0],tail[cells-i][0]));
     rec.depth=Math.min(rec.depth,best);
   }
 }
 return summaries;
}
if(require.main===module){const v=verify();console.log(JSON.stringify(v,null,2));if(v.some(r=>r.bad||r.depth<=0)||v[0].derivative[1]>=0||v[1].derivative[0]<=0||
  v[0].ends[0][0]<=.08024||v[0].ends[1][1]>=-.05857||v[1].ends[0][1]>=-.07265||v[1].ends[1][0]<=.37186)throw Error('unresolved characteristic arc');}
module.exports={verify};