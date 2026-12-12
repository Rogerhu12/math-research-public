'use strict';
const source=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function certifyIndependentHuCylinders(g,profileTool){
 const {I,Q,one,zero,k,add,sub,mul,div,scale,sq,root}=g;
 const {C,Jedge,B,W,lowAngle,trig}=profileTool(g,4000,8,10,86,true);
 const a=Q(7,25),d=mul(k,a),p=Q(4,5),p2=sq(p),c=Q(123,1000),j=sub(C,mul(d,c));
 const F=sub(mul(mul(c,j),sub(sq(j),p2)),mul(mul(d,p2),sub(one,sq(c))));
 if(F[0]<=0||sub(C,scale(mul(d,c),4))[0]<=0||sub(sq(j),p2)[0]<=0)throw Error('uniform root range');
 const D=add(one,div(mul(C,c),d)),omega=mul(k,root(D)),farInitial=div(Jedge,k),farAll=div(root(sub(sq(Jedge),p2)),omega);
 const u=Q(589,10000),y0=Q(14,125),half=Q(32,1000),R=Q(270259,1e6);
 const shifted=add(u,mul(Q(65,1000),mul(Q(4,10),B))),theta=lowAngle(div(shifted,W));
 if(theta[1]>.05)throw Error('initial shoulder angle large');
 const q=mul(u,theta),z=add(u,half),end=mul(Q(2,5),k);
 const x=add(div(trig(end,false),k),q),maxy=div(sub(one,trig(end,true)),k);
 const distY=add(I(Math.max(y0[1],sub(maxy,y0)[1])),q);
 const ball=root(add(add(sq(x),sq(z)),sq(distY)));
 const initial=add(div(one,k),q),M=I(Math.max(ball[1],initial[1]));
 // In the terminal family planar height is at most f(0)*r^5. The second
 // projected horizontal coordinate is obtained with speed <=1 in arclength.
 const alpha=div(root(div(mul(k,I(6435)),mul(a,sq(sq(sq(W)))))),I(5));
 const fmax=mul(Q(31,100),alpha),terminalHeight=mul(fmax,mul(sq(sq(u)),u));
 const fixedY=I(Math.max(distY[1],add(y0,terminalHeight)[1])),horizontal=root(add(sq(z),sq(fixedY)));
 const first=sub(farInitial,M),other=sub(farAll,horizontal),twice=scale(R,2);
 if(first[0]<=twice[1]||other[0]<=twice[1])throw Error('cross-piece separation not established');
 return {C,Jedge,rootSign:F,farInitial,farAll,theta,q,ball,initial,horizontal,terminalHeight,separationDuringReposition:first,separationDuringOpening:other,diameterOfNormalBall:twice};
}
module.exports=certifyIndependentHuCylinders;
if(require.main===module)console.log(JSON.stringify(certifyIndependentHuCylinders(source(100,0,true),profile)));
