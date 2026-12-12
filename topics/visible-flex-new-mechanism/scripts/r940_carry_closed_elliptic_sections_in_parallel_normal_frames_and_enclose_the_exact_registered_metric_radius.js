'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const oldBridge=require('./r940_bend_the_whole_middle_axis_of_a_round_bridge_in_space_and_swing_both_complete_rigid_Hu_arms.js');



function makeEllipticBishopArms(time,parameters={}){
 if(time<0||time>1)throw Error('invalid time');
 const r=.276,rho=.553,a=.355,leg=.92,phi=1.56,er=.001,eb=.006,rim=.2704,ec=.0002,delta=(parameters.turn??.1285)*time,psi=(parameters.spin??.005)*time,gamma=(parameters.skew??.002)*time;
 const lb=rho*phi+er,S=a+lb+leg,H=rim*Math.PI/2+ec,flex=(parameters.flex??.103)*time;
 const sm=x=>x**3*(10-15*x+6*x*x),smD=x=>30*x*x*(1-x)*(1-x),F=x=>x**4*(2.5-3*x+x*x);
 const A=(x,y)=>x.map((v,i)=>v+y[i]),M=(x,c)=>x.map(v=>v*c),cv=(x,y,z)=>[x,y,z];
 const add=(x,y)=>x.map((v,i)=>v+y[i]),mul=(x,y)=>[x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]],scale=(x,c)=>x.map(z=>z*c),constant=x=>[x,0,0];
 const sin=x=>[Math.sin(x[0]),Math.cos(x[0])*x[1],Math.cos(x[0])*x[2]-Math.sin(x[0])*x[1]**2],cos=x=>[Math.cos(x[0]),-Math.sin(x[0])*x[1],-Math.sin(x[0])*x[2]-Math.cos(x[0])*x[1]**2];
 const ab=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],wt=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function quad(f,x,y){let n=[0,0,0];const mid=(x+y)/2,h=(y-x)/2;for(let i=0;i<4;i++)for(const sign of [-1,1])n=A(n,M(f(mid+h*sign*ab[i]),h*wt[i]));return n;}
 function integrate(f,x,cuts){let v=[0,0,0],lo=0;for(const e of [...cuts,x]){const hi=Math.min(e,x);if(hi>lo)v=A(v,quad(f,lo,hi));lo=hi;if(lo>=x)break;}return v;}
 function shape(s){const den=a-eb/2;if(s<a-eb)return [s/den,1/den,0];const x=(a-s)/eb;return [1-eb*F(x)/den,sm(x)/den,-smD(x)/(eb*den)];}
 function armTilt(s){
  if(s<=0)return [0,0,0];if(s>=lb)return [phi,0,0];
  if(s<er)return [er*F(s/er)/rho,sm(s/er)/rho,smD(s/er)/(rho*er)];
  if(s>lb-er){const x=(lb-s)/er;return [phi-er*F(x)/rho,sm(x)/rho,-smD(x)/(rho*er)];}
  return [(s-er/2)/rho,1/rho,0];
 }
 const compensator=.98,lateLength=r*phi/compensator+er,lateStart=lb+leg-lateLength,aspect=.9975;
 function legWindow(q){
  const x=q-lateStart;
  if(x<=0)return [0,0,0];if(x<er)return [er*F(x/er),sm(x/er),smD(x/er)/er];
  if(x>lateLength-er){const v=(lateLength-x)/er;return [lateLength-er-er*F(v),sm(v),-smD(v)/er];}
  return [x-er/2,1,0];
 }
 function axial(q){const raw=armTilt(q),lw=legWindow(q);return [1-flex*r*raw[1]+flex*compensator*lw[1],-flex*r*raw[2]+flex*compensator*lw[2]];}
 function openedTilt(q){
  const end=lb+leg,v=armTilt(q);
  let W;
  if(q<=er){const x=q/er;W=[er*F(x),sm(x),smD(x)/er];}
  else if(q>=end-er){const x=(end-q)/er;W=[end-er-er*F(x),sm(x),-smD(x)/er];}
  else W=[q-er/2,1,0];
  const legW=legWindow(q);
   return v.map((a,i)=>a-flex*(W[i]-compensator*legW[i])/r);
 }
 function bishopAngle(f){
  const [u,du,ddu]=f;
  let angle=0,coefficient=1;
  for(let j=0;j<10;j++){angle-=gamma*coefficient*(u**(2*j+1)/(2*j+1)-2*u**(2*j+2)/(2*j+2));coefficient*=-delta*delta/((2*j+1)*(2*j+2));}
  const cq=Math.cos(delta*u),sn=Math.sin(delta*u),first=-gamma*(1-2*u)*cq,second=2*gamma*cq+gamma*(1-2*u)*delta*sn;
  return [angle,first*du,second*du*du+first*ddu];
 }
 function shaft(s){
  const f=shape(s),al=scale(f,-delta),be=scale(mul(f,add(constant(1),scale(f,-1))),gamma),ca=cos(al),sa=sin(al),cb=cos(be),sb=sin(be),q=bishopAngle(f),cq=cos(q),sq=sin(q);
  const T=[ca,mul(sa,cb),mul(sa,sb)],U=[scale(sa,-1),mul(ca,cb),mul(ca,sb)],V=[constant(0),scale(sb,-1),cb],n=U.map((w,i)=>add(mul(w,cq),mul(V[i],sq))),b=U.map((w,i)=>add(scale(mul(w,sq),-1),mul(V[i],cq)));
  return {T,n,b};
 }
 const j=shaft(a),get0=v=>v.map(q=>q[0]),TJ=get0(j.T),NJ=get0(j.n),BJ=get0(j.b);
 const cj=integrate(s=>get0(shaft(s).T),a,[a-eb]),memo=new Map();
 function arm(q){const ph=openedTilt(q),c=cos(ph),sn=sin(ph);return {T:TJ.map((x,i)=>add(scale(c,x),scale(sn,NJ[i]))),n:TJ.map((x,i)=>add(scale(sn,-x),scale(c,NJ[i]))),b:BJ.map(constant)};}
 const cuts=[er,lb-er,lb,lateStart,lateStart+er,lb+leg-er],je=arm(lb+leg),TE=get0(je.T),NE=get0(je.n),BE=get0(je.b),ce=A(cj,integrate(s=>M(get0(arm(s).T),axial(s)[0]),lb+leg,cuts)); 
 function chart(s){
  if(memo.has(s))return memo.get(s);let J,C;
  if(s<=a){J=shaft(s);C=integrate(v=>get0(shaft(v).T),s,[a-eb]);}
  else{const q=s-a;J=arm(q);C=A(cj,integrate(v=>M(get0(arm(v).T),axial(v)[0]),q,cuts));}
  const v=s<=a?[1,0]:axial(s-a);const p={C:C.map((x,i)=>[x,v[0]*J.T[i][0],v[1]*J.T[i][0]+v[0]*J.T[i][1]]),n:J.n,b:J.b};memo.set(s,p);return p;
 }
 function capTheta(q){if(q<ec)return [q*q/(2*ec*rim),q/(ec*rim)];if(q>H-ec){const d=H-q;return [Math.PI/2-d*d/(2*ec*rim),d/(ec*rim)];}return [(q-ec/2)/rim,1/rim];}
 function capRad(q){const v=integrate(s=>{const th=capTheta(s)[0];return [Math.sin(th),Math.cos(th),0];},q,[ec,H-ec]);const [th,k]=capTheta(q);return {rr:[r-v[0],-Math.sin(th),-k*Math.cos(th)],ax:[v[1],Math.cos(th),-k*Math.sin(th)]};}
 function positive(s,theta){
  let C,n,b,rr;if(s<=S){({C,n,b}=chart(s));rr=constant(r);}
  else{const u=capRad(Math.min(H,s-S));rr=u.rr;n=NE.map(constant);b=BE.map(constant);C=ce.map((x,i)=>add(constant(x),scale(u.ax,TE[i])));}
  const c=Math.cos(theta),sn=Math.sin(theta),N=n.map((v,i)=>mul(rr,add(scale(v,c),scale(b[i],aspect*sn)))),V=n.map((v,i)=>mul(rr,add(scale(v,-sn),scale(b[i],aspect*c)))),X=C.map((v,i)=>add(v,N[i])),col=(v,k)=>v.map(x=>x[k]);
  return [col(X,0),col(X,1),col(V,0),col(X,2),col(V,1),M(col(N,0),-1)];
 }
 function at(side,s,theta){const v=positive(s,side*theta);if(side>0)return v;
  return v.map((row,k)=>{const flip=k===2||k===4?-1:1;return [-row[0]*flip,row[1]*flip,-row[2]*flip];});}
 function disk(side,x,y){const u=capRad(H);const p=A(A(ce,M(TE,u.ax[0])),M(A(M(NE,x),M(BE,aspect*side*y)),u.rr[0]));return side>0?p:[-p[0],p[1],-p[2]];}
 return {time,r,a,lb,S,H,at,disk,center(s){return get0(chart(s).C);},materialPeriod:2*Math.PI};
}

