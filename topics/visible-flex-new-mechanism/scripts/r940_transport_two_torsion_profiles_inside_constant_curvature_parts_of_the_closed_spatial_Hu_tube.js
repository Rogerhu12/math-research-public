'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function makeTravellingTwistSphere(time,nsteps=6500){
 if(time<0||time>1)throw Error('invalid time');
 const r=.276,rho=.553,a=.355,leg=.92,phi=1.515,er=.001,eb=.006,rim=.2704,ec=.0002,initialMiddleTurn=.045,centralSpin=.024,armSpin=1.15;
 const lb=rho*phi+er,S=a+lb+leg,H=rim*Math.PI/2+ec;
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
 const start0=.245*(1-time)+.053*time,start1=a+(lb-.013-.028)*(1-time)+.013*time;
 function primitive(s){
  if(s<=a)return scale(shape(s),initialMiddleTurn);
  const j=armTilt(s-a);return [initialMiddleTurn+j[0],j[1],j[2]];
 }
 function phaseJet(s){
  const v=constant(0);
  for(const [start,width,spin] of [[start0,.039,centralSpin],[start1,.028,armSpin]]){
   const b=(s-start)/width;
   if(b>=1){v[0]+=spin;continue;}if(b<=0)continue;
   v[0]+=spin*sm(b);v[1]+=spin*smD(b)/width;v[2]+=spin*60*b*(1-b)*(1-2*b)/(width*width);
  }
  return v;
 }
 const get0=v=>v.map(x=>x[0]),matvec=(B,v)=>B[0].map((_,i)=>B[0][i]*v[0]+B[1][i]*v[1]+B[2][i]*v[2]);
 function step(state,lo,hi){
  const p=(phaseJet(lo)[0]+phaseJet(hi)[0])/2,v=primitive(hi)[0]-primitive(lo)[0],u=Math.cos(p),w=Math.sin(p);
  function rotate(x){const c=Math.cos(x),s=Math.sin(x),d=1-c;return [[c,u*s,w*s],[-u*s,1-u*u*d,-u*w*d],[-w*s,-w*u*d,1-w*w*d]].map(y=>matvec(state.B,y));}
  return {B:rotate(v),C:A(state.C,M(rotate(v/2)[0],hi-lo))};
 }
 const dl=(a+lb)/nsteps,states=[{B:[[1,0,0],[0,1,0],[0,0,1]],C:[0,0,0]}],memo=new Map();
 for(let i=0;i<nsteps;i++)states.push(step(states[i],i*dl,(i+1)*dl));
 function chart(s){
  if(memo.has(s))return memo.get(s);
  const u=Math.min(s,a+lb),i=Math.min(nsteps,Math.floor(u/dl)),z=step(states[i],i*dl,u),T=z.B[0],ch=phaseJet(s),angle=ch[0],N=A(M(z.B[1],Math.cos(angle)),M(z.B[2],Math.sin(angle))),B=A(M(z.B[1],-Math.sin(angle)),M(z.B[2],Math.cos(angle))),C=A(z.C,M(T,s-u));
  const [,k,kp]=primitive(s),tau=ch[1],tp=ch[2],jp=(v,v1,v2)=>v.map((x,j)=>[x,v1[j],v2[j]]);
  const out={C:jp(C,T,M(N,k)),n:jp(N,A(M(T,-k),M(B,tau)),A(A(M(T,-kp),M(B,tp)),M(N,-(k*k+tau*tau)))),b:jp(B,M(N,-tau),A(A(M(T,tau*k),M(N,-tp)),M(B,-tau*tau)))};
  memo.set(s,out);return out;
 }
 const end=chart(S),TE=end.C.map(x=>x[1]),NE=get0(end.n),BE=get0(end.b),ce=get0(end.C);
 function capTheta(q){if(q<ec)return [q*q/(2*ec*rim),q/(ec*rim)];if(q>H-ec){const d=H-q;return [Math.PI/2-d*d/(2*ec*rim),d/(ec*rim)];}return [(q-ec/2)/rim,1/rim];}
 function capRad(q){const v=integrate(s=>{const th=capTheta(s)[0];return [Math.sin(th),Math.cos(th),0];},q,[ec,H-ec]);const [th,k]=capTheta(q);return {rr:[r-v[0],-Math.sin(th),-k*Math.cos(th)],ax:[v[1],Math.cos(th),-k*Math.sin(th)]};}
 function positive(s,theta){
  let C,n,b,rr;if(s<=S){({C,n,b}=chart(s));rr=constant(r);}
  else{const u=capRad(Math.min(H,s-S));rr=u.rr;n=NE.map(constant);b=BE.map(constant);C=ce.map((x,i)=>add(constant(x),scale(u.ax,TE[i])));}
  const c=Math.cos(theta),sn=Math.sin(theta),N=n.map((v,i)=>mul(rr,add(scale(v,c),scale(b[i],sn)))),V=n.map((v,i)=>mul(rr,add(scale(v,-sn),scale(b[i],c)))),X=C.map((v,i)=>add(v,N[i])),col=(v,k)=>v.map(x=>x[k]);
  return [col(X,0),col(X,1),col(V,0),col(X,2),col(V,1),M(col(N,0),-1)];
 }
 function at(side,s,theta){const v=positive(s,side*theta);if(side>0)return v;
  return v.map((row,k)=>{const flip=k===2||k===4?-1:1;return [-row[0]*flip,row[1]*flip,-row[2]*flip];});}
 function disk(side,x,y){const u=capRad(H);const p=A(A(ce,M(TE,u.ax[0])),M(A(M(NE,x),M(BE,side*y)),u.rr[0]));return side>0?p:[-p[0],p[1],-p[2]];}
 return {time,r,a,lb,S,H,at,disk,center(s){return get0(chart(s).C);},materialPeriod:2*Math.PI};
}

