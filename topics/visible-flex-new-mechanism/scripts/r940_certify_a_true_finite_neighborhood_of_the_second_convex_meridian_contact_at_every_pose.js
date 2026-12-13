'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
function verify(widthDenominator=256){
 const {base,cfg}=certifiedBase(),g=base.g,{Q,one,pi,mul,div,scale,add,sub,sq,root,trig}=g,R=Q(87,100),sine=trig(div(pi,Q(60,1)),false),cosine=trig(div(pi,Q(60,1)),true),w=mul(pi,Q(11,6));
 const dot=(x,y)=>x.map((a,i)=>mul(a,y[i])).reduce(add),norm2=x=>x.map(sq).reduce(add),cross=(x,y)=>x.map((_,j)=>sub(mul(x[(j+1)%3],y[(j+2)%3]),mul(x[(j+2)%3],y[(j+1)%3]))),vadd=(v,z,eps)=>v.map((x,j)=>add(x,mul(eps,z[j])));
 let lower=Infinity,upper=0,visits=0,leaves=0,along=0,down=0;const ww=Q(1,widthDenominator),dW=[-ww[1],ww[1]];
 function check(h,l){visits++;const lo=Math.max(0,h[0],-h[1]),hi=Math.max(Math.abs(h[0]),Math.abs(h[1])),a=base.analytic.extrema(g.I(lo)),b=base.analytic.extrema(g.I(hi)),H={h,h2:sq(h),om:[a.omega[0],b.omega[1]],peak:[b.peak[0],a.peak[1]]};
 const f=localTongueFrame(base,cfg,H,w),minus=vadd(f.T,f.Np,scale(R,-1)),den=root(norm2(minus));
 if(den[0]>0){const V=minus.map(x=>div(x,den)),U=cross(V,f.n),e=U.map((x,j)=>sub(mul(cosine,x),mul(sine,V[j]))),A=sub(norm2(f.T),mul(sq(R),norm2(f.Np))),di=add(A,one);
 const hh=(x,y)=>x.map((a,j)=>[Math.min(a[0],y[j][0]),Math.max(a[1],y[j][1])]);
 let T=null,M=null;
 for(let ii=0;ii<32;ii++){const subW=add(w,mul(ww,[Q(-32+2*ii,32)[0],Q(-30+2*ii,32)[1]])),ff=localTongueFrame(base,cfg,H,subW);
 const ph=mul(dW,[-2,2]),c=trig(ph,true),s=trig(ph,false),rot=v=>[sub(mul(c,v[0]),mul(s,v[1])),add(mul(s,v[0]),mul(c,v[1])),v[2]];
 const speed=div(ff.T[1],ff.r);if(speed[0]<-2||speed[1]>2)throw Error('azimuth derivative invariant');
 const X=rot(ff.T),Y=rot(ff.Np);T=T?hh(T,X):X;M=M?hh(M,Y):Y;}
 const ss=dot(T,M),err=mul(R,sub(g.I(ss[1]),g.I(ss[0]))),cost=sub(sub(norm2(T),mul(sq(R),norm2(M))),err);const Tminus=vadd(T,M,scale(R,-1)),Tplus=vadd(T,M,R),near=Math.max(sq(dot(e,Tplus))[1],sq(dot(e,Tminus))[1]),dd=sub(cost,g.I(near));
 const lateral=mul(ww,root([0,near]))[1],normal=mul(ww,root([0,Math.max(sq(dot(f.n,Tminus))[1],sq(dot(f.n,Tplus))[1])]))[1];
 if(dd[0]>.04&&di[1]<1.6&&lateral<.0149&&normal<.025){lower=Math.min(lower,dd[0]);upper=Math.max(upper,di[1]);along=Math.max(along,lateral);down=Math.max(down,normal);leaves++;return;}}
 if(l>=20)throw Error('unresolved contact frame '+h);const mid=(h[0]+h[1])/2;check([h[0],mid],l+1);check([mid,h[1]],l+1);}
 check([Q(-245,1000)[0],Q(1557,1000)[1]],0);
 return {station:[88,192],degrees:3,widthDenominator,along,down,visits,leaves,minimumDeterminant:lower,maximumTrace:upper};
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={verify};