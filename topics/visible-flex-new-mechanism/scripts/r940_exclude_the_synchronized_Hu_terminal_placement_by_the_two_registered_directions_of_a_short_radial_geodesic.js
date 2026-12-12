'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const {knots}=require('./r940_enclose_the_full_Hu_opening_with_a_synchronized_axis_roll_and_two_real_translations.js');
function certifyHuRadialEndpointGate(g,profile,knots){
 const {I,Q,k,one,zero,add,sub,mul,div,sq,scale,neg,root}=g,N=4000;
 const {J,C,B,W,sn,du,lowAngle,trig}=profile(g,N,8,10,86,true),data=profile(g,N,8,10,46,false),c0=data.c0,s=Q(35,100),p=Q(4,5),p2=sq(p),d=mul(k,Q(7,25)),D=add(one,sub(div(mul(C,c0),d),scale(sq(c0),2))),omega=mul(k,root(D));
 const par=knots.find(a=>a[0]===80)[1].map(v=>Q(v,100000)),[A,yc,roll,slide]=par,ca=trig(A,true),sa=trig(A,false);
 const iB=88*N/100,iBack=865*N/1000,uA=Q(35,1000),half=Q(32,1000);
 const shift=mul(Q(65,1000),mul(Q(4,10),B)),allNear=lowAngle(div(add(Q(589,10000),shift),W)),cosNear=trig(allNear,true);
 const oldMaxJ=J[N][1];if(oldMaxJ>=2.83)throw Error('radius over 2.83');
 const outDot=(a,b)=>a.reduce((z,v,i)=>add(z,mul(v,b[i])),zero);
 function point(index){let Z=zero,V=zero;
  const h=(j,sn)=>neg(root(sub(sub(one,div(p2,sq(j))),div(sq(sn),D))));
  for(let i=index;i<N;i++){const j=[J[i][0],J[i+1][1]],zp=h(j,sn[i]);Z=sub(Z,mul(du,zp));V=add(V,div(mul(mul(mul(p,omega),zp),du),sub(sq(j),p2)));}
  const zf=h(J[N],zero);Z=sub(Z,mul(half,zf));V=add(V,div(mul(mul(mul(p,omega),zf),half),sub(sq(J[N]),p2)));
  const r=div(root(sub(sq(J[index]),p2)),omega),q=add(add(mul(omega,s),V),roll),u=mul(r,trig(q,false)),v=neg(mul(r,trig(q,true))),w=add(add(Z,mul(p,s)),slide);
  return {q,X:[add(mul(ca,u),mul(sa,w)),add(yc,v),add(neg(mul(sa,u)),mul(ca,w))]};
 }
 const Bp=point(iB),Bp0=point(iBack),near=[s,zero,add(half,mul(uA,[cosNear[0],1]))],chord=Bp.X.map((v,i)=>sub(v,near[i])),length=root(chord.reduce((z,v)=>add(z,sq(v)),zero)),dir=chord.map(v=>div(v,length));
 const hB=mul(Q(15,1000),B),hA=Q(2,100),qrange=[Math.min(Bp.q[0],Bp0.q[0]),Math.max(Bp.q[1],Bp0.q[1])],jj=[J[iBack][0],J[iB][1]],si=[Math.min(...sn.slice(iBack,iB).map(x=>x[0])),Math.max(...sn.slice(iBack,iB).map(x=>x[1]))],rootJ=root(sub(sq(jj),p2)),rf=div(rootJ,omega),rp=div(mul(mul(jj,k),si),mul(omega,rootJ)),zp=neg(root(sub(sub(one,div(p2,sq(jj))),div(sq(si),D)))),vp=div(neg(mul(mul(p,omega),zp)),sub(sq(jj),p2));
 const sc=trig(qrange,false),cc=trig(qrange,true),u=add(mul(rp,sc),mul(mul(rf,cc),vp)),v=add(neg(mul(rp,cc)),mul(mul(rf,sc),vp)),velocity=[add(mul(ca,u),mul(sa,zp)),v,sub(mul(ca,zp),mul(sa,u))];
 const L0=sub(mul(Q(88,100),B),uA),eps=Q(1,1000000),b=root(div(add(one,eps),sub(one,eps))),a=div(one,b),delta=mul(sub(div(b,a),one),L0),r=Q(4,25);
 function endpointError(h){const h2=div(h,a),mt=sub(h2,h),dy=add(delta,mt),ds=root(scale(mul(h2,delta),2));return add(div(h,scale(r,2)),div(mul(b,root(add(sq(mul(I(2.83),ds)),sq(dy)))),h));}
 if(div(b,a)[1]>=1.00001||Math.min(cosNear[0],.999)*.0049<.0048)throw Error('buffer'); 
 const ca0=add(dir[2],endpointError(hA)),ca1=add(outDot(velocity,dir),endpointError(hB)),angle0=Q(24,10),angle1=Q(143,100);
 if(ca0[1]>=trig(angle0,true)[0]||ca1[1]>=trig(angle1,true)[0]||length[0]<=mul(r,add(angle0,angle1))[1])throw Error('endpoint angle gate '+[ca0,ca1,length]);
 const required=add(length,mul(r,sub(add(angle0,angle1),add(trig(angle0,false),trig(angle1,false))))),allowed=mul(b,L0);
 if(required[0]<=allowed[1])throw Error('remaining length margin');
 return {initialLengthUpper:L0[1],maximumNewLength:allowed[1],chord:length,materialToWorldEndpointErrors:[endpointError(hA),endpointError(hB)],cosineUpperAtEnds:[ca0[1],ca1[1]],neededLengthLower:required[0],gap:sub(required,allowed)[0]};
}
module.exports=certifyHuRadialEndpointGate;
if(require.main===module)console.log(JSON.stringify(certifyHuRadialEndpointGate(geometry(100,0,true),profile,knots)));
