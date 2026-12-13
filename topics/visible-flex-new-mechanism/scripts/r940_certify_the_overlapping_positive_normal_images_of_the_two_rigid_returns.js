'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
function evaluateLoads(base) {
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,root,scale,trig}=base.g;
 const deg=(v)=>div(mul(pi,I(v)),I(180)),sin=(x)=>trig(x,false),cos=(x)=>trig(x,true);
 const T=Q(198,100),t=div(sq(T),I(10)),rem=I(0,1.e-12);
 let H=one,G=div(T,I(10)),a=H,b=G;
 for(let i=1;i<=6;i++){
   a=div(mul(a,t),I(2*i*(2*i-1)));b=div(mul(b,t),I(2*i*(2*i+1)));
   H=add(H,a);G=add(G,b);
 }
 H=add(H,rem);G=add(G,rem);
 const rad=div(H,root(sub(one,sq(G)))),width=deg(202),q=div(pi,I(2)),cap=deg(170);
 const Nextra=mul(sub(scale(pi,2),width),sub(one,sin(deg(87))));
 const Pextra=mul(sub(scale(pi,2),cap),sub(one,sin(deg(84))));
 const neck=mul(width,scale(G,10));
 const ncap=add(mul(width,add(one,G)),Nextra);
 const bend=mul(q,add(scale(deg(150),2),sub(cos(deg(230)),cos(deg(80)))));
 const pcap=add(cap,Pextra);
 const area=[neck,mul(ncap,sq(rad)),bend,pcap].reduce(add,zero);
 const gplus=[ncap,mul(q,add(one,cos(deg(230)))),pcap].reduce(add,zero);
 const gminus=add(div(neck,I(10)),mul(q,add(one,cos(deg(80)))));
 const A=deg(59),B=deg(238),ca=cos(A),sa=sin(A),cb=cos(B),sb=sin(B);
 const cones=[zero,zero];let cells=[0,0];
 for(let sheet=0;sheet<2;sheet++){
   const from=sheet?180:84,to=sheet?230:254;
   for(let i=from*2;i<to*2;i++){
     const l=deg(i/2),r=deg((i+1)/2),x=[l[0],r[1]],sx=sin(x),cx=cos(x);
     for(let j=0;j<180;j++){
       const v=deg(j/2),w=deg((j+1)/2),y=[v[0],w[1]],sy=sin(y),cy=cos(y);
       const [e,n,z]=sheet?[neg(mul(sx,sy)),cx,mul(sx,cy)]:[neg(mul(sx,cy)),mul(cx,cy),sy];
       if(e[1]>=G[0]||sub(mul(ca,z),mul(sa,n))[0]<=0||sub(mul(sb,n),mul(cb,z))[0]<=0)continue;
       const mass=sheet?mul(sub(cos(r),cos(l)),sub(w,v)):mul(sub(r,l),sub(sin(w),sin(v)));
       cones[sheet]=add(cones[sheet],mass);cells[sheet]++;
     }
   }
 }
 const overlap=add(...cones);
 const necessary=add(scale(pi,4),overlap);
 return {area,positive:gplus,negative:gminus,overlap,overlapCells:cells,coneIntegrals:cones,
   outsideNegative:sub(necessary,gminus),outsidePositive:sub(necessary,gplus),
   outsideArea:mul(sq(Q(87,100)),sub(scale(necessary,2),add(gplus,gminus)))};
}
if(require.main===module){
 const result=evaluateLoads(certifiedBase().base);
 console.log(JSON.stringify(result,null,2));
 if(result.area[0]<=23.84||result.overlap[0]<=2.16277||result.outsideArea[0]<=14.418)throw Error('Normal measure budget failed');
}
module.exports={evaluateLoads};
