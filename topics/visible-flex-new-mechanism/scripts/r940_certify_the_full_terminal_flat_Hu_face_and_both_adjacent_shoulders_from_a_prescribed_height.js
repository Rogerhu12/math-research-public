'use strict';
const actualMeridian = require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
function certifyHuTerminalHeight(geometry, radialCells=256, traceCells=32, widthNumerator=65, amplitudeFamily=false, widthDenominator=1000) {
 const {I,Q,one,zero,add,sub,mul,div,root,expneg,sq,scale,neg,k,R,W,powers,data}=geometry;
 const width=Q(widthNumerator,widthDenominator), dv=div(width,I(radialCells));
 const a0=div(scale(k,6435),mul(Q(28,100),powers(W,8)[8]));
 const alpha=div(root(a0),I(5)), maxHeight=mul(Q(31,100),alpha);
 const beta=div(mul(Q(5,4),sq(alpha)),maxHeight);
 const mag=x=>I(Math.max(Math.abs(x[0]),Math.abs(x[1])));
 const jetMul=(a,b)=>[mul(a[0],b[0]),add(mul(a[1],b[0]),mul(a[0],b[1])),add(add(mul(a[2],b[0]),scale(mul(a[1],b[1]),2)),mul(a[0],b[2]))];
 const jetScale=(a,x)=>a.map(z=>mul(z,x)),jetSub=(a,b)=>a.map((x,i)=>sub(x,b[i]));
 const jetOne=[one,zero,zero];
 function jetSqrt(a){
  const v=root(a[0]),d=div(Q(1,2),v),dd=neg(div(Q(1,4),mul(v,sq(v))));
  return [v,mul(d,a[1]),add(mul(dd,sq(a[1])),mul(d,a[2]))];
 }
 function jetInv(a){
  const v=div(one,a[0]),d=neg(sq(v)),dd=scale(mul(v,sq(v)),2);
  return [v,mul(d,a[1]),add(mul(dd,sq(a[1])),mul(d,a[2]))];
 }
 let J=one,rho=zero;const rows=[];
 for(let j=0;j<radialCells;j++){
  const vl=mul(I(j),dv),vr=mul(I(j+1),dv),z=data([Math.max(0,vl[0]),vr[1]],vr[1]<.007);
  const nextJ=add(J,mul(z.Jv,dv)),dR=mul(z.H,dv),nextR=add(rho,dR);
  const Jbin=add(J,mul([0,dv[1]],z.Jv)),r=[Math.max(0,rho[0]),nextR[1]];
  const hExp=expneg(scale(r,5)),rr=powers(r,5);
  const h=mul(hExp,rr[5]),hp=mul(hExp,sub(scale(rr[4],5),scale(rr[5],5)));
  const hpp=mul(hExp,add(sub(scale(rr[3],20),scale(rr[4],50)),scale(rr[5],25)));
  rows.push({J:Jbin,jp:z.jp,jpp:z.jpp,r,dR,h,hp,hpp});
  J=nextJ;rho=nextR;
 }
 let metric=0,maxHess=0,maxJac=0,maxCurvature=0,nuLower=1;
 for(let i=0;i<traceCells;i++){
  const x=[Math.max(0,Q(i,traceCells)[0]),Math.min(1,Q(i+1,traceCells)[1])],xx=powers(x,5);
  // The two signs of f' are related by reflection in s. Magnitudes of the s derivatives are identical.
  const f=mul(maxHeight,xx[2]),fp=mul(alpha,root(sub(one,xx[5]))),fpp=neg(mul(beta,xx[3]));
  const fppp=neg(mul(div(mul(Q(3,2),beta),maxHeight),mul(x,fp)));
  const lambda=amplitudeFamily?I(0,1):one;
  const fj=[f,fp,fpp].map(z=>mul(z,lambda)),df=[fp,fpp,fppp].map(z=>mul(z,lambda));let integralK=zero,defect=zero,angle=[zero,zero,zero],P1=zero,P2=zero;
  for(const {J,jp,jpp,dR,h,hp,hpp} of rows){
   const hr=jetScale(fj,hp),hs=jetScale(df,h),hrr=jetScale(fj,hpp),c2=jetSub(jetOne,jetMul(hr,hr));
   const nu2=jetSub(c2,jetScale(jetMul(hs,hs),div(one,sq(J))));
   const c=jetSqrt(c2),nu=jetSqrt(nu2),rot=jetScale(jetMul(jetMul(hs,hrr),jetInv(jetMul(nu,c2))),div(one,J));
   nuLower=Math.min(nuLower,nu[0][0]);
   const hss=add(mul(fpp,h),mul(mul(J,jp),hr[0])),hsr=sub(mul(fp,hp),div(mul(jp,hs[0]),J));
   const gap=mul(J,jpp),fullHr=mul(f,hp),fullHs=mul(fp,h),fullNu=sub(sub(one,sq(fullHr)),div(sq(fullHs),sq(J)));
   const fullHss=add(mul(fpp,h),mul(mul(J,jp),fullHr)),fullHsr=sub(mul(fp,hp),div(mul(jp,fullHs),J));
   const fullResidual=mag(add(sub(mul(fullHss,mul(f,hpp)),sq(fullHsr)),mul(gap,fullNu)));
   const numerator=amplitudeFamily?I(Math.max(mag(gap)[1],fullResidual[1])):fullResidual;
   const kArea=div(numerator,mul(J,mul(nu[0],nu2[0])));
   defect=add(defect,add(mul(dR,integralK),mul(Q(1,2),mul(sq(dR),kArea))));integralK=add(integralK,mul(dR,kArea));
   const D=div(defect,J);metric=Math.max(metric,mul(D,add(I(2),D))[1]);
   angle=angle.map((value,j)=>add(value,mul(dR,mag(rot[j]))));
   const vel1=add(mag(c[1]),mul(mag(c[0]),angle[1]));
   const vel2=add(add(mag(c[2]),scale(mul(mag(c[1]),angle[1]),2)),mul(mag(c[0]),add(angle[2],sq(angle[1]))));
   P1=add(P1,mul(dR,vel1));P2=add(P2,mul(dR,vel2));
   const dP=root(add(sq(P1),sq(add(mag(sub(one,c[0])),angle[0]))));
   const Hss=root(add(sq(P2),sq(mul(fpp,h)))),Hsr=root(add(sq(vel1),sq(mul(fp,hp))));
   const Hrr=root(add(div(sq(hrr[0]),c2[0]),mul(c2[0],sq(rot[0]))));
   const hess=mul(Q(1,2),add(add(Hss,Hrr),root(add(sq(sub(Hss,Hrr)),scale(sq(Hsr),4)))));
   maxJac=Math.max(maxJac,dP[1]);maxHess=Math.max(maxHess,hess[1]);maxCurvature=Math.max(maxCurvature,div(mul(R,hess),sq(sub(one,dP)))[1]);
  }
 }
 const feet=div(mul(R,I(maxHess)),sq(sub(one,I(maxJac))));
 return {widthNumerator,widthDenominator,amplitudeFamily,radialCells,traceCells,arcWidth:rho,J,metric,nuLower,
  horizontalJacobianError:maxJac,worldHessian:maxHess,focalRatioUpper:maxCurvature,allOrderedFootRatioUpper:feet[1]};
}
function huTerminalHeightSweep(base, initial, options={}) {
 const m=4,alpha=Math.sqrt(base.elbow*6435/(.28*(.12*Math.PI)**8))/(m+1);
 const halfLength=.4, maxHeight=.31*alpha, exponent=2.5, radius=.270259;
 const width=options.width??.12, steps=options.steps??192, sides=options.sides??40;
 const scale=options.scale??.1,shape=options.shape??[0,0,0],step=width/steps;
 const initialPoints=Array.from({length:2*steps+1},(_,i)=>initial(base.straight+i*step/2));
 const acceleration=f=>-.5*exponent*alpha**2/maxHeight*(Math.max(0,f)/maxHeight)**(exponent-1);
 function heightTrace(s) {
  let y=maxHeight,yp=0;const n=Math.max(1,Math.ceil(Math.abs(s)*900)),ds=s/n;
  for(let i=0;i<n;i++){
   const a=acceleration(y),b=acceleration(y+ds*yp/2),c=acceleration(y+ds*(yp+ds*a/2)/2);
   const d=acceleration(y+ds*(yp+ds*b/2));
   y+=ds*(yp+2*(yp+ds*a/2)+2*(yp+ds*b/2)+yp+ds*c)/6;
   yp+=ds*(a+2*b+2*c+d)/6;
  }
  if(y<=0)throw Error('terminal trace reaches zero');
  const ypp=acceleration(y);return [y,yp,ypp,(exponent-1)*ypp*yp/y];
 }
 function depth(r) {
  const x=r/scale;
  const [a,b,c]=shape,p=a*x+b*x*x+c*x**3,ep=Math.exp(p);
  const pp=(a+2*b*x+3*c*x*x)/scale,ppp=(2*b+6*c*x)/scale**2;
  return [ep*r**5,ep*(5*r**4+pp*r**5),ep*(20*r**3+10*pp*r**4+(ppp+pp*pp)*r**5)];
 }
 // Scalar two-jets in the longitudinal material coordinate.
 const twice=(f,d,dd,x)=>[f,d*x[1],dd*x[1]**2+d*x[2]];
 const times=(x,y)=>[x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]];
 const scaled=(x,k)=>x.map(v=>v*k),sum=(a,b)=>a.map((x,i)=>x+b[i]),one=[1,0,0];
 function root(x){const z=Math.sqrt(x[0]);return twice(z,.5/z,-.25/z**3,x);}
 function inverse(x){return twice(1/x[0],-1/x[0]**2,2/x[0]**3,x);}
 function interior(row,r,trace) {
  const [y,yp,ypp,yppp]=trace,[h,hp,hpp]=depth(r),f=[y,yp,ypp],df=[yp,ypp,yppp];
  const hr=scaled(f,hp),hs=scaled(df,h),hrr=scaled(f,hpp),C2=sum(one,scaled(times(hr,hr),-1));
  const nu2=sum(C2,scaled(times(hs,hs),-1/row.J**2));
  if(nu2[0]<=0)return null;
  const C=root(C2),nu=root(nu2),thetaR=scaled(times(times(hs,hrr),inverse(times(nu,C2))),1/row.J);
  const hss=h*ypp+row.J*row.jp*hr[0],hsr=hp*yp-row.jp*hs[0]/row.J;
  const defect=Math.abs(hss*hrr[0]-hsr**2+row.J*row.jpp*nu2[0])/(row.J*nu[0]**3);
  return {thetaR,C,nu2,h,hp,hpp,hr,defect};
 }
 function observed(tangent,radial,ss,sr,rr,J){
  const dot=(a,b)=>a.reduce((sum,x,i)=>sum+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  const E=dot(tangent,tangent),G=dot(radial,radial),F=dot(tangent,radial),area2=E*G-F*F;
  const normal=scaled(cross(tangent,radial),1/Math.sqrt(area2)),L=dot(ss,normal),M=dot(sr,normal),N=dot(rr,normal);
  const tr=(L*G-2*F*M+N*E)/area2,det=(L*N-M*M)/area2,e=E/J**2-1,f=F/J,g=G-1;
  return [(Math.abs(e+g)+Math.hypot(e-g,2*f))/2,radius*(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*det)))/2];
 }
 const bands=Array.from({length:steps+1},(_,i)=>({v:i*step,metric:0,focal:0,curvatureIntegralBound:0,flatError:0,minimumVerticalNormal:1}));
 function rhs(state,id,trace){
  const r=state[0],ang=state.slice(1,4),row=initialPoints[id],I=interior(row,r,trace);
  if(!I)return null;
  const cos=twice(Math.cos(ang[0]),-Math.sin(ang[0]),-Math.cos(ang[0]),ang);
  const sin=twice(Math.sin(ang[0]),Math.cos(ang[0]),-Math.sin(ang[0]),ang);
  return scaled([1,...I.thetaR,...times(I.C,cos),...times(I.C,sin),I.defect,state[10]],row.H);
 }
 function shifted(x,k,dt){return x.map((y,i)=>y+dt*k[i]);}
 for(let index=0;index<=sides;index++){
  const s=-halfLength+2*halfLength*index/sides,trace=heightTrace(s),[y,yp,ypp]=trace;
  let X=[0,Math.PI/2,0,0,s,1,0,0,0,0,0,0];
  for(let j=0;j<=steps;j++){
   const row=initialPoints[2*j],r=X[0],I=interior(row,r,trace);
   if(!I){for(let k=j;k<=steps;k++)bands[k].minimumVerticalNormal=0;break;}
   const {C,h,hp,hpp,hr}=I,ct=Math.cos(X[1]),st=Math.sin(X[1]),tv=I.thetaR[0],Cr=-hr[0]*y*hpp/C[0];
   const U=[X[5],X[8],yp*h],V=[C[0]*ct,C[0]*st,y*hp],U2=[X[6],X[9],ypp*h];
   const UV=[C[1]*ct-C[0]*X[2]*st,C[1]*st+C[0]*X[2]*ct,yp*hp];
   const V2=[Cr*ct-C[0]*tv*st,Cr*st+C[0]*tv*ct,y*hpp];
   const result=observed(U,V,U2,UV,V2,row.J),b=bands[j],D=X[11]/row.J;
   b.metric=Math.max(b.metric,result[0]);b.focal=Math.max(b.focal,result[1]);b.curvatureIntegralBound=Math.max(b.curvatureIntegralBound,D*(2+D));
   b.flatError=Math.abs(1/row.J**2-1);b.minimumVerticalNormal=Math.min(b.minimumVerticalNormal,Math.sqrt(I.nu2[0]));b.arc=r;
   if(j===steps)break;
   const a=rhs(X,2*j,trace),bb=rhs(shifted(X,a,step/2),2*j+1,trace);
   const c=bb&&rhs(shifted(X,bb,step/2),2*j+1,trace),d=c&&rhs(shifted(X,c,step),2*j+2,trace);
   if(!d){for(let k=j+1;k<=steps;k++)bands[k].minimumVerticalNormal=0;break;}
   X=X.map((x,i)=>x+step*(a[i]+2*bb[i]+2*c[i]+d[i])/6);
  }
 }
 const summary=[];
 for(const [e,fc] of [[1.e-6,1],[1.e-5,1],[1.e-4,1],[1.e-3,1],[.01,1],[.1,1],[1,1]]){
  let end=0,flat=0;
  for(let j=1;j<bands.length;j++){const b=bands[j];if(b.metric>e||b.focal>=fc||b.minimumVerticalNormal<=0)break;end=j;}
  for(let j=1;j<bands.length;j++){if(bands[j].flatError>e)break;flat=j;}
  summary.push({e,terminal:bands[end],flatWidth:flat*step});
 }
 return {shape,scale,width,steps,sides,summary,bands};
}
function certifyAllOpeningHuStrips(geometry, radialCells=1600, widthMillionths=58500){
 const {I,Q,one,zero,add,sub,mul,div,root,sq,scale,k,R,data}=geometry;
 const width=Q(widthMillionths,1000000),dv=div(width,I(radialCells));
 let J=one,arc=zero,sectionCurvature=0,maxSlope=0,materialError=0;
 for(let j=0;j<radialCells;j++){
  const l=mul(I(j),dv),h=mul(I(j+1),dv),v=[Math.max(0,l[0]),h[1]];
  const d=data(v,h[1]<.007),slope=div(d.jp,k),zp=root(sub(one,sq(slope)));
  const curvature=div(d.jpp,mul(k,zp)),inside=add(J,mul([0,dv[1]],d.Jv));
  materialError=Math.max(materialError,sub(one,div(one,sq(inside)))[1]);
  sectionCurvature=Math.max(sectionCurvature,curvature[1]);
  maxSlope=Math.max(maxSlope,Math.abs(slope[0]),Math.abs(slope[1]));
  J=add(J,mul(dv,d.Jv));arc=add(arc,mul(dv,d.H));
 }
 const supportRadius=Q(31,100),longitudinalLimit=div(one,k);
 if(!(supportRadius[1]<longitudinalLimit[0]&&mul(supportRadius,I(sectionCurvature))[1]<1))throw Error('radius exceeds one of the two convex support windows');
 return {radialCells,widthMillionths,arc,J,materialError,maxSlope,sectionCurvature,commonRollingRadius:supportRadius,focalAndOrderedFootRatio:div(R,supportRadius)[1]};
}
module.exports={certifyHuTerminalHeight,huTerminalHeightSweep,certifyAllOpeningHuStrips};
if(require.main===module){
 const geometry=actualMeridian(3200,0,true);
 const result=certifyHuTerminalHeight(geometry,1800,160,69);
 if(!(result.metric<.786e-6 && result.allOrderedFootRatioUpper<.881 &&
      result.arcWidth[0]>.0689978 && result.nuLower>.99805))throw Error('terminal strip certificate failed');
 const flatError=geometry.sub(geometry.one,geometry.div(geometry.one,geometry.sq(result.J)));
 if(!(flatError[0]>4.e-6))throw Error('flat comparison unresolved');
 const moving=certifyAllOpeningHuStrips(geometry,1800,58900);
 if(!(moving.materialError<.992e-6 && moving.arc[0]>.0588984 && moving.focalAndOrderedFootRatio<.872))throw Error('all-time opening window failed');
 const amplitude=certifyHuTerminalHeight(geometry,800,32,589,true,10000);
 if(!(amplitude.metric<.997e-6 && amplitude.allOrderedFootRatioUpper<.591))throw Error('complete terminal height homotopy failed');
 console.log(JSON.stringify({terminal:result,allTime:moving,amplitude}));
}