function makeEllipticRegisteredSphere(t){
 const base=makeEllipticBishopArms(t);
 const B=.001*t,width=.32,focus=.43,ap=.4;
 function at(side,s,theta){
  const z=(s-base.a-focus)/width;if(Math.abs(z)>=1||!B)return base.at(side,s,theta);
  const u=1-z*z,psi=u**4,ps=-8*z*u**3/width,pss=(-8*u**3+48*z*z*u*u)/width**2;
  const az=Math.atan2(Math.sin(theta-Math.PI/2),Math.cos(theta-Math.PI/2))/ap;
  if(Math.abs(az)>=1)return base.at(side,s,theta);
  const h0=1-az*az,H=h0**4,H1=-8*az*h0**3/ap,H2=(-8*h0**3+48*az*az*h0*h0)/ap**2;
  const qs=1+B*ps*H,qt=B*psi*H1,qss=B*pss*H,qst=B*ps*H1,qtt=B*psi*H2;
  const [X,S,T,SS,ST,TT]=base.at(side,s+B*psi*H,theta);
  const mix=(i,...terms)=>terms.reduce((a,[u,f])=>a+u[i]*f,0),vec=(...terms)=>X.map((_,i)=>mix(i,...terms));
  return [X,vec([S,qs]),vec([S,qt],[T,1]),vec([SS,qs*qs],[S,qss]),vec([SS,qs*qt],[ST,qs],[S,qst]),vec([SS,qt*qt],[ST,2*qt],[TT,1],[S,qtt])];
 }
 return {...base,at};
}