function coverTravellingTwist(g,profile,t,n=4200){
 const {I,Q,one,pi,add,sub,neg,mul,div,sq,scale,root}=g,tt=I(t),p=profile(g,100,4,10,97,true),sin=x=>p.trig(x,false),cos=x=>p.trig(x,true);
 const r=Q(276,1000),R=Q(270259,1e6),rho=Q(553,1000),l=Q(355,1000),e=Q(1,1000),eb=Q(6,1000),k=Q(45,1000),phi=Q(1515,1000),leg=Q(92,100),rim=Q(2704,10000),ec=Q(2,10000),den=sub(l,div(eb,I(2))),lb=add(mul(rho,phi),e),cy=Q(93,100),h=div(add(l,lb),I(n)),w1=Q(39,1000),w2=Q(28,1000),s1=add(mul(sub(one,tt),Q(245,1000)),mul(tt,Q(53,1000))),s2=add(l,add(mul(sub(one,tt),sub(sub(lb,Q(13,1000)),w2)),mul(tt,Q(13,1000)))),spin1=Q(24,1000),spin2=Q(115,100);
 const F=x=>mul(sq(sq(x)),add(sub(Q(5,2),scale(x,3)),sq(x)));
 const cap=x=>[Math.max(0,Math.min(1,x[0])),Math.max(0,Math.min(1,x[1]))];
 const smooth=x=>{x=cap(x);if(x[1]===0)return I(0);if(x[0]===1)return one;return mul(mul(x,sq(x)),add(sub(I(10),scale(x,15)),scale(sq(x),6)));};
 function angle(s){if(s[1]<=sub(l,eb)[0])return div(mul(k,s),den);if(s[0]>=l[1]){const q=sub(s,l);if(q[1]<=e[0])return add(k,div(mul(e,F(cap(div(q,e)))),rho));if(q[0]>=sub(lb,e)[1])return sub(add(k,phi),div(mul(e,F(cap(div(sub(lb,q),e)))),rho));if(q[0]>=e[1]&&q[1]<=sub(lb,e)[0])return add(k,div(sub(q,div(e,I(2))),rho));}if(s[0]>=sub(l,eb)[1]&&s[1]<=l[0])return mul(k,sub(one,div(mul(eb,F(cap(div(sub(l,s),eb)))),den)));const seams=[[sub(l,eb),div(mul(k,sub(l,eb)),den)],[l,k],[add(l,e),add(k,div(e,scale(rho,2)))],[sub(add(l,lb),e),sub(add(k,phi),div(e,scale(rho,2)))],[add(l,lb),add(k,phi)]];
 const anchor=seams.reduce((a,b)=>Math.abs(s[0]-a[0][0])<Math.abs(s[0]-b[0][0])?a:b),z=sub(s,anchor[0]),err=div(I(Math.max(-z[0],z[1])),rho)[1];
 return [sub(anchor[1],I(err))[0],add(anchor[1],I(err))[1]];}
 const phase=s=>add(mul(spin1,smooth(div(sub(s,s1),w1))),mul(spin2,smooth(div(sub(s,s2),w2))));
 const aplus=(a,b)=>a.map((v,i)=>add(v,b[i])),smul=(a,b)=>a.map(v=>mul(v,b)),zero=[I(0),I(0),I(0)],axis=[[one,I(0),I(0)],[I(0),one,I(0)],[I(0),I(0),one]];
 const set=(P,v)=>P.reduce((a,c,i)=>aplus(a,smul(c,v[i])),zero);
 let B=axis,C=zero,ang=angle(I(0)),ch=phase(I(0)),maxRad=0,witness;
 const boundNorm=v=>root(add(sq(v[0]),add(sq(sub(v[1],cy)),sq(v[2]))));
 for(let i=1;i<=n;i++){
   const s=scale(h,i),aa=angle(s),chi=phase(s),v=sub(aa,ang),mc=div(add(ch,chi),I(2)),u=cos(mc),w=sin(mc),c=cos(v),sn=sin(v),j=sub(one,c);
   maxRad=Math.max(maxRad,add(boundNorm(C),h)[1]);C=aplus(C,smul(B[0],h));
   B=[[c,mul(u,sn),mul(w,sn)],[neg(mul(u,sn)),sub(one,mul(sq(u),j)),neg(mul(mul(u,w),j))],[neg(mul(w,sn)),neg(mul(mul(w,u),j)),sub(one,mul(sq(w),j))]].map(col=>set(B,col));
   ch=chi;ang=aa;
   if(i===Math.floor(.855*n/(.355+.553*1.515+.001))){const n0=aplus(smul(B[1],cos(ch)),smul(B[2],sin(ch))),foot=aplus(C,smul(n0,neg(r)));witness=[neg(foot[0]),foot[1],neg(foot[2])];}
 }
 maxRad=Math.max(maxRad,boundNorm(C)[1]);C=aplus(C,smul(B[0],leg));maxRad=Math.max(maxRad,boundNorm(C)[1]);
 const dirErr=div(mul(h,add(spin1,spin2)),scale(rho,2)),len=add(l,lb),posErr=mul(len,add(dirErr,div(h,scale(rho,2)))),endErr=add(posErr,mul(add(leg,add(rim,ec)),dirErr)),bodyErr=add(posErr,mul(leg,dirErr));
 const polar=aplus(C,smul(B[0],[rim[0],add(rim,ec)[1]])),half=root(add(sq(polar[0]),sq(polar[2])));
 const hLo=sub(half,endErr)[0],hHi=add(half,endErr)[1],D=scale(add(add(add(I(maxRad),bodyErr),r),ec),2);
 const raw=root(polar.reduce((z,v,j)=>add(z,sq(sub(v,witness[j]))),I(0))),Dlow=sub(raw,add(endErr,add(posErr,mul(r,dirErr))));
 return {diameterLowerAtTwoActualMaterialFeet:Dlow[0],t,n,half:[hLo,hHi],diameterUpper:D[1],rotationError:dirErr[1],polarPositionError:endErr[1],trueRollingRadius:.270259,minCenterlineJacobian:sub(one,div(add(r,R),rho))[0]};
}

