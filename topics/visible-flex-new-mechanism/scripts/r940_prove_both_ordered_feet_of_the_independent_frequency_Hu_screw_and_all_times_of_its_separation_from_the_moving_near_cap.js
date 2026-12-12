'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function certifyHuFreeFrequencySeparation(g,profile,nt=96,ns=80){
 const {I,Q,k,one,zero,pi,add,sub,mul,div,sq,scale,neg,root,expneg}=g,N=4000;
 const {J,Jedge,B,W,lowAngle,trig}=profile(g,N,4,10,97,true),j=J[N],x0=div(sub(one,j),k),h=Q(2,5*ns);
 const u=Q(589,10000),delta=mul(u,lowAngle(div(add(u,mul(Q(65,1000),mul(Q(4,10),B))),W))),pad=[-delta[1],delta[1]];
 const fmax=mul(Q(31,500),mul(root(div(mul(k,I(6435)),mul(Q(7,25),sq(sq(sq(W)))))),mul(sq(sq(u)),u)));
 const hup=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 const radius=(x,y)=>root(add(sq(x),sq(y)))[1],ex=[[],[]];for(let sign=0;sign<2;sign++)for(let i=0;i<=ns;i++){const a=expneg(scale(h,6*i));ex[sign].push(sign?a:div(one,a));}
 let least=1,site=null;const rows=[];
 for(let e=0;e<=nt;e++){
  const t=e===nt?one:[Q(e,nt)[0],Q(e+1,nt)[1]],p=mul(Q(2,5),t),om=add(k,mul(sub(Q(12,5),k),t)),shift=add(mul(Q(22,100),t),mul(Q(11,100),trig(mul(pi,t),false)));
  const mid=div(root(sub(sq(j),sq(p))),om),outer=div(root(sub(sq(Jedge),sq(p))),om),O=sub(add(x0,mid),shift);
  let near=0;if(e===nt){near=radius(I(-.459,.459),sub([-fmax[1],fmax[1]],O));}
  else for(let sign=0;sign<2;sign++){let angle=zero,x=zero,y=zero;
   for(let i=0;i<ns;i++){const E=hup(ex[sign][i],ex[sign][i+1]),den=add(one,mul(t,sub(E,one))),curv=div(mul(k,sub(one,t)),den),a=add(angle,mul(h,curv)),theta=hup(angle,a);
    const xx=add(x,mul(h,trig(theta,true))),yy=add(y,mul(h,trig(theta,false)));near=Math.max(near,radius(add(hup(x,xx),pad),sub(add(hup(y,yy),pad),O)));x=xx;y=yy;angle=a;}}
  const length=sub(outer,I(near))[0];if(length<least){least=length;site=[e,t,outer,O,near];}rows.push(length);
 }return {least,site,rows};
}
function certifyHuFreeFrequencyTube(g,profile){
 const {I,Q,k,one,zero,add,sub,mul,div,sq,scale,neg,root}=g,N=4000;
 const {J,Jedge,lowAngle,B,W}=profile(g,N,4,10,97,true),j=[Jedge[0],J[N][1]];
 const abs=q=>Math.max(-q[0],q[1]),even=q=>[-abs(q),abs(q)],p=[0,Q(2,5)[1]],om=[Q(12,5)[0],k[1]];
 const h=div(p,om),D=root(sub(sq(j),sq(p))),r=div(D,om),ang=lowAngle(Q(1,10));
 const jv=even(mul(k,ang)),curv=div(mul(I(16384),sq(sq(sq(Q(1,10))))),Q(7,25));
 const jvv=even(mul(k,curv)),rv=div(mul(j,jv),mul(om,D)),rvv=sub(div(mul(j,jvv),mul(om,D)),div(mul(sq(p),sq(jv)),mul(mul(om,D),sq(D))));
 const zz=neg(root(sub(sub(one,div(sq(p),sq(j))),sq(div(jv,om))))),zzv=div(sub(div(mul(jv,jvv),sq(om)),div(mul(sq(p),jv),mul(j,sq(j)))),neg(zz));
 const aa=neg(div(mul(h,zz),sq(r))),aav=neg(mul(h,sub(div(zzv,sq(r)),div(mul(scale(zz,2),rv),mul(sq(r),r)))));
 const wv=sub(zz,mul(h,aa)),wvv=sub(zzv,mul(h,aav)),f1=div(neg(rv),neg(wv)),f2=div(sub(rvv,mul(f1,wvv)),sq(wv));
 const c=div(mul(h,f1),r),d=neg(f1),cx=sub(div(mul(h,f2),r),div(mul(c,f1),r)),dx=neg(f2);
 const E=root(add(one,add(sq(c),sq(d)))),nr=div(one,E),na=div(c,E),nz=div(d,E),ed=div(add(mul(c,cx),mul(d,dx)),E);
 const nrw=neg(div(ed,sq(E))),naw=div(sub(cx,mul(na,ed)),E),nzw=div(sub(dx,mul(nz,ed)),E);
 const lambda=even(Q(270259,1000000)),U=add(r,mul(lambda,nr)),V=mul(lambda,na),uw=add(f1,mul(lambda,nrw)),vw=mul(lambda,naw),rr=root(add(sq(U),sq(V)));
 const r_w=div(add(mul(U,uw),mul(V,vw)),rr),r_l=div(add(mul(U,nr),mul(V,na)),rr);
 const a_w=div(sub(mul(U,vw),mul(V,uw)),sq(rr)),a_l=div(sub(mul(U,na),mul(V,nr)),sq(rr));
 const w_w=sub(add(one,mul(lambda,nzw)),mul(h,a_w)),w_l=sub(nz,mul(h,a_l));
 const det=sub(mul(I(r_l[0]),I(w_w[0])),mul(I(abs(r_w)),I(abs(w_l))));
 const psilength=add(add(mul(Q(4,5),om),mul(add(mul(Q(6,100),B),Q(64,1000)),I(abs(aa)))),scale(div(I(abs(V)),I(U[0])),2));
 if(U[0]<=0||r_l[0]<=0||w_w[0]<=0||det[0]<=0||psilength[1]>=6)throw Error('the open helical tube fails its injectivity bounds');
 const chordThreshold=Q(86,100),halfThreshold=div(chordThreshold,I(2)),radialFloor=sub(I(r[0]),halfThreshold),slope=I(abs(f1)),second=I(abs(f2));
 const hessian=add(div(one,radialFloor),add(mul(second,add(one,sq(div(h,radialFloor)))),div(mul(slope,h),sq(radialFloor))));
 const close=mul(Q(270259,1000000),hessian),distant=div(Q(540518,1000000),chordThreshold);
 if(psilength[1]>=g.pi[0]||radialFloor[0]<=0||close[1]>=1||distant[1]>=1)throw Error('the two ordered chord bound failed');
 return {nearChordAndFocalRatio:close[1],distantPairRatio:distant[1],J:j,Jprime:jv,Jsecond:jvv,radius:r,frequency:om,freeHelicalGradient:f1,freeHelicalHessian:f2,
 radialInNormal:r_l,radialInAxial:r_w,axialInAxial:w_w,axialInNormal:w_l,positiveSeparationDeterminant:det,fullLiftedAngleUpper:psilength[1]};
}
module.exports={certifyHuFreeFrequencySeparation,certifyHuFreeFrequencyTube};
if(require.main===module){const g=geometry(100,0,true);console.log(JSON.stringify({separation:certifyHuFreeFrequencySeparation(g,profile,144,96),screw:certifyHuFreeFrequencyTube(g,profile)}));}