function encloseEllipticBishopSphere(g,prior,certifyOld,n=4096){
 const {I,Q,one,pi,add,sub,mul,div,root,sq,scale}=g,p=prior(g,100,4,10,97,true),sin=x=>p.trig(x,false),cos=x=>p.trig(x,true);
 const r=Q(276,1000),rho=Q(553,1000),a=Q(355,1000),R=Q(270259,1e6),er=Q(1,1000),phi=Q(156,100),leg=Q(92,100),rim=Q(2704,10000),d=Q(103,1000),delta=Q(1285,10000),psi=Q(5,1000),gamma=Q(2,1000),den=Q(352,1000),lb=add(mul(rho,phi),er),end=add(lb,leg);
 const rootData=certifyOld(g,prior),nearQ=sub(one,div(mul(d,rho),r)),terminalAngle=sub(mul(add(one,d),phi),div(mul(d,sub(end,er)),r));
 const J=div(mul(r,delta),den),je=mul(J,mul(gamma,add(Q(5,4),div(sq(delta),I(4))))),H=I(0),gm=div(add(one,sq(sub(one,J))),I(2));
 const e=x=>div(sub(one,sq(sub(one,x))),add(one,sq(sub(one,x))));
 const middle=add(add(e(J),div(add(mul(je,add(scale(add(one,J),2),je)),sq(H)),gm)),div(H,root(gm))),arm=e(d);
 const rad=add(r,R),curv=div(mul(delta,add(one,gamma)),den),middleMargin=sub(cos(scale(delta,2)),mul(rad,curv)),armMargin=sub(one,div(rad,rho)),separate=sub(mul(a,cos(delta)),mul(rad,sin(delta)));
 const c=cos(delta),s=mul(sin(delta),cos(psi)),project=theta=>add(mul(c,cos(theta)),mul(s,sin(theta))),h=div(end,I(n));
 const legRatio=Q(98,100),lateLength=add(div(mul(r,phi),legRatio),er),lateStart=sub(end,lateLength),aspect=Q(9975,10000),newReach=mul(R,sq(aspect));
 let first=mul(a,c);
 for(let i=0;i<n;i++){
  const q=[scale(h,i)[0],scale(h,i+1)[1]],old=(q[0]>=lb[1])?phi:(q[0]>=er[1]&&q[1]<=sub(lb,er)[0])?div(sub(q,div(er,I(2))),rho):[Math.max(0,Math.min(phi[0],div(sub(q,er),rho)[0])),Math.max(0,Math.min(phi[1],div(q,rho)[1]))],integ=(q[0]>=er[1]&&q[1]<=sub(end,er)[0])?sub(q,div(er,I(2))):[Math.max(0,sub(q,er)[0]),q[1]],qleg=sub(q,lateStart),legPrimitive=q[1]<=lateStart[0]?I(0):qleg[0]>=er[1]&&qleg[1]<=sub(lateLength,er)[0]?sub(qleg,div(er,I(2))):[Math.max(0,sub(qleg,er)[0]),Math.max(0,qleg[1])],theta=sub(old,div(mul(d,sub(integ,mul(legRatio,legPrimitive))),r));
  const oldK=q[0]>=lb[1]?I(0):q[0]>=er[1]&&q[1]<=sub(lb,er)[0]?div(one,rho):[0,div(one,rho)[1]],legDer=q[1]<=lateStart[0]?I(0):qleg[0]>=er[1]&&qleg[1]<=sub(lateLength,er)[0]?one:[0,1],speed=add(sub(one,mul(mul(d,r),oldK)),mul(mul(d,legRatio),legDer));
  first=add(first,mul(h,mul(speed,project(theta))));
 }
 first=add(first,mul(rim,project(terminalAngle)));const initial=I(rootData.firstHalfChordUpper),D=I(rootData.initialDiameterUpper),gain=sub(first,initial),mat=div(gain,D),un=div(sub(first,div(D,I(2))),D);
 const wave=Q(1,1000),width=Q(32,100),angularWidth=Q(4,10),u=sin(angularWidth),ka=div(r,rho),upperG=mul(add(one,d),add(one,mul(ka,u))),maxChange=div(mul(d,add(ka,u)),add(one,mul(ka,u))),sectorError=e(maxChange),peakSlope=scale(mul(root(div(one,I(7))),mul(sq(Q(6,7)),Q(6,7))),8),dSlope=div(mul(wave,peakSlope),width),dTilt=div(mul(mul(upperG,wave),peakSlope),mul(mul(r,aspect),angularWidth)),chart=root(add(sq(dSlope),sq(dTilt))),halfChart=div(chart,sub(I(2),chart)),twisted=sub(mul(add(one,sectorError),sq(add(one,halfChart))),one),mu=sub(div(one,rho),div(d,r)),v0=sub(one,mul(d,div(r,rho))),det4=scale(mul(mul(aspect,sq(r)),mul(div(v0,mu),sin(mul(mu,wave)))),2);
 if(newReach[0]<=D[1]/10||twisted[1]>=arm[0]||middle[1]>=arm[0]||arm[1]>=.109||mat[0]<=.3||un[0]<=0||separate[0]<=0||armMargin[0]<=0||middleMargin[0]<=0||terminalAngle[0]<=0||nearQ[0]<=0)throw Error('unverified moving arm '+JSON.stringify([first,mat,un,arm,middle]));
 return {optimalWholeRegisteredError:arm,sectorErrorAfterCompleteWarp:twisted[1],unwarpedSectorBound:sectorError[1],halfClockNormBound:halfChart[1],chartIncrementBound:chart[1],terminalArmAngle:terminalAngle,initialDiameterUpper:D[1],reachLower:newReach[0],originalUnscaledCapRadius:R[0],trueEllipseMinimumRadius:mul(r,sq(aspect))[0],lateWindowOnset:lateStart,initialPolarHalfUpper:initial[1],terminalPolarHalfLower:first[0],twoSignedMaterialLower:mat[0],unmarkedLower:un[0],middleSquaredMetricErrorUpper:middle[1],deformingArmSquaredMetricErrorUpper:arm[1],middleNormalDiskMargin:middleMargin[0],armNormalDiskMargin:armMargin[0],rightArmPlaneSeparation:separate[0],nonplanarityDetLower:det4[0],outgoingArmCurvatureAtTimeOne:div(mul(sub(I(0),d),sub(one,legRatio)),mul(r,add(one,mul(d,legRatio)))),armQuadratureCells:n};
}