function checkTranslatedLocalPatches(make,t){
 const left=make(0),now=make(t),r=.276,a=.355,b=.553*1.515+.001,ss=[.245,.053*t+.245*(1-t),a+b-.013-.028,a+.013*t+(b-.013-.028)*(1-t)],dot=(x,y)=>x.reduce((u,v,i)=>u+v*y[i],0),sub=(x,y)=>x.map((u,i)=>u-y[i]),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],error={t,maxGramRelative:0,maxOrientedSecondForm:0,maxNeighborhoodChord:0,matchedPatches:0};
 for(let side of [-1,1])for(let j of [0,2])for(let k=0;k<7;k++)for(let m=0;m<12;m++){
   const q=(k+.31)*(j===0?.039:.028)/7,th=2*Math.PI*(m+.29)/12,P=[],Q=[];
   for(let [ds,da] of [[0,0],[.00054,.0012],[-.00052,.0008],[.00041,-.0018],[-.00056,-.0013]]){
    const z=left.at(side,ss[j]+q+ds,th+da),h=now.at(side,ss[j+1]+q+ds,th+da);P.push(z[0]);Q.push(h[0]);
    const zn=cross(z[1],z[2]),hn=cross(h[1],h[2]),ng=Math.hypot(...zn),nh=Math.hypot(...hn);
    for(const [d,e] of [[1,1],[1,2],[2,2]])error.maxGramRelative=Math.max(error.maxGramRelative,Math.abs(dot(z[d],z[e])-dot(h[d],h[e]))/(1+Math.abs(dot(z[d],z[e]))));
    for(let l=3;l<=5;l++)error.maxOrientedSecondForm=Math.max(error.maxOrientedSecondForm,Math.abs(dot(z[l],zn)/ng-dot(h[l],hn)/nh)/(1+Math.abs(dot(z[l],zn)/ng)));
   }
   for(let d=0;d<P.length;d++)for(let k=0;k<d;k++)error.maxNeighborhoodChord=Math.max(error.maxNeighborhoodChord,Math.abs(Math.hypot(...sub(P[d],P[k]))-Math.hypot(...sub(Q[d],Q[k]))));
   error.matchedPatches++;
 }return error;
}

function angularRelease(g,profile){
 const {one,Q,I,sub,add,mul,div,sq,root,scale}=g,p=profile(g,100,4,10,97,true),sine=x=>p.trig(x,false);
 function cost(v,a){const b=mul(v,sine(div(a,I(2)))),D=root(add(sub(one,sq(v)),sq(b)));return div(scale(mul(b,D),2),add(sq(D),sq(b)));}
 const r=Q(276,1000),rho=Q(553,1000),v=div(r,rho),a=Q(115,100),e=cost(v,a),center=cost(div(mul(r,Q(45,1000)),Q(352,1000)),Q(24,1000)),J=sub(one,v),ds=div(Q(27,10000),J);
 if(ds[1]>=.0054||e[1]>=.57||center[1]>=.001)throw Error('lost clock or tube localization');return {angularlyReleasedMetricPeakUpper:e[1],middleAngularlyReleasedPeakUpper:center[1],threeIntrinsicBallRadiiInLongitudinalMaterial:ds[1],trueIntrinsicBallRadius:.0009};
}
function prove(){const g=geometry(100,0,true),a=coverTravellingTwist(g,profile,0,3300),b=coverTravellingTwist(g,profile,1,3300),m=g.div(g.sub(g.I(b.half[0]),g.I(a.half[1])),g.I(a.diameterUpper)),u=g.div(g.sub(g.I(b.half[0]),g.div(g.I(a.diameterUpper),g.I(2))),g.I(a.diameterUpper));if(a.diameterUpper>=2.70259||m[0]<=.3||u[0]<=0)throw Error('unresolved macroscopic bounds');return {initial:a,terminal:b,twoSignedMaterialLower:m[0],unmarkedLower:u[0],clockAndLocality:angularRelease(g,profile)};}
module.exports={makeTravellingTwistSphere,prove,checkTranslatedLocalPatches};
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--patches'?checkTranslatedLocalPatches(makeTravellingTwistSphere,Number(process.argv[3]||1)):prove(),null,2));