function priceMovingArms(t){
 const A=makeEllipticRegisteredSphere(0),B=makeEllipticRegisteredSphere(t),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),sub=(x,y)=>x.map((v,i)=>v-y[i]),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
 const finalWorld=makeEllipticBishopArms(1);const G=j=>[dot(j[1],j[1]),dot(j[1],j[2]),dot(j[2],j[2])],det=g=>g[0]*g[2]-g[1]**2,R=.26890939411,sites=[],stats={t,relativeInitial:0,focus:0,ordinary:0};
 const cuts=[0,A.a-.006,A.a,A.a+.001,A.a+.11,A.a+.43,A.a+.75,A.a+A.lb-.001,A.a+A.lb,A.a+1.3433330612,A.a+1.3443330612,A.S-.001,A.S,A.S+.0002,A.S+A.H-.0002,A.S+A.H];
 function addSurface(i,s,theta){
  const j=B.at(i,s,theta),a=A.at(i,s,theta),w=G(j),g=G(a),d=det(w),n=cross(j[1],j[2]).map(x=>x/Math.sqrt(d)),tr=(w[2]*g[0]+w[0]*g[2]-2*w[1]*g[1])/det(g),de=d/det(g);
  stats.relativeInitial=Math.max(stats.relativeInitial,(Math.abs(tr-2)+Math.sqrt(Math.max(0,tr*tr-4*de)))/2);
  const finalG=G(finalWorld.at(i,s,theta)),axis=.276*.1285*(s<A.a-.006?1/0.352:s<=A.a?((A.a-s)/.006)**3*(10-15*(A.a-s)/.006+6*((A.a-s)/.006)**2)/.352:0),J=1+axis*Math.cos(theta),oldTarget=s<=A.a?[(1+J*J)/2,0,g[2]]:g.map((x,k)=>(x+finalG[k])/2),cz=(s-A.a-.43)/.32,bu=Math.abs(cz)<1?1-cz*cz:0,az=Math.atan2(Math.sin(theta-Math.PI/2),Math.cos(theta-Math.PI/2))/.4,hu=Math.abs(az)<1?1-az*az:0,Qs=1-.0005*8*cz*bu**3*hu**4/.32,Qt=-.0005*bu**4*8*az*hu**3/.4,target=[oldTarget[0]*Qs*Qs,Qs*(oldTarget[0]*Qt+oldTarget[1]),oldTarget[0]*Qt*Qt+2*oldTarget[1]*Qt+oldTarget[2]],d0=det(target),trace=(w[2]*target[0]+w[0]*target[2]-2*w[1]*target[1])/d0;stats.staticMetric=Math.max(stats.staticMetric??0,(Math.abs(trace-2)+Math.sqrt(Math.max(0,trace*trace-4*d/d0)))/2);
  const z=j.slice(3).map(x=>dot(x,n)),trS=(w[2]*z[0]+w[0]*z[2]-2*w[1]*z[1])/d;
  stats.focus=Math.max(stats.focus,R*(Math.abs(trS)+Math.sqrt(Math.max(0,trS*trS-4*(z[0]*z[2]-z[1]*z[1])/d)))/2);
  sites.push([j[0],n]);
 }
 for(const i of [-1,1]){
  for(let m=0;m+1<cuts.length;m++)for(let j=0;j<5;j++)for(let k=0;k<19;k++)addSurface(i,cuts[m]+(cuts[m+1]-cuts[m])*(j+.49)/5,2*Math.PI*(k+.23)/19);
  for(const h of [0,Math.PI/2-.39,Math.PI/2,Math.PI/2+.39,Math.PI])addSurface(i,A.a+.43,h);
  const center=B.disk(i,0,0),dx=sub(B.disk(i,1,0),center),dy=sub(B.disk(i,0,1),center),v=cross(dx,dy),n=v.map(x=>x/Math.hypot(...v));
  sites.push([center,n]);
  for(const m of [.33,.66,.99])for(let k=0;k<19;k++)sites.push([B.disk(i,m*Math.cos(k*2*Math.PI/19),m*Math.sin(k*2*Math.PI/19)),n]);
 }
 for(let j=0;j<sites.length;j++)for(let k=0;k<j;k++){const d=sub(sites[j][0],sites[k][0]),m=dot(d,d);if(m>1e-20)stats.ordinary=Math.max(stats.ordinary,2*R*Math.max(Math.abs(dot(sites[j][1],d)),Math.abs(dot(sites[k][1],d)))/m);}
 const axisRight=B.disk(1,0,0),axisLeft=B.disk(-1,0,0),mid=[.07,.14,.23,.31].map(s=>B.center(s));
 stats.endpointHalfChord=Math.hypot(...sub(axisRight,axisLeft))/2;stats.middleCenterTetrahedronSixVolume=dot(sub(mid[1],mid[0]),cross(sub(mid[2],mid[0]),sub(mid[3],mid[0])));const ring=[0,Math.PI/2,Math.PI,3*Math.PI/2].map(th=>B.at(1,A.a+.43,th)[0]);stats.nonplanarRingSixVolume=Math.abs(dot(sub(ring[0],ring[3]),cross(sub(ring[1],ring[3]),sub(ring[2],ring[3]))));stats.orderedPairs=sites.length*(sites.length-1);return stats;
}



function prove(){return encloseEllipticBishopSphere(geometry(100,0,true),profile,()=>oldBridge.prove(),16384);}
module.exports={makeEllipticBishopArms,makeEllipticRegisteredSphere,prove,priceMovingArms};
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--world'?priceMovingArms(Number(process.argv[3]||0)):prove(),null,2));